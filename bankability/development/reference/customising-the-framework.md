---
title: Customising the framework
about: reference
---

# Customising the framework

The framework is customised at three levels: the base framework for everyone, the institution's adjustments for all its deals, and the deal's adjustments for one deal. [Adapting the framework to an institution](../explanations/adapting-the-framework.md) explains this with an example.

## Rules

- **In the methodology paper.** An analyst can add a check on a contract, and institutions can keep their own versions (paper, section 5). A governance body could approve versioned changes to the common definitions, while institutions stay free to adapt theirs (paper, Annex A.1). A lesson from one deal need not become a universal rule (paper, Annex A.5).
- **Order.** The tool applies the base framework, the institution's adjustments and the deal's adjustments in that order on every run, and the files of the framework are not edited.
- **Files.** A deal folder holds `Internal/record/base.json`, `institution.json` and `deal.json`. `start` copies the base framework that comes with the tool, and the institution's file given with `--institution`. A file that uses the names of an earlier version is taken to the names of this one, and `start` says so.
- **Kinds of adjustment.** `adjust` can `add` a check or an assessment topic, `change` any field with `set`, `switch_off` (`not_now` or `not_for_this_deal`) and `switch_on`, `note` what is missing for one entity, and `lock`, in the institution's adjustments only.
- **Reasons and locks.** In the deal's adjustments every adjustment needs a reason, and a change or switch-off of what is locked is refused. A target can be an entry of the framework, such as `stage:concept`.
- **Upgrade.** `upgrade` replaces `base.json` and applies the adjustments again. An adjustment that no longer applies shows as a note on the framework in `status`.
- **`after`.** Since version 4.5.0 no check of the base framework has `after`, and an adjustment can still give one (`CHANGES.md`, version 4.5.0).
- **In the guide.** The analyst adjusts by saying so, with a reason. A check of the deal's own has an ID that starts with `DEAL_`. An adjustment for every deal belongs in the institution's adjustments, and the AI assistant tells the analyst (`skill/aissociate/references/framework.md`, "Adjusting").

## Where it is implemented

- `aissociate/framework.py`: `effective` applies the institution's adjustments to the base, then the deal's.
- `examples/institution.example.json` renames two [stages](stage.md) and locks OBS_SANC_001.
- `examples/cedar-foods/changes/4-adjust.json` switches off CAS_COVERAGE_001 for now, notes what is missing for OBS_REV_004, and adds a check of the deal's own to CAS_INPUT_CONC_001.

## Open points

- Moving an adjustment up to the institution's adjustments is done by hand (`docs/design.md`, section 12).
- The institution's adjustments can only be given at `start`.
- The institution's adjustments carry no version. The base framework has one.
- Proposal: when `upgrade` lists a changed check, say whether an adjustment touches it. Try it with the Cedar Foods adjustments.

## Sources

- Paper, section 5, Annex A.1 ("Learn by doing") and A.5
- `docs/design.md`, sections 6.2 and 12
- `aissociate/framework.py`: `adjust`, `effective`
- `skill/aissociate/references/framework.md`, "Adjusting"
- `examples/institution.example.json`, `examples/cedar-foods/changes/4-adjust.json`
- `bankability/CHANGES.md`, versions 4.5.0 and 6.0.0
