---
title: Index and mapping
about: concept
---

# Index and mapping

## What it is

An index is a way into the record from where a reader starts, and not another assessment. A mapping to an outside framework or template is an index too. Several indexes can point at the same claims, checks and evidence.

## What we know

**In the paper.** Annex A.4 proposes indexes by objective, subject, condition and driver, [risk family](risk-families.md), evidence and DFI memo, each for a different reader (paper, section 5 and Annex A.4). Neither an index nor the [roadmap](roadmap.md) activates or closes a check (paper, section 5 and Annex A.4). An index and a mapping need a version of their own, and an outside framework or template is tied to a specific version. A mapping links to claims and tests, not only to questions of discovery, and does not establish compliance (paper, Annex A.4). The IFC Performance Standards can serve as a reference index: worked Example B gives evidence relevant to PS2 on worker safety without establishing compliance with PS2 as a whole. An applicable [requirement](requirement.md) can activate checks. Membership of an index cannot (paper, Annex B).

**In the list and the tool today.** `bankability/indexes/` holds one index, `dataroom.yaml`: see [Data room](data-room.md). It has no version field. It changes with the list, whose version is in `bankability/standard.yaml` (5.0.0). No check depends on the data room to apply: `look_in` names slots where an answer is usually found, and the tool uses it to list documents that are not in the folder (`next_list` in `aissociate/assess.py`). No index by objective, driver, risk family or memo exists, and no mapping. The nine [pillars](pillar.md) order the list and also decide who is asked, so they are more than an index.

## Assumptions and open points

- Where indexes and mappings are kept: [an index and a mapping are the same kind of thing, in one folder](../decisions/indexes-and-mappings-in-one-folder.md).
- Whether the pillars become one index among others: [the stages and the pillars stay with the DDQ](../decisions/stages-and-pillars-stay-with-the-ddq.md).
- The data room has no version apart from the list's, unlike what the paper asks of an index.
- Proposal: a first mapping, from the claims to the parts of the DFI memo in Annex A.4, with its own version, tried on the Cedar Foods example.

## Sources

- Paper, section 5, Annex A.4 and Annex B
- `bankability/indexes/dataroom.yaml`, `bankability/standard.yaml`
- `aissociate/assess.py` (`next_list`)
