---
title: Kinds of check
about: concept
---

# Kinds of check

## What it is

The kind of a check is the part it plays in testing a claim. The paper names five kinds, and the list gives each check one of three jobs.

## What we know

**In the paper.** The five kinds are discovery, risk signal, claim test, mitigant test and reassessment, each shown on a currency mismatch (paper, section 6). A risk signal guides the search and does not decide the claim (paper, Annex A.1 rule 5). Remedy, buffer and transfer are types of mitigant, not further kinds (rule 7). The list is to use the five kinds (rule 8).

**In the list and the tool today.** The three jobs are question, test and mitigant (`bankability/README.md`, "A check"). The job is not a field. The tool reads a check with an `assumption` as a test, and one with `mitigant: true` as a mitigant (`aissociate/assess.py`). Today there are 119 questions, 365 tests and 67 mitigants. Of the tests, 322 decide on `disproved_by` and 43 on `flag_when`.

- [Discovery](discovery.md) is a question. A question counts for a claim only when two facts answer it differently.
- [Risk signal](risk-signal.md) has no job of its own. In CAS_FX_001 the paper's risk signal is OBS_FX_008, which is a test: a yes challenges the claim, and OBS_FX_009, the [claim test](claim-test.md), is asked only after that yes. In the Cedar Foods deal, CAS_FX_001 is challenged on OBS_FX_008 alone, with OBS_FX_009 still open.
- A claim test is a test.
- A mitigant test is a mitigant. The list has no type of [mitigant](mitigant.md).
- [Reassessment](reassessment.md) is no check. The nearest is `look_again_when`, which all 70 indicators have.

## Assumptions and open points

- The list does not say which of the 365 tests are risk signals.
- Where a risk signal is a test, a claim can be challenged before it is tested, and a small exposure leaves the claim test unasked. The paper has size guide priority, not exclusion (paper, section 6).
- Undecided: whether the kind becomes a field, or stays worked out from other fields.
- Proposal: make OBS_FX_008 a risk signal that opens OBS_FX_009 without challenging CAS_FX_001, and compare the headline state of Cedar Foods before and after.

## Sources

- Paper, section 6, and Annex A.1 rules 5, 7 and 8.
- `bankability/README.md`, "A check".
- `aissociate/standard.json`, counted on 30 November 2026.
- `aissociate/assess.py`, `claims`.
