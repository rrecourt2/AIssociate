---
title: Power: generation and sale
about: CAS_ENERGY_GENERATION_001
---

# Power: generation and sale

<!-- build:begin description -->
A power plant earns only on energy it gets onto the grid and someone is bound to buy. The topic compares the output the projections count on with the plant's capacity, an independent yield assessment and its record, and asks how much a buyer must take or pay for. It also covers the grid connection, the grid code, and who bears the loss when the grid holds output back.
<!-- build:end -->

This topic applies to a plant that sells its electricity, whether the borrower is a power company or a business in another sector that sells power from a plant the loan pays for.

## From capacity to energy sold

Capacity, in megawatts, says how large a plant is. What it earns depends on the energy it sells in a year, and the link between the two is the capacity factor: the energy sold as a share of what the plant would produce at full capacity all year round, net of its own use, losses up to the meter and planned outages. Take an illustrative solar plant of 50 megawatts. At a capacity factor of 22 per cent it sells about 96 gigawatt hours a year; at 25 per cent it would sell about 110. A few points on this one figure move revenue in every year of the loan, and it is easily set too high.

For a new plant, the anchor is the P50 of an independent yield assessment, the output it is as likely to exceed as to miss. Projections that count on more in any year sell energy the plant is not expected to produce. For a plant already running, the anchor is its metered record. A year below the projections is not in itself a sign of a weak plant, since a central estimate is missed in a year of poor wind, sun or water. A specialist corrects each year to an average resource and takes the years together; what remains below the projections is the plant's own shortfall, from outages, faults or curtailment.

## Getting the power onto the grid

Energy that cannot reach the grid earns nothing. The plant must be connected, or hold a signed agreement for its full capacity with a connection date no later than its start of operation; an application or an offer not yet accepted is not a connection. It must also meet the grid code, the technical rules under which the grid operator lets it deliver, or it can be refused connection or disconnected. And the grid must be able to take the output. Where new wind and solar capacity has outrun the network, the operator holds output back at times, which is called curtailment. A grid study or the operator's record for the area shows how much to expect, and whether it is more than the projections allow.

## What the purchase agreement has to say

A plant that sells under a power purchase agreement has a known buyer and usually a known price. Three points of the agreement bear on whether the plant's output is sold. The first is whether it is signed: an award letter or an initialled draft binds nobody. The second is how much of the projected energy the buyer must take or pay for. Suppose the solar plant's agreement binds the buyer for 77 gigawatt hours, four fifths of the 96 the projections sell: the rest is sold at whatever price the market gives. The third is who bears curtailment. Where the buyer pays for energy the plant could have delivered but the grid could not take, curtailment is the buyer's cost. Where the project bears it, or the agreement is silent, a grid study that expects 6 per cent curtailment against 2 per cent in the projections takes about 4 gigawatt hours a year from revenue.

## How the framework examines it

The condition has to hold in full, and seven tests can each contradict it: the projections against the independent P50, where there is one; a signed purchase agreement and, once there is one, the share of projected energy the buyer is bound for, where anything below the whole counts against it, and who bears curtailment; the grid connection; the grid code; and curtailment beyond what the projections allow. For a running plant, a risk signal asks whether each of the last three years reached the projections, and a shortfall opens an eighth test, of the years together, corrected for the resource, which settles whether the shortfall is the plant's own. Two questions record capacity and capacity factor. The P50, the grid study and the correction are a specialist's models.

<!-- build:begin glance -->
- **Condition:** The plant can deliver to the grid the energy the projections count on, and a buyer is bound to take it or pay for it.
- **Assessment area:** Business. **Asked of:** financed_project. **Ideally by:** Concept note.
- **Statement type:** necessary condition, observed.
- **Applies only when:** OBS_SECTOR_002 is `power`; or OBS_ACTIVITY_001 is `power_for_sale`.
- **Matters more when:**
  - OBS_CASHFLOW_BASIS_001 is `contracted`. Repayment rests on the purchase agreement, so its terms on output and curtailment decide the cash flow.
  - OBS_LIFECYCLE_001 is `greenfield`. There is no operating record to set the forecast against.
