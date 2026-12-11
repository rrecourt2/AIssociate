---
title: Mitigation measure
about: reference
---

# Mitigation measure

A mitigation measure is an action or arrangement that limits the damage if a risk comes true. It can take away or reduce the weakness (a remedy), carry the loss (a buffer), or pass the risk to someone else (a transfer), which brings a new dependency on them.

[Addressing risks](../explanations/addressing-risks.md) explains the three with examples.

## Rules

- **In the methodology paper.** An offtake contract can reduce demand risk and make the business depend on the buyer (paper, section 4). Two dimensions are kept apart: the status of a mitigation measure (none, proposed, agreed or implemented) and its effect (untested, effective, partly effective, ineffective or inconclusive) under stated conditions (paper, section 6). A remedy is retested on a new date, a buffer reruns the scenario, and a transfer leads to its new dependencies. These are types of mitigation measure, not types of check (paper, Annex A.1, rule 7). In the currency illustration the test of the mitigation measure verifies the hedge cash flows, tests the counterparty and recalculates (paper, section 6). The paper calls a mitigation measure a mitigant.
- **Mitigation check.** A mitigation check is a check with `is_mitigation_check: true` and an `assumption`. It is asked once a risk signal or a test has gone against its assumption (`FRAMEWORK.md`, section 6): each has a `when` with `against: true`.
- **State.** A mitigation check that is answered or open is `holds`, `fails` or `not known`. One that holds leaves the topic's adverse finding in place.
- **Agreed action.** A decision that covers a check is an agreed action when it names an owner or a date; `FRAMEWORK.md` (section 9) asks for both.
- **Another party.** A mitigation measure at one party does not cover another (section 10).
- **In the guide.** A remedy is not a new answer to the test. Where a test went against the statement and the company says it has put the matter right, the AI assistant answers the mitigation check, and answers the test again only on evidence that the remedy is in place, with its date (`skill/aissociate/references/framework.md`; CHANGES.md, tool 0.11.0).

## Where it is implemented

- `aissociate/assess.py`: `assess_topics` gives a mitigation check that is answered or open the state `holds`, `fails` or `not known`.
- 59 of the 643 checks are mitigation checks.
- In Cedar Foods, CAS_FX_001 is not yet tested, under the [risk signal](risk-signal.md) OBS_FX_008, its five mitigation checks are not known, and D-002 covers OBS_HEDGE_003 with an owner and a due date.

## Open points

- A mitigation check has one state, its answer. The status and the effect of the measure are not kept apart; an agreed action stands in for "agreed".
- No mitigation check reruns the test: nothing recalculates OBS_FX_009 with the hedges in place.
- OBS_HEDGE_COUNTERPARTY_001 tests the new dependency a hedge brings, in our reading of a transfer. The framework does not name the type of a mitigation measure.
- Proposal: record the type (`remedy`, `buffer`, `transfer`) on the 59 mitigation checks, and try it on Cedar Foods.
- What a mitigation measure means for the decision: see [Assessment and decision](assessment-and-decision.md).
- Four checks carry `_MIT_` in their identifier and are tests, not mitigation checks: OBS_LIFECYCLE_MIT_001, OBS_ASSET_MIT_001, OBS_LENDER_MIT_001 and OBS_SUPPLIER_MIT_001. An identifier is not changed once deals carry it, so the names stay. The field `is_mitigation_check` says what a check is.

## Sources

- Paper, sections 4 and 6, Annex A.1, rule 7
- `bankability/FRAMEWORK.md`, sections 6, 9 and 10
- `aissociate/assess.py`: `assess_topics`
- `skill/aissociate/references/framework.md`
- `bankability/CHANGES.md`, tool 0.11.0 and version 6.0.0
- Cedar Foods: `status`, `show D-002`
