---
title: Assessment and decision
about: reference
---

# Assessment and decision

The assessment says what the evidence shows about a testable statement, and the decision says what people do about it. [From findings to decisions](../explanations/from-findings-to-decisions.md) explains this with an example.

## Rules

- **In the methodology paper.** The framework establishes what the evidence shows, not whether the investment is acceptable. Institutions can share definitions and tests without sharing risk appetites, assumptions and policies. Requirements and the choice of stress scenario are kept apart from the result. A necessary condition not met means the objective cannot be met as specified. A failed downside test of a resilience assumption (the paper's "robustness test") shows how the investment could fail under stated assumptions, and does not by itself rule it out (paper, section 5). Decision status is a dimension of its own: open, deferred with action, accepted or not accepted, with reasons (paper, section 6).
- **People decide.** People make the decision, and the record keeps it with its reason.
- **No scores.** There are no scores or weights, and the tool does not judge (`FRAMEWORK.md`, sections 6 and 11).
- **Thresholds.** 60 checks carry a threshold in `flag_when`, 23 of them a number. An institution or a deal can change it, and the institution can lock it. See [Customising the framework](customising-the-framework.md).
- **A decision is a record.** A decision is a record of its own: it requires `decision` and `reason`, and may have `about`, `rests_on`, `by`, `covers`, `owner` and `due`.
- **Agreed action.** A decision that `covers` a check and has an `owner` or a `due` date is a gap with an agreed action.
- **Settling decision.** A decision with neither settles the check for the entity in `about`, where the check has the state `closed_by_decision` (`FRAMEWORK.md`, section 9).

## Where it is implemented

- `aissociate/framework.py`: `adjust` (changing and locking a threshold).
- `aissociate/store.py`: the decision record and its fields.
- `aissociate/assess.py`: the state `closed_by_decision`.
- In Cedar Foods, `D-002` is an agreed action on `OBS_HEDGE_003`, and the topic Currency risk keeps its own assessment status: not yet tested, under a risk signal.

## Open points

- Every testable statement that is contradicted is bad news (`FRAMEWORK.md`, section 6). Each topic has a statement type (`CHANGES.md`, version 5.0.0). Until version 6.0.0 the tool showed a necessary condition not met and a failed downside test alike, as challenged. Since version 6.0.0 the status `adverse_finding` is shown with its kind: "condition not met", "downside test failed under its stated assumptions", "assumption contradicted" or "target not met". The status itself stays one value, and the count by assessment area adds the kinds together. See [Testable statement](testable-statement.md).
- An agreed action is the paper's "deferred with action". A decision has no state, so nothing records accepted or not accepted.
- Proposal: where a number answers a test with a threshold, such as `below 1.2` on `OBS_DS_003`, print its distance from that point, so the two show apart (paper, section 5).

## Sources

- Paper, sections 5 and 6.
- `bankability/FRAMEWORK.md`, sections 6, 9 and 11.
- `docs/design.md`, sections 2 and 6.1.
- `aissociate/store.py`, `aissociate/assess.py`, `aissociate/framework.py`.
- `bankability/CHANGES.md`, versions 5.0.0 and 6.0.0.
