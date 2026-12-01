---
title: Falsification
about: concept
---

# Falsification

## What it is

Falsification is testing a claim about this business by looking for the evidence that would show it to be false, instead of inferring the truth from the category the business belongs to.

## What we know

**In the paper.** Claims are tested about the business itself, wherever the activity or the dependency is found, by looking for what could prove them wrong, after Popper. Its example is currency: borrowing in a currency the company does not earn is a reason to test repayment after a devaluation, and is not yet a shortfall. People and AI can mistake what is typical for what is true of this case (paper, section 6).

**In the list and the tool today.** A claim has to forbid something, and each test tries to disprove it (`FRAMEWORK.md`, sections 6 and 12). The build refuses a test whose `assumption` no answer can go against (`bankability/README.md`, "Build it"). The tool believes an answer against a claim whatever it rests on. An answer against one of the 88 [risk signals](risk-signal.md) does not challenge the claim, and calls for the test the signal names ([decision](../decisions/a-risk-signal-names-its-test.md)). A favourable answer that rests only on a party's [own word](own-word.md) does not make a claim stand (`aissociate/assess.py`). What is typical of a kind of business is kept in `matters_more_when`, in 69 indicators: CAS_FX_001 names primary producers and manufacturers. The tool checks that field and computes nothing from it (`aissociate/standard.py`).

**In the guide.** An AI assistant's first guess is the typical company (top-level `README.md`, "The Bankability DDQ"). The guide has it look for what would disprove a claim before what supports it, and record a search that found nothing as a fact with `nothing_found` (`skill/aissociate/SKILL.md`, "Rules").

What one test can establish is on [Claim test](claim-test.md).

## Assumptions and open points

- A reading: the list still opens some claims by category. Of the 30 indicators with `applies_when`, 19 depend on the kind of credit (OBS_SECTOR_001). The paper has checks follow what is found, as when a manufacturer lends to its customers (paper, section 3): the 5 indicators that depend on the sector (OBS_SECTOR_002) now also open on what the business is found to do (OBS_ACTIVITY_001), CAS_CLIENT_FINANCE_001 among them (CHANGES.md, version 5.0.0). See [Applicability](applicability.md).
- Proposal: on Cedar Foods, have the AI assistant write down what would disprove CAS_FX_001 before it reads the checks, and compare that with the tests of the indicator.

## Sources

- Paper, sections 3 and 6.
- Top-level `README.md`, "The Bankability DDQ".
- `bankability/FRAMEWORK.md`, sections 6 and 12.
- `bankability/README.md`, "Build it".
- `aissociate/assess.py`; `aissociate/standard.py`.
- `skill/aissociate/SKILL.md`, "Rules".
