"""What the record means: who holds which role, where each check stands, and what to do next.

Everything here is worked out from the record and the framework on every run. None of it is stored.
"""
import datetime

from .framework import FLAG, TIERS, slots_of
from .store import DEAL, as_list, live

STATUSES = ("adverse_finding", "conflicting_evidence", "not_yet_tested", "no_adverse_findings_so_far", "supported_by_available_evidence")  # worst first
AWAITING = ("awaiting_applicability", "awaiting_entity")  # the states of a check that cannot be answered yet
SET_ASIDE = ("excluded", "closed_by_decision", "not_applicable")  # the states of a check that is not asked here
MAIN = {"borrower", "repayment_source", "guarantor", "sponsor", "financed_project"}  # the roles at the centre of a deal


def holds_still(link, memory):
    """Whether a relationship is still part of the structure: neither it nor an entity at its ends has ended."""
    ends = (memory["entities"][link["from"]], memory["entities"][link["to"]])
    return link["state"] != "ended" and not any(end.get("state") == "ended" for end in ends)


def counts(link, memory, fw):
    """Whether a relationship gives its role and is asked its checks: it still holds, and it points at a kind it counts for."""
    allowed = next(kind for kind in fw["relationship_types"] if kind["id"] == link["type"]).get("counts_for")
    return holds_still(link, memory) and (allowed is None or memory["entities"][link["to"]]["kind"] in allowed)


def roles(memory, fw):
    """The roles each entity holds. A role is the end of a relationship that counts."""
    kinds = {kind["id"]: kind for kind in fw["relationship_types"]}
    held = {}
    for link in memory["relationships"].values():
        if counts(link, memory, fw):
            for end, role in (("from", "role_from"), ("to", "role_to")):
                if role in kinds[link["type"]]:
                    held.setdefault(link[end], set()).add(kinds[link["type"]][role])
    return held


def central(sid, memory, held):
    """Whether an entity is at the centre of the deal: the loan under review, or the holder of a main role."""
    return memory["entities"][sid]["kind"] == "facility" or bool(held.get(sid, set()) & MAIN)


def targets(ind, check, memory, fw, held):
    """Whom or what a check is asked about: the deal, holders of a role, entities of a kind, or relationships of a type.

    The business and its money are examined once, on the repayment scope: a member of a group that is asked the same check
    is not asked. A group is no legal entity: what is asked of one is asked of each of its members in its place. A kind
    of entity may be asked only some assessment topics.
    """
    names = check.get("applies_to", ind["applies_to"])
    kind_of = {sid: subject["kind"] for sid, subject in live(memory).items()}
    only = {kind["id"]: kind["asked_only"] for kind in fw["entity_kinds"] if "asked_only" in kind}
    asked_of = next((pillar.get("asked_of") for pillar in fw["assessment_areas"] if pillar["id"] == ind["assessment_area"]), None)
    holders = {sid for sid in kind_of if held.get(sid, set()) & set(names)}
    members = {link["from"] for link in memory["relationships"].values()
               if link["type"] == "member_of" and link["state"] != "ended" and link["to"] in holders}
    if asked_of == "repayment_scope":
        holders -= members
    elif asked_of == "legal_entity":
        holders = {sid for sid in holders | members & set(kind_of) if kind_of[sid] != "group"}
    parts = {link["from"] for link in memory["relationships"].values() if link["type"] == "part_of" and link["state"] != "ended"
             and kind_of.get(link["from"]) == kind_of.get(link["to"]) == "asset"}  # examined with the asset it is part of
    found = [DEAL] if "deal" in names else []
    found += [sid for sid, kind in kind_of.items()
              if (kind in names or sid in holders) and ind["id"] in only.get(kind, [ind["id"]]) and sid not in parts]
    return found + [lid for lid, link in memory["relationships"].items() if link["type"] in names and counts(link, memory, fw)]


def whom(answer, fact, fw):
    """Whom or what an answer is for: the entity its entry is about, unless it says otherwise or the check is asked
    about the deal only."""
    check = fw["checks"].get(answer["check"], {})
    asked_about = check.get("applies_to") or fw["by_id"].get(check.get("assessment_topic_id"), {}).get("applies_to")
    return answer.get("for") or (DEAL if asked_about == ["deal"] else fact["about"])


