---
title: Index and mapping
about: concept
---

# Index and mapping

## What it is

An index is a way into the record from where a reader starts, and not another assessment. A mapping to an outside framework or template is an index too. Several indexes can point at the same claims, checks and evidence.

## What we know

**In the paper.** Annex A.4 proposes indexes by objective, subject, condition and driver, [risk family](risk-families.md), evidence and DFI memo, each for a different reader (paper, section 5 and Annex A.4). Neither an index nor the [roadmap](roadmap.md) activates or closes a check (paper, section 5 and Annex A.4). An index and a mapping need a version of their own, and an outside framework or template is tied to a specific version. A mapping links to claims and tests, not only to questions of discovery, and does not establish compliance (paper, Annex A.4). The IFC Performance Standards can serve as a reference index: worked Example B gives evidence relevant to PS2 on worker safety without establishing compliance with PS2 as a whole. An applicable [requirement](requirement.md) can activate checks. Membership of an index cannot (paper, Annex B).

**In the list and the tool today.** `bankability/indexes/` holds two indexes. `dataroom.yaml` is the data room: see [Data room](data-room.md). It has no version field, and changes with the list, whose version is in `bankability/standard.yaml`. No check depends on the data room to apply: `look_in` names slots where an answer is usually found, and the tool uses it to list documents that are not in the folder (`next_list` in `aissociate/assess.py`). `memo.yaml`, new in standard 5.1.0, maps every claim to one of seven parts of a credit memo, and has two more parts that draw together the risks and the decision. It carries a version of its own, 1.0.0. The build refuses a claim that no part names, and the tool's own check of a standard refuses a claim named twice. `show <deal> memo` prints a deal by these parts (`show_memo` in `aissociate/__main__.py`), and, where the institution has no template, the guide takes them as the outline of a draft: see [the memo index shows a deal by the parts of a memo](../decisions/the-memo-index-is-the-outline-of-a-draft.md). An institution gives its own parts in its layer. No index by objective, driver or risk family exists, and no mapping to an outside framework. The nine [pillars](assessment-area.md) order the list and also decide who is asked, so they are more than an index.

## Assumptions and open points

- Where indexes and mappings are kept: [an index and a mapping are the same kind of thing, in one folder](../decisions/indexes-and-mappings-in-one-folder.md).
- Whether the pillars become one index among others: [the stages and the pillars stay with the DDQ](../decisions/stages-and-pillars-stay-with-the-ddq.md).
- The data room has no version apart from the list's, unlike what the paper asks of an index.
- The memo index is tied to no version of the list by a field of its own: the build ties them, because it refuses a claim that the index leaves out or names twice.
- A part's `holds` is both a description and an instruction to whoever drafts it. Whether an index should carry instructions is for the owner.

## Sources

- Paper, section 5, Annex A.4 and Annex B
- `bankability/indexes/dataroom.yaml`, `bankability/indexes/memo.yaml`, `bankability/standard.yaml`
- `aissociate/assess.py` (`next_list`), `aissociate/__main__.py` (`show_memo`), `aissociate/standard.py` (`memo_problems`)
- [What a trial on a listed company taught](../research/a-trial-on-a-listed-company.md)
