"""Build the framework: check it, write the file the tool reads, keep the development wiki in step, write pages for a website.

    python3 bankability/build.py              check, write aissociate/framework.json and the tool's parts of the wiki
    python3 bankability/build.py --site DIR   also write one Markdown page per assessment topic and folder

Needs PyYAML. The tool itself does not: it reads the JSON file.
"""
import glob
import json
import os
import re
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from aissociate.framework import STATEMENT_TYPES, problems  # noqa: E402  the tool's own check of a framework

JSON_PATH = os.path.join(HERE, "..", "aissociate", "framework.json")
TIERS = ("best", "supporting", "stated")


def read(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return yaml.safe_load(f)


def load():
    fw = read("framework.yaml")
    for name in ("framework/stages", "framework/assessment-areas", "ontology/entity-kinds", "ontology/relationship-types",
                 "ontology/source-kinds"):
        fw.update(read(f"{name}.yaml"))  # in this order: it is the order of the built file
    fw["dataroom"], fw["memo"] = read("indexes/dataroom.yaml"), read("indexes/memo.yaml")
    paths = sorted(glob.glob(os.path.join(HERE, "framework", "assessment-topics", "*", "*.yaml")))
    order = [area["id"] for area in fw["assessment_areas"]]
    fw["assessment_topics"] = sorted((read(os.path.relpath(p, HERE)) for p in paths), key=lambda ind: order.index(ind["assessment_area"])
                                     if ind.get("assessment_area") in order else len(order))
    return fw


# ---------------------------------------------------------------- pages for a website

def page(path, title, lines):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"---\ntitle: \"{title}\"\n---\n\n# {title}\n\n" + "\n".join(lines).rstrip() + "\n")


def said(cond):
    if cond.get("answered"):
        return "is answered"
    if cond.get("against"):
        return "goes against its assumption"
    if "is" not in cond:
        return "is given"
    value = cond["is"]
    return "is " + ("yes" if value is True else "no" if value is False else f"`{value}`")


def check_lines(check, std_names):
    title, slot_page = std_names
    lines = [f"### {check['id']}", "", check["question"], "", f"- **Type of check:** {job(check).capitalize()}"]
    if "assumption" in check:
        by = f" A {check['contradicted_by']} contradicts it." if "contradicted_by" in check else ""
        lines.append(f"- **Assumption:** {check['assumption']}.{by}")
    for key, label in (("why", "Why it is asked"), ("flag_when", "Threshold"), ("unit", "Unit"),
                       ("due_by", "Ideally answered by")):
        if key in check:
            lines.append(f"- **{label}:** {title.get(check[key], check[key])}")
    if "options" in check:
        lines.append("- **Options:** " + ", ".join(f"`{o}`" for o in check["options"]))
    if "after" in check:
        lines.append("- **Asked after:** " + ", ".join(check["after"]))
    if "follow_up_test_ids" in check:
        lines.append("- **Tested by:** " + ", ".join(check["follow_up_test_ids"]))
    if "when" in check:
        lines.append("- **Asked when:** " + " or ".join(f"{c['check']} {said(c)}" for c in check["when"]))
    for call in check.get("calls_for", []):
        wanted = f"a {call['entity_kind']}" if "entity_kind" in call else "a relationship of type " + " or ".join(f"`{name}`" for name in call["relationship"])
        wanted += f", with the entity asked about at its `{call['end']}` end" if "end" in call else ""
        lines.append(f"- **Calls for:** {wanted} in the structure, when the answer {said(call)}")
    if "look_in" in check:
        lines.append("- **Where to look:** " + ", ".join(f"[{s}]({slot_page(s)})" for s in check["look_in"]))
    for tier in TIERS:
        if tier in check.get("evidence", {}):
            lines.append(f"- **Evidence, {tier}:** " + ", ".join(title[k] for k in check["evidence"][tier]))
    for key, label in (("ask", "How to ask"), ("if_unknown", "If unknown"), ("note", "Note")):
        if key in check:
            lines.append(f"- **{label}:** {check[key]}")
    for lead in check.get("leads_to", []):
        lines.append(f"- **Leads to:** [{lead['assessment_topic_id']}]({lead['assessment_topic_id']}.md) when the answer {said(lead)}. {lead['reason']}.")
    return lines + [""]