def answers(memory, fw):
    """The entries that answer each check, by check and by whom or what the answer is for. Where the entries are of different
    dates, the latest answers, also for a condition on that check: a balance at a later date does not contest an earlier one.
    An entry without a date of its own is as of the date of its source."""
    found = {}
    for fid, fact in memory["recorded_information"].items():
        if fact["state"] != "outdated":
            for answer in fact.get("answers", []):
                found.setdefault((answer["check"], whom(answer, fact, fw)), []).append((fid, answer["value"]))
    for key, given in found.items():
        dated = {fid: str(memory["recorded_information"][fid].get("as_of") or memory["sources"][memory["recorded_information"][fid]["source"]].get("date") or "")
                 for fid, _ in given}
        found[key] = [(fid, value) for fid, value in given if dated[fid] == max(dated.values())]
    return found


def holds(condition, target, found, fw):
    """Whether a condition on an answer holds. None while the answer is not there."""
    given = found.get((condition["check"], target)) or found.get((condition["check"], DEAL)) or []
    if not given:
        return None
    if condition.get("answered"):
        return True
    if condition.get("against"):
        return any(against(fw["checks"][condition["check"]], value) for _, value in given)
    return any(value == condition["is"] or (isinstance(value, list) and condition["is"] in value) for _, value in given)


def against(check, value):
    """Whether an answer goes against the assumption a check tests."""
    if "contradicted_by" in check:
        return isinstance(value, bool) and value == (check["contradicted_by"] == "yes")
    return "flag_when" in check and bool(meets(check["flag_when"], value))


def differs(check, one, other):
    """Whether two answers to a check say different things. For a test: one goes against its assumption and the other does
    not. For a yes/no or a choice: the values differ. A figure or a text that is only made more precise differs in nothing."""
    if "assumption" in check:
        return against(check, one) != against(check, other)
    return check["answer"] in ("yes_no", "choice") and options(one) != options(other)


def options(value):
    """An answer as it is compared: the options of a choice that takes several, in any order."""
    return sorted(value, key=str) if isinstance(value, list) else value


def meets(rule, value):
    """Whether an answer meets a reference point such as "above 20" or "is not none"."""
    limit = FLAG.match(rule)
    if limit.group(1):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            return None
        number = float(limit.group(2))
        return {"above": value > number, "below": value < number,
                "at most": value <= number, "at least": value >= number}[limit.group(1)]
    named = limit.group(4).split(" or ")
    same = any(option in named for option in (value if isinstance(value, list) else [value]))
    return not same if limit.group(3) else same


def months_since(date, today):
    """Whole months from a date written as 2026, 2026-06 or 2026-06-30. None if it cannot be read."""
    try:
        parts = [int(part) for part in str(date)[:10].split("-")]
    except ValueError:
        return None
    year, month = parts[0], parts[1] if len(parts) > 1 else 12
    return (today.year - year) * 12 + today.month - month


