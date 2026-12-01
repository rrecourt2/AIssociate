---
title: Coverage of a set
about: concept
---

# Coverage of a set

## What it is

Coverage says how much of a set a test has seen. A claim about every member of a set is verified only when the whole set has been seen on reliable evidence, and one member that fails contradicts it whatever the coverage.

## What we know

**In the paper.** A claim about all members of a finite set can be verified with full coverage and reliable evidence, and coverage is untested, partial or complete within scope (paper, section 6). A set needs a boundary and a membership, reconciled to an independent total or register where possible, with gaps recorded (paper, Annex A.1, rules 2 and 6). In worked example B, one of 12 guards is missing and one is not inspected: the claim is contradicted and coverage stays partial. Maturity buckets reconcile to total principal, and an unallocated balance is kept (paper, Annex A.2).

**In the list and the tool today.** `assess` in `aissociate/assess.py` makes one row per check and per subject or link it is asked of: CAS_OFFTAKER_CREDIT_001 is asked of each `sells_to` link that counts. An answer has no field for the set it covers. OBS_COST_007 asks about five years of operating profit and takes yes or no whatever the years behind the fact. A fact can carry `nothing_found`, and only its statement says what was searched (`aissociate/store.py`).

In the invented Cedar Foods deal, F-009 names two customers above a tenth of revenue. Only Bluegate is a subject (R-003). D-001 records why Lakeside, at 14%, gets no checks.

**In the guide.** One case can decide a test against the claim. A favourable answer needs the whole: with three good years of five, the test stays open (`skill/aissociate/references/standard.md`). A search answers a check only where it covered the record that would show the thing (`references/recording.md`).

## Assumptions and open points

- No field holds a set, its boundary or a reconciliation to a total.
- Partial coverage has no state: Example B would show only as challenged. See [Headline state](headline-state.md).
- A member that is not in the structure is asked nothing. See [Subject](subject.md) and [Inferences that must not be drawn](prohibited-inferences.md).
- Proposal: an optional `coverage` on an answer, `partial` or `complete`. A favourable answer marked `partial` counts as work left on the claim. Try it on OBS_COST_007.

## Sources

- Paper, section 6, Annex A.1, worked example B, Annex A.2
- `aissociate/assess.py`, `aissociate/store.py`
- `skill/aissociate/references/standard.md`, `recording.md`
