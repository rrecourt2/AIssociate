---
title: Risk signal
about: reference
---

# Risk signal

A risk signal is an observation that gives a reason to look more closely at a testable statement, such as an exposure, a concentration or a mismatch. [How investigations develop](../explanations/how-investigations-develop.md) follows one risk signal to its test.

## Rules

- **In the methodology paper.** Rising arrears give a reason to look more closely (paper, section 5). A risk signal does not decide the testable statement (paper, Annex A.1, rule 5).
- **Guidance, not a finding.** A risk signal guides the search and does not by itself establish an adverse finding.
- **The exposure and the test result.** In the currency illustration, the exposure is the debt owed in other currencies than the one that earns the cash. Its size guides priority, not exclusion, and it does not establish a shortfall. The test asks whether payments can still be met at a chosen depreciation and horizon (paper, section 6). Only the test gives a result for the statement.
- **Types of check.** There are four [types of check](types-of-check.md): question, risk signal, test and mitigation check.
- **It names its test.** A risk signal is written like a test, and names in `follow_up_test_ids` the test of its own assessment topic that settles what it shows. That test opens on the risk signal. The build refuses a risk signal that names no test of its own topic, or one that does not open on it (`bankability/README.md`, "A check"; CHANGES.md, version 5.0.0).
- **The model.** OBS_FX_008 asks whether more than about a tenth of the debt is owed in another currency than the one that services it. It has an `assumption` and `contradicted_by: 'yes'`, and `follow_up_test_ids: [OBS_FX_009]`. OBS_FX_009 comes closest to the paper's test: debt service after a fall as deep as the worst twelve months of the last ten years. It is asked only when OBS_FX_008 is yes. The five mitigation checks of CAS_FX_001 are asked when OBS_FX_008 or OBS_FX_009, among others, goes against its assumption.
- **No adverse finding from the signal.** An answer to a risk signal against its assumption gives the topic no adverse finding, where the test it names is asked of that entity. It stays a risk signal until one of the tests it names is answered on more than a report, and then counts as a test answered.
- **A test gives the finding.** A test gives its topic an adverse finding once its answer goes `against` it.
- **What is shown.** `status`, the page of the opportunity and the page of the entity print a line "Risk signal" with the test to answer, one line for a topic under several risk signals, and the page of checks marks the answer "a risk signal".

## Where it is implemented

- 89 checks are risk signals.
- `aissociate/assess.py`: `assess_topics` (no adverse finding from a risk signal; settled by a test answered on more than a report), `against`.
- `aissociate/pages.py`: `signals` and `check_page` (the line "Risk signal" and the mark "a risk signal").
- `bankability/framework/assessment-topics/5-liquidity/CAS_FX_001.yaml`: holds OBS_FX_008, with `follow_up_test_ids: [OBS_FX_009]`, and OBS_FX_009 ([CAS_FX_001](../assessment-topics/CAS_FX_001.md)).
- In Cedar Foods, F-007, an inference that the loan is in euros and all sales in Kenya, answers OBS_FX_008 yes. CAS_FX_001 is not yet tested, under a risk signal, while OBS_FX_009 is still open (CHANGES.md, tool 0.11.0).

## Open points

- What was decided on it on 1 December 2026, and what was rejected: [a risk signal names the test that settles it](../decisions/a-risk-signal-names-its-test.md).
- FRAMEWORK.md (section 6) has a test take the favourable answer when the thing is too small to matter. The paper lets size guide priority, not exclusion.
- Undecided: whether `matters_more_when`, on 69 assessment topics and not used in an assessment, should carry risk signals.

## Sources

- Paper, sections 5 and 6, Annex A.1, rule 5
- `bankability/FRAMEWORK.md`, section 6
- `bankability/framework/assessment-topics/5-liquidity/CAS_FX_001.yaml`; [CAS_FX_001](../assessment-topics/CAS_FX_001.md)
- `aissociate/assess.py`: `assess_topics`, `against`; `aissociate/pages.py`: `signals`, `check_page`
- `bankability/README.md`, "A check"; `bankability/CHANGES.md`, tool 0.11.0 and versions 4.5.0, 5.0.0 and 6.0.0
- Cedar Foods: `status`, `show assessments`, `show F-007`