def answered_row(row, check, given, memory, fw, today):
    """Fill in what an answer rests on: its value, the strength of the evidence, its age and what it means."""
    facts = [memory["recorded_information"][fid] for fid, _ in given]
    values = [value for _, value in given]
    row.update(information_ids=[fid for fid, _ in given], value=values[0])
    if any(fact["state"] == "disputed" for fact in facts) or any(options(value) != options(values[0]) for value in values):
        row["state"] = "conflicting_evidence"
        return
    row["state"] = "answered"
    stage = next(stage for stage in fw["stages"] if stage["id"] == memory["deal"]["stage"])
    kinds = {memory["sources"][fact["source"]]["kind"] for fact in facts}
    tiers = [tier for tier in TIERS if kinds & set(check.get("evidence", {}).get(tier, []))]
    if tiers[-1:] == ["best"] and all(fact.get("information_origin") == "inference" for fact in facts):
        tiers[-1] = "supporting"  # what was concluded or worked out from a document is never the best evidence
    row["evidence"] = tiers[-1] if tiers else "unlisted"
    if "assumption" in check:
        row["against"] = against(check, values[0])
        client = all(fact.get("information_origin") == "client" for fact in facts)
        if (client or tiers[-1:] == ["stated"]) and not row["against"]:  # a favourable answer that rests only on what was reported
            row["reported_only"] = "client_statement" if client else "stated_evidence"
    weak = "evidence" in check and TIERS.index(tiers[-1] if tiers else TIERS[0]) < TIERS.index(stage["ideal_evidence"])
    if weak and not row.get("against"):  # an adverse answer is believed whatever it rests on
        row["flags"].append("limited_evidence")
    ages = [months_since(fact.get("as_of") or memory["sources"][fact["source"]].get("date"), today) for fact in facts]
    ages = [age for age in ages if age is not None]
    if ages and min(ages) > stage["ideal_max_age_months"]:
        row["flags"].append("evidence_outdated")


def assess(memory, fw, today=None):
    """One row per check and per entity it is asked about, with its state."""
    today = today or datetime.date.today()
    held, found = roles(memory, fw), answers(memory, fw)
    rows, states = [], {}
    actions = {(cid, decision.get("about", DEAL)): did for did, decision in memory["decisions"].items()
               for cid in decision.get("covers", [])}
    agreed = {did for did, decision in memory["decisions"].items() if decision.get("owner") or decision.get("due")}  # actions

    def parked(off, check, target):
        """A "not now" lasts until the stage changes or a check it follows gets a new answer."""
        if off["strength"] == "not_for_this_deal":
            return True
        if off.get("stage") != memory["deal"]["stage"]:
            return False
        earlier = check.get("after", []) + [cond["check"] for cond in check.get("when", [])]
        return not any(memory["recorded_information"][fid]["rev"] > (off.get("rev") or 0)
                       for cid in earlier for fid, _ in found.get((cid, target), []))

    def decided(cond, check, target):
        """Whether a condition is met. A condition on a check of the same assessment topic that is not asked there, or that
        is itself not applicable there, is not met."""
        same_topic = fw["checks"][cond["check"]]["assessment_topic_id"] == check["assessment_topic_id"]
        if same_topic and not {(cond["check"], target), (cond["check"], DEAL)} & pairs:
            return False
        result = holds(cond, target, found, fw)
        if result is None and same_topic and state(cond["check"], target) == "not_applicable":
            return False
        return result

    def state(cid, target):
        if (cid, target) in states:
            return states[cid, target]["state"]
        check = fw["checks"][cid]
        ind = fw["by_id"][check["assessment_topic_id"]]
        row = {"check": cid, "assessment_topic_id": ind["id"], "for": target, "state": "open", "flags": [],
               "due_by": check.get("due_by", ind["due_by"])}
        states[cid, target] = row
        off = check.get("off") or ind.get("off")
        given = found.get((cid, target))
        unnamed = target in memory["entities"] and not memory["entities"][target].get("name")  # a seat nobody holds yet
        after = check.get("after", [])
        conds = [decided(cond, check, target) for cond in check.get("when", [])]
        applies = [holds(cond, target, found, fw) for cond in ind.get("applies_when", [])]
        own, wide = actions.get((cid, target)), actions.get((cid, DEAL))
        settles = own and own not in agreed and not (check.get("locked") or ind.get("locked"))  # for this entity only
        action = own if own in agreed or settles else wide if wide in agreed else None  # an agreed action can cover them all
        if action:
            row["action"] = action  # a decision that covers this check: an agreed action, or the reason nothing is needed
        follows_dead_end = any(state(dep, target) == "not_applicable" for dep in after
                               if fw["checks"][dep]["assessment_topic_id"] == ind["id"])
        dead = (conds and all(cond is False for cond in conds)) or follows_dead_end  # none of its conditions can hold
        if off and parked(off, check, target):
            row.update(state="excluded" if off["strength"] == "not_for_this_deal" else "deferred", reason=off["reason"])
        elif given:
            answered_row(row, check, given, memory, fw, today)
            if dead:
                row["not_applicable"] = True  # an answer to a check that is not applicable here: `add` says so
        elif dead:
            row["state"] = "not_applicable"
        elif settles:
            row["state"] = "closed_by_decision"  # settled for this entity by the decision that row["action"] names
        elif (any(not (found.get((dep, target)) or found.get((dep, DEAL))) for dep in after) or unnamed
              or (conds and True not in conds) or (applies and True not in applies)):
            row["state"] = "awaiting_entity" if unnamed else "awaiting_applicability"  # the seat to be filled, or an earlier answer
            earlier = after + [cond["check"] for cond in check.get("when", []) + ind.get("applies_when", [])]
            row["waits_for"] = [dep for dep in dict.fromkeys(earlier) if not (found.get((dep, target)) or found.get((dep, DEAL)))]
        if row["state"] == "open" and target in check.get("missing", {}):
            row["missing"] = check["missing"][target]  # a note on what is missing: it answers nothing, and goes with the answer
        return row["state"]

    asked = [(ind, check["id"], target) for ind in fw["assessment_topics"] for check in ind["checks"]
             for target in targets(ind, check, memory, fw, held)]
    pairs = {(cid, target) for _, cid, target in asked}  # every check with whom or what it is asked about
    for ind, cid, target in asked:
        applies = [holds(cond, target, found, fw) for cond in ind.get("applies_when", [])]
        if applies and all(cond is False for cond in applies):
            continue  # discovery has shown that the assessment topic does not apply here
        state(cid, target)
        rows.append(states[cid, target])
    return rows


