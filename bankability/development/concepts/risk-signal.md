---
title: Risk signal
about: concept
---

# Risk signal

## What it is

A risk signal is an observation that gives a reason to look more closely at a claim, such as an exposure, a concentration or a mismatch. It guides the search and does not decide the claim.

## What we know

**In the paper.** Rising arrears give a reason to look more closely (paper, section 5). A risk signal does not decide the claim (paper, Annex A.1, rule 5).

**The exposure and the test result.** In the currency illustration, the exposure is the debt owed in other currencies than the one that earns the cash. Its size guides priority, not exclusion, and it does not establish a shortfall. The test asks whether payments can still be met at a chosen depreciation and horizon (paper, section 6). Only the test gives a result for the claim.

**In the list and the tool today.** A check has four jobs: question, signal, test and mitigant. A signal is written like a test, and names in `tested_by` the tests of its own indicator that settle what it shows. The build refuses a signal that names no test of its own indicator (`bankability/README.md`, "A check"; CHANGES.md, standard 4.5.0). One check is a signal. OBS_FX_008 asks whether more than about a tenth of the debt is owed in another currency than the one that services it. It has an `assumption` and `disproved_by: 'yes'`, and `tested_by: [OBS_FX_009]`. OBS_FX_009 comes closest to the paper's test: debt service after a fall as deep as the worst twelve months of the last ten years. It is asked only when OBS_FX_008 is yes. The five mitigants of CAS_FX_001 are asked when OBS_FX_008, among others, goes against its assumption, and none on an answer to OBS_FX_009. In `claims` in `aissociate/assess.py`, an answer to a signal against its assumption does not mark the claim challenged. It stays a signal until one of the tests it names is answered on more than someone's own word, and then counts as a test answered. `status`, the page of the opportunity and the page of the subject print a line "Risk signal" with the test to answer, and the page of checks marks the answer "a risk signal" (`signals` and `check_page` in `aissociate/pages.py`). Every other test that reads as a risk signal still marks its claim challenged once its answer goes `against` it. In Cedar Foods, F-007, an inference that the loan is in euros and all sales in Kenya, answers OBS_FX_008 yes. CAS_FX_001 is not tested, under a risk signal, while OBS_FX_009 is still open (CHANGES.md, tool 0.11.0).

## Assumptions and open points

- What was decided on it on 1 December 2026, and what was rejected: [a risk signal names the test that settles it](../decisions/a-risk-signal-names-its-test.md).
- An exposure written as a test decides the claim, unless it is marked as a signal, as only OBS_FX_008 is. See [Kinds of check](kinds-of-check.md).
- FRAMEWORK.md (section 6) has a test take the favourable answer when the thing is too small to matter. The paper lets size guide priority, not exclusion.
- On CAS_FX_001, a yes to OBS_FX_008 opens OBS_FX_009 without marking the claim challenged (CHANGES.md, standard 4.5.0). The mitigants are still asked on OBS_FX_008, not when OBS_FX_009 goes against the claim.
- Undecided: whether `matters_more_when`, on 68 indicators and not used in an assessment, should carry risk signals.

## Sources

- Paper, sections 5 and 6, Annex A.1, rule 5
- `bankability/FRAMEWORK.md`, section 6
- `bankability/ddq/indicators/5-liquidity/CAS_FX_001.yaml`; [CAS_FX_001](../claims/CAS_FX_001.md)
- `aissociate/assess.py`: `claims`, `against`; `aissociate/pages.py`: `signals`, `check_page`
- `bankability/README.md`, "A check"; `bankability/CHANGES.md`, tool 0.11.0 and standard 4.5.0
- Cedar Foods: `status`, `show claims`, `show F-007`
