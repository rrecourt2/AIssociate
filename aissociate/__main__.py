"""The commands. Run as: python -m aissociate <command> <deal folder>"""
import argparse
import datetime
import json
import re
import sys
import unicodedata

from . import __version__, assess, files, framework, pages, store
from .files import Refused

TEXT = re.compile(r"\.(md|txt|html?)$", re.I)  # an original that is a text itself
READ = re.compile(r"^[ \t]*\[read from the page\][ \t]*$.*?^[ \t]*\[end\][ \t]*$", re.I | re.M | re.S)  # rows written out from a scan
PLACE = re.compile(r"(PDF\s+)?\bp(?:p|ages?)?\.?\s*(\d+(?:\s*(?:-|–|to|and|,)\s*\d+)*)", re.I)  # the page, or the pages, that a place names
COUNTED = ("answered", "open", "conflicting_evidence", "not_applicable", *assess.AWAITING, "deferred", "excluded", "closed_by_decision")
PAGE = re.compile(r"\f|^=+[^=\n]*\bpage\s+(\d+)\b[^=\n]*=+[ \t]*$", re.I | re.M)  # where a page of a text starts


def older(deal):
    """A line for a folder that keeps its record or its framework where an earlier version of the tool put it, or keeps
    them under the names of an earlier version."""
    for path, old, what in ((files.MEMORY, files.OLD_MEMORY, "record"), (files.BASE, f"{files.OLD_STANDARD}/base.json", "framework")):
        if files.read(deal, path) is None and files.read(deal, old) is not None:
            return f"{deal} keeps its {what} where an earlier version of the tool put it. Move it with: upgrade <folder>"
    memory, base = files.read_json(deal, files.MEMORY), files.read_json(deal, files.BASE)
    if (memory is not None and memory.get("format") != store.FORMAT) or (base is not None and "assessment_topics" not in base):
        return "This deal folder was made by an earlier version of the tool. Run: upgrade <folder>"
    return None


def load(deal):
    memory = files.read_json(deal, files.MEMORY)
    if older(deal):
        raise Refused(older(deal))
    if memory is None:
        raise Refused(f"{deal} holds no deal. The deal folder comes right after the command, as in: show <folder> information. "
                      "To start a deal there: start <folder> --name <name>")
    return memory, framework.effective(deal)


def given(path):
    """The JSON handed to a command: a file, or standard input when the path is "-"."""
    return json.load(sys.stdin) if path == "-" else files.read_input(path)


def start(args):
    if any(files.read(args.deal, path) is not None for path in (files.MEMORY, files.OLD_MEMORY)):
        raise Refused(f"{args.deal} already holds a deal")
    fw = files.packaged_framework()
    if args.stage not in [stage["id"] for stage in fw["stages"]]:
        raise Refused(f"unknown stage {args.stage!r}")
    for name in files.INTERNAL_FOLDERS:  # the client folder comes with its manifest. The data room is an index, not folders
        files.make_folder(args.deal, f"Internal/{name}")
    files.write_json(args.deal, files.BASE, fw)
    if args.institution:
        given = files.read_input(args.institution)
        institution = framework.renamed(given, "adjustments")
        files.write_json(args.deal, files.INSTITUTION, institution)
        if institution != given:
            print("The institution's adjustments used the names of an earlier version, and were taken to the names this version uses.")
    files.write_json(args.deal, files.MANIFEST, {"documents": []})
    files.write_json(args.deal, files.MEMORY, store.new(args.name, args.stage, fw["version"]))
    print(f"Started {args.name} at stage {args.stage}, with framework {fw['version']}.")


def group(title, lines, limit):
    print(f"\n### {title} ({len(lines)})")
    for line in lines[:limit]:
        print(f"- {line}")
    if limit and len(lines) > limit:
        print(f"- and {len(lines) - limit} more: use --all")


def structure(memory, fw, scope=None):
    """The entities with their roles, and the relationships. With a scope: only what is looked at, and what touches it."""
    held = assess.roles(memory, fw)
    shown_as = {kind["id"]: f", {kind['shown_as']}" for kind in fw["entity_kinds"] if "shown_as" in kind}
    print("\n## Structure")
    ended = [rid for table in ("entities", "relationships") for rid, entry in memory[table].items() if entry.get("state") == "ended"]
    for sid, subject in store.live(memory).items():
        if scope is None or sid in scope:
            short = f" ({subject['short']})" if subject.get("short") else ""
            print(f"- {sid} {subject.get('name') or 'not yet named'}{short}: {subject['kind']}{shown_as.get(subject['kind'], '')}"
                  + "".join(f", {role}" for role in sorted(held.get(sid, ()))))
    for lid, link in memory["relationships"].items():
        if (scope is None or lid in scope) and lid not in ended:
            towards = " or ".join(framework.find(fw, "relationship:" + link["type"]).get("counts_for", []))
            why = "one of its ends has ended" if {link["from"], link["to"]} & set(ended) else f"it does not point at a {towards}"
            print(f"- {lid} {pages.name_of(lid, memory)} ({link['state']}"
                  + ("" if assess.counts(link, memory, fw) else f"; it gives no role and no checks, because {why}") + ")")
    past = [rid for rid in ended if scope is None or rid in scope]
    if past:
        print(f"- Ended, and kept in the record: {', '.join(past)}")


def marked_lines(rows, memory, fw):
    """One line for each check marked as what matters for this deal: its reason, and for whom it is open, answered or in
    another state. Its question is in the list of checks below, and in show <ID>."""
    found = {}
    for row in sorted(rows, key=lambda row: pages.ORDER.index(row["state"])):
        if fw["checks"][row["check"]].get("matters"):
            found.setdefault(row["check"], {}).setdefault(pages.words(row["state"]), []).append(  # a relationship by its ID: short
                row["for"] if row["for"] in memory["relationships"] else pages.name_of(row["for"], memory))
    lines = []
    for cid, states in found.items():
        whom = "; ".join(f"{state} for {', '.join(names[:3])}" + f" and {len(names) - 3} more" * (len(names) > 3)
                         for state, names in states.items())
        lines.append(f"{cid}: {fw['checks'][cid]['matters']} {whom[0].upper()}{whom[1:]}.")
    return lines