def tally(rows):
    """How many checks are in each state."""
    counts = {}
    for row in rows:
        counts[row["state"]] = counts.get(row["state"], 0) + 1
    return counts


def assess_topics(rows, memory, fw):
    """The assessment status of each topic, for each entity or relationship it is asked about. Tests count. A question
    counts only when two entries answer it differently: the evidence on the topic is then conflicting."""
    found, given, rests = {}, answers(memory, fw), {}
    by_key = {(row["check"], row["for"]): row for row in rows}
    for row in rows:
        check = fw["checks"][row["check"]]
        test = "assumption" in check
        if row["state"] in SET_ASIDE or not (test or row["state"] == "conflicting_evidence"):
            continue
        topic = found.setdefault((row["assessment_topic_id"], row["for"]), {
            "assessment_topic_id": row["assessment_topic_id"], "for": row["for"], "asked": 0, "tests": 0, "reported_only": 0, "to_strengthen": 0,
            "against": [], "risk_signals": [], "conflicting": [], "mitigation_checks": {}, "actions": [], "review_required": [], "seen": 0})
        answered = row["state"] == "answered"
        topic["seen"] = max([topic["seen"], *(memory["recorded_information"][fid]["rev"] for fid in row.get("information_ids", []))])
        rests.setdefault((row["assessment_topic_id"], row["for"]), []).extend(row.get("information_ids", []))
        if row.get("action") and row["action"] not in topic["actions"]:
            topic["actions"].append(row["action"])
        topic["asked"] += test and not check.get("is_mitigation_check")  # every test of the statement, also one not yet answerable
        named = [by_key.get((tid, row["for"]), {}) for tid in as_list(check.get("follow_up_test_ids"))]  # the tests a risk signal
        named = [one for one in named if one.get("state") in ("open", *AWAITING, "answered", "conflicting_evidence", "deferred")]  # names, where asked
        if check.get("is_mitigation_check"):
            if answered or row["state"] == "open":
                topic["mitigation_checks"][row["check"]] = ("fails" if row["against"] else "holds") if answered else "not known"
        elif row["state"] == "conflicting_evidence":
            topic["conflicting"].append(row["check"])
        elif answered and row["against"] and named:  # a risk signal: it shows an exposure, and the tests it names settle it
            settled = any(one["state"] == "answered" and not one.get("reported_only") for one in named)
            topic["tests"] += settled  # once settled it is answered like any test, and holds the statement back no longer
            topic["risk_signals"] += [] if settled else [row["check"]]
        elif answered and row["against"]:
            topic["against"].append(row["check"])
        elif answered:
            topic["tests"] += 1
            topic["reported_only"] += bool(row.get("reported_only"))
            listed = "evidence" not in check or row["evidence"] in TIERS[1:]  # what the check lists as supporting or best
            topic["to_strengthen"] += not row.get("reported_only") and (bool(row["flags"]) or not listed)
    contradicted = {}  # a source one of whose entries gave way to an entry from another source that answers a check differently
    for fid, old in memory["recorded_information"].items():
        new = memory["recorded_information"].get(old.get("replaced_by") or "", {})
        said, told = ({(answer["check"], whom(answer, fact, fw)): answer["value"] for answer in fact.get("answers", [])}
                      for fact in (old, new))
        if new.get("source", old["source"]) != old["source"] and any(
                key in said and key[0] in fw["checks"] and differs(fw["checks"][key[0]], said[key], value) for key, value in told.items()):
            what = f"{fid} from {old['source']} was contradicted by {old['replaced_by']} from {new['source']}"
            contradicted[old["source"]] = max(contradicted.get(old["source"], (0, "")), (new["rev"], what))  # the latest one counts
    for key, topic in found.items():
        for sid, (rev, what) in contradicted.items():  # what else rests on that source, and was not read again since
            again = [fid for fid in dict.fromkeys(rests[key]) if memory["recorded_information"][fid]["source"] == sid and memory["recorded_information"][fid]["rev"] < rev]
            if again:
                topic["review_required"].append(f"{what}. Read again what else rests on {sid}: {', '.join(again)}")
        done = topic["tests"] == topic["asked"] and not (topic["reported_only"] or topic["to_strengthen"])  # no work is left
        topic["assessment_status"] = (
            "adverse_finding" if topic["against"] else "conflicting_evidence" if topic["conflicting"] else "not_yet_tested"
            if topic["tests"] <= topic["reported_only"] else "supported_by_available_evidence" if done else "no_adverse_findings_so_far")
        for item in fw["by_id"][topic["assessment_topic_id"]].get("review_when", []) if topic["seen"] else []:
            if "new_source" in item:
                later = any(source["kind"] == item["new_source"] and source["rev"] > topic["seen"]
                            and (not source.get("about") or {topic["for"], DEAL} & set(as_list(source["about"])))
                            for source in memory["sources"].values())
            else:
                facts = given.get((item["check"], topic["for"])) or given.get((item["check"], DEAL)) or []
                later = any(memory["recorded_information"][fid]["rev"] > topic["seen"] and value == item.get("is", value)
                            for fid, value in facts)
            if later:
                topic["review_required"].append(item["reason"])
    return [topic for topic in found.values() if topic["asked"] or topic["conflicting"]]  # with every test off, no status


