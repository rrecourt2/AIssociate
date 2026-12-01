---
title: Assessment and decision
about: concept
---

# Assessment and decision

## What it is

The assessment says what the evidence shows about a claim, and the decision says what people do about it. People make the decision, and the record keeps it with its reason.

## What we know

**In the paper.** The list establishes what the evidence shows, not whether the investment is acceptable. Institutions can share definitions and tests and keep their own risk appetites, assumptions and policies. Requirements and the choice of stress scenario are kept apart from the result. A failed necessary condition means the objective cannot be met as specified. A failed robustness test shows how it could fail under stated assumptions, and does not rule it out (paper, section 5). Decision status is a dimension of its own: open, deferred with action, accepted or not accepted, with reasons (paper, section 6).

**In the list and the tool today.** There are no scores and no weights, and the tool does not judge (`FRAMEWORK.md`, sections 6 and 11). 51 checks carry a reference point in `flag_when`, 16 of them a number, such as `below 1.2` on `OBS_DS_003`. An institution or a deal can change it, and the institution can lock it (`aissociate/standard.py`, `adjust`). See [layers of adjustment](layers-of-adjustment.md).

A decision is a record of its own: `decision` and `reason` are required, and `about`, `rests_on`, `by`, `covers`, `owner` and `due` optional (`aissociate/store.py`). One that `covers` a check and has an `owner` or a `due` date is a gap with an agreed action. With neither, it settles the check for the subject in `about`, where the check shows `off` (`aissociate/assess.py`; `FRAMEWORK.md`, section 9). In Cedar Foods, `D-002` is an agreed action on `OBS_HEDGE_003`, and the currency claim stays challenged.

**In the guide.** A check is settled for one subject on the analyst's word (`references/standard.md`).

## Assumptions and open points

- The list has no type of claim, and every disproved claim is bad news (`FRAMEWORK.md`, section 6). A failed necessary condition and a failed robustness test look the same. See [claim](claim.md).
- A decision has no state. Nothing records accepted or not accepted.
- Proposal: on `OBS_DS_003`, record the cover as the result and 1.2 as the institution's reference point, and see what the tool then shows.

## Sources

- Paper, sections 5 and 6.
- `bankability/FRAMEWORK.md`, sections 6, 9 and 11.
- `docs/design.md`, sections 2 and 6.1.
- `aissociate/store.py`, `aissociate/assess.py`, `aissociate/standard.py`.
- `skill/aissociate/references/standard.md`.
