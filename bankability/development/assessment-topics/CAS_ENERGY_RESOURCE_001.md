---
title: Power: resource
about: CAS_ENERGY_RESOURCE_001
---

# Power: resource

<!-- build:begin description -->
The output of a wind, solar or hydro plant follows the weather, and a thermal plant runs only while its fuel arrives. The questions are whether the yield estimate rests on site data reviewed by an independent specialist, and whether debt service could be paid in a poor year as well as an average one. Equipment wear and the fuel supply contract are examined too.
<!-- build:end -->

This topic applies to a power plant that sells its electricity, whether the borrower is a power company or a business in another sector that has built a plant to sell power. It is asked of the plant that the loan pays for.

## How a yield estimate is built

A wind, solar or hydro plant has no fuel bill, but it cannot choose how much it generates. Its revenue rests on an energy yield assessment: an estimate of the electricity the plant will produce in a year, built from data on the resource at the site, a model of the plant and its losses, and a long-term record that puts the measured period in context. The data decide the quality of the estimate. For wind, that means measurement at or near the height of the turbine hubs, since readings at a nearby airport say little about the wind on a ridge. For water, it means river flows over many years, and for sun, satellite records checked against measurement on the ground. A year of site data is the least that specialists accept. An estimate built on regional averages, or produced by the developer or the equipment supplier's own software, has nothing beneath it that an independent specialist has checked.

The assessment gives a range rather than a single figure. The P50 is the yield the plant is as likely to exceed as to miss; the P90 is the yield it should exceed in nine years out of ten. The further the P90 lies below the P50, the less certain the estimate. A P90 for a single year is lower than one averaged over ten years, because good and poor years partly cancel over a decade, and it is a single year that has to pay a single year's debt service.

## Sizing the debt to a poor year

Take an illustrative wind farm with a P50 of 200 gigawatt hours and a single-year P90 of 172, selling at a fixed 70 per megawatt hour, with operating costs of 4.0 million a year and debt service of 7.0 million a year. At the P50 it earns 14.0 million and covers its debt service 1.43 times. At the P90 it earns about 12.0 million and covers it 1.15 times: it still pays, with little room. Cover falls to one at about 157 gigawatt hours, 79 per cent of the P50. Under a fixed tariff the quantity generated is what moves revenue, so that figure says more than the yes or no. Where a poor year does not pay, the usual answers are less debt, repayments shaped to the expected yield, or a debt service reserve that carries the project through.

Equipment also wears. Solar panels lose a little output every year, and turbines and engines lose efficiency as they age. A projection that holds output flat for the life of the loan counts on more in later years than the plant will give.

## Plants that burn fuel

A thermal plant controls its output but has to buy what it burns. Its resource is a supply contract: a supplier bound to deliver the quantity the projections count on until the loan is repaid. That holds for gas, coal and oil, and for fuel that is grown or collected, such as biomass, whose supply can be as seasonal as a harvest. A contract shorter than the loan, or for less than the plan needs, leaves the plant to the market for its fuel.

## How the framework examines it

The assumption is decided on a modelled case. A first question splits the route. For a plant on a natural resource, two tests ask whether the yield estimate rests on a year or more of site data and was made or reviewed by an independent specialist. A question records the P90 as a share of the P50, and the decisive test asks whether debt service is paid in full in every year at the single-year P90, on the party's model run by the lender or an adviser. A question records the lowest cover in that case. For a plant that burns fuel, one test asks for a signed supply contract. A test on wear is asked of both, and no mitigation check is asked.

<!-- build:begin glance -->
- **Assumption:** In every year of the loan the wind, sun, water or fuel will be enough to pay the debt service in full, even in a year as poor as one in ten.
- **Assessment area:** Business. **Asked of:** financed_project. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, modelled.
- **Applies only when:** OBS_SECTOR_002 is `power`; or OBS_ACTIVITY_001 is `power_for_sale`.
- **Matters more when:**
  - OBS_LIFECYCLE_001 is `greenfield`. There is no operating record, so the yield estimate is the only measure of the resource.
  - OBS_CASHFLOW_BASIS_001 is `contracted`. A fixed price leaves the quantity generated as the main thing that can move revenue.
- **Looked at again when a new source arrives:**
  - Technical feasibility. A new yield study or a longer measurement record can move the estimate and its uncertainty.
  - Supply agreement. A new or amended fuel contract changes the quantity and the term that are secured.
- **Leads to:**
  - [Projections and downside](CAS_PROJECTIONS_001.md), when OBS_ERES_008 is no. The downside case has to show what a poor resource year does to debt service.
  - [Cash flow against debt service](CAS_DEBT_SERVICE_001.md), when OBS_ERES_008 is no. A debt service reserve or a sponsor's undertaking may carry the project through a poor year.
  - [Key supplier](CAS_SUPPLIER_LINK_001.md), when OBS_ERES_009 is yes. The contract is worth what the supplier can deliver.
  - [Inputs and suppliers](CAS_INPUT_CONC_001.md), when OBS_ERES_009 is no. Fuel bought without a contract is exposed to price and to availability.