def stray(memory, fw, rows, facts=None):
    """Answers, in all entries or in the ones named, to a check that is not asked about that entity or relationship, or is
    not applicable there. An answer for one party to a check about the deal is discovery for that party, and is left alone.
    And decisions, in all or in the ones named, that cover a check for an entity it is not asked of: they settle nothing."""
    by_key = {(row["check"], row["for"]): row for row in rows}
    ended = set(memory["entities"]) - set(live(memory))  # what was answered about something that has ended is history
    ended |= {lid for lid, link in memory["relationships"].items() if not holds_still(link, memory)}
    found = []
    for fid in memory["recorded_information"] if facts is None else facts:
        fact = memory["recorded_information"].get(fid, {})
        for answer in fact.get("answers", []) if fact.get("state") != "outdated" else []:
            about = whom(answer, fact, fw)
            if about in ended:
                continue
            row = by_key.get((answer["check"], about), {} if (answer["check"], DEAL) in by_key else None)
            if row is None or row.get("not_applicable"):
                found.append(f"{fid} answers {answer['check']} for {about}, " + (
                    "where that check is not applicable" if row else "which is not asked that check"
                    if answer["check"] in fw["checks"] else "and the framework has no such check any more"))
    for did in memory["decisions"] if facts is None else facts:
        decision = memory["decisions"].get(did, {})
        about = decision.get("about", DEAL)
        wide = about == DEAL and (decision.get("owner") or decision.get("due"))  # an agreed action for the deal covers them all
        for cid in decision.get("covers", []) if about not in ended else []:
            asked = sorted({row["for"] for row in rows if row["check"] == cid})
            if (cid, about) not in by_key and not (wide and asked):
                found.append(f"{did} covers {cid} for {about}, which is not asked that check"
                             + (f": it is asked of {', '.join(asked)}" if asked else ""))
    return found


