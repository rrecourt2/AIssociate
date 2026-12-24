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

### Investment wiki lint

**Proposed.** Suppose price adjustment clauses covered all of last year’s sales to the ten customers we knew of. The ledger reveals sales to an eleventh that year. The ten findings stand. What share of last year’s revenue did the clauses cover?

Extend the [checks on the record and wiki](record-and-wiki.md) to cover the population a finding concerns. For sales, record the company, period and how we established the list of customers.

**After a change.** Compare the two revisions. Follow the links from inputs to calculations and conclusions. Include changes in group membership. Compare amounts, units, dates and terms explicitly. A revised figure may leave the answer to a check unchanged and still alter a forecast.

**From time to time.** Ask a colleague or another assistant to look for links we missed. Trace apparently independent accounts to their origins. Check whether a competing explanation would have passed the same tests. Before relying on a proposed mitigant, repeat the calculation with and without it.

**One test, several explanations.** Give the test a stable identifier. Link each dated expectation to the explanation it tests and retain what was already known. For a quarterly price adjustment, show the price implied by the formula and the price implied by the market side by side. Record the net price paid once, with its source. If the two predictions coincide, the result cannot distinguish them.

**What the reviewer sees.** Group the consequences of one change under one question on the [roadmap](roadmap.md). Show what changed, what depends on it and the next useful test. For a material finding, record who reconsidered it, against which revision, what they concluded and why. An edit alone should never clear a material concern. Leave disputes visible.

**Keeping it small.** Read the changed records and what uses them first. A skill can follow these links in JSON. A program can build the reverse index from them. Keep past reviews in the record and show only the latest assessment and unresolved questions by default.

**A trial.** Start each time with the same ten contracts. Add a customer with sales last year, a confirmed alias for an existing customer or a customer whose first sale came after year end. Only the first case should reopen last year’s coverage. When the contract arrives, check the calculation and the forecast. Can we still recover the assessment at approval?

## Sources

- Paper, sections 3 and 6, Annex A.4
- `bankability/FRAMEWORK.md`, section 10
- `aissociate/assess.py`: `assess_topics`, `answered_row`, `next_list`
- `aissociate/store.py`
- `bankability/CHANGES.md`, tool 0.11.0 and version 6.0.0
- `skill/aissociate/references/framework.md`; Cedar Foods, `status`
