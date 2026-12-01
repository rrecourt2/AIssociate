---
title: Power: resource
about: CAS_ENERGY_RESOURCE_001
---

# Power: resource

## What it is

The lender relies on a power project getting the wind, sun, water or fuel that its projections count on, in every year of the loan. A year as poor as one in ten in which the project cannot pay its debt service shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The wind, sun, water or fuel will be there, year after year, in the quantity the projections count on.
- **Pillar:** Business. **Asked of:** financed_project. **Ideally by:** Due diligence.
- **Applies only when:** OBS_SECTOR_002 is `power`.
- **Checks:** 2 questions, 5 tests. With a condition of their own: 5 of 7.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_ERES_006 | question | yes/no |  | Does the plant draw its energy from a natural resource at its site (sun, wind, water or heat from the ground)? |
| OBS_ERES_001 | test | yes/no | OBS_ERES_006 is yes | Is the yield estimate based on resource data for the site itself (measurements on site, or long-term records ... |
| OBS_ERES_002 | test | yes/no | OBS_ERES_006 is yes | Has a specialist who is independent of the sponsor and the equipment supplier made or reviewed the energy ... |
| OBS_ERES_007 | question | number | OBS_ERES_006 is yes | What is the P90 annual energy yield (the yield the plant should exceed in nine years out of ten) as a share ... |
| OBS_ERES_008 | test | yes/no | OBS_ERES_006 is yes | Does the project still pay its debt service in full in every year of the loan if the yield is the single-year ... |
| OBS_ERES_005 | test | yes/no |  | Do the projections lower the plant's output each year for the wear of the equipment, at a rate that the ... |
| OBS_ERES_009 | test | yes/no | OBS_ERES_006 is no | Is the fuel the plant needs secured under a signed supply contract, for the quantity the projections count on ... |
<!-- build:end -->

## What we know

**How it is tested today.** OBS_ERES_006 splits the route. For a plant on a natural resource, OBS_ERES_001 and OBS_ERES_002 ask what the yield estimate rests on, OBS_ERES_007 records the P90 as a share of the P50, and OBS_ERES_008 asks whether debt service is paid in full at the single-year P90. A no there leads to [CAS_PROJECTIONS_001](CAS_PROJECTIONS_001.md). For a plant that burns fuel, OBS_ERES_009 asks for a signed supply contract. OBS_ERES_005, on wear, is asked of both. No mitigant follows a test that goes against the claim.

**In the paper's terms.** Our reading: a [robustness claim](../concepts/claim.md), modelled. The wording names no shock. The reading takes it from the assumption of OBS_ERES_008: a year as poor as one in ten. The lender's repayment is at stake. OBS_ERES_006 and OBS_ERES_007 are [discovery](../concepts/discovery.md). OBS_ERES_008 is the one [claim test](../concepts/claim-test.md). OBS_ERES_001 and OBS_ERES_002 are [risk signals](../concepts/risk-signal.md) on the quality of the estimate. OBS_ERES_005 is a risk signal: the resource can be there while the plant turns less of it into power. So is OBS_ERES_009: fuel bought without a contract can still arrive. Today each of these marks the claim challenged.

**What its tests can and cannot establish.** A yes to OBS_ERES_008 holds only under that P90 and the model it was run on (paper, section 6). The yes/no hides the lowest cover and the yield at which it falls below one. One poor year is tested, not two in a row or a resource that declines. For a fuel plant nothing tests debt service when fuel is short or dear.

**History.** OBS_ERES_007 replaced a check that asked for both yields in one answer (CHANGES.md, version 4.0.1). Since version 3.0.1 the power checks apply only to power, and since 4.1.0 they are asked of the financed project (CHANGES.md, versions 3.0.1 and 4.1.0).

## Assumptions and open points

- Read to the letter, the claim fails in about half the years where the projections use the P50. Proposal: reword it as robustness to a stated poor year.
- Proposal: a [mitigant](../concepts/mitigant.md) test on a debt service reserve, opened by a no to OBS_ERES_008.
- Proposal: a claim test for a fuel plant, on debt service with less fuel or dearer fuel.
- OBS_SECTOR_002 is asked of the deal and goes by where most of the profit comes from. The guide says to record it for one party alone where that party differs, and says nothing of a financed project. A power plant financed for a business in another sector may then not be asked these checks. To confirm.

## Sources

- Paper, section 5 (claim types), section 6 ("What a test can establish").
- CHANGES.md, versions 3.0.1, 4.0.1 and 4.1.0.