def write_site(fw, out):
    title = {x["id"]: x["title"] for key in ("stages", "assessment_areas", "source_kinds", "relationship_types", "entity_kinds")
             for x in fw[key]}

    def slot_page(slot, up="../"):
        return f"{up}dataroom/{slot[:2]}.md#{slot.replace('.', '')}"

    for ind in fw["assessment_topics"]:
        lines = [ind.get("description", ""), "", f"**{kind(ind)}:** {ind['testable_statement']}", "", f"- **Assessment area:** {title[ind['assessment_area']]}",
                 f"- **Ideally done by:** {title[ind['due_by']]}", "- **Asked about:** " + ", ".join(ind["applies_to"])]
        if "applies_when" in ind:
            lines.append("- **Only when:** " + " or ".join(f"{c['check']} {said(c)}" for c in ind["applies_when"]))
        for key, label in (("matters_more_when", "Matters more"), ("matters_less_when", "Matters less")):
            for item in ind.get(key, []):
                lines.append(f"- **{label}** when {item['check']} {said(item)}. {item['reason']}.")
        for item in ind.get("review_when", []):
            lines.append(f"- **Review required:** {item['reason'].rstrip('.')}.")
        lines += ["", "## Checks", ""]
        for check in ind["checks"]:
            lines += check_lines(check, (title, slot_page))
        page(os.path.join(out, TOPICS, ind["id"] + ".md"), ind["title"], lines)

    looked_in = {}
    for ind in fw["assessment_topics"]:
        link = f"[{ind['title']}](../{TOPICS}/{ind['id']}.md)"
        for slot in {s for check in ind["checks"] for s in check.get("look_in", [])}:
            looked_in.setdefault(slot, []).append(link)
    for folder in fw["dataroom"]["folders"]:
        lines = []
        for sub in folder["sub_folders"]:
            lines += [f"## {sub['id']} {sub['title']}", ""]
            for slot in sub["slots"]:
                belongs = [k["title"] for k in fw["source_kinds"] if k.get("slot") == slot["id"]]
                lines += [f"### {slot['id']} {slot['title']} <a id=\"{slot['id'].replace('.', '')}\"></a>", "",
                          slot["holds"], "", f"- **Expected:** {slot['expected']}"]
                if belongs:
                    lines.append("- **Kinds of source filed here:** " + ", ".join(belongs))
                if slot["id"] in looked_in:
                    lines.append("- **Assessment topics that look here:** " + ", ".join(looked_in[slot["id"]]))
                lines.append("")
        page(os.path.join(out, "dataroom", folder["id"] + ".md"), f"{folder['id']} {folder['title']}", lines)

    lines = [fw["description"], "", f"Version {fw['version']}.", "", "## Assessment topics", ""]
    for area in fw["assessment_areas"]:
        lines += [f"### {area['title']}", "", area["description"], ""]
        lines += [f"- [{i['title']}]({TOPICS}/{i['id']}.md): {i.get('description') or i['testable_statement']}" for i in fw["assessment_topics"]
                  if i["assessment_area"] == area["id"]]
        lines.append("")
    lines += ["## Data room", ""]
    lines += [f"- [{f['id']} {f['title']}](dataroom/{f['id']}.md)" for f in fw["dataroom"]["folders"]]
    lines += ["", "## Lists", "", "- [Stages, kinds of entity, types of relationship and kinds of source](lists.md)"]
    page(os.path.join(out, "index.md"), fw["name"], lines)

    lines = ["## Stages", "", "| Stage | Purpose | Ideal evidence | Ideal age, months |", "|---|---|---|---|"]
    lines += [f"| {s['title']} | {s['purpose']} | {s['ideal_evidence']} | {s['ideal_max_age_months']} |" for s in fw["stages"]]
    lines += ["", "## Kinds of entity", "", "| Kind | What it is |", "|---|---|"]
    lines += [f"| {k['title']} | {k['description']} |" for k in fw["entity_kinds"]]
    lines += ["", "## Types of relationship", "", "| Relationship | What it means | Role it gives |", "|---|---|---|"]
    lines += [f"| {l['title']} (`{l['id']}`) | {l['description']} | {l.get('role_from') or l.get('role_to') or ''} |"
              for l in fw["relationship_types"]]
    lines += ["", "## Kinds of source", "", "| Kind | What it is | Data-room slot |", "|---|---|---|"]
    lines += [f"| {k['title']} | {k['description']} | {k.get('slot', 'internal folder')} |" for k in fw["source_kinds"]]
    page(os.path.join(out, "lists.md"), "Lists", lines)


