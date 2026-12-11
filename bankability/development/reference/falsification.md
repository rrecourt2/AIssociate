---
title: Falsification
about: reference
---

# Falsification

Falsification is testing a condition, assumption or target about this business by looking for the evidence that would show it to be false, instead of inferring the truth from the category the business belongs to. [What needs to be true?](../explanations/what-needs-to-be-true.md) explains this with an example.

## Rules

- **In the methodology paper.** Testable statements are tested about the business itself, wherever the activity or the dependency is found, by looking for what could prove them wrong, after Popper. The paper calls them claims. Its example is currency: borrowing in a currency the company does not earn is a reason to test repayment after a devaluation, and is not yet a shortfall. People and AI can mistake what is typical for what is true of this case (paper, section 6).
- **A statement forbids something.** A testable statement has to forbid something, and each test tries to contradict it (`FRAMEWORK.md`, sections 6 and 12). The build refuses a test whose `assumption` no answer can go against (`bankability/README.md`, "Build it").
- **An answer against a statement.** The tool believes an answer against a testable statement whatever it rests on. An answer against one of the 89 [risk signals](risk-signal.md) gives no adverse finding, and calls for the test the risk signal names ([decision](../decisions/a-risk-signal-names-its-test.md)).
- **A favourable answer on reports.** A favourable answer that rests only on [reports](reported-only.md) leaves the topic not yet tested.
- **What is typical.** What is typical of a kind of business is kept in `matters_more_when`, in 69 assessment topics: CAS_FX_001 names primary producers and manufacturers. The tool checks that field and computes nothing from it.
- **In the guide.** An AI assistant's first guess is the typical company (top-level `README.md`, "The due diligence framework"). The guide has it look for what would contradict a testable statement before what supports it, and record a search that found nothing as an entry with `nothing_found` (`skill/aissociate/SKILL.md`, "Rules").
- **What one test can establish** is on [Test](test.md).

## Where it is implemented

- `aissociate/assess.py`: the answer against a statement and the favourable answer that rests only on reports.
- `aissociate/framework.py`: the check of `matters_more_when`.

## Open points

- A reading: the framework still opens some topics by category. Of the 30 assessment topics with `applies_when`, 19 depend on the kind of credit (OBS_SECTOR_001). The paper has checks follow what is found, as when a manufacturer lends to its customers (paper, section 3): the 5 topics that depend on the sector (OBS_SECTOR_002) now also open on what the business is found to do (OBS_ACTIVITY_001), CAS_CLIENT_FINANCE_001 among them (`CHANGES.md`, version 5.0.0). See [Applicability](applicability.md).
- Proposal: on Cedar Foods, have the AI assistant write down what would contradict the assumption of CAS_FX_001 before it reads the checks, and compare that with the tests of the topic.

## Sources

- Paper, sections 3 and 6.
- Top-level `README.md`, "The due diligence framework".
- `bankability/FRAMEWORK.md`, sections 6 and 12.
- `bankability/README.md`, "Build it".
- `aissociate/assess.py`; `aissociate/framework.py`.
- `skill/aissociate/SKILL.md`, "Rules".