- **Looked at again when a new source arrives:**
  - Offtake agreement. A new draft or the signed purchase agreement can change the volume, the price and who bears curtailment.
  - Technical feasibility. A new yield study, grid study or engineer's report can change the output the plant is expected to deliver.
- **Leads to:**
  - [Key customer](CAS_OFFTAKER_CREDIT_001.md), when OBS_EGEN_004 is yes. The agreement is worth what the buyer can pay.
  - [Material contract](CAS_CONTRACT_REVIEW_001.md), when OBS_EGEN_004 is yes. The term, the price and the rights to terminate decide what the agreement gives the lender.
  - [Interest rate and price risk](CAS_RATE_PRICE_RISK_001.md), when OBS_EGEN_004 is no. Without a contract the project is exposed to the market price of power.
- **Checks:** 2 questions, 8 tests, 1 risk signal. Conditional: 5 of 11.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_EGEN_001 | question | number |  | What is the plant's installed or planned generating capacity? |
| OBS_EGEN_002 | question | number |  | What capacity factor do the projections assume (the energy sold in a year as a share of what the plant would ... |
| OBS_EGEN_010 | test | yes/no | OBS_ERES_002 is yes | In every year of the loan, is the energy the projections count on no more than the P50 yield of the ... |
| OBS_EGEN_004 | test | yes/no |  | Has the project signed a power purchase agreement, or another contract of sale, for its output? |
| OBS_EGEN_009 | test | number | OBS_EGEN_004 is yes | What share of the yearly energy the projections count on does the signed agreement bind the buyer to take or ... |
| OBS_EGEN_007 | test | choice | OBS_EGEN_004 is yes | Under the purchase agreement, who bears the loss when the grid cannot take the plant's output (curtailment or ... |
| OBS_EGEN_003 | test | yes/no |  | Is the plant connected to the grid, or does it hold a signed connection agreement for its full capacity with ... |
| OBS_EREG_005 | test | yes/no |  | Has the grid operator or an independent engineer confirmed that the plant meets, or as designed will meet, ... |
| OBS_EGEN_005 | test | yes/no |  | Does a grid study, or the grid operator's record for this area, show that more of the plant's output is ... |
| OBS_EGEN_008 | risk signal | yes/no | OBS_LIFECYCLE_001 is `established`; or OBS_LIFECYCLE_001 is `expanding`; or OBS_LIFECYCLE_001 is `distressed` | Has the energy the plant delivered in each of the last three full years reached the yearly figure the ... |
| OBS_EGEN_011 | test | yes/no | OBS_EGEN_008 goes against its assumption | Over the years asked about in OBS_EGEN_008 taken together, has the plant delivered on average at least the ... |
<!-- build:end -->

A signed agreement is worth what the buyer can pay, examined under [Key customer](CAS_OFFTAKER_CREDIT_001.md), and its term, price and rights to terminate are read under [Material contract](CAS_CONTRACT_REVIEW_001.md). Power sold without a contract is exposed to the market price, taken up under [Interest rate and price risk](CAS_RATE_PRICE_RISK_001.md). Whether a poor year of wind, sun or water can still be paid is asked under [Power: resource](CAS_ENERGY_RESOURCE_001.md), and the tariff and its regulation under [Power: tariff and regulation](CAS_ENERGY_REGULATORY_001.md).

## Limits and open questions

- **The agreement's term is read elsewhere.** The share the buyer is bound for shows whether the agreement covers all the energy counted on, not for how long.
- **An independent P50 is not always there.** The projections are set against it only where an independent assessment exists, and a plant that burns fuel has none.
- **No curtailment found is only as good as the study.** The answer needs a grid study or the operator's record, and counts only as far as they could have shown it.
- **The correction covers the resource only.** Outages, faults and curtailment in the plant's record stay counted, even with a one-off cause.
- **Undecided thresholds.** The whole of the projected energy as the share the buyer must be bound for, and whether shared curtailment with a small allowance of unpaid hours should count against the condition, await confirmation.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic opens when OBS_SECTOR_002 is power or OBS_ACTIVITY_001 records `power_for_sale`. OBS_EGEN_010 is asked only where OBS_ERES_002 is yes. A yes to OBS_EGEN_004 opens OBS_EGEN_009 and OBS_EGEN_007. The basis is observed because the tests that decide the condition most directly, OBS_EGEN_004 and OBS_EGEN_003, read signed contracts; OBS_EGEN_005, OBS_EGEN_010 and OBS_EGEN_011 rest on a study or a calculation. OBS_EGEN_008 is a [risk signal](../reference/risk-signal.md) with OBS_EGEN_011 as its [test](../reference/test.md): projections at a central estimate are missed in a poor year, so a year below them does not by itself contradict the condition. OBS_EGEN_007 stays a test: the test it would open, OBS_EGEN_005, is asked of every power project and cannot wait on it. OBS_EGEN_003 stays a test: a missing connection agreement is a missing right, and nothing short of signing it tests further. OBS_EREG_005 is a test for the same reason. OBS_EGEN_009 takes the lowest year before the agreement ends and adds the shares of several agreements; its term is left to OBS_CONT_005. No mitigation check follows an adverse finding.

**History.** Since version 3.0.1 the power checks apply only to power, and OBS_EGEN_005 is asked whether or not the plant is connected. Version 4 asks a check of version 3 as OBS_FEAS_002. Since version 4.1.0 a project is checked only once the facility `finances` it (`bankability/CHANGES.md`, versions 3.0.1, 4.0.1 and 4.1.0). Version 5.0.0 gave the topic a statement type and a basis, added OBS_EGEN_010 and OBS_EGEN_009, made OBS_EGEN_008 a risk signal settled by OBS_EGEN_011, moved OBS_EREG_005, on the grid code, here with its ID from [CAS_ENERGY_REGULATORY_001](CAS_ENERGY_REGULATORY_001.md), beside the grid connection, because it tests delivery rather than the tariff, and opened the topic also where OBS_ACTIVITY_001 finds power sold by a business of another sector (`bankability/CHANGES.md`, version 5.0.0).

**Open points.**

- Not built: treating OBS_EGEN_007 and OBS_EGEN_003 as risk signals, for the reasons given under Logic above.
- The condition joins two statements, delivery and a bound buyer. Whether to split it is decided for the whole framework.
- To confirm: OBS_EGEN_010, the independent P50 as the ceiling of the base case, year by year.
- To confirm: OBS_EGEN_009, the threshold of the whole of the projected energy, taking the lowest year before the agreement ends, and adding up the shares where several signed agreements sell the output.
- To confirm: OBS_EGEN_008 as a risk signal, and OBS_EGEN_011 as its test, with the correction for the resource made by a specialist and outages not set aside.
- To confirm: OBS_EGEN_007, read by the page before as a risk signal, stays a test; and whether `shared` curtailment should count against the condition when its allowance is small.
- To confirm: OBS_EGEN_003, read by the page before as a risk signal, stays a test.
- To confirm: OBS_EREG_005, moved here from [CAS_ENERGY_REGULATORY_001](CAS_ENERGY_REGULATORY_001.md), as a test of delivery, with its new reason and note: a confirmation for the design counts before the plant is built, the grid operator's acceptance once it runs.
- To confirm: the statement type necessary condition with basis observed, given that OBS_EGEN_005, OBS_EGEN_010 and OBS_EGEN_011 rest on a study or a calculation.

**Sources.** Methodology paper, sections 5 and 6, and Annex A.1. `bankability/CHANGES.md`, versions 3.0.1, 4.0.1, 4.1.0 and 5.0.0.
