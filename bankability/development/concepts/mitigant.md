---
title: Mitigant
about: concept
---

# Mitigant

## What it is

A mitigant limits the damage if a risk comes true. It can take away or reduce the weakness (a remedy), carry the loss (a buffer), or pass the risk to someone else (a transfer), which brings a new dependence on them.

## What we know

**In the paper.** An offtake contract can reduce demand risk and make the business reliant on the buyer (paper, section 4). Two states are kept apart: mitigant status (none, proposed, agreed or implemented) and mitigant effect (untested, effective, partly effective, ineffective or inconclusive) under stated conditions (paper, section 6). A remedy is retested on a new date, a buffer reruns the scenario, and a transfer leads to its new dependencies. These are types of mitigant, not kinds of check (paper, Annex A.1, rule 7). In the currency illustration the mitigant test verifies the hedge cash flows, tests the counterparty and recalculates (paper, section 6).

**In the list and the tool today.** A mitigant is a check with `mitigant: true` and an `assumption`: 59 of 643. It is asked once a signal or a test has gone against its assumption (FRAMEWORK.md, section 6): each has a `when` with `against: true`. In `claims` in `aissociate/assess.py`, a mitigant that is answered or open is `holds`, `fails` or `not known`. One that holds leaves the claim challenged. A decision that covers a check is an agreed action when it names an owner or a date; FRAMEWORK.md (section 9) asks for both. A mitigant at one party does not cover another (section 10). In Cedar Foods, CAS_FX_001 is not tested, under the [risk signal](risk-signal.md) OBS_FX_008, its five mitigants are not known, and D-002 covers OBS_HEDGE_003 with an owner and a due date.

**In the guide.** A remedy is not a new answer to the test. Where a test went against the claim and the company says it has put the matter right, the AI assistant answers the mitigant, and answers the test again only on evidence that the remedy is in place, with its date (`references/standard.md`; CHANGES.md, tool 0.11.0).

## Assumptions and open points

- A mitigant has one state, its answer. Status and effect are not kept apart; an agreed action stands in for "agreed".
- No mitigant reruns the claim test: nothing recalculates OBS_FX_009 with the hedges in place.
- OBS_HEDGE_COUNTERPARTY_001 tests the new dependence a hedge brings, in our reading of a transfer. The list does not name a mitigant's type.
- Proposal: record the type (`remedy`, `buffer`, `transfer`) on the 59 mitigants, and try it on Cedar Foods.
- What a mitigant means for the decision: see [Assessment and decision](assessment-and-decision.md).

## Sources

- Paper, sections 4 and 6, Annex A.1, rule 7
- `bankability/FRAMEWORK.md`, sections 6, 9 and 10
- `aissociate/assess.py`: `claims`
- `skill/aissociate/references/standard.md`
- Cedar Foods: `status`, `show D-002`