# ---------------------------------------------------------------- the development wiki

WIKI = os.path.join(HERE, "development")
TOPICS, AREAS = "assessment-topics", "framework"  # the folders with a page for every assessment topic and for every assessment area
END = "<!-- build:end -->"
PART = re.compile(r"<!-- build:begin (\w+) -->\n.*?" + END, re.S)  # a part of a page that the build writes, with its name
NAMED = re.compile(r"\b(?:CAS|OBS)_[A-Z0-9_]+\b")  # the ID of an assessment topic or of a check
KINDS = ("explanation", "reference", "decision", "research", "paper", "overview", "assessment-area")  # what a page is about, if not one topic
APART = ("index.md", "README.md", "contents.md")  # the landing page, how the wiki is written, and the complete index: in no group
LABEL = {"necessary_condition": "Condition", "resilience_assumption": "Assumption", "outcome_target": "Target"}
WORDS = "no one two three four five six seven eight nine ten eleven twelve".split()
SKELETON = """---
title: {title}
about: {about}
---

# {title}

## How the framework examines it

<!-- build:begin glance -->
""" + END + """

## Limits and open questions


## Development notes

"""


def job(check):
    """The type of a check, as shown."""
    return ("mitigation check" if check.get("is_mitigation_check") else "risk signal" if "follow_up_test_ids" in check
            else "test" if "assumption" in check else "question")


def asked(conds):
    """When something is asked, in words: any of these is enough. The checks that share an answer stand together."""
    groups = {}
    for cond in conds:
        groups.setdefault(said(cond), []).append(cond["check"])
    return "; or ".join(f"{' or '.join(ids)} {how}" for how, ids in groups.items())


def count(number, noun):
    """A count with its noun, in words up to twelve."""
    return f"{WORDS[number] if number < len(WORDS) else number} {noun}{'s' * (number != 1)}"


def kind(ind):
    """What the testable statement of an assessment topic is, in one word: a condition, an assumption or a target."""
    return LABEL.get(ind.get("statement_type"), "Testable statement")


def part(name, lines):
    """A part of a page that the build writes, between its markers."""
    return "\n".join([f"<!-- build:begin {name} -->", *lines, END])


def glance(ind, fw):
    """What the framework holds on one assessment topic: the part of its page that the build writes under its description."""
    title = {x["id"]: x["title"] for key in ("stages", "assessment_areas", "source_kinds", "assessment_topics") for x in fw[key]}
    jobs = [job(check) for check in ind["checks"]]
    own = sum("when" in check for check in ind["checks"])
    why = lambda items, name: [f"  - {name(item)}. {item['reason'].rstrip('.')}." for item in items]
    when = lambda item: f"{item['check']} {said(item)}"
    lines = [f"- **{kind(ind)}:** {ind['testable_statement']}", f"- **Assessment area:** {title[ind['assessment_area']]}. **Asked of:** "
             f"{', '.join(ind['applies_to'])}. **Ideally by:** {title[ind['due_by']]}."]
    if "statement_type" in ind:
        lines.append(f"- **Statement type:** {STATEMENT_TYPES[ind['statement_type']]}, {ind['basis']}.")
    if "applies_when" in ind:
        lines.append(f"- **Applies only when:** {asked(ind['applies_when'])}.")
    review = ind.get("review_when", [])
    for label, items, name in (("Matters more when", ind.get("matters_more_when", []), when), ("Matters less when", ind.get("matters_less_when", []), when),
                               ("Looked at again when a new source arrives", [item for item in review if "new_source" in item], lambda item: title[item["new_source"]]),
                               ("Looked at again when another check is answered", [item for item in review if "check" in item], when)):
        lines += [f"- **{label}:**", *why(items, name)] * bool(items)
    leads = {}  # the topics that an answer here leads to: one line for each topic and answer, with the checks that lead there
    for check in ind["checks"]:
        for lead_ in check.get("leads_to", []):
            ids, reasons = leads.setdefault((lead_["assessment_topic_id"], said(lead_)), ([], []))
            ids.append(check["id"])
            reasons += [lead_["reason"].rstrip(".")] * (lead_["reason"].rstrip(".") not in reasons)
    lines += ["- **Leads to:**"] * bool(leads) + [f"  - [{title[to]}]({to}.md), when {' or '.join(ids)} {how}. {'. '.join(reasons)}."
                                                 for (to, how), (ids, reasons) in leads.items()]
    lines += ["- **Checks:** " + ", ".join(f"{jobs.count(name)} {name}{'s' * (jobs.count(name) != 1)}" for name in dict.fromkeys(jobs))
              + f". Conditional: {own} of {len(jobs)}.", "", "| Check | Type | Answer | Asked when | Question |", "|---|---|---|---|---|"]
    for check in ind["checks"]:
        words = check["question"] if len(check["question"]) <= 110 else check["question"][:110].rsplit(" ", 1)[0] + " ..."
        lines.append(f"| {check['id']} | {job(check)} | {check['answer'].replace('_', '/')} | {asked(check.get('when', []))} | "
                     f"{words.replace('|', '/')} |")
    return lines


