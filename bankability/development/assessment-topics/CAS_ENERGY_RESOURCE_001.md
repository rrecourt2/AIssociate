---
title: Power: resource
about: CAS_ENERGY_RESOURCE_001
---

# Power: resource

## What it is

The lender relies on a power project getting enough wind, sun, water or fuel to pay its debt service in full in every year of the loan, even in a year as poor as one in ten. A case at the single-year P90 in which the project cannot pay shows it wrong, and so does a fuel plant whose fuel no one is bound to deliver.

## At a glance

<!-- build:begin glance -->
- **Testable statement:** In every year of the loan the wind, sun, water or fuel will be enough to pay the debt service in full, even in a year as poor as one in ten.
- **Assessment area:** Business. **Asked of:** financed_project. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, modelled.
- **Applies only when:** OBS_SECTOR_002 is `power`; or OBS_ACTIVITY_001 is `power_for_sale`.
- **Checks:** 3 questions, 5 tests. With a condition of their own: 6 of 8.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_ERES_006 | question | yes/no |  | Does the plant draw its energy from a natural resource at its site (sun, wind, water or heat from the ground)? |
| OBS_ERES_001 | test | yes/no | OBS_ERES_006 is yes | Is the yield estimate based on resource data for the site itself (measurements on site, or long-term records ... |
| OBS_ERES_002 | test | yes/no | OBS_ERES_006 is yes | Has a specialist who is independent of the sponsor and the equipment supplier made or reviewed the energy ... |
| OBS_ERES_007 | question | number | OBS_ERES_006 is yes | What is the P90 annual energy yield (the yield the plant should exceed in nine years out of ten) as a share ... |
| OBS_ERES_008 | test | yes/no | OBS_ERES_006 is yes | Does the project still pay its debt service in full in every year of the loan if the yield is the single-year ... |
| OBS_ERES_010 | question | number | OBS_ERES_008 is answered | In the case run for OBS_ERES_008, what is the lowest yearly cover of debt service by cash flow available for ... |
| OBS_ERES_005 | test | yes/no |  | Do the projections lower the plant's output each year for the wear of the equipment, at a rate that the ... |
| OBS_ERES_009 | test | yes/no | OBS_ERES_006 is no | Is the fuel the plant needs secured under a signed supply contract, for the quantity the projections count on ... |
<!-- build:end -->

## What we know

**How it is tested today.** The indicator opens when OBS_SECTOR_002 is power, or when OBS_ACTIVITY_001 records `power_for_sale`, and is asked of the financed project. OBS_ERES_006 splits the route. For a plant on a natural resource, OBS_ERES_001 and OBS_ERES_002 ask what the yield estimate rests on, OBS_ERES_007 records the P90 as a share of the P50, and OBS_ERES_008 tests debt service at the single-year P90, keeping the yearly loss of output for wear that the projections assume. OBS_ERES_010 records the lowest cover in that case. A no to OBS_ERES_008 leads to [CAS_PROJECTIONS_001](CAS_PROJECTIONS_001.md) and to [CAS_DEBT_SERVICE_001](CAS_DEBT_SERVICE_001.md), where the reserve and the sponsor's undertaking are asked. For a plant that burns fuel, OBS_ERES_009 asks for a signed supply contract, and a no leads to [CAS_INPUT_CONC_001](CAS_INPUT_CONC_001.md). OBS_ERES_005, on wear, is asked of both. No mitigant is asked here.

**In the paper's terms.** A [robustness claim](../reference/testable-statement.md), modelled, with the lender's repayment at stake: the claim is about every future year, and its shock is a year as poor as one in ten. The basis follows OBS_ERES_008, a case run on a model, which decides the claim most directly for a plant on a natural resource. The other claim tests are observed: OBS_ERES_001, OBS_ERES_002 and OBS_ERES_005 on documents and the model's inputs, and OBS_ERES_009, which decides the claim for a fuel plant, on the contract. OBS_ERES_006 is [discovery](../reference/discovery.md); OBS_ERES_007 records a figure the test uses, and OBS_ERES_010 the margin (paper, Annex A.1, rule 6). All five checks with an assumption are [claim tests](../reference/test.md). The earlier reading of OBS_ERES_001, OBS_ERES_002, OBS_ERES_005 and OBS_ERES_009 as [risk signals](../reference/risk-signal.md) was not kept, because no test here can show that the exposure leaves the claim standing. A P90 drawn from regional data, or from the developer's own figures, is no sound base for OBS_ERES_008. A projection that ignores wear is not settled by OBS_ERES_008, which keeps the projections' own wear, and nothing here runs a case for a fuel plant. And fuel that no one is bound to deliver is tested for availability and price in CAS_INPUT_CONC_001, not here.

**What its tests can and cannot establish.** A yes to OBS_ERES_008 holds only under that P90, the wear the projections assume and the model it was run on (paper, section 6); OBS_ERES_010 shows how much room is left, and the institution may choose a harsher year. The P90 is only as good as the data and the review behind it, which is why OBS_ERES_001 and OBS_ERES_002 stand as tests of their own. Nothing tests a resource that declines over the life of the loan, such as a river whose flow falls or a wind farm built upwind. For a fuel plant this claim establishes only that a supplier is bound; whether the fuel arrives at a price the project can bear is left to CAS_INPUT_CONC_001.

**History.** OBS_ERES_007 replaced a check that asked for both yields in one answer (CHANGES.md, checks that were dropped). The power checks apply only to power since version 3.0.1, and are asked of the financed project since 4.1.0. The rebuild reworded the claim to a stated poor year and to debt service, asked OBS_ERES_008 to keep the projections' wear and to record its case, gave it its type and basis, added the margin OBS_ERES_010, and wrote down what not knowing means for each claim test (CHANGES.md, version 5.0.0). For the whole list, the indicator also opens where OBS_ACTIVITY_001 finds power sold by a business of another sector, or a plant for selling power that the loan pays for (CHANGES.md, version 5.0.0).

## Assumptions and open points

- A [mitigant](../reference/mitigation-measure.md) test on a debt service reserve, opened by a no to OBS_ERES_008, was not built: OBS_DS_MIT_001 in CAS_DEBT_SERVICE_001 asks it, and OBS_ERES_008 now leads there. That check does not yet open on OBS_ERES_008.
- A claim test for a fuel plant on debt service with less fuel or dearer fuel was not built: CAS_INPUT_CONC_001 tests the supply and the price of a critical input, and OBS_ERES_009 leads there.
- OBS_SECTOR_002 goes by where most of the profit comes from. A power plant financed for a business in another sector is now found by OBS_ACTIVITY_001 (`power_for_sale`), which opens this indicator. A plant whose power the business uses itself is not, and is asked nothing here.
- To confirm: the reworded claim, and the single-year P90 as the poor year. Some lenders size debt on a P99 for one year, or on a ten-year P90.
- To confirm: OBS_ERES_010 as the margin, recorded before any reserve is drawn, and OBS_ERES_008 keeping the wear the projections assume rather than a rate set by the lender.
- To confirm: that OBS_ERES_001, OBS_ERES_002, OBS_ERES_005 and OBS_ERES_009 stay claim tests and not risk signals.

## Sources

- Paper, section 5 (claim types), section 6 ("What a test can establish"), Annex A.1 (rules 3 and 6).
- CHANGES.md, versions 3.0.1, 4.0.1, 4.1.0 and 5.0.0.
