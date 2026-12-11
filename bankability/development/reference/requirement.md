---
title: Requirement
about: reference
---

# Requirement

A requirement is a law, a policy or a standard that the lender must meet, and it is the second reason for a check to apply. Sanctions screening and an environmental and social assessment are examples. [When is a check relevant?](../explanations/when-is-a-check-relevant.md) explains how requirements and exposures make checks apply.

## Rules

- **In the methodology paper.** A lender may require sanctions screening or an E&S assessment before any exposure is known (paper, section 3). Requirements can activate checks. Neither an index nor the roadmap activates or closes one, and a mapping does not establish compliance (paper, Annex A.4). The IFC Performance Standards can serve as a reference index: an applicable obligation activates checks without a recorded exposure, and being in the index does not. Example B bears on PS2 without establishing compliance with it (paper, Annex B). See [Index and mapping](index-and-mapping.md).
- **No field names a requirement.** In our reading, one enters in two ways.
  - A check without a condition is asked of every deal: OBS_SANC_001, the sanctions screening of CAS_SANCTIONS_001, is asked of each role its topic's `applies_to` names.
  - The institution's adjustments can add checks and lock one. `adjust` accepts `lock` only there, with a reason, and then refuses a deal's `change` or `switch_off`. Nothing is locked by default (`docs/design.md`, section 6.2).
- **A locked check.** `assess` does not let a decision close a locked check for one entity.
- **Independent assessment.** The independent E&S assessment, OBS_ES_005, is a test of CAS_ES_SCREENING_001, asked only when OBS_ES_003 or OBS_ES_004 goes against its assumption.
- **Mandate.** OBS_ESG_MANDATE_001 asks what the lender's mandate requires, and CAS_IMPACT_001 and CAS_OUTCOME_TARGET_001 apply only when it is `dfi_impact` (CHANGES.md, version 5.0.0).

## Where it is implemented

- `aissociate/framework.py`: `adjust` (the `lock` adjustment).
- `aissociate/assess.py`: `assess` (the locked check).
- The invented institution's adjustments in `examples/` lock OBS_SANC_001.

## Open points

- A lock does not make a check apply. Its reason, in free text, is all that names the requirement.
- The paper suggests a policy wiki to keep institutional requirements apart from findings (paper, section 2). The tool has the institution's adjustments only: see [Customising the framework](customising-the-framework.md).
- A mandate that calls for an independent assessment whatever the category cannot open OBS_ES_005: it is asked only when OBS_ES_003 or OBS_ES_004 goes against its assumption.
- Undecided: whether a requirement becomes a record with an edition, as the mapping to PS2 (2012) suggests.

## Sources

- Paper, sections 2 and 3, Annex A.4 and Annex B
- `docs/design.md`, section 6.2
- `aissociate/framework.py`: `adjust`; `aissociate/assess.py`: `assess`
- `examples/institution.example.json`; `bankability/README.md`, "A check"
- `bankability/framework/assessment-topics/6-es-impact/CAS_ES_SCREENING_001.yaml`