def wiki_data():
    """The development wiki as data, from wiki.json: its areas with their groups, the order in which the topics of an
    assessment area are read, and the earlier path of each folder and page that has moved."""
    with open(os.path.join(WIKI, "wiki.json"), encoding="utf-8") as f:
        return json.load(f)


def in_order(fw, data):
    """The assessment topics of each assessment area, by the ID of the area, in the order in which wiki.json has them read.
    A topic that it does not name comes after those it names."""
    given = data.get("topic_order", {})
    place = lambda ind: (given.get(ind["assessment_area"], []) + [ind["id"]]).index(ind["id"])
    return {area["id"]: sorted((ind for ind in fw["assessment_topics"] if ind["assessment_area"] == area["id"]), key=place)
            for area in fw["assessment_areas"]}


def area_page(area, mine):
    """The page of an assessment area: what the area examines, then each of its assessment topics with its description."""
    kinds = [kind(ind).lower() for ind in mine]
    counts = [count(kinds.count(name), name) for name in dict.fromkeys(kinds)]
    lines = [area["description"], "", f"{count(len(mine), 'assessment topic').capitalize()} with {sum(len(ind['checks']) for ind in mine)} "
             f"checks: {' and '.join(filter(None, [', '.join(counts[:-1]), counts[-1]]))}."]
    for ind in mine:
        lines += ["", f"## [{ind['title']}](../{TOPICS}/{ind['id']}.md)", "", ind["description"], "",
                  f"{kind(ind)}, {ind.get('basis', 'no basis given')}. {len(ind['checks'])} checks."]
    return f"---\ntitle: {area['title']}\nabout: assessment-area\n---\n\n# {area['title']}\n\n{part('area', lines)}\n"


def overview(fw, order):
    """The framework on one page, for its overview: what it holds, then each assessment area with a table of its topics."""
    stage = {x["id"]: x["title"] for x in fw["stages"]}
    asked_when = sum("when" in check or "applies_when" in ind for ind in fw["assessment_topics"] for check in ind["checks"])
    lines = [f"Version {fw['version']} holds {len(fw['assessment_topics'])} assessment topics in {count(len(fw['assessment_areas']), 'assessment area')}, "
             f"with {sum(len(ind['checks']) for ind in fw['assessment_topics'])} checks. {asked_when} of the checks are conditional: each is asked "
             "only when the kind of investment or an earlier answer calls for it."]
    for area in fw["assessment_areas"]:
        lines += ["", f"## [{area['title']}]({AREAS}/{area['id']}.md)", "", area["description"], "",
                  "| Assessment topic | What is tested | Ideally by | Checks |", "|---|---|---|---|"]
        lines += [f"| [{ind['title']}]({TOPICS}/{ind['id']}.md) | {kind(ind)}, {ind.get('basis', 'no basis given')} | {stage[ind['due_by']]} | "
                  f"{len(ind['checks'])} |" for ind in order[area["id"]]]
    return lines


def top(text):
    """The top lines of a page, by their names."""
    block = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return dict(re.findall(r"^(\w+):[ \t]*(.*?)[ \t]*$", block.group(1), re.M)) if block else {}


