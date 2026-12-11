---
title: Test coverage
about: reference
---

# Test coverage

Test coverage says how much of a set a test has examined. A testable statement about every member of a set is verified only when the whole set is examined on reliable evidence, and one member that fails contradicts it.

[What evidence can and cannot establish](../explanations/what-does-the-evidence-establish.md) explains this with the paper's example of the guards.

## Rules

- **In the methodology paper.** A statement about every member of a finite set can be verified, but only when every member is covered and the evidence is reliable. Coverage is untested, partial or complete within scope (paper, section 6). A set needs a boundary and a membership, reconciled to an independent total or register where possible, with gaps recorded (paper, Annex A.1, rules 2 and 6). In worked example B, one of 12 guards is missing and one is not inspected: the statement is contradicted and coverage stays partial. Maturity buckets reconcile to total principal (paper, Annex A.2). The paper's heading is the coverage of a set.
- **One row per entity or relationship.** `assess` makes one row per check and per entity or relationship it is asked of: CAS_OFFTAKER_CREDIT_001 is asked of each `sells_to` relationship that counts.
- **No field for the set.** An answer has no field for the set it covers. OBS_COST_007 asks about five years of operating profit, and its note says to answer for the years there are and say how many.
- **A search that found nothing.** A search that found nothing is on the page [Evidence quality](evidence-quality.md).
- **In the guide.** One case can decide a test against the statement. A favourable answer needs the whole: with three good years of five, the test stays open (`skill/aissociate/references/framework.md`, "Judgment").

## Where it is implemented

- `aissociate/assess.py`: `assess`, which makes the row for each check and each entity or relationship.
- In the invented Cedar Foods deal, F-009 names two customers above a tenth of revenue. Only Bluegate is an entity (P-003, on the relationship R-003). D-001 records why Lakeside, at 14%, gets no checks.

## Open points

- What was put forward on it on 1 December 2026, for the owner to confirm, and what was rejected: [Coverage of a set is not built yet](../decisions/coverage-is-not-built-yet.md).
- No field holds a set, its boundary or a reconciliation to a total.
- Partial coverage has no state: Example B would show only as an adverse finding. See [Assessment status](assessment-status.md).
- A member that is not in the structure is asked nothing, unless an answer calls for it (`FRAMEWORK.md`, section 7). See [Entity](entity.md).
- Set aside on 1 December 2026: an optional `coverage` on an answer, `partial` or `complete`, under which a favourable answer on part of a set would have counted as an answer. What would call for coverage now is an answer against a testable statement that must show how much of the set was examined: see the decision.
- Where each member of a set is an entity or a relationship, the page of checks already shows each one answered or open. A member that was given no relationship does not show: a trial recorded relationships to three of ten lenders, and that the three held about half the debt stood only in the text of an entry and of a decision.

## Sources

- Paper, section 6, worked example B, Annexes A.1 and A.2
- `bankability/FRAMEWORK.md`, section 7
- `aissociate/assess.py`
- `skill/aissociate/references/framework.md`
