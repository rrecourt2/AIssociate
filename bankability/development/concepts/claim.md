---
title: Claim
about: concept
---

# Claim

## What it is

A claim is the one statement an indicator makes about a deal, written so that evidence can show it to be false. Its checks try to disprove it.

## What we know

**In the paper.** A claim names whose objective is at stake, the exposure or outcome, the conditions, and the date or period (paper, section 5 and Annex A.1 rule 1). It has one of three types: a necessary condition, a robustness claim or an outcome target. Its basis is observed or modelled. A failed necessary condition means the objective cannot be met as specified; a failed robustness claim does not rule the investment out by itself (paper, section 5). The worked examples on customer dependence, worker safety and resource efficiency show one type each (paper, section 6).

**In the list and the tool today.** Each of the 70 indicators has one `claim`, a `title`, an `applies_to` and a `due_by` (`bankability/README.md`, "An indicator"). The claim is what the lender relies on (`FRAMEWORK.md`, section 6). The list has no field for the type or the basis. The conditions are in its words or its checks: the depth of the fall in currency that CAS_FX_001 speaks of is in OBS_FX_009. `due_by` is the stage by which the checks are ideally answered, not the time the claim is about. The tool works out a [headline state](headline-state.md) for each subject or link the claim is asked about.

**In the guide.** The AI assistant starts from the claims the deal turns on (`skill/aissociate/SKILL.md`, "Follow the deal, not the list").

## Assumptions and open points

- What was decided on it on 1 December 2026, and what was rejected: [the type of a claim stays a reading](../decisions/the-type-of-a-claim-stays-a-reading.md).
- With no type, a failed necessary condition shows as challenged, like a failed robustness claim. The paper keeps failed necessary conditions visible (paper, section 5).
- A reading, not in the list: CAS_ES_SCREENING_001 is a necessary condition and CAS_FX_001 a robustness claim.
- Some claims join several statements. CAS_IMPACT_001 holds three: additionality, a measurable impact and the lender's climate commitment.
- Undecided: where the date or period of a claim, and whose [objective](objective.md) it is, are kept.
- Proposal: give CAS_FX_001 a `type` and a `basis`, and see on Cedar Foods whether the AI assistant reads a challenge on it differently.

## Sources

- Paper, sections 5 and 6, and Annex A.1 rule 1.
- `bankability/FRAMEWORK.md`, section 6.
- `bankability/README.md`, "An indicator".
- `aissociate/standard.json`; `aissociate/assess.py`, `claims`.
- `skill/aissociate/SKILL.md`.