def lead(text):
    """The first sentence that a page says of itself, for a line of an index."""
    text = re.sub(r"<!-- build:(?:begin \w+|end) -->\n?", "", re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S))
    for block in re.split(r"\n\s*\n", text):
        block = re.sub(r"^> (\*\*[^*]+\*\*\s*)?", "", " ".join(block.split()))  # a note at the top of a page: without its mark
        if block and not block.startswith(("#", "|", "- ", "<!--")):
            return (re.match(r".+?[.!?](?=\s|$)", block) or re.match(".+", block)).group()
    return "*not written yet*"


def shelves(fw, texts, data):
    """Where every page stands: the areas of wiki.json in order, each with its groups, and each group with its pages in order.
    A group holds the pages that wiki.json names for it, then those of its folder, then those whose top lines name it. The
    assessment areas of the framework follow the groups of the area that asks for them, each with its page and its topics."""
    tops = {path: top(text) for path, text in texts.items()}
    by_title = lambda path: (path != "reference/vocabulary.md", tops[path].get("title", path).lower())

    def held(group):
        folder = [path for path in texts if "folder" in group and os.path.dirname(path) == group["folder"]]
        dated = sorted((path for path in folder if "date" in tops[path]), key=lambda path: (tops[path]["date"], path))
        named = sorted((path for path in texts if "id" in group and tops[path].get("group") == group["id"]),
                       key=lambda path: (int(tops[path].get("order") or 0), path))
        return [*group.get("pages", []), *dated, *sorted(set(folder) - set(dated), key=by_title), *named]

    found, order = [], in_order(fw, data)
    for area in data["areas"]:
        groups = [("Overview", [area["page"]])] + [(group["title"], held(group)) for group in area["groups"]] if "groups" in area else [
            (None, [area["page"], *held(area)])]
        if area.get("assessment_areas"):
            groups += [(mine["title"], [f"{AREAS}/{mine['id']}.md"] + [f"{TOPICS}/{ind['id']}.md" for ind in order[mine["id"]]])
                       for mine in fw["assessment_areas"]]
        found.append({"title": area["title"], "purpose": area["purpose"], "groups": [(name, paths) for name, paths in groups if paths]})
    return found


def contents(fw, texts, data):
    """The complete index: every page of the wiki once, by area and group, each with a line on what it is. The website
    builds its menu from this page."""
    tops, by_id = {path: top(text) for path, text in texts.items()}, {ind["id"]: ind for ind in fw["assessment_topics"]}

    def line(path):
        about, name = tops.get(path, {}).get("about"), tops.get(path, {}).get("title", path)
        if about in by_id:  # an assessment topic: its ID, what is tested and the number of its checks
            ind = by_id[about]
            return f"- [{name}]({path}): {about}. {kind(ind)}, {ind.get('basis', 'no basis given')}. {len(ind['checks'])} checks."
        note = f" ({tops[path].get('status', 'no status')}, {tops[path].get('date', 'no date')})" * (about == "decision")
        return f"- [{name}]({path}){note}: " + re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", lead(texts.get(path, "")))  # no links

    lines = ["---", "title: Contents", "about: overview", "---", "", "# Contents", "",
             "Every page of the wiki, by area. [The landing page](index.md) is the place to start, and [How the wiki is written](README.md) says "
             "how the pages are kept. The build writes this page from `wiki.json`, from the top lines of each page and from the framework.", ""]
    for area in shelves(fw, texts, data):
        lines += [f"## {area['title']}", "", area["purpose"], ""]
        for name, paths in area["groups"]:
            lines += [f"### {name}", ""] * bool(name) + [line(path) for path in paths] + [""]
    return lines


