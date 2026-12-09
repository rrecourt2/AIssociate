"""Build the standard: check it, write the file the tool reads, keep the development wiki in step, write pages for a website.

    python3 bankability/build.py              check, write aissociate/standard.json and the tool's parts of the wiki
    python3 bankability/build.py --site DIR   also write one Markdown page per indicator and folder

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
from aissociate.standard import TYPES, problems  # noqa: E402  the tool's own check of a standard

JSON_PATH = os.path.join(HERE, "..", "aissociate", "standard.json")
TIERS = ("best", "supporting", "stated")


def read(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return yaml.safe_load(f)


def load():
    std = read("standard.yaml")
    for name in ("ddq/stages", "ddq/pillars", "ontology/subject-kinds", "ontology/link-types", "ontology/source-kinds"):
        std.update(read(f"{name}.yaml"))  # in this order: it is the order of the built file
    std["dataroom"], std["memo"] = read("indexes/dataroom.yaml"), read("indexes/memo.yaml")
    paths = sorted(glob.glob(os.path.join(HERE, "ddq", "indicators", "*", "*.yaml")))
    order = [pillar["id"] for pillar in std["pillars"]]
    std["indicators"] = sorted((read(os.path.relpath(p, HERE)) for p in paths), key=lambda ind: order.index(ind["pillar"]) if ind.get("pillar") in order else len(order))
    return std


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
    job = "Mitigant" if check.get("mitigant") else "Signal" if "tested_by" in check else "Test" if "assumption" in check else "Question"
    lines = [f"### {check['id']}", "", check["question"], "", f"- **Job:** {job}"]
    if "assumption" in check:
        by = f" A {check['disproved_by']} disproves it." if "disproved_by" in check else ""
        lines.append(f"- **Assumption:** {check['assumption']}.{by}")
    for key, label in (("why", "Why it is asked"), ("flag_when", "Reference point"), ("unit", "Unit"),
                       ("due_by", "Ideally answered by")):
        if key in check:
            lines.append(f"- **{label}:** {title.get(check[key], check[key])}")
    if "options" in check:
        lines.append("- **Options:** " + ", ".join(f"`{o}`" for o in check["options"]))
    if "after" in check:
        lines.append("- **Asked after:** " + ", ".join(check["after"]))
    if "tested_by" in check:
        lines.append("- **Tested by:** " + ", ".join(check["tested_by"]))
    if "when" in check:
        lines.append("- **Asked when:** " + " or ".join(f"{c['check']} {said(c)}" for c in check["when"]))
    for call in check.get("calls_for", []):
        wanted = f"a {call['kind']}" if "kind" in call else "a link of kind " + " or ".join(f"`{name}`" for name in call["link"])
        wanted += f", with the subject asked about at its `{call['end']}` end" if "end" in call else ""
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
        lines.append(f"- **Leads to:** [{lead['indicator']}]({lead['indicator']}.md) when the answer {said(lead)}. {lead['reason']}.")
    return lines + [""]


def write_site(std, out):
    title = {x["id"]: x["title"] for key in ("stages", "pillars", "source_kinds", "link_types", "subject_kinds")
             for x in std[key]}

    def slot_page(slot, up="../"):
        return f"{up}dataroom/{slot[:2]}.md#{slot.replace('.', '')}"

    for ind in std["indicators"]:
        lines = [f"**The claim:** {ind['claim']}", "", f"- **Pillar:** {title[ind['pillar']]}",
                 f"- **Ideally done by:** {title[ind['due_by']]}", "- **Asked about:** " + ", ".join(ind["applies_to"])]
        if "applies_when" in ind:
            lines.append("- **Only when:** " + " or ".join(f"{c['check']} {said(c)}" for c in ind["applies_when"]))
        for key, label in (("matters_more_when", "Matters more"), ("matters_less_when", "Matters less")):
            for item in ind.get(key, []):
                lines.append(f"- **{label}** when {item['check']} {said(item)}. {item['reason']}.")
        for item in ind.get("look_again_when", []):
            lines.append(f"- **Look again:** {item['reason'].rstrip('.')}.")
        lines += ["", "## Checks", ""]
        for check in ind["checks"]:
            lines += check_lines(check, (title, slot_page))
        page(os.path.join(out, "indicators", ind["id"] + ".md"), ind["title"], lines)

    looked_in = {}
    for ind in std["indicators"]:
        link = f"[{ind['title']}](../indicators/{ind['id']}.md)"
        for slot in {s for check in ind["checks"] for s in check.get("look_in", [])}:
            looked_in.setdefault(slot, []).append(link)
    for folder in std["dataroom"]["folders"]:
        lines = []
        for sub in folder["sub_folders"]:
            lines += [f"## {sub['id']} {sub['title']}", ""]
            for slot in sub["slots"]:
                belongs = [k["title"] for k in std["source_kinds"] if k.get("slot") == slot["id"]]
                lines += [f"### {slot['id']} {slot['title']} <a id=\"{slot['id'].replace('.', '')}\"></a>", "",
                          slot["holds"], "", f"- **Expected:** {slot['expected']}"]
                if belongs:
                    lines.append("- **Kinds of source filed here:** " + ", ".join(belongs))
                if slot["id"] in looked_in:
                    lines.append("- **Indicators that look here:** " + ", ".join(looked_in[slot["id"]]))
                lines.append("")
        page(os.path.join(out, "dataroom", folder["id"] + ".md"), f"{folder['id']} {folder['title']}", lines)

    lines = [std["description"], "", f"Version {std['version']}.", "", "## Indicators", ""]
    for pillar in std["pillars"]:
        lines += [f"### {pillar['title']}", "", pillar["description"], ""]
        lines += [f"- [{i['title']}](indicators/{i['id']}.md): {i['claim']}" for i in std["indicators"] if i["pillar"] == pillar["id"]]
        lines.append("")
    lines += ["## Data room", ""]
    lines += [f"- [{f['id']} {f['title']}](dataroom/{f['id']}.md)" for f in std["dataroom"]["folders"]]
    lines += ["", "## Lists", "", "- [Stages, kinds of subject, kinds of link and kinds of source](lists.md)"]
    page(os.path.join(out, "index.md"), std["name"], lines)

    lines = ["## Stages", "", "| Stage | Purpose | Ideal evidence | Ideal age, months |", "|---|---|---|---|"]
    lines += [f"| {s['title']} | {s['purpose']} | {s['ideal_evidence']} | {s['ideal_max_age_months']} |" for s in std["stages"]]
    lines += ["", "## Kinds of subject", "", "| Kind | What it is |", "|---|---|"]
    lines += [f"| {k['title']} | {k['description']} |" for k in std["subject_kinds"]]
    lines += ["", "## Kinds of link", "", "| Link | What it means | Role it gives |", "|---|---|---|"]
    lines += [f"| {l['title']} (`{l['id']}`) | {l['description']} | {l.get('role_from') or l.get('role_to') or ''} |"
              for l in std["link_types"]]
    lines += ["", "## Kinds of source", "", "| Kind | What it is | Data-room slot |", "|---|---|---|"]
    lines += [f"| {k['title']} | {k['description']} | {k.get('slot', 'internal folder')} |" for k in std["source_kinds"]]
    page(os.path.join(out, "lists.md"), "Lists", lines)


# ---------------------------------------------------------------- the development wiki

WIKI = os.path.join(HERE, "development")
TOPICS = "assessment-topics"  # the folder with a page for every indicator
SHELVES = {"": "The methodology paper", TOPICS: "Claims", "reference": "Concepts", "decisions": "Decisions", "research": "Research"}
BEGIN, END = "<!-- build:begin glance -->", "<!-- build:end -->"
PART = re.compile(BEGIN + ".*?" + END, re.S)
NAMED = re.compile(r"\b(?:CAS|OBS)_[A-Z0-9_]+\b")  # the ID of an indicator or of a check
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
    return "mitigant" if check.get("mitigant") else "signal" if "tested_by" in check else "test" if "assumption" in check else "question"


def asked(conds):
    """Conditions in words: any of them is enough. The checks that share a condition stand together."""
    groups = {}
    for cond in conds:
        groups.setdefault(said(cond), []).append(cond["check"])
    return "; or ".join(f"{' or '.join(ids)} {how}" for how, ids in groups.items())


def glance(ind, std):
    """What the list holds on one indicator: the part of its page that the build writes."""
    title = {x["id"]: x["title"] for key in ("stages", "pillars") for x in std[key]}
    jobs = [job(check) for check in ind["checks"]]
    own = sum("when" in check for check in ind["checks"])
    lines = [f"- **Claim:** {ind['claim']}", f"- **Pillar:** {title[ind['pillar']]}. **Asked of:** "
             f"{', '.join(ind['applies_to'])}. **Ideally by:** {title[ind['due_by']]}."]
    if "type" in ind:
        lines.append(f"- **Type:** {TYPES[ind['type']]}, {ind['basis']}.")
    if "applies_when" in ind:
        lines.append(f"- **Applies only when:** {asked(ind['applies_when'])}.")
    lines += ["- **Checks:** " + ", ".join(f"{jobs.count(name)} {name}{'s' * (jobs.count(name) != 1)}" for name in dict.fromkeys(jobs))
              + f". With a condition of their own: {own} of {len(jobs)}.", "", "| Check | Job | Answer | Asked when | Question |",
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


def wiki(std):
    """The development wiki as the build leaves it: a page for every indicator, each with what the list holds on it
    between its markers, and the contents page. Returns the text of every page by its path from the wiki folder."""
    texts = {}
    for path in sorted(glob.glob(os.path.join(WIKI, "**", "*.md"), recursive=True)):
        with open(path, encoding="utf-8") as f:
            texts[os.path.relpath(path, WIKI).replace(os.sep, "/")] = f.read()
    for ind in std["indicators"]:
        path = f"{TOPICS}/{ind['id']}.md"
        text = texts.get(path) or SKELETON.format(title=ind["title"], about=ind["id"])
        texts[path] = PART.sub(lambda _: "\n".join([BEGIN, *glance(ind, std), END]), text)
    order = {f"{TOPICS}/{ind['id']}.md": place for place, ind in enumerate(std["indicators"])}
    pillar = {f"{TOPICS}/{ind['id']}.md": next(p["title"] for p in std["pillars"] if p["id"] == ind["pillar"]) for ind in std["indicators"]}
    lines = ["# Bankability: the development wiki", "", "What is understood about each claim of the Bankability DDQ and about "
             "the concepts behind it, with the decisions taken. [README.md](README.md) says how it is kept. The build writes this page.", ""]
    for shelf, heading in SHELVES.items():
        mine = sorted((path for path in texts if os.path.dirname(path) == shelf and path not in ("index.md", "README.md")
                       and (shelf != TOPICS or path in order)), key=lambda path: (order.get(path, 0), path))
        lines += [f"## {heading}", ""] * bool(mine)
        for place, path in enumerate(mine):
            if pillar.get(path) != pillar.get(mine[place - 1] if place else None):  # the claims stand by pillar
                lines += [""] * bool(place) + [f"### {pillar[path]}", ""]
            named = re.search(r"^title:\s*(.+)$", texts[path], re.M)
            lines.append(f"- [{named.group(1).strip() if named else path}]({path}): {lead(texts[path])}")
        lines += [""] * bool(mine)
    texts["index.md"] = "\n".join(lines)
    return texts


def wiki_problems(std, texts):
    """What is wrong in the development wiki: a page that names an indicator or a check the list does not hold, a link
    to a page that is not there, and a page of a claim without the markers of the part the build writes."""
    known = {ind["id"] for ind in std["indicators"]} | {check["id"] for ind in std["indicators"] for check in ind["checks"]}
    found = []
    for path, text in texts.items():
        found += [f"{path}: names {rid}, which the list does not hold" for rid in sorted(set(NAMED.findall(text)) - known)]
        found += [f"{path}: links to {link}, which is not there" for link in re.findall(r"\]\((?![a-z]+:)([^)#\s]+\.md)", text)
                  if os.path.normpath(os.path.join(os.path.dirname(path), link)).replace(os.sep, "/") not in texts]
        if path.startswith(TOPICS + "/") and path[len(TOPICS) + 1:-3] not in known:
            found.append(f"{path}: is the page of no indicator of the list")
        elif path.startswith(TOPICS + "/") and not PART.search(text):
            found.append(f"{path}: has lost the markers of the part the build writes")
    return found


def main():
    std = load()
    placed = [iid for part in std["memo"]["parts"] for iid in part.get("claims", [])]
    found = problems(std) + [f"{ind['id']} is in no part of the memo: give it one in indexes/memo.yaml" for ind in std["indicators"] if ind["id"] not in placed]
    if found:
        sys.exit("\n".join(found))
    with open(JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(std, f, indent=1, ensure_ascii=False)
        f.write("\n")
    checks = sum(len(i["checks"]) for i in std["indicators"])
    print(f"{std['name']} {std['version']}: {len(std['indicators'])} indicators, {checks} checks")
    texts = wiki(std)
    for path, text in texts.items():
        if path.startswith(TOPICS + "/") or path == "index.md":  # the pages the build has a part in. It writes no other page
            os.makedirs(os.path.dirname(os.path.join(WIKI, path)), exist_ok=True)
            with open(os.path.join(WIKI, path), "w", encoding="utf-8") as f:
                f.write(text)
    print("\n".join(f"Wiki: {line}" for line in wiki_problems(std, texts)) or f"The development wiki: {len(texts)} pages, no problems found.")
    if "--site" in sys.argv:
        write_site(std, sys.argv[sys.argv.index("--site") + 1])


if __name__ == "__main__":
    main()