def status(args):
    memory, fw = load(args.deal)
    rows, scope = assess.assess(memory, fw), None
    part = {area["id"]: area["title"] for area in fw["assessment_areas"]}.get(args.about)
    if part:  # only the checks of one assessment area, and whom they are asked of
        rows = [row for row in rows if fw["by_id"][row["assessment_topic_id"]]["assessment_area"] == args.about]
        scope = {row["for"] for row in rows}
    elif args.about:  # only what concerns one entity or relationship, and for an entity the relationships that touch it
        if args.about != store.DEAL and store.table_of(memory, args.about) not in ("entities", "relationships"):
            raise Refused(f"--for takes the ID of an entity or a relationship, {store.DEAL} or an assessment area "
                          f"({', '.join(area['id'] for area in fw['assessment_areas'])}), and {args.about!r} is none of them")
        scope = {args.about} | {lid for lid, link in memory["relationships"].items() if args.about in (link["from"], link["to"])}
        rows = [row for row in rows if row["for"] in scope]
    listed = files.read_json(args.deal, files.MANIFEST, {"documents": []})["documents"]
    todo = assess.next_list(memory, fw, rows, in_folder={doc["slot"] for doc in listed}, scope=scope)
    found = assess.assess_topics(rows, memory, fw)
    if args.json:
        print(json.dumps({"deal": memory["deal"], "revision": store.revision(memory), "checks": rows,
                          "assessments": found, "next": todo}, indent=1, ensure_ascii=False))
        return
    deal, titles = memory["deal"], fw["stage_titles"]
    print(f"# {deal['name']}: stage {titles[deal['stage']]}, revision {store.revision(memory)}, framework {deal['framework']}")
    if scope is None:
        print("\nThe record holds: " + ", ".join(f"{table.replace('_', ' ')} {len(memory[table])}" for table in store.TABLES) + ".")
        if deal.get("avoid"):
            print("Wordings to avoid: " + "; ".join(deal["avoid"]) + ".")
        bare = sum(fact["state"] != "outdated" and fact.get("information_origin") != "inference"
                   and not (fact.get("quote") or fact.get("nothing_found"))  # a search that found nothing has no words to quote
                   and bool(memory["sources"][fact["source"]].get("where")) for fact in memory["recorded_information"].values())
        if bare:
            print(f"Entries from a document that carry no quotation: {bare}.")
        loose = sum(map(len, uncited(args.deal, memory).values()))
        if loose:
            print(f"Entries that no page cites: {loose}. List them with: show <deal> uncited")
    if scope:
        print(f"\nOnly what concerns {part or pages.name_of(args.about, memory)} ({args.about}).")
    structure(memory, fw, None if args.about == store.DEAL else scope)
    entries = memory["log"][-5:] if args.since is None else [entry for entry in memory["log"] if entry["n"] > args.since]
    if scope is None or args.since is not None:
        print("\n## What changed")
        for entry in entries:
            touched = len(entry["added"]) + len(entry["changed"])
            print(f"- {entry['n']}. {entry['at'][:10]} {entry['by']}: {entry['note']} ({touched} record{'s' * (touched != 1)})")
    counts = assess.tally(rows)
    mitigation = sum(row["state"] == "awaiting_applicability" and bool(fw["checks"][row["check"]].get("is_mitigation_check")) for row in rows)
    print("\n## Next steps\n\nChecks: " + (", ".join(f"{counts[state]} {pages.words(state)}" + f" ({mitigation} of them mitigation check{'s' * (mitigation != 1)})"
                                                     * bool(mitigation and state == "awaiting_applicability") for state in COUNTED if state in counts) or "none apply yet") + ".")
    due = pages.by_stage(rows, fw)
    if due:
        print(f"Open, by the stage each is ideally answered by: {due}.")
    print("\n## Assessment status\n")
    for area in fw["assessment_areas"]:
        counts = assess.view(found, fw)[area["id"]]
        if scope is None or any(counts):
            print(f"- {area['title']}: " + (", ".join(f"{count} {pages.words(name)}" for name, count in zip(assess.STATUSES, counts)
                                                      if count) or "no assessment topic applies yet"))
    urgent = [line[2:] for line in pages.topic_lines(found, memory, fw) if not line.startswith("- **Assessment topics:**")]
    lines = {}  # one line for a check that stands the same for several entities
    for row in todo["checks"]:
        waits = f"; {row['unlocks']} check{'s wait' if row['unlocks'] > 1 else ' waits'} on it" if row["unlocks"] else ""
        rest = f"ideally by {titles[row['due_by']]}; {pages.shown_state(row)}{waits}"
        rest += f"; missing: {row.get('missing')}" * ("missing" in row)
        lines.setdefault((row["check"], rest), []).append(pages.name_of(row["for"], memory))
    lines = [f"{fw['checks'][cid]['question']} ({'; '.join(names)}; {rest}) [{cid}: {framework.takes(fw['checks'][cid])}]"
             for (cid, rest), names in lines.items()]
    limit = None if args.all else 15
    group("Topics with an adverse finding, conflicting evidence, a risk signal or a review required", urgent, limit)
    group("Structure still open", todo["structure"], limit)
    group("What matters most", marked_lines(rows, memory, fw), limit)
    group("Checks to answer or strengthen", lines, limit)
    group("Gaps with an agreed action", todo["actions"], limit)
    if scope is None:
        group("Documents not in the folder", [f"{doc['slot']} {doc['title']}: {doc['why']}" for doc in todo["documents"]], limit)
        named = {source.get(key) for source in memory["sources"].values() for key in ("where", "extract")}
        group("Documents filed and not recorded", [path for folder in (files.CLIENT, "Internal/sources") for path in files.listing(
            args.deal, folder) if path not in named | {files.MANIFEST, files.CLIENT + "/index.md"}], limit)
    group("Questions without an answer", [f"{q['id']} to {q['asked_of']}, " + (f"asked {q['asked']}" if q.get("asked") else
                                          "not sent yet") + f": {q['text']}" for q in todo["questions"]], limit)
    group("Entries that rest on a replaced source", todo["replaced"], limit)
    copied = copied_quotes(args.deal, memory) if scope is None else []
    if copied:
        group("Quotations to compare with the page", copied, limit)
    if scope is None:
        group("System fields without a value", todo["fields"], limit)
    if todo["stray"]:
        group("Answers and decisions for a check that is not asked or not applicable there", todo["stray"], limit)
    if fw["notes"] and scope is None:
        group("Notes on the framework", fw["notes"], limit)


def add(args):
    memory, fw = load(args.deal)
    change = given(args.changes)
    if not isinstance(change, dict):
        raise Refused("a set of changes is one JSON object")
    missing = []
    sources = change.get("sources", [])
    for source in sources if isinstance(sources, list) else []:
        known = memory["sources"].get(str(source.get("id")), {}) if isinstance(source, dict) else {}
        if isinstance(source, dict) and source.get("where") and source["where"] != known.get("where"):  # new, or moved
            mark = files.fingerprint(args.deal, source["where"])
            if mark:
                source.setdefault("fingerprint", mark)
            else:
                missing.append(source["where"])
    before = assess.assess(memory, fw)
    was, wanted = assess.tally(before), assess.called_for(before, memory, fw)
    try:
        entry, names = store.apply(memory, change, fw)
    except (TypeError, KeyError, AttributeError) as error:  # nothing is written before apply returns
        raise Refused(f"Nothing was recorded. A value in this set of changes has the wrong shape: {error!r}")
    if entry is None:
        print("Already recorded: this set of changes was applied before.")
        return
    if not args.dry:
        files.write_json(args.deal, files.MEMORY, memory)
    print(("A trial run: nothing was written. It would be recorded" if args.dry else "Recorded")
          + f" as revision {entry['n']}. Added: {', '.join(entry['added']) or 'nothing'}. "
          f"Changed: {', '.join(entry['changed']) or 'nothing'}.")
    for name, rid in names.items():
        print(f"{name} -> {rid}")
    for path in missing:
        print(f"Note: {path} was not found in this copy of the folder, so it has no fingerprint.")
    rows = assess.assess(memory, fw)
    now = assess.tally(rows)
    moved = [f"{now.get(state, 0) - was.get(state, 0):+d} {pages.words(state)}" for state in {**was, **now} if now.get(state) != was.get(state)]
    if moved:
        print(f"Checks: {', '.join(moved)}.")
    for line in assess.stray(memory, fw, rows, [*entry["added"], *entry["changed"]]):
        print(f"Note: {line}. It is recorded all the same.")
    favourable = [{(row["check"], row["for"]): row["value"] for row in found if row["state"] == "answered" and not row.get("against")}
                  for found in (before, rows)]  # what was answered in favour before this set, and what is now
    held = {cid for (cid, who), value in favourable[1].items() if favourable[0].get((cid, who), not value) != value}
    for cid in [cid for cid in fw["checks"] if cid in held and "assumption" in fw["checks"][cid] and fw["checks"][cid].get("note")]:
        print(f"Note: {cid} is answered in favour. Hold the answer against what its note asks: {fw['checks'][cid]['note']}")
    for call in assess.called_for(rows, memory, fw):
        if call not in wanted:
            print(f"Note: the answer to {call['check']} for {call['for']} calls for {call['wanted']}, and there is none.")
    for line in quote_problems(args.deal, memory, [*entry["added"], *entry["changed"]]):  # before a trial run is made real
        print(f"Note: {line}.")
    cite = [path for path, text in pages.all_pages(args.deal).items()  # what a page says of a changed record may no longer hold
            if set(entry["changed"]) & set(pages.ID.findall(pages.own_text(text)))]
    if cite:
        print("Pages that cite a record this set changed, to read again: " + ", ".join(cite))


