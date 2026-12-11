---
title: Index and mapping
about: reference
---

# Index and mapping

An index is a way into the record from where a reader starts, and not another assessment. A mapping to an outside framework or template is an index too. Several indexes can point at the same assessment topics, checks and evidence. [Adapting the framework to an institution](../explanations/adapting-the-framework.md) explains this with an example.

## Rules

- **In the methodology paper.** Annex A.4 proposes indexes by objective, entity, condition and risk driver, [risk family](risk-families.md), evidence and DFI memo, each for a different reader (paper, section 5 and Annex A.4). Neither an index nor the [roadmap](roadmap.md) activates or closes a check (paper, section 5 and Annex A.4). An index and a mapping need a version of their own, and an outside framework or template is tied to a specific version. A mapping links to testable statements and tests (the paper's "claims and tests"), not only to questions of discovery, and does not establish compliance (paper, Annex A.4). The IFC Performance Standards can serve as a reference index: worked Example B gives evidence relevant to PS2 on worker safety without establishing compliance with PS2 as a whole. An applicable [requirement](requirement.md) can activate checks. Membership of an index cannot (paper, Annex B).
- **Two indexes.** `bankability/indexes/` holds two indexes.
- **The data room.** `dataroom.yaml` is the data room: see [Data room](data-room.md). It has no version field, and changes with the framework, whose version is in `bankability/framework.yaml`. No check depends on the data room to apply: `look_in` names slots where an answer is usually found, and the tool uses it to list documents that are not in the folder.
- **The memo.** `memo.yaml`, new in version 5.1.0, maps every assessment topic to one of seven parts of a credit memo, in `assessment_topic_ids`, and has two more parts that draw together the risks and the decision. It carries a version of its own, 2.0.0 since version 6.0.0 renamed its field.
- **One place in the memo.** The build refuses a topic that no part names, and the tool's own check of a framework refuses a topic named twice.
- **Showing a deal.** `show <deal> memo` prints a deal by these parts, and, where the institution has no template, the guide takes them as the outline of a draft: see [the memo index shows a deal by the parts of a memo](../decisions/the-memo-index-is-the-outline-of-a-draft.md). An institution gives its own parts in its adjustments.
- **What does not exist.** No index by objective, risk driver or risk family exists, and no mapping to an outside framework.
- **Assessment areas.** The nine [assessment areas](assessment-area.md) order the framework and also decide who is asked, so they are more than an index.

## Where it is implemented

- `bankability/indexes/dataroom.yaml`, `bankability/indexes/memo.yaml`, `bankability/framework.yaml` (the version of the framework).
- `aissociate/assess.py`: `next_list`, which uses `look_in` to list the documents that are not in the folder.
- `aissociate/__main__.py`: `show_memo`, which prints a deal by the parts of the memo.
- `aissociate/framework.py`: `memo_problems`, which reports a topic that the memo names twice.

## Open points

- Where indexes and mappings are kept: [an index and a mapping are the same kind of thing, in one folder](../decisions/indexes-and-mappings-in-one-folder.md).
- Whether the assessment areas become one index among others: [The stages and the pillars stay with the DDQ](../decisions/stages-and-pillars-stay-with-the-ddq.md).
- The data room has no version apart from the framework's, unlike what the paper asks of an index.
- The memo index is tied to no version of the framework by a field of its own: the build ties them, because it refuses a topic that the index leaves out or names twice.
- A part's `holds` is both a description and an instruction to whoever drafts it. Whether an index should carry instructions is for the owner.

## Sources

- Paper, section 5, Annex A.4 and Annex B
- `bankability/indexes/dataroom.yaml`, `bankability/indexes/memo.yaml`, `bankability/framework.yaml`
- `aissociate/assess.py` (`next_list`), `aissociate/__main__.py` (`show_memo`), `aissociate/framework.py` (`memo_problems`)
- `bankability/CHANGES.md`, versions 5.1.0 and 6.0.0
- [What a trial on a listed company taught](../research/a-trial-on-a-listed-company.md)
