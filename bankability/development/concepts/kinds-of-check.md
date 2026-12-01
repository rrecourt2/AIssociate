---
title: Kinds of check
about: concept
---

# Kinds of check

## What it is

The kind of a check is the part it plays in testing a claim. The paper names five kinds, and the list gives each check one of four jobs.

## What we know

**In the paper.** The five kinds are discovery, risk signal, claim test, mitigant test and reassessment, each shown on a currency mismatch (paper, section 6). A risk signal guides the search and does not decide the claim (paper, Annex A.1 rule 5). Remedy, buffer and transfer are types of mitigant, not further kinds (rule 7). The list is to use the five kinds (rule 8).

**In the list and the tool today.** The four jobs are question, signal, test and mitigant (`bankability/README.md`, "A check"). The job is not a field. The tool reads a check with `mitigant: true` as a mitigant, one with `tested_by` as a signal, and any other check with an `assumption` as a test (`aissociate/assess.py`, `claims`). There are 119 questions, 1 signal, 364 tests and 67 mitigants. Of the tests, 321 decide on `disproved_by` and 43 on `flag_when`.

- [Discovery](discovery.md) is a question. A question counts for a claim only when two facts answer it differently.
- [Risk signal](risk-signal.md) is a signal. Only OBS_FX_008 is marked, with OBS_FX_009, the [claim test](claim-test.md), in `tested_by`. A yes to OBS_FX_008 does not challenge CAS_FX_001, and opens OBS_FX_009. On Cedar Foods, `status` prints "Risk signal" with OBS_FX_009 to answer. Every other test that reads as a risk signal still challenges its claim when answered against.
- A claim test is a test.
- A mitigant test is a mitigant, asked once a signal or a test it names has gone against its assumption. The list has no type of [mitigant](mitigant.md).
- [Reassessment](reassessment.md) is no check. The nearest are `look_again_when`, which all 70 indicators have, and the tool's line on a claim whose test rests on a contradicted source (`CHANGES.md`, 4.5.0).

## Assumptions and open points

- What was decided on it on 1 December 2026, and what was rejected: [a risk signal names the test that settles it](../decisions/a-risk-signal-names-its-test.md).
- Which of the 364 tests read as risk signals is said only on the pages of the claims (`bankability/README.md`, "A check").
- A small exposure leaves the claim test unasked: OBS_FX_009 opens only on a yes to OBS_FX_008. The paper has size guide priority, not exclusion (paper, section 6).
- Undecided: whether the kind becomes a field, or stays worked out from other fields.

## Sources

- Paper, section 6, and Annex A.1 rules 5, 7 and 8.
- `bankability/README.md`, "A check".
- `aissociate/standard.json`, 4.5.0.
- `bankability/CHANGES.md`, 4.5.0.
- `aissociate/assess.py`, `claims`.
