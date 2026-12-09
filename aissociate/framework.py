"""The framework a deal uses: the base framework, changed by the institution's adjustments and then by the deal's."""
import re

from . import files
from .files import Refused

ANSWERS = ("yes_no", "number", "choice", "text")
TIERS = ("stated", "supporting", "best")  # weakest first
STRENGTHS = ("not_now", "not_for_this_deal")
STATEMENT_TYPES = {"necessary_condition": "necessary condition", "resilience_assumption": "resilience assumption",
                   "outcome_target": "outcome target"}  # of a testable statement
FLAG = re.compile(r"^(above|below|at most|at least) (-?\d+(?:\.\d+)?)$|^is (not )?(\w+(?: or \w+)*)$")


RENAMED = {  # the names an earlier version used, by what they stood in, and the names that took their place
    "record": {"facts": "recorded_information", "subjects": "entities", "links": "relationships", "said_by": "information_origin"},
    "show": {"claims": "assessments", "facts": "information", "subjects": "entities", "links": "relationships"},
    "framework": {"pillars": "assessment_areas", "subject_kinds": "entity_kinds", "link_types": "relationship_types",
                  "indicators": "assessment_topics"},
    "adjustments": {"layer": "scope"},
    "adjustment": {"indicator": "assessment_topic"},
    "area": {"layer": "analysis_level"},
    "topic": {"pillar": "assessment_area", "claim": "testable_statement", "type": "statement_type", "look_again_when": "review_when"},
    "check": {"disproved_by": "contradicted_by", "tested_by": "follow_up_test_ids", "mitigant": "is_mitigation_check"},
    "leads_to": {"indicator": "assessment_topic_id"},
    "calls_for": {"link": "relationship", "kind": "entity_kind"},
    "part": {"claims": "assessment_topic_ids"},
    "values": {"necessary": "necessary_condition", "robustness": "resilience_assumption", "outcome": "outcome_target",
               "links": "relationships", "link": "relationship", "perimeter": "repayment_scope", "entity": "legal_entity"},
}
VALUED = ("statement_type", "assessment_area", "analysis_level", "asked_of")  # the keys whose values RENAMED["values"] renames
INSIDE = {"assessment_areas": "area", "assessment_topics": "topic", "assessment_topic": "topic", "checks": "check", "check": "check",
          "leads_to": "leads_to", "calls_for": "calls_for", "memo": "memo", "parts": "part", "adjustments": "adjustment", "set": "set"}
EXPECTS = {"yes_no": "true or false", "number": "a number", "choice": "one of the check's options", "text": "text"}


def takes(check):
    """The answer a check takes, as a person reads it: yes/no, a number with its unit, the options, or text."""
    if check["answer"] == "choice":
        return ("any of " if check.get("many") else "one of ") + " | ".join(check.get("options", []))
    if check["answer"] == "number":
        return "number" + (f", {check['unit']}" if check.get("unit") else "")
    return "yes/no" if check["answer"] == "yes_no" else "text"


def fits(check, value):
    """Whether a value is the kind of answer the check asks for."""
    if check["answer"] == "yes_no":
        return isinstance(value, bool)
    if check["answer"] == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if check["answer"] == "choice":
        values = value if isinstance(value, list) else [value]
        return bool(values) and all(option in check.get("options", []) for option in values)
    return isinstance(value, str)


def flag_fits(check):
    """Whether a reference point can be met by the kind of answer the check asks for."""
    rule = FLAG.match(str(check.get("flag_when")))
    if not rule:
        return False
    if rule.group(1):
        return check["answer"] == "number"
    return check["answer"] == "choice" and set(rule.group(4).split(" or ")) <= set(check.get("options", []))


def slots_of(fw):
    return [slot for folder in fw["dataroom"]["folders"] for sub in folder["sub_folders"] for slot in sub["slots"]]


def find(fw, target):
    """The assessment topic, the check or the entry that an ID names, or None. An entry is named as "stage:concept",
    and a part of the memo as "part:financials"."""
    if ":" in target:
        name, _, rid = target.partition(":")
        entries = {"stage": fw["stages"], "slot": slots_of(fw), "kind": fw["source_kinds"], "relationship": fw["relationship_types"],
                   "part": (fw.get("memo") or {}).get("parts", [])}.get(name, [])
        return next((entry for entry in entries if entry["id"] == rid), None)
    for ind in fw["assessment_topics"]:
        if ind["id"] == target:
            return ind
        for check in ind["checks"]:
            if check["id"] == target:
                return check
    return None