def wiki(fw):
    """The development wiki as the build leaves it. A page for every assessment topic, with its description and what the
    framework holds on it between their markers. A page for every assessment area. The lists on the overview of the
    framework, of the technical reference and of the decisions. The complete index. Returns every page by its path."""
    texts, data = {}, wiki_data()
    for path in sorted(glob.glob(os.path.join(WIKI, "**", "*.md"), recursive=True)):
        with open(path, encoding="utf-8") as f:
            texts[os.path.relpath(path, WIKI).replace(os.sep, "/")] = f.read()
    fill = lambda text, parts: PART.sub(lambda found: part(found.group(1), parts[found.group(1)]) if found.group(1) in parts else found.group(), text)
    order = in_order(fw, data)
    for ind in fw["assessment_topics"]:
        path = f"{TOPICS}/{ind['id']}.md"
        text = texts.get(path) or SKELETON.format(title=ind["title"], about=ind["id"])
        if "<!-- build:begin description -->" not in text:  # a page that has none yet gets it under its title
            text = re.sub(r"^(# [^\n]*\n)", lambda found: found.group(1) + "\n" + part("description", []) + "\n", text, count=1, flags=re.M)
        texts[path] = fill(text, {"description": [ind.get("description", "*not written yet*")], "glance": glance(ind, fw)})
    for area in fw["assessment_areas"]:
        texts[f"{AREAS}/{area['id']}.md"] = area_page(area, order[area["id"]])
    tops = {path: top(text) for path, text in texts.items()}
    listed = lambda folder, about: [path for area in shelves(fw, texts, data) for _, paths in area["groups"] for path in paths
                                    if os.path.dirname(path) == folder and tops.get(path, {}).get("about") == about]
    line = lambda path: f"- [{tops[path].get('title', path)}]({path}): " + re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", lead(texts[path]))
    lists = {"framework.md": {"framework": overview(fw, order)}, "reference.md": {"entries": [line(path) for path in listed("reference", "reference")]},
             "decisions.md": {"decisions": ["| Date | Decision | Status |", "|---|---|---|"] + [
                 f"| {tops[path].get('date', '')} | [{tops[path].get('title', path)}]({path}) | {tops[path].get('status', '').capitalize()} |"
                 for path in listed("decisions", "decision")]}}
    for path, parts in lists.items():
        if path in texts:
            texts[path] = fill(texts[path], parts)
    texts["contents.md"] = "\n".join(contents(fw, texts, data))
    return texts


