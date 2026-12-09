---
title: Perimeter
about: concept
---

# Perimeter

## What it is

The perimeter is the party or group whose cash repays the loan, and the business and its money are examined once, there. Each company inside it is examined on its own as a legal entity.

## What we know

**In the paper.** It matters where cash is earned, where assets are held and who is legally responsible. Group accounts can show ample cash and hide limits on moving it (paper, section 3). Which boundary is right follows from the claim. The consolidated group, the company that legally owes the debt, and the perimeter drawn for emissions or for connected clients need not be the same (paper, Annex A.2). That group cash gives the borrower access is an inference a test case should forbid (paper, Annex A.3).

**In the list and the tool today.** `FRAMEWORK.md` section 3 keeps apart the loan under review, the perimeter and the entity. A facility `relies_on` the perimeter, which then holds the role of repayment source. `bankability/ddq/pillars.yaml` sets `asked_of`: `perimeter` on six pillars with 48 indicators, though most indicators of the links pillar are asked of a link, and `entity` on people and governance with 11. In `targets` (`aissociate/assess.py`), a member of a group that holds the role is not asked a perimeter pillar. With `P-001` a member of `G-001` and the loan relying on `G-001`, `OBS_REV_004` is asked of `G-001` alone and `OBS_BOARD_001` of `P-001` alone (`tests/test_tool.py`, `test_who_is_asked`).

`OBS_WAYOUT_003` asks whether the borrower earns the cash itself. A no calls for a `relies_on` link and leads to `CAS_GROUP_LINK_001`, which examines an `owns` or `sponsors` link: whether cash goes up, and whether support comes down. Cedar Foods has no group and no `relies_on` link, so the borrower `P-001` is asked the perimeter pillars.

**In the guide.** What a group says does not answer a check asked of one of its companies unless it gives that company's own figure, document or site (`references/recording.md`).

## Assumptions and open points

- What was decided on it on 1 December 2026, and what was rejected: [who is asked stays with the pillar](../decisions/who-is-asked-stays-with-the-pillar.md).
- The list fixes the boundary by pillar, the paper by claim. An emissions or a connected-client perimeter has no place. See [layers](analysis-levels.md).
- A borrower tied to the group only by `member_of` is not asked `CAS_GROUP_LINK_001`, since that link brings no checks.
- Proposal: a [regression case](test-case.md) in which group cash is ample and the borrower's own is short, to see which checks catch it. See [inferences that must not be drawn](limits-of-inference.md).

## Sources

- Paper, section 3, Annex A.2 and A.3.
- `bankability/FRAMEWORK.md`, section 3.
- `bankability/ddq/pillars.yaml`.
- `aissociate/assess.py` (`targets`), `tests/test_tool.py`.
- `skill/aissociate/references/recording.md`.