def adjust(fw, item, scope):
    """Apply one adjustment to the framework. Returns a problem, or None."""
    do, target = item.get("do"), item.get("target", "")
    if scope == "deal" and not item.get("reason"):
        return f"{do!r} needs a 'reason'"
    if do == "add":
        home = find(fw, item.get("to", "")) if "check" in item else fw
        new = item.get("check") or item.get("assessment_topic")
        fits = isinstance(new, dict) and "id" in new and isinstance((home or {}).get("checks", new.get("checks")), list)
        if not fits or find(fw, new["id"]):
            return "add needs a check with a new ID and the assessment topic it goes 'to', or a whole assessment topic with its checks"
        (home["checks"] if "check" in item else fw["assessment_topics"]).append(dict(new))
        return None
    found = find(fw, target)
    if found is None:
        return f"{target!r} names nothing in the framework"
    home = next((ind for ind in fw["assessment_topics"] if any(found is check for check in ind["checks"])), {})
    locked = next((one["locked"] for one in (found, home, *found.get("checks", [])) if one.get("locked")), None)
    if scope == "deal" and locked and do in ("change", "switch_off"):  # a lock covers an assessment topic and its checks
        return f"{target} is locked by the institution: {locked}"
    if do == "change" and isinstance(item.get("set"), dict):
        found.update(item["set"])
        for key in [key for key, value in item["set"].items() if value is None]:
            del found[key]  # setting a field to null takes it off
    elif do == "switch_off" and item.get("strength") in STRENGTHS and item.get("reason"):
        found["off"] = {key: item.get(key) for key in ("strength", "reason", "by", "date", "rev", "stage")}
    elif do == "switch_on":
        found.pop("off", None)
    elif do == "note" and "question" in found and all(isinstance(item.get(key), str) for key in ("for", "reason")) and item["reason"]:
        found.setdefault("missing", {})[item["for"]] = item["reason"]  # what is missing for one entity, while the check is open
    elif do == "lock" and scope == "institution" and item.get("reason"):
        found["locked"] = item["reason"]
    else:
        return (f"{do!r} on {target}: use add, change (with 'set'), switch_off (with 'strength' {' or '.join(STRENGTHS)} "
                "and a 'reason'), switch_on, note (on a check, with 'for' and a 'reason'), "
                "or lock (the institution's adjustments only, with a 'reason')")
    return None


def renamed(item, where="framework"):
    """A framework, an adjustment or a file of adjustments under the names of this version, whatever names it had: an
    item that has them already comes back the same. `where` says what the item is, which says what its keys mean."""
    if isinstance(item, list):
        return [renamed(one, where) for one in item]
    if not isinstance(item, dict):
        return item
    names = {**RENAMED["topic"], **RENAMED["check"]} if where == "set" else RENAMED.get(where, {})
    new = {}
    for key, value in item.items():
        key = names.get(key, key)
        value = RENAMED["values"].get(value, value) if key in VALUED and isinstance(value, str) else value
        if key == "target" and isinstance(value, str) and value.startswith("link:"):
            value = "relationship:" + value[5:]
        new[key] = renamed(value, INSIDE[key]) if key in INSIDE and where not in ("leads_to", "calls_for") else value
    if where == "area" and new.get("id") == "links":
        new.update(id="relationships", title="Relationships")
    return new


def effective(deal, extra=(), stored=None):
    """The framework as this deal uses it. `extra` holds adjustments that are being tried out. `stored` holds, by its
    path, a file to use in place of the one on disk: `upgrade` reads an earlier folder under the names of this version."""
    stored = stored or {}
    fw = stored.get(files.BASE) or files.read_json(deal, files.BASE)
    if fw is None:
        raise Refused(f"{deal} is not a deal folder: it holds no {files.BASE}" + (
            ". Bring in that file too, or, where an earlier version kept the framework in Internal/standard, that folder, "
            "then run: upgrade <folder>") * (files.read(deal, files.MEMORY) is not None))
    notes, fw["systems"] = [], []
    for scope, path in (("institution", files.INSTITUTION), ("deal", files.DEAL_ADJUSTMENTS)):
        given = stored.get(path) or files.read_json(deal, path, {})
        fw["systems"] += given.get("systems", [])
        fw["memo"] = given.get("memo") or fw.get("memo")  # adjustments may give the parts of their own memo
        for item in given.get("adjustments", []) + (list(extra) if scope == "deal" else []):
            problem = adjust(fw, item, scope)
            if problem:
                notes.append(f"the {scope}'s adjustments: {problem}")
    fw["notes"] = notes + problems(fw)
    return index(fw)