def view(found, fw):
    """For each assessment area: how many topics have each status. A topic about several entities counts once, at its worst."""
    worst = {}
    for topic in found:
        tid = topic["assessment_topic_id"]
        worst[tid] = min(worst.get(tid, 9), STATUSES.index(topic["assessment_status"]))
    counts = {area["id"]: [0] * len(STATUSES) for area in fw["assessment_areas"]}
    for tid, place in worst.items():
        counts[fw["by_id"][tid]["assessment_area"]][place] += 1
    return counts


def called_for(rows, memory, fw):
    """Answers that call for a relationship or an entity which the structure does not hold yet."""
    found = []
    for row in rows:
        asked = row["state"] == "answered" and "action" not in row  # a decision can say why nothing is needed
        for call in fw["checks"][row["check"]].get("calls_for", []) if asked else []:
            value = row["value"]
            if not (call.get("answered") or value == call.get("is") or (isinstance(value, list) and call.get("is") in value)):
                continue
            link = memory["relationships"].get(row["for"])
            ends = {link["from"], link["to"]} if link else {row["for"]} | {  # what a member of a group has, the group has
                member["from"] for member in memory["relationships"].values() if member["type"] == "member_of" and member["to"] == row["for"]
                and holds_still(member, memory)}
            sides = [call["end"]] if "end" in call and not link else ["from", "to"]  # the end the entity must be
            kinds = {sid: subject["kind"] for sid, subject in live(memory).items()}
            there = (call["entity_kind"] in kinds.values() if "entity_kind" in call
                     else any(other["type"] in call["relationship"] and holds_still(other, memory)  # also one that gives no role
                              and (row["for"] == DEAL or ends & {other[side] for side in sides}
                                   or ("end" not in call and kinds.get(other["to"]) == "facility"))  # support for the loan
                              for other in memory["relationships"].values()))
            if not there:
                wanted = f"a {call['entity_kind']}" if "entity_kind" in call else "a relationship of type " + " or ".join(call["relationship"])
                found.append({"check": row["check"], "for": row["for"], "wanted": wanted})
    return found


