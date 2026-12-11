---
title: Analysis levels
about: reference
---

# Analysis levels

Every assessment topic belongs to one of four analysis levels that are kept apart: the deal, each party on its own, the relationships, and the facility. [Understanding the investment](../explanations/understanding-the-investment.md) explains this with an example.

## Rules

- **In the methodology paper.** The paper does not name the four levels. It says that the boundary to use follows from the testable statement (the paper's "claim"), since the consolidated group, the company that legally owes the debt and an emissions boundary need not be the same, and that joint effects and feedback are looked at where the system as a whole shows them (paper, Annex A.2). Each risk is examined where it arises, and its consequences are traced (paper, section 3).
- **No averaging.** A weak level is not averaged away by a strong one.
- **Not adjustments.** These are levels of the analysis, distinct from the adjustments described in [Customising the framework](customising-the-framework.md).
- **Level of a topic.** The analysis level is the field `analysis_level` of the [assessment area](assessment-area.md), not of the topic. The levels of the topics follow from the level of their area.
- **Question of each level.** `FRAMEWORK.md` section 2 gives the question of each level.
- **Area 6.** Area 6 is at `party`, but `FRAMEWORK.md` section 5 says "Party and deal", and `CAS_ES_SCREENING_001`, `CAS_IMPACT_001` and `CAS_OUTCOME_TARGET_001` apply to `deal`.
- **The tool does not read the field.** The tool does not read the field `analysis_level`. The levels stay apart because the tool gives no overall verdict: each topic has its own assessment status for each entity or relationship.
- **Count by area.** Where a topic is asked of several entities, the count by area takes it once, at its worst.
- **Which party is asked.** Which party is asked an area is the subject of [Analysis scope](analysis-scope.md).

## Where it is implemented

- `bankability/framework/assessment-areas.yaml`: the field `analysis_level` of each assessment area. One area is at the level `deal`, six at `party`, one at `relationship` and one at `facility`. By the level of their area, 5 topics are at the deal, 47 at a party, 12 at the relationships and 8 at the facility.
- `aissociate/assess.py`: `view`, which takes a topic asked of several entities once, at its worst, in the count by area.

## Open points

- The paper chooses the boundary by the testable statement, the framework by the assessment area. A joint effect across levels, such as a guarantor whose cash comes from the borrower (paper, Annex A.5), is tested inside one level, by the risk signal `OBS_GTOR_005` and its test `OBS_GTOR_010`.
- The field `analysis_level` is data that nothing uses. Undecided: whether it stays as documentation or the tool reads it.
- Proposal: let a topic state its own analysis level where it differs from its area, and try it on `CAS_IMPACT_001`.

## Sources

- Paper, section 3, Annex A.2 and A.5.
- `bankability/FRAMEWORK.md`, sections 2 and 5.
- `bankability/framework/assessment-areas.yaml`.
- `aissociate/assess.py` (`view`).
- `bankability/CHANGES.md`, version 6.0.0.