def index(fw):
    """Add the lookups the tool uses. They are computed on every run and never stored."""
    fw["stage_ids"] = [stage["id"] for stage in fw["stages"]]
    fw["stage_titles"] = {stage["id"]: stage["title"] for stage in fw["stages"]}
    fw["relationship_ids"] = {link["id"] for link in fw["relationship_types"]}
    fw["kinds_by_table"] = {"sources": {kind["id"] for kind in fw["source_kinds"]},
                             "entities": {kind["id"] for kind in fw["entity_kinds"]}}
    fw["by_id"] = {ind["id"]: ind for ind in fw["assessment_topics"]}
    fw["checks"] = {}
    for ind in fw["assessment_topics"]:
        for check in ind["checks"]:
            check["assessment_topic_id"] = ind["id"]
            fw["checks"][check["id"]] = check
    return fw


def memo_problems(fw, topics):
    """What is unsound in the index of a memo: a part without an id or a title, and an assessment topic that it names twice
    or that does not exist. A topic has one place in a memo, or none."""
    parts = (fw.get("memo") or {}).get("parts", [])
    placed = [iid for part in parts for iid in part.get("assessment_topic_ids", [])]
    return [f"part {part.get('id')!r} of the memo: needs an id and a title, and draws nothing, risks or decision" for part in parts
            if not (part.get("id") and part.get("title") and part.get("draws") in (None, "risks", "decision"))] + [
        f"the memo names {iid}, which is {'named twice' if iid in topics else 'no assessment topic'}"
        for iid in sorted(set(placed)) if placed.count(iid) > 1 or iid not in topics]


