---
title: Testable statement
about: reference
---

# Testable statement

A testable statement defines a condition, assumption or target that evidence or a specified model can challenge. Each assessment topic makes one about a deal, and its checks try to show it false.

[What needs to be true?](../explanations/what-needs-to-be-true.md) explains this with an example.

## Rules

- **In the methodology paper.** A testable statement names whose objective is at stake, the exposure or outcome, the conditions, and the date or period (paper, section 5 and Annex A.1 rule 1). It has one of three types: a necessary condition, a resilience assumption or an outcome target. Its basis is observed or modelled. A necessary condition not met means the objective cannot be met as specified; a failed resilience assumption does not rule the investment out by itself (paper, section 5). The worked examples on customer dependency, worker safety and resource efficiency show one type each (paper, section 6). The paper calls a testable statement a claim, and a resilience assumption a robustness claim.
- **Fields of a topic.** Each assessment topic has one `testable_statement`, a `title`, an `applies_to` and a `due_by` (`bankability/README.md`, "An assessment topic"). The statement is what the lender depends on (`FRAMEWORK.md`, section 6).
- **Type and basis.** Each topic also has a `statement_type` and a `basis`.
- **Objective.** The [objective](objective.md) at stake is the lender's repayment or recovery, unless the statement says otherwise ([The type of a claim is in the list](../decisions/the-type-of-a-claim-stays-a-reading.md)).
- **Conditions.** The conditions of a statement are in its words or its checks: the depth of the fall in currency that CAS_FX_001 speaks of is in OBS_FX_009.
- **Due by.** `due_by` is the stage by which the checks are ideally answered, not the time the statement is about.
- **Status.** The tool works out an [assessment status](assessment-status.md) for each entity or relationship the topic is asked about.
- **In the guide.** The AI assistant starts from the assessment topics the deal turns on (`skill/aissociate/SKILL.md`, "Follow the deal, not the framework's order").

## Where it is implemented

- 72 assessment topics, each with one `testable_statement`.
- 40 statements are necessary conditions, 31 resilience assumptions and one an outcome target; 55 are observed and 17 modelled (`CHANGES.md`, version 5.0.0).
- CAS_ES_SCREENING_001 is a necessary condition, and CAS_FX_001 a modelled resilience assumption.
- `aissociate/assess.py`: `assess_topics` (the assessment status of each topic, for each entity or relationship it is asked about).
- `aissociate/pages.py`: `status_of` (the status as shown: an adverse finding by statement type and basis).

## Open points

- What was decided on it on 1 December 2026, and what was rejected: [The type of a claim is in the list](../decisions/the-type-of-a-claim-stays-a-reading.md).
- A necessary condition not met has the same status as a failed resilience assumption: an adverse finding. Since version 6.0.0 the tool adds "condition not met". The guide tells the AI assistant to name it first (`skill/aissociate/references/framework.md`, "Assessment topics"). The paper keeps necessary conditions not met visible (paper, section 5).
- Some statements join several. CAS_IMPACT_001 holds three: additionality, a measurable impact and the lender's climate commitment.
- Undecided: where the date or period of a statement is kept.

## Sources

- Paper, sections 5 and 6, and Annex A.1 rule 1.
- `bankability/FRAMEWORK.md`, section 6.
- `bankability/README.md`, "An assessment topic".
- `aissociate/framework.json`; `aissociate/assess.py`, `assess_topics`; `aissociate/pages.py`, `status_of`.
- `skill/aissociate/SKILL.md`; `bankability/CHANGES.md`, versions 5.0.0 and 6.0.0.
