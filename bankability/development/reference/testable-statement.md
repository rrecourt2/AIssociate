---
title: Claim
about: concept
---

# Claim

## What it is

A claim is the one statement an indicator makes about a deal, written so that evidence can show it to be false. Its checks try to disprove it.

## What we know

**In the paper.** A claim names whose objective is at stake, the exposure or outcome, the conditions, and the date or period (paper, section 5 and Annex A.1 rule 1). It has one of three types: a necessary condition, a robustness claim or an outcome target. Its basis is observed or modelled. A failed necessary condition means the objective cannot be met as specified; a failed robustness claim does not rule the investment out by itself (paper, section 5). The worked examples on customer dependence, worker safety and resource efficiency show one type each (paper, section 6).

**In the list and the tool today.** Each of the 72 indicators has one `claim`, a `title`, an `applies_to` and a `due_by` (`bankability/README.md`, "An indicator"). The claim is what the lender relies on (`FRAMEWORK.md`, section 6). Each also has a `type` and a `basis`: 40 claims are necessary conditions, 31 robustness claims and one an outcome target, 55 observed and 17 modelled (`CHANGES.md`, version 5.0.0). CAS_ES_SCREENING_001 is a necessary condition, and CAS_FX_001 a modelled robustness claim. The [objective](objective.md) at stake is the lender's repayment or recovery, unless the claim says otherwise ([the type of a claim is in the list](../decisions/the-type-of-a-claim-stays-a-reading.md)). The conditions of a claim are in its words or its checks: the depth of the fall in currency that CAS_FX_001 speaks of is in OBS_FX_009. `due_by` is the stage by which the checks are ideally answered, not the time the claim is about. The tool works out a [headline state](assessment-status.md) for each subject or link the claim is asked about.

**In the guide.** The AI assistant starts from the claims the deal turns on (`skill/aissociate/SKILL.md`, "Follow the deal, not the list").

## Assumptions and open points

- What was decided on it on 1 December 2026, and what was rejected: [the type of a claim is in the list](../decisions/the-type-of-a-claim-stays-a-reading.md).
- A failed necessary condition shows as challenged, like a failed robustness claim. The guide tells the AI assistant to name it first (`references/standard.md`, "Claims"). The paper keeps failed necessary conditions visible (paper, section 5).
- Some claims join several statements. CAS_IMPACT_001 holds three: additionality, a measurable impact and the lender's climate commitment.
- Undecided: where the date or period of a claim is kept.

## Sources

- Paper, sections 5 and 6, and Annex A.1 rule 1.
- `bankability/FRAMEWORK.md`, section 6.
- `bankability/README.md`, "An indicator".
- `aissociate/standard.json`; `aissociate/assess.py`, `claims`.
- `skill/aissociate/SKILL.md`.
