---
title: Assessment and decision
about: concept
---

# Assessment and decision

## What it is

The assessment says what the evidence shows about a claim, and the decision says what people do about it. People make it, and the record keeps it with its reason.

## What we know

**In the paper.** The list establishes what the evidence shows, not whether the investment is acceptable. Institutions can share definitions and tests without sharing risk appetites, assumptions and policies. Requirements and the choice of stress scenario are kept apart from the result. A failed necessary condition means the objective cannot be met as specified. A failed robustness test shows how the investment could fail under stated assumptions, and does not by itself rule it out (paper, section 5). Decision status is a dimension of its own: open, deferred with action, accepted or not accepted, with reasons (paper, section 6).

**In the list and the tool today.** There are no scores or weights, and the tool does not judge (`FRAMEWORK.md`, sections 6 and 11). 60 checks carry a reference point in `flag_when`, 23 of them a number. An institution or a deal can change it, and the institution can lock it (`aissociate/standard.py`, `adjust`). See [layers of adjustment](customising-the-framework.md).

A decision is a record of its own: it requires `decision` and `reason`, and may have `about`, `rests_on`, `by`, `covers`, `owner` and `due` (`aissociate/store.py`). One that `covers` a check and has an `owner` or a `due` date is a gap with an agreed action. With neither, it settles the check for the subject in `about`, where the check shows `off` (`aissociate/assess.py`; `FRAMEWORK.md`, section 9). In Cedar Foods, `D-002` is an agreed action on `OBS_HEDGE_003`, and the currency claim keeps its own state: not tested, under a risk signal.

## Assumptions and open points

- Every disproved claim is bad news (`FRAMEWORK.md`, section 6). Each claim has a type (`CHANGES.md`, version 5.0.0), but the tool shows a failed necessary condition and a failed robustness test alike, as challenged. See [claim](testable-statement.md).
- An agreed action is the paper's "deferred with action". A decision has no state, so nothing records accepted or not accepted.
- Proposal: where a number answers a test with a reference point, such as `below 1.2` on `OBS_DS_003`, print its distance from that point, so the two show apart (paper, section 5).

## Sources

- Paper, sections 5 and 6.
- `bankability/FRAMEWORK.md`, sections 6, 9 and 11.
- `docs/design.md`, sections 2 and 6.1.
- `aissociate/store.py`, `aissociate/assess.py`, `aissociate/standard.py`.