def next_list(memory, fw, rows, in_folder=(), scope=None):
    """Every candidate for what to do or collect next. The assistant chooses what to show.

    `in_folder` names the data-room slots that hold a document according to the manifest. `scope` holds the IDs
    to keep to, when only one entity or relationship is looked at. The rows are then already those of the scope.
    """
    def kept(table):
        return [(rid, entry) for rid, entry in memory[table].items() if scope is None or rid in scope
                or (table not in ("entities", "relationships") and entry.get("about", DEAL) in scope)]

    order = {stage: place for place, stage in enumerate(fw["stage_ids"])}
    unlocks = {}
    for check in fw["checks"].values():
        opens = [cond["check"] for cond in check.get("when", []) + fw["by_id"][check["assessment_topic_id"]].get("applies_when", [])]
        for earlier in set(check.get("after", []) + opens):
            unlocks[earlier] = unlocks.get(earlier, 0) + 1
    work = [dict(row, unlocks=unlocks.get(row["check"], 0) if row["state"] == "open" else 0) for row in rows
            if (row["state"] in ("open", "conflicting_evidence") and "action" not in row) or (row["state"] == "answered" and row["flags"])]
    held = roles(memory, fw)

    def near(rid):
        """How close to the loan: the deal, the loan and the holders of a main role, their relationships, the other
        entities, and the relationships among those."""
        if rid in memory["relationships"]:
            return 1 + min(near(memory["relationships"][rid][end]) for end in ("from", "to"))
        return 0 if rid == DEAL else 1 if central(rid, memory, held) else 3

    work.sort(key=lambda row: (not fw["checks"][row["check"]].get("matters"), order[row["due_by"]], near(row["for"]), -row["unlocks"]))

    slot_of = {kind["id"]: kind.get("slot") for kind in fw["source_kinds"]}
    filed = {slot_of.get(source["kind"]) for source in memory["sources"].values() if source["state"] == "current"} | set(in_folder)
    wanted = {}
    for row in work:
        for slot in fw["checks"][row["check"]].get("look_in", []):
            wanted[slot] = wanted.get(slot, 0) + 1
    documents = []
    for slot in slots_of(fw):
        if slot["id"] not in filed and (slot["expected"] == "always" or slot["id"] in wanted):
            why = "always expected" if slot["expected"] == "always" else ""
            if slot["id"] in wanted:
                why = (why + ", " if why else "") + f"open checks that look here: {wanted[slot['id']]}"
            documents.append({"slot": slot["id"], "title": slot["title"], "why": why})

    filled = {field for fact in memory["recorded_information"].values() if fact["state"] == "current" for field in fact.get("fills", [])}
    return {
        "stray": stray(memory, fw, rows) if scope is None else [],
        "structure": [f"{sid}: {subject['kind']} not yet named. {subject.get('note', '')}".strip()
                      for sid, subject in kept("entities") if not subject.get("name") and subject.get("state") != "ended"]
                     + [f"{lid}: {link['from']} {link['type']} {link['to']} is proposed, not confirmed"
                        for lid, link in kept("relationships") if link["state"] == "proposed" and holds_still(link, memory)]
                     + [(memory["entities"].get(call["for"], {}).get("short") or memory["entities"].get(call["for"], {}).get("name")
                         or call["for"].replace(DEAL, "The opportunity"))
                        + f": the answer to {call['check']} calls for {call['wanted']}, and there is none"
                        for call in called_for(rows, memory, fw)],
        "actions": [f"{did}: {decision['decision']} (owner: {decision.get('owner', 'not named')}; due: "
                    f"{decision.get('due', 'no date')}; covers {', '.join(decision['covers'])})"
                    for did, decision in kept("decisions")  # without an owner or a date it is settled, not an action
                    if decision.get("covers") and (decision.get("owner") or decision.get("due"))],
        "documents": documents,
        "checks": work,
        "questions": [dict(question, id=qid) for qid, question in kept("questions") if question["state"] == "open"],
        "replaced": [f"{fid} rests on {fact['source']}, which was replaced by {memory['sources'][fact['source']].get('replaced_by')}"
                     for fid, fact in kept("recorded_information")
                     if fact["state"] == "current" and memory["sources"][fact["source"]]["state"] == "replaced"],
        "fields": [f"{system['id']}: {field['id']} {field.get('label', '')} ({field.get('gate', 'no gate')})"
                   for system in fw["systems"] for field in system.get("fields", []) if field["id"] not in filled],
    }


def sheet(memory, fw):
    """For each of the institution's systems: every field with its value and where the value comes from."""
    lines = []
    for system in fw["systems"]:
        lines.append(f"## {system.get('title', system['id'])}")
        lines += ["", "| Field | Gate | Value | As of | Entry | Source |", "|---|---|---|---|---|---|"]
        for field in system.get("fields", []):
            facts = [(fid, fact) for fid, fact in memory["recorded_information"].items()
                     if fact["state"] == "current" and field["id"] in fact.get("fills", [])]
            if not facts:
                lines.append(f"| {field.get('label', field['id'])} | {field.get('gate', '')} | **missing** | | | |")
            for fid, fact in facts:
                value = f"{fact['value']} {fact.get('unit', '')}".strip() if "value" in fact else fact["statement"]
                lines.append(f"| {field.get('label', field['id'])} | {field.get('gate', '')} | {value} | "
                             f"{fact.get('as_of', '')} | {fid} | {fact['source']} |")
        lines.append("")
    return lines
