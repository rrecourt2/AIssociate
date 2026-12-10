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
    for key, label in (("why", "Why it is asked"), ("flag_when", "Reference point"), ("unit", "Unit"),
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
        lines = [f"**Testable statement:** {ind['testable_statement']}", "", f"- **Assessment area:** {title[ind['assessment_area']]}",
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
        lines += [f"- [{i['title']}]({TOPICS}/{i['id']}.md): {i['testable_statement']}" for i in fw["assessment_topics"]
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
TOPICS = "assessment-topics"  # the folder with a page for every assessment topic
AREAS = (  # the reader areas of the contents page, in order: the `area` of an explanatory or a reference page, its heading, what it holds
    ("problem", "The problem", "What an investment memorandum keeps and what it leaves out, and why that matters more once an AI assistant does the reading."),
    ("how-it-works", "How Bankability works", "The framework, the record, the investment wiki and the next steps, and where people decide."),
    ("investigating", "Investigating investments", "What has to be true, how an investigation develops, and what the evidence does and does not establish."),
    ("understanding", "Understanding investments", "Who and what is in a deal, how they relate, and what repayment depends on."),
    ("framework", "Due diligence framework", "Assessment topics and checks, when a check is asked, how a risk is addressed, and how an institution adjusts the framework."),
    ("knowledge", "Knowledge and collaboration", "How what is learned stays traceable and builds up, and how objectives other than repayment fit in."),
    ("system", "System design", "The record, the views the tool writes, the validation, and the limits that keep the tool small."),
    ("research", "Research and development", "What the trials showed, what is open and what is proposed. A comment on an open question is welcome."),
)
BEGIN, END = "<!-- build:begin glance -->", "<!-- build:end -->"
PART = re.compile(BEGIN + ".*?" + END, re.S)
NAMED = re.compile(r"\b(?:CAS|OBS)_[A-Z0-9_]+\b")  # the ID of an assessment topic or of a check
SKELETON = """---
title: {title}
about: {about}
---

# {title}

## What it is


## At a glance

""" + BEGIN + "\n" + END + """

## What we know


## Assumptions and open points


## Sources

"""


def job(check):
    """The type of a check, as shown."""
    return ("mitigation check" if check.get("is_mitigation_check") else "risk signal" if "follow_up_test_ids" in check
            else "test" if "assumption" in check else "question")


def asked(conds):
    """Conditions in words: any of them is enough. The checks that share a condition stand together."""
    groups = {}
    for cond in conds:
        groups.setdefault(said(cond), []).append(cond["check"])
    return "; or ".join(f"{' or '.join(ids)} {how}" for how, ids in groups.items())


def glance(ind, fw):
    """What the framework holds on one assessment topic: the part of its page that the build writes."""
    title = {x["id"]: x["title"] for key in ("stages", "assessment_areas") for x in fw[key]}
    jobs = [job(check) for check in ind["checks"]]
    own = sum("when" in check for check in ind["checks"])
    lines = [f"- **Testable statement:** {ind['testable_statement']}", f"- **Assessment area:** {title[ind['assessment_area']]}. **Asked of:** "
             f"{', '.join(ind['applies_to'])}. **Ideally by:** {title[ind['due_by']]}."]
    if "statement_type" in ind:
        lines.append(f"- **Statement type:** {STATEMENT_TYPES[ind['statement_type']]}, {ind['basis']}.")
    if "applies_when" in ind:
        lines.append(f"- **Applies only when:** {asked(ind['applies_when'])}.")
    lines += ["- **Checks:** " + ", ".join(f"{jobs.count(name)} {name}{'s' * (jobs.count(name) != 1)}" for name in dict.fromkeys(jobs))
              + f". With a condition of their own: {own} of {len(jobs)}.", "", "| Check | Type | Answer | Asked when | Question |",
              "|---|---|---|---|---|"]
    for check in ind["checks"]:
        words = check["question"] if len(check["question"]) <= 110 else check["question"][:110].rsplit(" ", 1)[0] + " ..."
        lines.append(f"| {check['id']} | {job(check)} | {check['answer'].replace('_', '/')} | {asked(check.get('when', []))} | "
                     f"{words.replace('|', '/')} |")
    return lines


def lead(text):
    """The first sentence that a page says of itself, for the contents page."""
    for block in re.split(r"\n\s*\n", PART.sub("", re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S))):
        block = re.sub(r"^> (\*\*[^*]+\*\*\s*)?", "", " ".join(block.split()))  # a note at the top of a page: without its mark
        if block and not block.startswith(("#", "|", "- ", "<!--")):
            return (re.match(r".+?[.!?](?=\s|$)", block) or re.match(".+", block)).group()
    return "*not written yet*"


def top(text):
    """The top lines of a page, by their names."""
    block = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return dict(re.findall(r"^(\w+):[ \t]*(.*?)[ \t]*$", block.group(1), re.M)) if block else {}


def contents(fw, texts):
    """The contents page: the explanatory pages by reader area, each area with its reference pages, then one line for every
    other page: the reference pages, the assessment topics by assessment area, the paper and the decisions."""
    tops = {path: top(text) for path, text in texts.items()}
    name = lambda path: tops[path].get("title", path)
    line = lambda path, note="": f"- [{name(path)}]({path}){note}: " + re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", lead(texts[path]))  # no links
    shelf = lambda folder: sorted(path for path in texts if os.path.dirname(path) == folder)
    lines = ["# Bankability: the development wiki", "",
             "How Bankability is built, and why. The pages below start from the problem, explain the approach with an example, and say what "
             "the framework and the tool do today and what is still open. This wiki is public and holds no deal: [How the wikis relate]"
             "(explanations/how-the-wikis-relate.md) sets it beside the investment wiki of one deal. The reference pages, the assessment "
             "topics, the methodology paper and the decisions follow at the end. [README.md](README.md) says how the wiki is kept. "
             "The build writes this page.", ""]
    for area, heading, holds in AREAS:
        mine = lambda folder: [path for path in shelf(folder) if tops[path].get("area") == area]
        lines += [f"## {heading}", "", holds, ""]
        lines += [line(path) for path in sorted(mine("explanations"), key=lambda path: (int(tops[path].get("order") or 0), path))]
        lines += [line(path) for path in shelf("research")] * (area == "research")
        reference = sorted(mine("reference"), key=lambda path: name(path).lower())
        lines += ["", "Reference: " + ", ".join(f"[{name(path)}]({path})" for path in reference) + "."] * bool(reference) + [""]
    lines += ["## Reference", "", "One concept, one assessment topic or one decision to a page.", "", "### Vocabulary and concepts", ""]
    lines += [line(path) for path in sorted(shelf("reference"), key=lambda path: (path != "reference/vocabulary.md", name(path).lower()))]
    lines += ["", "### Assessment topics", "", "The page of a topic says what its testable statement means, how its checks test it, what they "
              "cannot establish, and what is open."]
    for area in fw["assessment_areas"]:
        lines += ["", f"#### {area['title']}", ""] + [line(f"{TOPICS}/{ind['id']}.md") for ind in fw["assessment_topics"]
                                                      if ind["assessment_area"] == area["id"]]
    lines += ["", "### The methodology paper", ""] + [line(path) for path in ("methodology.md", "paper-feedback.md") if path in texts]
    lines += ["", "### Decisions", "", "In the order they were taken. A decision keeps the words of its date.", ""]
    lines += [line(path, f" ({tops[path].get('status', 'no status')}, {tops[path].get('date', 'no date')})")
              for path in sorted(shelf("decisions"), key=lambda path: (tops[path].get("date", ""), path))]
    return lines + [""]


def wiki(fw):
    """The development wiki as the build leaves it: a page for every assessment topic, each with what the framework holds
    on it between its markers, and the contents page. Returns the text of every page by its path from the wiki folder."""
    texts = {}
    for path in sorted(glob.glob(os.path.join(WIKI, "**", "*.md"), recursive=True)):
        with open(path, encoding="utf-8") as f:
            texts[os.path.relpath(path, WIKI).replace(os.sep, "/")] = f.read()
    for ind in fw["assessment_topics"]:
        path = f"{TOPICS}/{ind['id']}.md"
        text = texts.get(path) or SKELETON.format(title=ind["title"], about=ind["id"])
        texts[path] = PART.sub(lambda _: "\n".join([BEGIN, *glance(ind, fw), END]), text)
    texts["index.md"] = "\n".join(contents(fw, texts))
    return texts


def wiki_problems(fw, texts):
    """What is wrong in the development wiki: a page that names an assessment topic or a check the framework does not hold,
    a link to a page that is not there, an explanatory or a reference page without its place on the contents page, and a page
    of a topic without the markers of the part the build writes."""
    known = {ind["id"] for ind in fw["assessment_topics"]} | {check["id"] for ind in fw["assessment_topics"] for check in ind["checks"]}
    found = []
    for path, text in texts.items():
        found += [f"{path}: names {rid}, which the framework does not hold" for rid in sorted(set(NAMED.findall(text)) - known)]
        found += [f"{path}: links to {link}, which is not there" for link in re.findall(r"\]\((?![a-z]+:)([^)#\s]+\.md)", text)
                  if os.path.normpath(os.path.join(os.path.dirname(path), link)).replace(os.sep, "/") not in texts]
        if path.startswith(("explanations/", "reference/")) and top(text).get("area") not in [area for area, _, _ in AREAS]:
            found.append(f"{path}: its top lines give no area of the contents page ({', '.join(area for area, _, _ in AREAS)})")
        if path.startswith("explanations/") and not top(text).get("order", "").isdigit():
            found.append(f"{path}: its top lines give no order within its area")
        if path.startswith(TOPICS + "/") and path[len(TOPICS) + 1:-3] not in known:
            found.append(f"{path}: is the page of no assessment topic of the framework")
        elif path.startswith(TOPICS + "/") and not PART.search(text):
            found.append(f"{path}: has lost the markers of the part the build writes")
    return found


def main():
    fw = load()
    placed = [iid for part in fw["memo"]["parts"] for iid in part.get("assessment_topic_ids", [])]
    found = problems(fw) + [f"{ind['id']} is in no part of the memo: give it one in indexes/memo.yaml" for ind in fw["assessment_topics"]
                            if ind["id"] not in placed]
    if found:
        sys.exit("\n".join(found))
    with open(JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(fw, f, indent=1, ensure_ascii=False)
        f.write("\n")
    checks = sum(len(i["checks"]) for i in fw["assessment_topics"])
    print(f"{fw['name']} {fw['version']}: {len(fw['assessment_topics'])} assessment topics, {checks} checks")
    texts = wiki(fw)
    for path, text in texts.items():
        if path.startswith(TOPICS + "/") or path == "index.md":  # the pages the build has a part in. It writes no other page
            os.makedirs(os.path.dirname(os.path.join(WIKI, path)), exist_ok=True)
            with open(os.path.join(WIKI, path), "w", encoding="utf-8") as f:
                f.write(text)
    print("\n".join(f"Wiki: {line}" for line in wiki_problems(fw, texts)) or f"The development wiki: {len(texts)} pages, no problems found.")
    if "--site" in sys.argv:
        write_site(fw, sys.argv[sys.argv.index("--site") + 1])


if __name__ == "__main__":
    main()
