---
title: Reassessment
about: reference
---

# Reassessment

Reassessment is looking at a result again because something it depends on has changed. The earlier result is kept with its date.

[How investigations develop](../explanations/how-investigations-develop.md) shows where reassessment comes into the work on a deal.

## Rules

- **In the methodology paper.** A result is revisited when an input, an assumption, a definition or a requirement it depends on changes (paper, section 3), and when a source it rests on is contradicted (paper, section 6). Results link to what they depend on, by ID and version where supported. Triggers include new sources, relationships, members and review dates. Affected results are marked for review, and earlier dated results are kept (paper, Annex A.4).
- **Review when.** Every assessment topic has `review_when`: 164 items name a kind of new source, such as `hedge_document` for CAS_FX_001, and 18 an answer to a check.
- **Review required.** A topic has a review required when such a source or answer came in after the latest entry that answers one of its tests, risk signals or mitigation checks.
- **A contradicted source.** When an entry gives way to an entry from another source that answers a check differently, each topic with a test that rests on the first source has a review required, and the line names the entries to read. Sending their answers again clears it.
- **A more precise figure.** A figure that another source only makes more precise, with the same answers, contradicts nothing (CHANGES.md, tool 0.11.0).
- **Outdated evidence.** The flag `evidence_outdated` shows an answer whose youngest entry is older than the stage allows, such as 18 months at concept.
- **Nothing is deleted.** A replaced entry stays, in the state `outdated`, and its answers no longer count. A replaced source stays, in the state `replaced`, and `next_list` lists the entries that still rest on it.
- **In the guide.** The AI assistant reads the new source against the tests and records a changed answer, or sends the entry again saying what it was read against (`skill/aissociate/references/framework.md`).

## Where it is implemented

- `aissociate/assess.py`: `assess_topics` sets the review required; `next_list` lists the entries that still rest on a replaced source.
- `aissociate/store.py`: nothing is deleted; the states `outdated` and `replaced`.
- `review_when` has 182 items in the framework.
- In Cedar Foods, CAS_FX_001 has a review required because an audited annual report came in after its risk signal OBS_FX_008 was answered. F-008 from the annual report replaced F-005 from the teaser and reopens nothing.

## Open points

- What was put forward on it on 1 December 2026, for the owner to confirm, and what was rejected: [a contradicted source reopens what else rests on it](../decisions/a-contradicted-source.md).
- A result does not link to its assumptions, definitions or requirements, nor their versions.
- The tool follows a replaced source, and a source contradicted by an entry that replaced one of its entries. A disputed entry that nothing replaces gives its check the state `conflicting_evidence`; other entries from its source are not listed.
- The trigger is per topic and entity, not per result, and a new relationship or member is no trigger.
- Proposal: list, beside a disputed entry, the other current entries that rest on its source. Try it on one source of Cedar Foods.
- What stays fixed at approval: see [Record and wiki](record-and-wiki.md).

## Sources

- Paper, sections 3 and 6, Annex A.4
- `bankability/FRAMEWORK.md`, section 10
- `aissociate/assess.py`: `assess_topics`, `answered_row`, `next_list`
- `aissociate/store.py`
- `bankability/CHANGES.md`, tool 0.11.0 and version 6.0.0
- `skill/aissociate/references/framework.md`; Cedar Foods, `status`