- **Checks:** 3 questions, 5 tests. Conditional: 6 of 8.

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

A poor year that does not pay goes into the downside case under [Projections and downside](CAS_PROJECTIONS_001.md), and the reserve or a sponsor's undertaking that might carry it is asked under [Cash flow against debt service](CAS_DEBT_SERVICE_001.md). A fuel contract is worth what the supplier can deliver, examined under [Key supplier](CAS_SUPPLIER_LINK_001.md); fuel bought without one is tested for price and availability under [Inputs and suppliers](CAS_INPUT_CONC_001.md). Whether the power reaches the grid and is paid for is the subject of [Power: generation and sale](CAS_ENERGY_GENERATION_001.md).

## Limits and open questions

- **One poor year, on one model.** A favourable case holds only under the single-year P90, the wear the projections assume and the model it was run on. Some lenders size debt on a P99 for one year or a ten-year P90; the institution may choose a harsher year, and the lowest cover shows how much room is left.
- **The estimate is only as good as its data.** That is why the site data and the independent review are tests of their own, not inputs to the case.
- **A declining resource.** Nothing tests a resource that falls over the life of the loan, such as a river whose flow declines or a wind farm built upwind of the plant.
- **Fuel plants.** For a plant that burns fuel the topic establishes only that a supplier is bound. Whether the fuel arrives at a price the plant can bear is examined elsewhere, and no case is run here on less fuel or dearer fuel.
- **Power for own use.** A plant whose power the business uses itself is not asked this topic.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic opens when OBS_SECTOR_002 is power or OBS_ACTIVITY_001 records `power_for_sale`. OBS_ERES_006 is [discovery](../reference/discovery.md) and splits the route; OBS_ERES_005 is asked on both. The basis follows OBS_ERES_008, which decides the topic most directly for a plant on a natural resource; OBS_ERES_009 decides it for a fuel plant on the contract. OBS_ERES_007 records a figure the test uses, and OBS_ERES_010 the margin (paper, Annex A.1, rule 6). The earlier reading of OBS_ERES_001, OBS_ERES_002, OBS_ERES_005 and OBS_ERES_009 as [risk signals](../reference/risk-signal.md) was not kept, because no test here can show that the exposure leaves the assumption standing. A P90 drawn from regional data, or from the developer's own figures, is no sound base for OBS_ERES_008. A projection that ignores wear is not settled by OBS_ERES_008, which keeps the projections' own wear, and nothing here runs a case for a fuel plant. Fuel that no one is bound to deliver is tested for availability and price in CAS_INPUT_CONC_001, not here.

**History.** OBS_ERES_007 replaced a check that asked for both yields in one answer (`bankability/CHANGES.md`, checks that were dropped). The power checks apply only to power since version 3.0.1, and are asked of the financed project since 4.1.0. Version 5.0.0 reworded the assumption to a stated poor year and to debt service, asked OBS_ERES_008 to keep the projections' wear and to record its case, gave it its type and basis, added the margin OBS_ERES_010, wrote down what not knowing means for each test, and opened the topic also where OBS_ACTIVITY_001 finds power sold by a business of another sector, or a plant for selling power that the loan pays for (`bankability/CHANGES.md`, version 5.0.0).

**Open points.**

- A [mitigation check](../reference/mitigation-measure.md) on a debt service reserve, opened by a no to OBS_ERES_008, was not built: OBS_DS_MIT_001 in CAS_DEBT_SERVICE_001 asks it, and OBS_ERES_008 now leads there. That check does not yet open on OBS_ERES_008.
- A test for a fuel plant on debt service with less fuel or dearer fuel was not built: CAS_INPUT_CONC_001 tests the supply and the price of a critical input, and OBS_ERES_009 leads there.
- OBS_SECTOR_002 goes by where most of the profit comes from. A power plant financed for a business in another sector is now found by OBS_ACTIVITY_001 (`power_for_sale`), which opens this topic. A plant whose power the business uses itself is not, and is asked nothing here.
- To confirm: the reworded assumption, and the single-year P90 as the poor year. Some lenders size debt on a P99 for one year, or on a ten-year P90.
- To confirm: OBS_ERES_010 as the margin, recorded before any reserve is drawn, and OBS_ERES_008 keeping the wear the projections assume rather than a rate set by the lender.
- To confirm: that OBS_ERES_001, OBS_ERES_002, OBS_ERES_005 and OBS_ERES_009 stay tests and not risk signals.

**Sources.** Methodology paper, section 5 (statement types), section 6 ("What a test can establish") and Annex A.1 (rules 3 and 6). `bankability/CHANGES.md`, versions 3.0.1, 4.0.1, 4.1.0 and 5.0.0.