def problems(fw):
    """What is unsound in a framework: an ID used twice, or a reference to something that does not exist."""
    found = []
    stages = {stage["id"] for stage in fw["stages"]}
    kinds = {kind["id"] for kind in fw["source_kinds"]}
    slots = [slot["id"] for slot in slots_of(fw)]
    roles = {link[end] for link in fw["relationship_types"] for end in ("role_from", "role_to") if end in link}
    links = {link["id"] for link in fw["relationship_types"]}
    entity_kinds = {kind["id"] for kind in fw["entity_kinds"]}
    groups = [{"deal"}, roles, entity_kinds, links]
    applicable = set().union(*groups)
    if sum(len(group) for group in groups) != len(applicable):
        found.append("a role, a kind of entity and a type of relationship share a name")
    topics = [ind["id"] for ind in fw["assessment_topics"]]
    checks = [check["id"] for ind in fw["assessment_topics"] for check in ind["checks"]]
    by_id = {check["id"]: check for ind in fw["assessment_topics"] for check in ind["checks"]}
    for name, ids in (("assessment topic", topics), ("check", checks), ("slot", slots),
                      ("kind of source", [kind["id"] for kind in fw["source_kinds"]])):
        found += [f"{name} {rid} appears twice" for rid in sorted(set(ids)) if ids.count(rid) > 1]

    def need(where, ok, message):
        if not ok:
            found.append(f"{where}: {message}")

    def known_checks(where, items):
        for item in items or []:
            named = by_id.get(item.get("check"))
            need(where, named, f"unknown check {item.get('check')!r}")
            need(where, not named or "is" not in item or fits(named, item["is"]),
                 f"{item.get('check')} cannot have the answer {item.get('is')!r}")
            need(where, not named or not item.get("against") or "assumption" in named,
                 f"{item.get('check')} tests no assumption, so no answer can go against it")

    found += memo_problems(fw, topics)
    for kind in fw["source_kinds"]:
        need(kind["id"], kind.get("slot") is None or kind["slot"] in slots, f"unknown slot {kind.get('slot')!r}")
    for link in fw["relationship_types"]:
        need(link["id"], set(link.get("counts_for", [])) <= entity_kinds, "counts_for names an unknown kind of entity")
    for kind in fw["entity_kinds"]:
        need(kind["id"], set(kind.get("asked_only", [])) <= set(topics), "asked_only names an unknown assessment topic")
    for area in fw["assessment_areas"]:
        need(area["id"], area.get("asked_of") in (None, "repayment_scope", "legal_entity"), "asked_of is repayment_scope or legal_entity")
    for ind in fw["assessment_topics"]:
        iid, own = ind["id"], {check["id"] for check in ind["checks"]}
        need(iid, ind.get("title") and ind.get("testable_statement"), "needs a title and a testable statement")
        need(iid, ind.get("statement_type") in (None, *STATEMENT_TYPES) and ind.get("basis") in ((None,) if "statement_type" not in ind else ("observed", "modelled")),
             f"statement_type is {', '.join(STATEMENT_TYPES)}, and comes with a basis: observed or modelled")
        need(iid, "statement_type" not in ind or any("assumption" in check and not (check.get("is_mitigation_check") or "follow_up_test_ids" in check) for check in ind["checks"]),
             "a statement type needs a test of the statement: a check with an assumption that is neither a mitigation check nor a risk signal")
        need(iid, ind.get("assessment_area") in {area["id"] for area in fw["assessment_areas"]}, "unknown assessment area")
        need(iid, ind.get("due_by") in stages, f"unknown stage {ind.get('due_by')!r}")
        need(iid, set(ind.get("applies_to", ["?"])) <= applicable, "applies_to names something unknown")
        for key in ("applies_when", "matters_more_when", "matters_less_when"):
            known_checks(iid, ind.get(key))
        for item in ind.get("review_when", []):
            known_checks(iid, [item] if "check" in item else [])
            need(iid, item.get("new_source") in kinds or "check" in item, "review_when needs a kind of source or a check")
            need(iid, item.get("reason"), "review_when needs a reason")
        for check in ind["checks"]:
            cid = check["id"]
            need(cid, check.get("question") and check.get("answer") in ANSWERS, "needs a question and a known answer type")
            need(cid, check.get("answer") != "choice" or check.get("options"), "a choice needs options")
            need(cid, check.get("due_by", ind.get("due_by")) in stages, f"unknown stage {check.get('due_by')!r}")
            need(cid, set(check.get("applies_to", [])) <= applicable, "applies_to names something unknown")
            need(cid, set(check.get("after", [])) <= set(checks), f"after names an unknown check: {check.get('after')}")
            known_checks(cid, check.get("when"))
            need(cid, set(check.get("look_in", [])) <= set(slots), f"unknown slot in {check.get('look_in')}")
            for tier, names in check.get("evidence", {}).items():
                need(cid, tier in TIERS and set(names) <= kinds, f"evidence {tier!r} has an unknown name")
            decides = ("contradicted_by" in check) != ("flag_when" in check)  # exactly one of the two
            need(cid, decides == ("assumption" in check), "an assumption needs contradicted_by or flag_when, and they need it")
            if "contradicted_by" in check:
                need(cid, check["answer"] == "yes_no" and check["contradicted_by"] in ("yes", "no"),
                     "contradicted_by is yes or no, on a yes/no check")
            if "flag_when" in check:
                need(cid, flag_fits(check), "flag_when does not fit the answer the check asks for")
                need(cid, check.get("why"), "a reference point needs its reason in 'why'")
            need(cid, not check.get("is_mitigation_check") or ("assumption" in check and check.get("when")),
                 "a mitigation check needs an assumption, and a 'when' that says which test it answers")
            if "follow_up_test_ids" in check:  # a risk signal: its adverse answer shows an exposure, and the tests it names settle it
                named = [by_id.get(tid, {}) for tid in check["follow_up_test_ids"]] if isinstance(check["follow_up_test_ids"], list) else []
                need(cid, "assumption" in check and not check.get("is_mitigation_check") and named and all(
                    one.get("id") in own and "assumption" in one and not (one.get("is_mitigation_check") or "follow_up_test_ids" in one) for one in named),
                    "follow_up_test_ids needs an assumption, and names tests of the same topic that are neither mitigation checks nor risk signals")
                bad = {"yes": True, "no": False}.get(check.get("contradicted_by"), "")  # the answer that calls for the test
                need(cid, all(any(cond.get("check") == cid and (cond.get("against") or cond.get("is") is bad) for cond in one.get("when", []))
                              for one in named if one.get("id") in own),
                     "a test it names must open on it: a test that is asked anyway could hide what the risk signal shows")
            for call in check.get("calls_for", []):
                need(cid, call.get("answered") is True or ("is" in call and fits(check, call["is"])),
                     "calls_for names an answer the check cannot have")
                need(cid, (set(call.get("relationship", ["?"])) <= links) != (call.get("entity_kind") in entity_kinds),
                     "calls_for needs known types of relationship, or one kind of entity")
                need(cid, call.get("end", "to") in ("from", "to"), "calls_for: 'end' is from or to")
            for lead in check.get("leads_to", []):
                need(cid, lead.get("assessment_topic_id") in topics, f"leads to unknown assessment topic {lead.get('assessment_topic_id')!r}")
                need(cid, "is" not in lead or fits(check, lead["is"]), f"leads_to names an answer the check cannot have")
    return found
