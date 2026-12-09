---
title: Layers of adjustment
about: concept
---

# Layers of adjustment

## What it is

The list is adjusted in three layers: the base for everyone, an institution's layer for all its deals, and a deal's layer for one deal. The tool applies them in that order on every run, and the files of the list are not edited.

## What we know

**In the paper.** An analyst can add a check on a contract, and institutions can keep their own versions (paper, section 5). A governance body could approve versioned changes to the common definitions, while institutions stay free to adapt theirs (paper, Annex A.1). A lesson from one deal need not become a universal rule (paper, Annex A.5).

**In the list and the tool today.** A deal folder holds `Internal/record/base.json`, `institution.json` and `deal.json`. `start` copies the base that comes with the tool, and the institution's file given with `--institution`. `effective` in `aissociate/standard.py` applies the institution's adjustments to the base, then the deal's. `adjust` can `add` a check or an indicator, `change` any field with `set`, `switch_off` (`not_now` or `not_for_this_deal`) and `switch_on`, `note` what is missing for one subject, and `lock`, in the institution's layer only. In the deal's layer every adjustment needs a reason, and a change or switch-off of what is locked is refused. A target can be a list entry, such as `stage:concept`. `upgrade` replaces `base.json`, applies the layers again, and prints a note for an adjustment that no longer applies.

`examples/institution.example.json` renames two [stages](stage.md) and locks OBS_SANC_001. `examples/cedar-foods/changes/4-adjust.json` switches off CAS_COVERAGE_001 for now, notes what is missing for OBS_REV_004, and adds a check of the deal's own to CAS_INPUT_CONC_001. Since standard 4.5.0 no check of the base has `after`, and a layer can still give one (`CHANGES.md`, 4.5.0).

**In the guide.** The analyst adjusts by saying so, with a reason. A check of the deal's own has an ID that starts with `DEAL_`. An adjustment for every deal belongs in the institution's layer, and the AI assistant tells the analyst (`skill/aissociate/references/standard.md`, "Adjusting").

## Assumptions and open points

- Moving an adjustment up to the institution's layer is done by hand (`docs/design.md`, section 12).
- The institution's layer can only be given at `start`.
- The institution's layer carries no version. The base has one.
- Proposal: when `upgrade` lists a changed check, say whether a layer adjusts it. Try it with the Cedar Foods adjustments.

## Sources

- Paper, section 5, Annex A.1 ("Learn by doing") and A.5
- `docs/design.md`, sections 6.2 and 12
- `aissociate/standard.py`: `adjust`, `effective`
- `skill/aissociate/references/standard.md`, "Adjusting"
- `examples/institution.example.json`, `examples/cedar-foods/changes/4-adjust.json`
