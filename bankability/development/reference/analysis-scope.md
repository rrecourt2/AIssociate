---
title: Analysis scope
about: reference
---

# Analysis scope

The analysis scope is the set of entities, relationships, period and assumptions to which a finding or a check applies. Its use for repayment is the repayment scope: the party or group whose cash repays the loan. [Understanding the investment](../explanations/understanding-the-investment.md) explains this with an example.

## Rules

- **In the methodology paper.** It matters where cash is earned, where assets are held and who is legally responsible. Group accounts can show ample cash and hide limits on moving it (paper, section 3). Which boundary is right follows from the testable statement (the paper's "claim"). The consolidated group, the company that legally owes the debt, and the boundary drawn for emissions or for connected clients need not be the same (paper, Annex A.2). That group cash gives the borrower access is an inference a test case should forbid (paper, Annex A.3).
- **Repayment scope.** In the repayment scope the business and its money are examined once, while each company inside it is examined on its own as a legal entity.
- **Three things kept apart.** `FRAMEWORK.md` section 3 keeps apart the loan under review, the repayment scope and the legal entity. A facility `relies_on` the repayment scope, which then holds the role `repayment_source`.
- **Who is asked.** `bankability/framework/assessment-areas.yaml` sets `asked_of`: `repayment_scope` on six assessment areas with 48 topics, though most topics of the area Relationships are asked of a relationship, and `legal_entity` on People and governance with 11.
- **Members of a group.** A member of a group that holds the role is not asked a topic of an area asked of the repayment scope (`targets`). With `P-001` a member of `G-001` and the loan relying on `G-001`, `OBS_REV_004` is asked of `G-001` alone and `OBS_BOARD_001` of `P-001` alone (`tests/test_tool.py`, `test_who_is_asked`).
- **The way out.** `OBS_WAYOUT_003` asks whether the borrower earns the cash itself. A no calls for a `relies_on` relationship and leads to `CAS_GROUP_LINK_001`, which examines an `owns` or `sponsors` relationship: whether cash goes up, and whether support comes down.
- **In the guide.** What a group says does not answer a check asked of one of its companies unless it gives that company's own figure, document or site (`references/recording.md`, "The repayment scope").

## Where it is implemented

- `aissociate/assess.py`: `targets`, which decides who is asked a topic.
- `bankability/framework/assessment-areas.yaml`: `asked_of` on each assessment area.
- `tests/test_tool.py`: `test_who_is_asked`.
- In the invented Cedar Foods deal there is no group and no `relies_on` relationship, so the borrower `P-001` is asked the areas of the repayment scope.

## Open points

- What was decided on it on 1 December 2026, and what was rejected: [Who is asked stays with the pillar](../decisions/who-is-asked-stays-with-the-pillar.md).
- The framework fixes the boundary by assessment area, the paper by testable statement. An emissions or a connected-client boundary has no place. See [Analysis levels](analysis-levels.md).
- A borrower tied to the group only by `member_of` is not asked `CAS_GROUP_LINK_001`, since that type of relationship brings no checks.
- Proposal: a [test case](test-case.md) in which group cash is ample and the borrower's own is short, to see which checks catch it. See [Limits of inference](limits-of-inference.md).

## Sources

- Paper, section 3, Annex A.2 and A.3.
- `bankability/FRAMEWORK.md`, section 3.
- `bankability/framework/assessment-areas.yaml`.
- `aissociate/assess.py` (`targets`), `tests/test_tool.py`.
- `skill/aissociate/references/recording.md`.
- `bankability/CHANGES.md`, version 6.0.0.
