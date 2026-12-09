---
title: Coverage of a set
about: concept
---

# Coverage of a set

## What it is

Coverage says how much of a set a test has seen. A claim about every member of a set is verified only when the whole set is seen on reliable evidence, and one member that fails contradicts it.

## What we know

**In the paper.** A claim about every member of a finite set can be verified, but only when every member is covered and the evidence is reliable. Coverage is untested, partial or complete within scope (paper, section 6). A set needs a boundary and a membership, reconciled to an independent total or register where possible, with gaps recorded (paper, Annex A.1, rules 2 and 6). In worked example B, one of 12 guards is missing and one is not inspected: the claim is contradicted and coverage stays partial. Maturity buckets reconcile to total principal (paper, Annex A.2).

**In the list and the tool today.** `assess` in `aissociate/assess.py` makes one row per check and per subject or link it is asked of: CAS_OFFTAKER_CREDIT_001 is asked of each `sells_to` link that counts. An answer has no field for the set it covers. OBS_COST_007 asks about five years of operating profit, and its note says to answer for the years there are and say how many. A search that found nothing is on the page [Evidence quality](evidence-quality.md).

In the invented Cedar Foods deal, F-009 names two customers above a tenth of revenue. Only Bluegate is a subject (P-003, on link R-003). D-001 records why Lakeside, at 14%, gets no checks.

**In the guide.** One case can decide a test against the claim. A favourable answer needs the whole: with three good years of five, the test stays open (`skill/aissociate/references/standard.md`, "Judgement").

## Assumptions and open points

- What was decided on it on 1 December 2026, and what was rejected: [coverage of a set is not built yet](../decisions/coverage-is-not-built-yet.md).
- No field holds a set, its boundary or a reconciliation to a total.
- Partial coverage has no state: Example B would show only as challenged. See [Headline state](assessment-status.md).
- A member that is not in the structure is asked nothing, unless an answer calls for it (`FRAMEWORK.md`, section 7). See [Subject](entity.md).
- Set aside on 1 December 2026: an optional `coverage` on an answer, `partial` or `complete`, under which a favourable answer on part of a set would have counted as an answer. What would call for coverage now is an answer against a claim that must show how much of the set was seen: see the decision.
- Where each member of a set is a subject or a link, the page of checks already shows each one answered or open. A member that was given no link does not show: a trial linked three of ten lenders, and that the three held about half the debt stood only in the text of a fact and of a decision.

## Sources

- Paper, section 6, worked example B, Annexes A.1 and A.2
- `bankability/FRAMEWORK.md`, section 7
- `aissociate/assess.py`
- `skill/aissociate/references/standard.md`
