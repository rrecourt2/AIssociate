---
title: Types of check
about: reference
---

# Types of check

The type of a check is the part it plays in testing a testable statement. The paper names five, and the framework gives each check one of four.

[How investigations develop](../explanations/how-investigations-develop.md) follows the types through one investigation.

## Rules

- **In the methodology paper.** The five are discovery, risk signal, test, test of a mitigation measure and reassessment, each shown on a currency mismatch (paper, section 6). The paper calls them kinds of check, and the third and fourth the claim test and the mitigant test. A risk signal guides the search and does not decide the statement (paper, Annex A.1 rule 5). Remedy, buffer and transfer are types of mitigation measure, not further types of check (rule 7). The framework is to use the five (rule 8).
- **The four types.** The four types are question, risk signal, test and mitigation check (`bankability/README.md`, "A check").
- **The type is worked out.** The type is not a field. The tool reads a check with `is_mitigation_check: true` as a mitigation check, one with `follow_up_test_ids` as a risk signal, and any other check with an `assumption` as a test (`assess_topics`).
- **Question.** [Discovery](discovery.md) is a question. A question counts for a topic only when two entries answer it differently.
- **Risk signal.** A [risk signal](risk-signal.md) is a risk signal. Each of the 89 names in `follow_up_test_ids` a [test](test.md) that opens on it, as OBS_FX_008 names OBS_FX_009. A yes to OBS_FX_008 gives CAS_FX_001 no adverse finding, and opens OBS_FX_009. A check that reads as a risk signal but has no such test stays a test, and gives its topic an adverse finding when answered against.
- **Test and mitigation check.** The paper's claim test is a test, and its mitigant test a mitigation check, asked once a risk signal or a test it names has gone against its assumption. The framework has no type of [mitigation measure](mitigation-measure.md).
- **Reassessment.** [Reassessment](reassessment.md) is no check. The nearest are `review_when`, which all 72 assessment topics have, and the tool's line on a topic whose test rests on a contradicted source (`CHANGES.md`, version 4.5.0).

## Where it is implemented

- `aissociate/assess.py`: `assess_topics` (reads the type of a check from its fields).
- `aissociate/pages.py`: `kind_of` (the lead-in "Mitigation check: " or "Risk signal: " before a check; none for a question or a test).
- 147 questions, 89 risk signals, 348 tests and 59 mitigation checks.
- Of the tests, 309 decide on `contradicted_by` and 39 on `flag_when`.
- On Cedar Foods, `status` prints "Risk signal" with OBS_FX_009 to answer.

## Open points

- What was decided on it on 1 December 2026, and what was rejected: [A risk signal names the test that settles it](../decisions/a-risk-signal-names-its-test.md).
- A small exposure leaves the test unasked: OBS_FX_009 opens only on a yes to OBS_FX_008. The paper has size guide priority, not exclusion (paper, section 6).
- Undecided: whether the type becomes a field, or stays worked out from other fields. Version 6.0.0 renamed those fields and left the type worked out.

## Sources

- Paper, section 6, and Annex A.1 rules 5, 7 and 8.
- `bankability/README.md`, "A check".
- `aissociate/framework.json`, version 6.1.0.
- `bankability/CHANGES.md`, versions 4.5.0, 5.0.0 and 6.0.0.
- `aissociate/assess.py`, `assess_topics`; `aissociate/pages.py`, `kind_of`.