def anchors(text):
    """The IDs of the headings of a page, as GitHub and the website give them: lower case, without punctuation, a space as
    a hyphen, and a number after one that repeats."""
    found, plain = [], lambda words: re.sub(r"[*`]", "", re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", words))
    for heading in re.findall(r"^#{1,6} +(.+?) *$", re.sub(r"^```.*?^```", "", text, flags=re.S | re.M), re.M):
        base = free = re.sub(r"[^\w\- ]", "", plain(heading).lower()).replace(" ", "-")
        while free in found:
            free = f"{base}-{sum(other == base or other.startswith(base + '-') for other in found)}"
        found.append(free)
    return found


def wiki_problems(fw, texts):
    """What is wrong in the development wiki. A page that names an assessment topic or a check the framework does not hold.
    A link to a page that is not there, or to a heading that its page does not have. A page that is about nothing the wiki
    knows, that names a group wiki.json does not have, or that does not stand on the complete index exactly once. A page
    of a topic without the markers of the part the build writes, and a part that the build does not write. In wiki.json,
    a topic in the wrong area's order, and an earlier path that is still there or a new one that is not."""
    known = {ind["id"]: ind["assessment_area"] for ind in fw["assessment_topics"]}
    checks = {check["id"] for ind in fw["assessment_topics"] for check in ind["checks"]}
    data = wiki_data()
    groups = [group["id"] for area in data["areas"] for group in area.get("groups", [])]
    there = lambda name: any(path.startswith(name) for path in texts) if name.endswith("/") else name in texts  # a folder, or a page
    placed = [path for area in shelves(fw, texts, data) for _, paths in area["groups"] for path in paths]
    found = [f"wiki.json: the group {group} is there twice" for group in sorted(set(groups)) if groups.count(group) > 1]
    found += [f"wiki.json: the order of {area} names {tid}, which is not a topic of that area" for area, ids in data.get("topic_order", {}).items()
              for tid in ids if known.get(tid) != area]
    for old, new in data["renamed"].items():
        if there(old):
            found.append(f"wiki.json: {old} is given as moved, and is still there")
        if not there(new) or old.endswith("/") != new.endswith("/"):
            found.append(f"wiki.json: {old} is given as {new} now, which is not there")
    found += [f"wiki.json: places {path}, which is not there" for path in sorted(set(placed) - set(texts))]
    for path, text in texts.items():
        about, parts = top(text), set(PART.findall(text))
        found += [f"{path}: names {rid}, which the framework does not hold" for rid in sorted(set(NAMED.findall(text)) - set(known) - checks)]
        for link, heading in re.findall(r"\]\((?![a-z]+:)([^)#\s]+\.md)?(?:#([^)\s]*))?\)", text):
            to = os.path.normpath(os.path.join(os.path.dirname(path), link)).replace(os.sep, "/") if link else path
            if to not in texts:
                found.append(f"{path}: links to {link}, which is not there")
            elif heading and heading not in anchors(texts[to]):
                found.append(f"{path}: links to the heading #{heading} of {to}, which that page does not have")
        if path not in APART and placed.count(path) != 1:
            found.append(f"{path}: stands on the complete index {placed.count(path)} times, and each page stands there once")
        if path not in APART[:2] and about.get("about") not in (KINDS if not path.startswith(TOPICS + "/") else (path[len(TOPICS) + 1:-3],)):
            found.append(f"{path}: its top lines say it is about {about.get('about')!r}: a page is about its own topic, or is one of {', '.join(KINDS)}")
        if "group" in about and about["group"] not in groups:
            found.append(f"{path}: its top lines name the group {about['group']}, which wiki.json does not have")
        if "group" in about and not about.get("order", "").isdigit():
            found.append(f"{path}: its top lines give no order within its group")
        if path.startswith(TOPICS + "/") and path[len(TOPICS) + 1:-3] not in known:
            found.append(f"{path}: is the page of no assessment topic of the framework")
        elif path.startswith(TOPICS + "/") and not {"description", "glance"} <= parts:
            found.append(f"{path}: has lost the markers of a part the build writes")
        own = {"framework.md": {"framework"}, "reference.md": {"entries"}, "decisions.md": {"decisions"}}.get(path, set())
        own = {"description", "glance"} if path.startswith(TOPICS + "/") else {"area"} if path.startswith(AREAS + "/") else own
        found += [f"{path}: has a part named {name}, which the build does not write there" for name in sorted(parts - own)]
        found += [f"{path}: has no part named {name} for the build to write" for name in sorted(own - parts) if not path.startswith(TOPICS + "/")]
    return found


def description_problems(fw):
    """What is wrong with the descriptions. An assessment topic says in 40 to 70 words what is examined and why, and an
    assessment area says it in at most 60. Neither names an ID, and a topic does not open with the lender."""
    found = []
    for ind in fw["assessment_topics"]:
        text = str(ind.get("description", ""))
        if not 40 <= len(text.split()) <= 70:
            found.append(f"{ind['id']}: its description has {len(text.split())} words, and it has 40 to 70")
        if NAMED.search(text) or text.startswith("The lender relies"):
            found.append(f"{ind['id']}: its description names an ID or opens with 'The lender relies'")
    found += [f"{area['id']}: the description of the assessment area has {len(area.get('description', '').split())} words, and it has 10 to 60"
              for area in fw["assessment_areas"] if not 10 <= len(area.get("description", "").split()) <= 60 or NAMED.search(area["description"])]
    return found


def main():
    fw = load()
    placed = [iid for part_ in fw["memo"]["parts"] for iid in part_.get("assessment_topic_ids", [])]
    found = problems(fw) + description_problems(fw) + [f"{ind['id']} is in no part of the memo: give it one in indexes/memo.yaml"
                                                       for ind in fw["assessment_topics"] if ind["id"] not in placed]
    if found:
        sys.exit("\n".join(found))
    with open(JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(fw, f, indent=1, ensure_ascii=False)
        f.write("\n")
    checks = sum(len(i["checks"]) for i in fw["assessment_topics"])
    print(f"{fw['name']} {fw['version']}: {len(fw['assessment_topics'])} assessment topics, {checks} checks")
    texts = wiki(fw)
    for path, text in texts.items():
        if set(PART.findall(text)) or path == "contents.md":  # the pages the build has a part in. It writes no other page
            os.makedirs(os.path.dirname(os.path.join(WIKI, path)), exist_ok=True)
            with open(os.path.join(WIKI, path), "w", encoding="utf-8") as f:
                f.write(text)
    print("\n".join(f"Wiki: {line}" for line in wiki_problems(fw, texts)) or f"The development wiki: {len(texts)} pages, no problems found.")
    if "--site" in sys.argv:
        write_site(fw, sys.argv[sys.argv.index("--site") + 1])


if __name__ == "__main__":
    main()
