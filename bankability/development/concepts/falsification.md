---
title: Falsification
about: concept
---

# Falsification

## What it is

Falsification is testing a claim about this business by looking for the evidence that would show it to be false, instead of inferring the truth from the category the business belongs to.

## What we know

**In the paper.** Claims are tested about the business itself, wherever the activity or the dependency is found, by looking for what could prove them wrong, after Popper (paper, section 6). Debt in a currency the company does not earn calls for a test of repayment after a devaluation, and does not by itself establish a shortfall (paper, section 6). People and AI can mistake what is typical for what is true of this case (paper, section 6).

**In the list and the tool today.** A claim has to forbid something, and each test tries to disprove it (`FRAMEWORK.md`, sections 6 and 12). The build refuses a test whose `assumption` no answer can go against (`bankability/README.md`, "Build it"). The tool believes an answer against a claim whatever it rests on. A favourable answer that rests only on a party's [own word](own-word.md) does not make a claim stand (`aissociate/assess.py`). What is typical of a kind of business is kept in `matters_more_when`, in 68 indicators: CAS_FX_001 names primary producers and manufacturers. The tool checks that field and computes nothing from it (`aissociate/standard.py`).

**In the guide.** An AI assistant's first guess is the typical company (top-level `README.md`, "The Bankability DDQ"). The guide has it look for what would disprove a claim before what supports it, and record a search that found nothing as a fact with `nothing_found` (`skill/aissociate/SKILL.md`, "Rules").

What one test can establish is on the page [Claim test](claim-test.md).

## Assumptions and open points

- The list still opens claims by category: 23 of the 27 indicators with `applies_when` depend on the kind of credit (OBS_SECTOR_001) or the sector (OBS_SECTOR_002). See [Applicability](applicability.md).
- A risk signal written as a test can challenge a claim before the claim test is answered. See [Kinds of check](kinds-of-check.md).
- Proposal: on Cedar Foods, have the AI assistant write down what would disprove CAS_FX_001 before it reads the checks, and compare that with the tests of the indicator.

## Sources

- Paper, section 6.
- Top-level `README.md`, "The Bankability DDQ".
- `bankability/FRAMEWORK.md`, sections 6 and 12.
- `bankability/README.md`, "Build it".
- `aissociate/assess.py`; `aissociate/standard.py`.
- `skill/aissociate/SKILL.md`, "Rules".