def uncited(deal, memory):
    """The current entries that no page of the wiki cites, by source. A citation in a draft, or in a part the tool writes, does not count."""
    cited = set(pages.ID.findall(" ".join(map(pages.own_text, pages.all_pages(deal).values()))))
    found = {}
    for fid, fact in memory["recorded_information"].items():
        if fact["state"] == "current" and fid not in cited:
            words = fact.get("label") or " ".join(fact["statement"].split()[:8]) + " ..." * (len(fact["statement"].split()) > 8)
            found.setdefault(fact["source"], []).append(f"- {fid}: {words}")
    return found


def summary(record):
    for key in ("title", "statement", "name", "decision", "text", "type", "note"):
        if record.get(key):
            return str(record[key])
    return ""


def folders(fw):
    """Where a document of each data-room slot is filed: the client folder, and the slot its index lists it under."""
    return {slot["id"]: f"{files.CLIENT}, listed under {slot['id']} {slot['title']}" for slot in framework.slots_of(fw)}


def show_kinds(fw):
    """The kinds of source with the folder each is filed in, the kinds of entity, and the types of relationship with their roles."""
    place = folders(fw)
    print("## Kinds of source, and the folder each is filed in when the client supplied it\n")
    for kind in fw["source_kinds"]:
        print(f"- {kind['id']}: {kind['title']}. Folder: {place.get(kind.get('slot'), 'Internal/sources')}. {kind['description']}")
    print("\n## Kinds of entity, and the letter its IDs start with\n")
    for kind in fw["entity_kinds"]:
        print(f"- {kind['id']} ({kind['prefix']}): {kind['description']}")
    print("\n## Types of relationship, and the role each gives\n")
    for link in fw["relationship_types"]:
        gives = " and ".join(f"{link['role_' + end]} to its '{end}' end" for end in ("from", "to") if "role_" + end in link)
        only = f" It counts only when it points at a {' or '.join(link['counts_for'])}." if "counts_for" in link else ""
        print(f"- {link['id']}: {link['description']} " + (f"Gives the role {gives}." if gives else "Gives no role.") + only)


def show_assessments(memory, fw, rows):
    """Every assessment topic, by assessment area, one line each: its assessment status and what that rests on."""
    found = assess.assess_topics(rows, memory, fw)
    for area in fw["assessment_areas"]:
        mine = [topic for topic in found if fw["by_id"][topic["assessment_topic_id"]]["assessment_area"] == area["id"]]
        if mine:
            print(f"## {area['title']}\n")
        for topic in mine:
            states = sorted(topic["mitigation_checks"].values())
            answered = topic["tests"] + len(topic["against"]) + len(topic["conflicting"])
            parts = [pages.status_of(topic, fw), f"tests answered {answered} of {topic['asked']}",
                     topic["against"] and f"against {', '.join(topic['against'])}",
                     topic["risk_signals"] and f"risk signals {', '.join(topic['risk_signals'])}",
                     topic["conflicting"] and f"entries disagree on {', '.join(topic['conflicting'])}",
                     topic["reported_only"] and f"answers on reports only {topic['reported_only']}",
                     topic["to_strengthen"] and f"answers on evidence to strengthen {topic['to_strengthen']}",
                     states and "mitigation checks " + ", ".join(f"{states.count(state)} {state}" for state in dict.fromkeys(states)),
                     topic["actions"] and f"decision {', '.join(topic['actions'])}",
                     topic["review_required"] and f"review required {len(topic['review_required'])}"]
            print(f"- {fw['by_id'][topic['assessment_topic_id']]['title']} ({pages.name_of(topic['for'], memory)}): "
                  f"{'; '.join(filter(None, parts))} [{topic['assessment_topic_id']}]")
        if mine:
            print()


def show_memo(memory, fw, rows, only):
    """The deal by the parts of a memo. Under each part come the assessment topics that belong there, each with its status,
    what its answers rest on and what is left to test, and what the part draws together. Last come the values the record
    holds under a label, by date. An index decides nothing: which topics apply, and the status of each, is as elsewhere."""
    parts = (fw.get("memo") or {}).get("parts")
    if not parts:
        raise Refused("The framework of this deal holds no index of a memo. Bring it in with: upgrade <folder>")
    found, by_key = assess.assess_topics(rows, memory, fw), {(row["check"], row["for"]): row for row in rows}
    spare = list(dict.fromkeys(topic["assessment_topic_id"] for topic in found if not any(topic["assessment_topic_id"] in part.get("assessment_topic_ids", []) for part in parts)))
    parts = parts + [{"id": "none", "title": "In no part of the memo", "assessment_topic_ids": spare}] * bool(spare) + [
        {"id": "values", "title": "Values by date", "holds": "What the record holds under a label, for the tables of the memo.", "draws": "values"}]
    if only and only[0] not in [part.get("id") for part in parts]:
        raise Refused(f"show memo takes no part, or one of: {', '.join(str(part.get('id')) for part in parts)}")

    def rests(cids, who, strength=False):
        """Each check as what it assumes or asks, with the number it was answered with, its ID and the entries it rests on."""
        said = []
        for cid in cids:
            check, row = fw["checks"][cid], by_key.get((cid, who), {})
            text, unit = check.get("assumption", check["question"]), check.get("unit", "")
            ids = row.get("information_ids", [])
            unit = memory["recorded_information"][ids[0]].get("unit", "") if unit == "currency" and ids else unit  # an amount: as its entry gives it
            value = f"{':' * (text[-1] != '?')} {pages.shown(row.get('value'))} {unit}".rstrip() * (check["answer"] == "number" and "value" in row)
            how = f" ({pages.words(row.get('reported_only') or row.get('evidence'))})" * (strength and "information_ids" in row)
            said.append(f"{text}{value} [{', '.join([cid, *ids])}]{how}")
        return "; ".join(said)

    def joined(blocks):
        """Texts that differ only in whom they are about become one, which names them all."""
        merged = {}
        for text, name in blocks:
            merged.setdefault(text, []).append(name)
        return [text.replace("\0", "; ".join(dict.fromkeys(names)), 1) for text, names in merged.items()]

    at_risk, stops, printed = [], [], {}
    for number, part in enumerate(parts, 1):  # first the parts with topics, in whatever order: what they find goes to the other parts
        blocks, quiet, mine = [], {}, [topic for tid in part.get("assessment_topic_ids", []) for topic in found if topic["assessment_topic_id"] == tid]
        for topic in mine:
            ind, who, name = fw["by_id"][topic["assessment_topic_id"]], topic["for"], pages.name_of(topic["for"], memory)
            own = [(row, fw["checks"][row["check"]]) for row in rows if row["assessment_topic_id"] == ind["id"] and row["for"] == who]
            tests = [(row, check) for row, check in own if "assumption" in check and not check.get("is_mitigation_check")]
            flagged = topic["against"] + topic["risk_signals"] + topic["conflicting"]
            groups = [("Against", topic["against"], False), ("Risk signal", topic["risk_signals"], False), ("Entries disagree on", topic["conflicting"], False),
                      ("Exposure that its test has settled", [row["check"] for row, _ in tests if row["state"] == "answered"
                                                               and row["against"] and row["check"] not in flagged], False),
                      ("In favour", [row["check"] for row, _ in tests if row["state"] == "answered" and not row["against"]], True),
                      ("Measured", [row["check"] for row, check in own if row["state"] == "answered" and "assumption" not in check
                                    and check["answer"] == "number"], False)]
            groups += [(f"Mitigation check {state}", [cid], True) for cid, state in topic["mitigation_checks"].items() if state != "not known"]
            shown = pages.status_of(topic, fw)
            state = shown if topic["against"] or topic["conflicting"] else "under a risk signal" * bool(topic["risk_signals"])
            at_risk += [(f"- {ind['title']} (\0): {state}, in part {number}.", name)] * bool(state)
            stops += [(f"- A necessary condition is not met: {ind['title']} (\0). The deal cannot go ahead as specified unless that changes.",
                       name)] * (bool(topic["against"]) and ind.get("statement_type") == "necessary_condition")
            if topic["assessment_status"] == "not_yet_tested" and not any(cids for _, cids, _ in groups) and not topic["actions"]:
                quiet.setdefault(name, []).append(ind["title"])
                continue
            lines = [f"- **{ind['title']} (\0)**" + "".join(f", {kind}" for kind in [framework.STATEMENT_TYPES.get(ind.get("statement_type"))] if kind) + f": {shown}, with "
                     f"{topic['tests'] + len(topic['against']) + len(topic['conflicting'])} of its {topic['asked']} tests answered."]
            lines += [f"  - {word}: {rests(cids, who, strength)}." for word, cids, strength in groups if cids]
            unknown = [cid for cid, state in topic["mitigation_checks"].items() if state == "not known"]
            lines += [f"  - Mitigation checks not known: {', '.join(unknown)}."] * bool(unknown)
            lines += [f"  - Decision {did}: {memory['decisions'][did]['decision']}" for did in topic["actions"]]
            left = [row["check"] for row, _ in tests if row["state"] in ("open", "deferred")]
            waits = sum(row["state"] in assess.AWAITING for row, _ in tests)
            lines += [f"  - Still to test: {', '.join(left) or 'nothing that can be answered now'}"
                      + f"; {waits} more await{'s' * (waits == 1)} an earlier answer or a name" * bool(waits) + "."] * bool(left or waits)
            blocks.append(("\n".join(lines), name))
        printed[number] = joined(blocks) + ["- Not yet tested: " + ". ".join(joined((f"for \0: {', '.join(titles)}", name) for name, titles in quiet.items()))
                                            + "."] * bool(quiet) + ["- No assessment topic of this part is asked of this deal."] * ("assessment_topic_ids" in part and not mine)
    todo = assess.next_list(memory, fw, rows)
    drawn = {"risks": joined(at_risk) + [f"- Marked as what matters: {line}" for line in marked_lines(rows, memory, fw)],
             "decision": joined(stops) + [f"- Agreed action: {line}" for line in todo["actions"]] + [f"- Structure still open: {line}" for line in todo["structure"]]
             + joined((f"- Questions without an answer, to {question['asked_of']}: \0.", question["id"]) for question in todo["questions"]),
             "values": pages.values_by_date(memory)}
    for number, part in enumerate(parts, 1):
        if not only or only[0] == part.get("id"):
            print(f"## {number}. {part.get('title')}\n\n" + f"{part.get('holds')}\n\n" * bool(part.get("holds"))
                  + "\n".join(printed[number] + drawn.get(part.get("draws"), []) or ["- Nothing in the record yet."]) + "\n")


