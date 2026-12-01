---
title: Requirement
about: concept
---

# Requirement

## What it is

A requirement is a law, a policy or a standard that the lender must meet, and it is the second reason for a check to apply. Sanctions screening and an environmental and social assessment are examples.

## What we know

**In the paper.** A lender may require sanctions screening or an E&S assessment before any exposure is known (paper, section 3). Requirements can activate checks, and mandatory approvals and legal conditions govern decisions and disbursements (paper, Annex A.4, the "Procedural" row). Neither an index nor a mapping activates a check, and a mapping does not establish compliance (paper, Annex A.4). The IFC Performance Standards can serve as a reference index: an applicable obligation activates checks without a recorded exposure, and being in the index does not. Example B bears on PS2 without establishing compliance with it (paper, Annex B). See [Index and mapping](index-and-mapping.md).

**In the list and the tool today.** No field names a requirement. In our reading, one enters in two ways. A check without a condition is asked of every deal: OBS_SANC_001, the sanctions screening of CAS_SANCTIONS_001, is asked of each role its `applies_to` names. And the institution's layer can add checks and lock one: `adjust` in `aissociate/standard.py` accepts `lock` only there, with a reason, and then refuses a deal's `change` or `switch_off`. Nothing is locked by default (`docs/design.md`, section 6.2). The invented institution layer in `examples/` locks OBS_SANC_001. `assess` does not let a decision settle a locked check for one subject. The independent E&S assessment, OBS_ES_005, is asked only when OBS_ES_004 gives category A. OBS_ESG_MANDATE_001 asks what the lender's mandate requires, and no check depends on its answer.

## Assumptions and open points

- A lock does not make a check apply; its reason, in free text, is all that names the requirement.
- The paper suggests a policy wiki to keep institutional requirements apart from findings (paper, section 2). The tool has the institution's layer only: see [Layers of adjustment](layers-of-adjustment.md).
- Proposal: a second `when` on OBS_ES_005, the answer `dfi_impact` to OBS_ESG_MANDATE_001, whatever the category. Try it on Cedar Foods.
- Undecided: whether a requirement becomes a record with an edition, as the mapping to PS2 (2012) suggests.

## Sources

- Paper, sections 2 and 3, Annex A.4 and Annex B
- `docs/design.md`, section 6.2
- `aissociate/standard.py`: `adjust`; `aissociate/assess.py`: `assess`
- `examples/institution.example.json`
- `bankability/ddq/indicators/6-es-impact/CAS_ES_SCREENING_001.yaml`
