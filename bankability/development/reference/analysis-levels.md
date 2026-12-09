---
title: Layers
about: concept
---

# Layers

## What it is

Every indicator belongs to one of four layers that are kept apart: the deal, each party on its own, the links, and the facility. A weak layer is not averaged away by a strong one. These are layers of the analysis, not the [layers of adjustment](customising-the-framework.md) of the list.

## What we know

**In the paper.** The paper does not name the four layers. It says that the boundary to use follows from the claim, since the consolidated group, the company that legally owes the debt and an emissions perimeter need not be the same, and that joint effects and feedback are looked at where the system as a whole shows them (paper, Annex A.2). Each risk is examined where it arises, and its consequences are traced (paper, section 3).

**In the list and the tool today.** The layer is a field of the [pillar](assessment-area.md) in `bankability/ddq/pillars.yaml`, not of the indicator. One pillar is in `deal`, six in `party`, one in `link` and one in `facility`. By the layer of their pillar, 5 indicators are in the deal, 47 in a party, 12 in the links and 8 in the facility. `FRAMEWORK.md` section 2 gives the question of each layer.

Pillar 6 is in `party`, but `FRAMEWORK.md` section 5 says "Party and deal", and `CAS_ES_SCREENING_001`, `CAS_IMPACT_001` and `CAS_OUTCOME_TARGET_001` apply to `deal`.

The tool does not read the field `layer`. They stay apart because the tool gives no overall verdict: each claim stands for each subject or link on its own. Where a claim is asked of several subjects, the count by pillar takes it once, at its worst (`aissociate/assess.py`, `view`). Which party is asked a pillar is the subject of [Perimeter](analysis-scope.md).

## Assumptions and open points

- The paper chooses the boundary by the claim, the list by the pillar. A joint effect across layers, such as a guarantor whose cash comes from the borrower (paper, Annex A.5), is tested inside one layer, by the risk signal `OBS_GTOR_005` and its test `OBS_GTOR_010`.
- The field `layer` is data that nothing uses. Undecided: whether it stays as documentation or the tool reads it.
- Proposal: let an indicator state its own layer where it differs from its pillar, and try it on `CAS_IMPACT_001`.

## Sources

- Paper, section 3, Annex A.2 and A.5.
- `bankability/FRAMEWORK.md`, sections 2 and 5.
- `bankability/ddq/pillars.yaml`.
- `aissociate/assess.py` (`view`).