def fact_lines(memory, terms, dated=False):
    """One line per entry that is current or disputed. With IDs or words: every entry whose line holds one of them, such as
    the entries about an entity, from a source or in answer to a check, an entry named by its ID, or the entries with a word.
    Dated: only the current or disputed entries that have a date, in the order of that date, each line led by it."""
    lines, ids = [], {term.upper() for term in terms} & set(memory["recorded_information"])  # an entry named by its ID: that entry, in full
    words = [term for term in terms if term.upper() not in ids]
    for fid, fact in sorted(memory["recorded_information"].items(), key=lambda item: str(item[1].get("as_of"))) if dated else memory["recorded_information"].items():
        if dated and (not fact.get("as_of") or fact["state"] == "outdated"):
            continue
        state = "" if fact["state"] == "current" else f" ({fact['state']})"
        value = f" {fact.get('label', 'Value')}: {fact.get('value')} {fact.get('unit', '')}".rstrip() + "."
        answers = ", ".join(f"{answer['check']}: {pages.shown(answer['value'])[:None if fid in ids else 60]}"
                            for answer in fact.get("answers", []))
        where = [fact["source"], fact.get("place"), not dated and fact.get("as_of") and f"as of {fact['as_of']}", fact.get("information_origin"),
                 answers and f"answers {answers}", fid in ids and fact.get("quote") and f'quote: "{fact["quote"]}"']
        line = (f"- {fid}{state} about {fact['about']}: {fact['statement']}{value if 'value' in fact else ''} "
                f"({'; '.join(filter(None, where))})")
        named = fid in ids or any(re.search(rf"(?<!\w){re.escape(term)}(?!\w)", line, re.I) for term in words)
        if named or (not terms and fact["state"] != "outdated"):  # a long statement is cut in the list of all entries
            cut = not terms and len(fact["statement"]) > 300
            line = line.replace(fact["statement"], fact["statement"][:300] + " ...") if cut else line
            lines.append(f"- {fact['as_of']} {line[2:]}" if dated else line)
    return lines


def text_paths(source):
    """Where the text of a source is: its extract, and its original where that is a text file."""
    return ([source["extract"]] if source.get("extract") else []) + ([source["where"]] if TEXT.search(source.get("where") or "") else [])


def text_pages(text):
    """The text of each page, by its number. A page starts at a form feed, or at a line such as "===== page 14 =====".
    A text without either is one page. What comes before the first page goes with it."""
    found, number, start = {}, 1, 0
    for mark in PAGE.finditer(text):
        found[number] = found.get(number, "") + text[start:mark.start()]
        number, start = int(mark.group(1)) if mark.group(1) else number + 1, mark.end()
    found[number] = found.get(number, "") + text[start:]
    return {n: part for n, part in found.items() if part.strip()} or {1: text}


def show_text(deal, memory, terms, search=False):
    """From the text of a source: one page, the lines that hold all the words with their page, or the pages."""
    if terms[:1] and terms[0].lower() == "all" and len(terms) > 1:  # the same words in every text: before saying that none holds them
        for sid in [sid for sid, source in memory["sources"].items() if text_paths(source) and source["state"] == "current"]:
            print(f"## {sid} {memory['sources'][sid]['title']}")
            try:
                show_text(deal, memory, [sid, *terms[1:]], search=True)
            except Refused as none:  # its text is not in this copy of the folder
                print(none)
        return
    source = memory["sources"].get(terms[0].upper()) if terms else None
    if source is None:
        raise Refused("show text takes the ID of a source or the word all, then a page or words, as in: show <folder> text S-002 14")
    path = text = None
    for path in text_paths(source):  # the extract first
        text = files.read(deal, path)
        if text:
            break
    if not text:
        raise Refused(f"{terms[0]} has no text in this copy of the folder: no extract, and no original in .md, .txt or .html")
    parts, offset = text_pages(text), source.get("page_offset") or 0  # the page of the PDF less the page number printed on it
    if len(terms) == 3 and terms[1].lower() in ("page", "p.", "p", "printed") and terms[2].isdigit():  # "page 14" as well as "14"
        terms = [terms[0], str(int(terms[2]) + offset * (terms[1].lower() == "printed"))]  # "printed 12": the page printed as 12
    if len(terms) == 2 and terms[1].isdigit() and not search:
        print(parts.get(int(terms[1]), "").strip() or f"{path} has no page {terms[1]}. Its pages run from {min(parts)} to {max(parts)}.")
    elif len(terms) > 1:
        words = [word.casefold() for word in terms[1:]]
        hits = [f"- page {n}" + f" (printed {n - offset})" * bool(offset) + f": {line.strip()}" for n, part in parts.items() for line in part.splitlines()
                if all(word in line.casefold() for word in words)]
        print("\n".join(hits[:40]) or "Nothing found.")
        if len(hits) > 40:
            print(f"And {len(hits) - 40} more lines hold these words.")
    else:
        print(f"The lines on each page of {path}: " + "; ".join(f"page {n}, {len(part.strip().splitlines())}" for n, part in parts.items()) + ".")


