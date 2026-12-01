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

**In the list and the tool today.** A check has three jobs, and none is a risk signal. OBS_FX_008 asks whether more than about a tenth of the debt is owed in another currency than the one that services it. It has an `assumption` and `disproved_by: 'yes'`, so it is a test. OBS_FX_009 comes closest to the paper's test: debt service after a fall as deep as the worst twelve months of the last ten years. It is asked only when OBS_FX_008 is yes. The five mitigants of CAS_FX_001 are asked when OBS_FX_008, among others, goes against the claim, and none on an answer to OBS_FX_009. In `assess.py`, `claims` marks a claim challenged once an answered test goes `against` it. In Cedar Foods, F-007, an inference that the loan is in euros and all sales in Kenya, answers OBS_FX_008 yes. CAS_FX_001 is challenged while OBS_FX_009 is still open.

## Assumptions and open points

- An exposure written as a test decides the claim. See [Kinds of check](kinds-of-check.md).
- FRAMEWORK.md (section 6) has a test take the favourable answer when the thing is too small to matter. The paper lets size guide priority, not exclusion.
- Proposal: on CAS_FX_001 alone, take the `assumption` off OBS_FX_008, so that a yes opens OBS_FX_009 without marking the claim challenged, and ask the mitigants when OBS_FX_009 goes against it. Compare on Cedar Foods.
- Undecided: whether `matters_more_when`, on 68 indicators and not used in an assessment, should carry risk signals.

## Sources

- Paper, sections 5 and 6, Annex A.1, rule 5
- `bankability/FRAMEWORK.md`, section 6
- `bankability/ddq/indicators/5-liquidity/CAS_FX_001.yaml`; [CAS_FX_001](../claims/CAS_FX_001.md)
- `aissociate/assess.py`: `claims`, `against`
- Cedar Foods: `show claims`, `show F-007`