def show(args):
    memory, fw = load(args.deal)
    what, rows = " ".join(args.what), assess.assess(memory, fw)
    if args.what[0] in framework.RENAMED["show"]:  # a word of an earlier version: the word that took its place
        raise Refused(f"{args.what[0]} is now {framework.RENAMED['show'][args.what[0]]}: show <deal> {framework.RENAMED['show'][args.what[0]]}")
    if what == "log":
        if len(memory["log"]) > 30:
            print(f"The last 30 of {len(memory['log'])} entries.")
        for entry in memory["log"][-30:]:
            print(f"{entry['n']}. {entry['at']} {entry['by']}: {entry['note']} "
                  f"added {entry['added']} changed {list(entry['changed'])}")
    elif what == "sheet":
        print("\n".join(assess.sheet(memory, fw)) or "The institution's adjustments list no systems.")
    elif what == "kinds":
        show_kinds(fw)
    elif what == "assessments":
        show_assessments(memory, fw, rows)
    elif args.what[0] == "memo":
        show_memo(memory, fw, rows, args.what[1:])
    elif what == "uncited":  # what the pages have not taken in yet, by source in the order of their IDs
        found = uncited(args.deal, memory)
        print("\n\n".join(f"## {sid} {source['title']} ({len(found[sid])})\n" + "\n".join(found[sid])
                          for sid, source in memory["sources"].items() if sid in found) or "Every current entry is cited on a page.")
        if found:
            print(f"\nEntries that no page cites: {sum(map(len, found.values()))}, from {len(found)} source{'s' * (len(found) != 1)}.")
    elif args.what[0] == "text":
        show_text(args.deal, memory, args.what[1:])
    elif args.what[0] == "dated":  # for the page of the history
        print("\n".join(fact_lines(memory, args.what[1:], dated=True)) or "Nothing found.")
    elif args.what[0] == "information" or (len(args.what) > 1 and all(term.upper() in memory["recorded_information"] for term in args.what)):
        print("\n".join(fact_lines(memory, args.what[args.what[0] == "information":])) or "Nothing found.")
        outdated = sum(fact["state"] == "outdated" for fact in memory["recorded_information"].values())
        if outdated and len(args.what) == 1:
            print(f"\nOutdated entries not listed: {outdated}. Name one, or a word it holds, to see it.")
    elif what == "sample":  # ten entries that are not inferences, spread over the record, to compare with the place each names
        taken = [fid for fid, fact in memory["recorded_information"].items() if fact["state"] == "current" and fact.get("information_origin") != "inference"]
        some = min(10, len(taken))  # another ten after each change to the record
        picked = [taken[(store.revision(memory) + i * len(taken) // some) % len(taken)] for i in range(some)]
        print("\n".join(fact_lines(memory, picked) if picked else []) or "Nothing found.")
    elif what in store.TABLES:  # every record of one kind, one line each
        print("\n".join(f"- {rid}: {pages.name_of(rid, memory) if what == 'relationships' else summary(record)}"
                        + f" ({record.get('state')})" * (record.get("state", "current") != "current")
                        for rid, record in memory[what].items()) or "Nothing found.")
    elif what in fw["checks"] or what in fw["by_id"]:
        entry = fw["checks"].get(what) or fw["by_id"][what]
        shown = {key: value for key, value in entry.items() if key not in ("checks", "missing")}  # a note shows with the rows
        print(json.dumps(shown, indent=1, ensure_ascii=False))
        print("\n".join(f"- {cid}: {check['question']} [{framework.takes(check)}]" for cid, check in fw["checks"].items()
                        if check["assessment_topic_id"] == what))
        print("\n".join(pages.check_lines([row for row in rows if what in (row["check"], row["assessment_topic_id"])], memory, fw)))
    elif store.table_of(memory, what):
        print(json.dumps(memory[store.table_of(memory, what)][what], indent=1, ensure_ascii=False))
        print("\nUsed by:")
        for table in store.TABLES:
            for rid, record in memory[table].items():
                if rid != what and what in json.dumps(record):
                    print(f"- {rid}: {summary(record)}")
        for path, text in pages.all_pages(args.deal).items():
            if what in pages.own_text(text):
                print(f"- page {path}")
        used = [row for row in rows if row["for"] == what or what in row.get("information_ids", []) + pages.ID.findall(row.get("missing", ""))]
        if used:
            print("\n" + "\n".join(pages.check_lines([row for row in used if row["state"] != "not_applicable"], memory, fw)))
    else:
        hits = []
        for table in store.TABLES:
            for rid, record in memory[table].items():  # with the fields that hold the words
                keys = [key for key, value in record.items() if what.lower() in json.dumps(value, ensure_ascii=False).lower()]
                if keys:
                    hits.append(f"- {rid}: {summary(record)}" + f" ({record.get('state')})" * (record.get("state", "current")
                                                                                              != "current") + f" [in {', '.join(keys)}]")
        hits += [f"- {cid}: {check['question']}" for cid, check in fw["checks"].items()  # and the checks of the framework
                 if what.lower() in f"{check['question']} {check.get('assumption', '')}".lower()]
        print("\n".join(hits) or "Nothing found.")


def refresh(args):
    def counted(number):
        return f"{number} page" + ("" if number == 1 else "s")

    memory, fw = load(args.deal)
    rows = assess.assess(memory, fw)
    created, changed, same = pages.refresh(args.deal, memory, fw, rows, assess.roles(memory, fw))
    if created:
        print(f"Created {counted(len(created))} for you to write: {', '.join(created)}.")
    if changed or same:
        print(f"Updated the tool's parts of {counted(len(changed))}. {counted(same)} needed no change.")
    words = {path[len(files.WIKI) + 1:]: sum(bool(re.search(r"\w", word)) for word in pages.ID.sub("", pages.own_text(text)).split())
             for path, text in pages.all_pages(args.deal).items()}  # without the citations
    print(f"Words you wrote: {sum(words.values()):,} in all; " + ", ".join(f"{path} {n:,}" for path, n in words.items()) + ".")
    print(f"Wrote the contents page, the sources page, {'the timeline, ' * pages.own_timeline(args.deal)}the page of checks and the "
          f"view for a browser, {files.WIKI}/wiki.html, which Wiki.html in the deal folder opens.")
    if not pages.own_timeline(args.deal):
        print(f"Wrote no timeline: {files.WIKI}/timeline.md is a page the tool did not write. Rename it, and pages writes the timeline.")


def file_problems(deal, memory):
    """Documents that are missing, changed or not listed. Skipped where the documents are not present."""
    listed = {doc["path"]: doc for doc in files.read_json(deal, files.MANIFEST, {"documents": []})["documents"]}
    present = [path for path in files.listing(deal, files.CLIENT) if path not in (files.MANIFEST, files.CLIENT + "/index.md")]
    wheres = [source["where"] for source in memory["sources"].values() if source.get("where")]
    if (listed or wheres) and not present and not any(files.fingerprint(deal, where) for where in wheres):
        return ["The documents are not in this copy of the folder, so files were not checked, "
                "and a quotation only where its text is here."]
    away = not present and any(path.startswith(files.CLIENT + "/") for path in [*listed, *wheres])  # a copy without it
    found = ["The documents of the client folder are not in this copy of the folder, so they were not checked, "
             "and a quotation only where its text is here."] * away
    found += [f"{path}: in the client folder but not in the manifest" for path in present if path not in listed]
    for path, doc in {} if away else listed.items():
        mark = files.fingerprint(deal, path)
        if mark != doc["fingerprint"]:
            found.append(f"{path}: {'missing' if mark is None else 'changed since it was filed'}")
    for sid, source in memory["sources"].items():
        mark = files.fingerprint(deal, source["where"]) if source.get("where") else None
        if source.get("where") and mark is None and not (away and source["where"].startswith(files.CLIENT + "/")):
            found.append(f"{sid}: {source['where']} was not found in this copy of the folder")
        elif mark and source.get("fingerprint") not in (None, mark):
            found.append(f"{sid}: {source['where']} changed since it was recorded")
        if source.get("extract") and files.fingerprint(deal, source["extract"]) is None:
            found.append(f"{sid}: the extract {source['extract']} was not found in this copy of the folder")
    return found


def plain(text):
    """A text as a quotation is compared: without the marks of Markdown, the tags of HTML or the bars of a table, in one
    case, with single spaces, an accented letter in one spelling. A tag starts with a letter and ends on its line."""
    return " ".join(re.sub(r"</?[A-Za-z][^<>\n]*>|[*_`|]", "", unicodedata.normalize("NFC", text)).split()).casefold()


def quote_problems(deal, memory, only=None):
    """Quotations that are not in the text of their source: its extract, or its original where that is a text file. And
    quotations that the text has on another page than the place of their entry names."""
    found, texts, paged = [], {}, {}
    for fid, fact in memory["recorded_information"].items():
        sid, source = fact["source"], memory["sources"][fact["source"]]
        if not fact.get("quote") or fact["state"] == "outdated" or (only is not None and fid not in only):
            continue
        if sid not in texts:
            paths = text_paths(source)
            try:
                raw = [text for text in (files.read(deal, path) for path in paths) if text]
                texts[sid] = [plain(PAGE.sub(" ", text)) for text in raw]  # without the marks of its pages: a quotation may run over one
                paged[sid] = {n: plain(part) for n, part in text_pages(raw[0]).items()} if raw else {}
            except UnicodeDecodeError:
                texts[sid] = found.append(f"{sid}: its text is not UTF-8, so its quotations were not checked") or []
            if not paths:
                found.append(f"{sid}: entries quote it, and it has no extract to check them against")
        quote, offset = plain(fact["quote"]), source.get("page_offset") or 0
        if texts[sid] and not any(quote in text for text in texts[sid]):
            found.append(f"{fid}: its quotation is not in the text of {sid}. Copy the words as the text has them, with nothing left out")
        named, there = PLACE.search(str(fact.get("place", ""))), [n for n, part in paged.get(sid, {}).items() if quote in part]
        given = [int(n) for n in re.findall(r"\d+", named.group(2))] if named else [0]
        shift = offset * (not named.group(1)) if named else 0  # a place gives a printed page, unless it says "PDF p."
        if named and there and len(paged[sid]) > 1 and not any(min(given) + shift <= n <= max(given) + shift for n in there):
            found.append(f"{fid}: its place names page {named.group(2)}, and the text of {sid} has its quotation on page {there[0]}"
                         + f", which is printed as {there[0] - offset}" * bool(offset) + ". A place gives the printed page, or the page of the file as in PDF p. 4")
    return found


def copied_quotes(deal, memory):
    """Entries whose quotation is found only in the lines an assistant wrote out from a scan, between "[read from the page]"
    and "[end]": it was compared with that transcription, not with the document."""
    found, texts = [], {}
    for fid, fact in memory["recorded_information"].items():
        sid = fact["source"]
        if not fact.get("quote") or fact["state"] == "outdated":
            continue
        if sid not in texts:
            try:
                raw = [files.read(deal, path) or "" for path in text_paths(memory["sources"][sid])]
            except UnicodeDecodeError:
                raw = []  # `check` reports it
            texts[sid] = [(plain(text), plain(READ.sub(" ", text))) for text in raw] if any(map(READ.search, raw)) else []
        quote = plain(fact["quote"])
        if any(quote in whole for whole, _ in texts[sid]) and not any(quote in rest for _, rest in texts[sid]):
            found.append(f"{fid}, from {sid}, {fact.get('place') or 'no place given'}")
    return found


def check(args):
    memory, fw = load(args.deal)
    if args.page:  # one page or draft, and nothing else
        given, known = args.page.replace("\\", "/"), [*pages.all_pages(args.deal), *pages.drafts(args.deal)]
        known = {files.inside(args.deal, path): path for path in known}  # a path in any form: relative, with ./, or whole
        page = next(filter(None, (known.get(files.inside(args.deal, path)) for path in (given, f"{files.WIKI}/{given}"))), None)
        if page is None:
            raise Refused(f"{args.page} is no page of the wiki and no draft. Give its path as check prints it.")
        print("\n".join(f"- {line}" for line in pages.problems(args.deal, memory, fw["checks"]) if line.startswith(page + ":")) or "No problems found.")
        return
    found = store.verify(memory) + fw["notes"] + file_problems(args.deal, memory) + pages.problems(args.deal, memory, fw["checks"])
    found += quote_problems(args.deal, memory)
    found += [f"{did}: the decision names nothing it rests on" for did, decision in memory["decisions"].items()
              if not decision.get("rests_on")]
    still = {(row["check"], row["for"]) for row in assess.assess(memory, fw) if row["state"] == "open"}  # a note shows while its check is open
    notes = {cid: {"note": " ".join([*(text for target, text in check.get("missing", {}).items() if (cid, target) in still),
                                     str(check.get("matters") or "")])} for cid, check in fw["checks"].items()}
    for records, keys in ((memory["recorded_information"], ["statement"]), (memory["decisions"], ["decision", "reason"]), (memory["relationships"], ["why"]),
                          (memory["entities"], ["note"]), (memory["questions"], ["note"]), (notes, ["note"])):  # notes: on what is missing or matters
        for rid, record in records.items():  # still in use, and names an entry that was replaced
            text = " ".join(str(record.get(key, "")) for key in keys)
            found += [f"{rid}: names {fid}, which is outdated (replaced by {fact.get('replaced_by')})"
                      for fid, fact in memory["recorded_information"].items() if fact["state"] == "outdated" and fact.get("replaced_by") != rid
                      and record.get("state") not in ("outdated", "ended") and re.search(rf"\b{fid}\b", text)]
    print("\n".join(f"- {line}" for line in found) or "No problems found.")


def adjust(args):
    memory, fw = load(args.deal)
    items = given(args.adjustment)
    items = items if isinstance(items, list) else [items]
    if not items or not all(isinstance(item, dict) for item in items):
        raise Refused("an adjustment is a JSON object, or a list of them")
    named = [store.DEAL, *memory["entities"], *memory["relationships"]]  # what a note on what is missing can be for
    if any(item.get("do") == "note" and item.get("for") not in named for item in items):
        raise Refused("a note names in 'for' the entity or the relationship the check is asked of, or DEAL: the framework was not changed")
    stamp = {"date": datetime.date.today().isoformat(), "rev": store.revision(memory), "stage": memory["deal"]["stage"]}
    items = [{**item, **stamp} for item in items]
    new = [note for note in framework.effective(args.deal, extra=items)["notes"] if note not in fw["notes"]]
    if new:
        raise Refused("The framework was not changed.\n" + "\n".join(new))
    mine = files.read_json(args.deal, files.DEAL_ADJUSTMENTS, {"scope": "deal", "adjustments": []})
    mine["adjustments"] += items
    files.write_json(args.deal, files.DEAL_ADJUSTMENTS, mine)
    done = "; ".join(f"{item['do']} {item.get('target') or (item.get('check') or item.get('assessment_topic'))['id']}" for item in items)
    store.note_outside_change(memory)
    store.record(memory, ", ".join(dict.fromkeys(str(item.get("by", "unknown")) for item in items)), f"Adjusted the framework: {done}")
    files.write_json(args.deal, files.MEMORY, memory)
    print(f"Adjusted the framework for this deal: {done}.")
    opened = {(row["check"], row["for"]) for row in assess.assess(memory, framework.effective(args.deal)) if row["state"] == "open"}
    print("".join(f"Note: {item['target']} is not open for {item['for']}, so its note shows only while it is.\n" for item in items
                  if item["do"] == "note" and (item["target"], item["for"]) not in opened), end="")


def file_documents(args):
    """Move each document to its place: the client folder if the client supplied it and its kind has a slot in the data
    room, the internal sources if not. A text extract made from it goes to the extracts. Then write the index of the client folder."""
    memory, fw = load(args.deal)
    kinds = {kind["id"]: kind for kind in fw["source_kinds"]}
    items, refused = given(args.filing), []
    items = items if isinstance(items, list) else [items]
    for item in items:
        if (not isinstance(item, dict) or item.get("kind") not in kinds or not isinstance(item.get("file"), str)
                or not isinstance(item.get("extract", ""), str) or not isinstance(item.get("from", "client"), str)):
            raise Refused(f"a filing is a list, and each document in it needs a 'file' and a known 'kind', and may name "
                          f"who it is 'from': {item!r}\nKnown kinds: {', '.join(kinds)}")
    manifest, made = files.read_json(args.deal, files.MANIFEST, {"documents": []}), []
    for item in items:
        name, extract = (item.get(key, "").replace("\\", "/").split("/")[-1] for key in ("file", "extract"))
        slot = kinds[item["kind"]].get("slot") if item.get("from", "client").strip().casefold() == "client" else None  # not the client's: internal
        target, moved = f"{files.CLIENT if slot else 'Internal/sources'}/{name}", False
        try:
            if name in ("index.md", "manifest.json") and slot:
                raise Refused(f"{target} is a name the tool keeps for itself")
            files.move(args.deal, item["file"], target)  # refuses to overwrite another document of that name
            moved = True
            if extract:
                files.move(args.deal, item["extract"], f"{files.EXTRACTS}/{extract}")
        except Refused as refusal:
            refused.append(f"{item['extract' if moved else 'file']}: {refusal}")
            if not moved:
                continue
            extract = ""  # the document is filed, without its extract
        manifest["documents"] = [doc for doc in manifest["documents"] if doc["path"] not in (target, item["file"])]
        if slot:
            manifest["documents"].append({"path": target, "slot": slot, "kind": item["kind"], "title": item.get("title", name),
                                          "party": item.get("party"), "period": item.get("period"),
                                          "fingerprint": files.fingerprint(args.deal, target),
                                          **({"extract": f"{files.EXTRACTS}/{extract}"} if extract else {})})
        files.write_json(args.deal, files.MANIFEST, manifest)  # after each move, so the list never lags the folder
        print(f"{item['file']} -> {target}" + (f", with its extract {files.EXTRACTS}/{extract}" if extract else ""))
        made.append({"ref": f"s{len(made) + 1}", "title": item.get("title", name), "kind": item["kind"], "where": target,
                     **({"extract": f"{files.EXTRACTS}/{extract}"} if extract else {})})
    files.write(args.deal, f"{files.CLIENT}/index.md", pages.documents(memory["deal"]["name"], manifest["documents"], fw))
    if made:  # filing records nothing: the documents become sources with the next `add`
        print("Filed, not yet recorded. As sources for `add`, each with its date, what was read and a note:\n"
              + ",\n".join(json.dumps(source, ensure_ascii=False) for source in made))
    if refused:
        raise Refused("Not filed. The tool never overwrites a file: where a name is taken, give the document a name of its "
                      "own and file it again.\n" + "\n".join(refused))


def reshelve(deal):
    """Take the pages of a folder made before the shelves changed to their places, and repoint the links between them:
    the page of the deal becomes the page of the opportunity, the other pages of deal/ go to assets/, those of terms/ to deal/."""
    texts, cut = pages.all_pages(deal), len(files.WIKI) + 1
    old = f"{files.WIKI}/deal/deal.md" in texts and f"{files.WIKI}/{pages.START}" not in texts

    def place(path):
        rel = path[cut:]
        return f"{files.WIKI}/" + (pages.START if rel == "deal/deal.md" else "assets/" + rel[5:] if rel.startswith("deal/")
                                   else "deal/" + rel[6:] if rel.startswith("terms/") else rel)

    for path, text in texts.items() if old else []:
        def repoint(found):
            target = files.beside(path, pages.decoded(found.group(1)))
            return f"]({'../' * place(path)[cut:].count('/')}{pages.encoded(place(target)[cut:])})" if target in texts else found.group()

        files.move(deal, path, place(path))
        files.write(deal, place(path), re.sub(r"\]\((?![a-z]+:)([^)#\s]+\.md)\)", repoint, text))
    if old:
        print("Moved the pages of the wiki to the shelves this version uses, and repointed the links between them.")


def migrate(deal):
    """Bring a folder of an earlier version to this one: its record, framework and adjustments where this version keeps
    them, and under the names it uses. A record of format 1 is checked first: what cannot be mapped is refused before
    anything is written. Returns the record, and the framework the deal used, under the names of this version."""
    text = files.read(deal, files.MEMORY) or files.read(deal, files.OLD_MEMORY)
    memory = json.loads(text) if text else None
    earlier = memory is not None and memory.get("format", 1) != store.FORMAT
    if earlier:
        memory, note = store.migrated(memory)  # refuses before anything is written
        kept = files.read(deal, files.OLD_FORMAT)
        if kept not in (None, text):
            raise Refused(f"{files.OLD_FORMAT} is there already and holds another record. Nothing was written: move it aside first")
        if files.read(deal, files.BASE) is None and files.read(deal, f"{files.OLD_STANDARD}/base.json") is None:
            raise Refused(f"{deal} holds no {files.BASE}. Bring it in, then run upgrade again. Nothing was written")
    if files.read(deal, files.MEMORY) is None and files.read(deal, files.OLD_MEMORY) is not None:
        files.move(deal, files.OLD_MEMORY, files.MEMORY)
        print(f"Moved the record to {files.MEMORY}. It was in {files.OLD_MEMORY}.")
    moved = [path for path in (files.BASE, files.INSTITUTION, files.DEAL_ADJUSTMENTS) if files.read(deal, path) is None
             and files.read(deal, f"{files.OLD_STANDARD}/{path.split('/')[-1]}") is not None]
    for path in moved:  # the framework, beside the record
        files.move(deal, f"{files.OLD_STANDARD}/{path.split('/')[-1]}", path)
    if moved:
        left = files.listing(deal, files.OLD_STANDARD)
        print(f"Moved {', '.join(path.split('/')[-1] for path in moved)} to Internal/record. They were in {files.OLD_STANDARD}, which "
              + (f"still holds {', '.join(left)}." if left else "is empty now. The tool deletes nothing: remove that folder yourself."))
    reshelve(deal)
    if earlier:
        if kept is None:
            files.write(deal, files.OLD_FORMAT, text)  # the record as it was, byte for byte
        store.record(memory, "tool", note)
        files.write_json(deal, files.MEMORY, memory)
        print(f"The record is now format {store.FORMAT}. The record as it was is kept in {files.OLD_FORMAT}.")
    for path in (files.INSTITUTION, files.DEAL_ADJUSTMENTS):
        given = files.read_json(deal, path)
        if given is not None and framework.renamed(given, "adjustments") != given:
            files.write_json(deal, path, framework.renamed(given, "adjustments"))
            print(f"Took {path} to the names this version uses.")
    base = files.read_json(deal, files.BASE)
    if memory is None or older(deal) and "assessment_topics" in (base or {}):
        return load(deal)  # says what is wrong
    return memory, framework.effective(deal, stored={files.BASE: framework.renamed(base)} if base else None)


def upgrade(args):
    """Put the framework that comes with the tool into the deal folder, say which answers it leaves without a check
    and which checks are new, gone or changed, and write the pages again. A folder of an earlier version is first
    brought to this one."""
    memory, was = migrate(args.deal)
    new, old = files.packaged_framework(), memory["deal"]["framework"]
    if files.read_json(args.deal, files.BASE) == new:
        print(f"The deal already uses the framework that comes with the tool: {old}.")
        refresh(args)
        return
    files.write_json(args.deal, files.BASE, new)
    fw = framework.effective(args.deal)  # with the adjustments of the institution and the deal on top
    store.note_outside_change(memory)
    memory["deal"]["framework"] = new["version"]
    names, before = new.get("renamed", {}), {store.DEAL: {"framework": old}}
    for table, key in (("sources", "kind"), ("recorded_information", "information_origin"), ("decisions", "by"), ("decisions", "owner")):  # where such a name is
        for rid, record in memory[table].items():
            if record.get(key) in names:
                before.setdefault(rid, {})[key], record[key] = record[key], names[record[key]]
    store.record(memory, "tool", f"Framework changed from {old} to {new['version']}", changed=before)
    files.write_json(args.deal, files.MEMORY, memory)
    print(f"The deal now uses framework {new['version']}. It used {old}.")
    if len(before) > 1:
        print(f"Records taken to the names the framework now uses ({', '.join(was + ' to ' + now for was, now in names.items())}): "
              f"{len(before) - 1}.")
    gone = [f"{fid}: {answer['check']}" for fid, fact in memory["recorded_information"].items() if fact["state"] != "outdated"
            for answer in fact.get("answers", []) if answer["check"] not in fw["checks"]]
    print("Answers that name a check that no longer exists. They stay in the recorded information and no longer count:\n- "
          + "\n- ".join(gone) if gone else "Every recorded answer still names a check of the framework.")
    older, was, now = was, was["checks"], fw["checks"]

    def asked(check):  # what an answer depends on: not the evidence a check lists, nor the settled_by of a framework before 4.4.0
        return {key: value for key, value in check.items() if key not in ("settled_by", "ask_whom", "evidence")}

    def differs(cid):  # the fields of a check that changed: where to read it again
        both = (asked(now[cid]), asked(was[cid])) if cid in now and cid in was else ({}, {})
        moved = f", moved from {both[1].get('assessment_topic_id')}" * (both[0].get("assessment_topic_id") != both[1].get("assessment_topic_id"))
        return moved + "".join(f", {key}" for key in sorted({*both[0], *both[1]} - {"assessment_topic_id"}) if both[0].get(key) != both[1].get(key))

    for title, ids in (("New checks", now.keys() - was.keys()), ("Checks that are gone", was.keys() - now.keys()),
                       ("Checks that changed", [cid for cid in now.keys() & was.keys() if asked(now[cid]) != asked(was[cid])])):
        if ids:  # with the assessment topic of each, where the check that took the place of a removed one is found
            print(f"{title}: " + (f"{len(ids)} checks. `show <check>` has each." if len(ids) > 40 else ", ".join(
                f"{cid} ({(now.get(cid) or was[cid])['assessment_topic_id']}{differs(cid)})" for cid in sorted(ids)) + "."))
    answered = {answer["check"] for fact in memory["recorded_information"].values() if fact["state"] != "outdated" for answer in fact.get("answers", [])}
    again = sorted(cid for cid in answered & now.keys() & was.keys() if asked(now[cid]) != asked(was[cid]))
    if again:  # an answer given under the earlier wording of a note may no longer fit it
        print(f"The deal holds answers to these changed checks. Read each again with show: {', '.join(again)}.")
    counts = [cid for cid in now.keys() & was.keys() if any(now[cid].get(key) != was[cid].get(key) for key in (
        "question", "answer", "options", "unit", "assumption", "contradicted_by", "flag_when", "follow_up_test_ids", "is_mitigation_check", "when", "applies_to", "assessment_topic_id"))
        or any(fw["by_id"][now[cid]["assessment_topic_id"]].get(key) != older["by_id"][was[cid]["assessment_topic_id"]].get(key) for key in ("applies_when", "applies_to"))]
    if counts:  # of the checks that changed, those to read again: the rest changed only in their guidance
        held = sorted(answered & set(counts))
        print(f"In {len(counts)} of the checks that changed, what is asked, of whom, when, or what an answer means has changed. "
              f"Of these, the deal holds answers to: {', '.join(held) or 'none'}.")
    for note in fw["notes"]:
        print(f"Note: {note}")
    refresh(args)


def doctor(args):
    packaged = files.packaged_framework()["version"]
    print(f"The tool of AIssociate (aissociate), version {__version__}, with framework {packaged}.")
    print(f"Python {sys.version.split()[0]} on {sys.platform}.")
    if args.deal:
        memory = files.read_json(args.deal, files.MEMORY)
        if memory is None or older(args.deal):
            print(older(args.deal) or f"{args.deal} holds no deal yet.")
            return
        framework.effective(args.deal)  # refuses a folder whose framework is not there
        print(f"Deal {memory['deal']['name']}: revision {store.revision(memory)}, framework {memory['deal']['framework']}.")
        if memory["deal"]["framework"] != packaged:
            print("Note: the deal uses another version of the framework than this tool carries. `upgrade` brings it in line.")
        files.write(args.deal, "Internal/record/doctor.txt", f"Checked on {datetime.date.today().isoformat()}\n")
        print("Writing to the deal folder works.")


def main(argv=None):
    parser = argparse.ArgumentParser(prog="aissociate", description="Keeps the record of an investment deal, against the due diligence framework.")
    commands = parser.add_subparsers(dest="command", required=True)

    def command(name, run, text, deal="deal"):
        sub = commands.add_parser(name, help=text)
        sub.add_argument("deal", nargs="?" if deal == "optional" else None, help="the deal folder")
        sub.set_defaults(run=run)
        return sub

    sub = command("start", start, "create a deal folder")
    sub.add_argument("--name", required=True)
    sub.add_argument("--stage", default="screening")
    sub.add_argument("--institution", help="the institution's adjustments to the framework, a JSON file")
    sub = command("status", status, "the structure, what changed and what to do next")
    sub.add_argument("--all", action="store_true", help="list every candidate")
    sub.add_argument("--for", dest="about", metavar="ID", help="only what concerns this entity or relationship, or this assessment area")
    sub.add_argument("--since", type=int, help="show changes after this revision")
    sub.add_argument("--json", action="store_true")
    sub = command("add", add, "record a set of changes")
    sub.add_argument("changes", help="a JSON file, or - for standard input")
    sub.add_argument("--try", dest="dry", action="store_true", help="say what the set would record, and write nothing")
    command("show", show, "look something up").add_argument(
        "what", nargs="+", help="an ID, 'log', 'sheet', 'kinds', 'assessments', 'sample', 'uncited', 'information', 'information <IDs or words>', 'dated', 'text <source>', the name of a "
                                 "kind of record such as 'decisions', or words to search for")
    command("pages", refresh, "fill in the tool's parts of the wiki pages, and write the view for a browser")
    command("check", check, "report what looks wrong").add_argument("page", nargs="?", help="only this page or draft")
    command("adjust", adjust, "adjust the framework for this deal").add_argument("adjustment", help="a JSON file, or -")
    command("file", file_documents, "file documents and index the client folder").add_argument("filing", help="a JSON file, or -")
    command("upgrade", upgrade, "put the framework that comes with the tool into the deal folder")
    command("doctor", doctor, "report where the tool runs", deal="optional")
    args = parser.parse_args(argv)
    for stream in filter(None, (sys.__stdin__, sys.__stdout__)):
        stream.reconfigure(encoding="utf-8")  # Windows would use its own code page when the tool is piped
    code = 0
    try:
        try:
            args.run(args)
        except BrokenPipeError:
            raise
        except (Refused, json.JSONDecodeError, UnicodeDecodeError, OSError) as refusal:
            print(f"Refused: {refusal}")
            code = 1
        if files.WRITTEN:  # also after a refusal: `file` may have moved documents before it was refused
            print("Wrote: " + ", ".join(dict.fromkeys(files.WRITTEN)))
        print(end="", flush=True)
    except BrokenPipeError:  # the reader stopped reading, as in `show ... | head`. That is not a refusal.
        try:
            sys.stdout.close()
        except BrokenPipeError:
            pass
    return code


if __name__ == "__main__":
    sys.exit(main())
