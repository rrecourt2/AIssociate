---
title: Power: generation and sale
about: CAS_ENERGY_GENERATION_001
---

# Power: generation and sale

<!-- build:begin description -->
A power plant earns only on energy it gets onto the grid and someone is bound to buy. The topic compares the output the projections count on with the plant's capacity, an independent yield assessment and its record, and asks how much a buyer must take or pay for. It also covers the grid connection, the grid code, and who bears the loss when the grid holds output back.
<!-- build:end -->

## How the framework examines it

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

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** The topic opens when OBS_SECTOR_002 is power, or when OBS_ACTIVITY_001 records `power_for_sale`, and is asked of the financed project. OBS_EGEN_001 and OBS_EGEN_002 give capacity and capacity factor. Where an independent yield assessment exists (OBS_ERES_002), OBS_EGEN_010 asks whether the projections count on no more than its P50 in any year of the loan. OBS_EGEN_004 asks for a signed purchase agreement. A yes leads to [CAS_OFFTAKER_CREDIT_001](CAS_OFFTAKER_CREDIT_001.md) and [CAS_CONTRACT_REVIEW_001](CAS_CONTRACT_REVIEW_001.md), and opens OBS_EGEN_009, the share of the projected energy the buyer is bound to take or pay for (flagged below the whole), and OBS_EGEN_007, on who bears curtailment. A no leads to [CAS_RATE_PRICE_RISK_001](CAS_RATE_PRICE_RISK_001.md). Delivery is tested by the grid connection (OBS_EGEN_003), the grid code (OBS_EREG_005) and curtailment beyond what the projections allow (OBS_EGEN_005). For a plant that already runs, OBS_EGEN_008 asks whether each of the last three years reached the projected figure; a no opens OBS_EGEN_011, which takes the years together, corrected for the wind, sun or water of each year. No mitigation check follows an adverse finding.

**In the paper's terms.** The framework holds it as a [necessary condition](../reference/testable-statement.md), basis observed: the tests that decide it most directly, OBS_EGEN_004 and OBS_EGEN_003, read signed contracts. OBS_EGEN_005, OBS_EGEN_010 and OBS_EGEN_011 rest on a study or a calculation (a grid study, a yield assessment, a correction for the resource), so they are modelled. OBS_EGEN_001 and OBS_EGEN_002 are [questions](../reference/discovery.md). OBS_EGEN_010, OBS_EGEN_004, OBS_EGEN_009, OBS_EGEN_007, OBS_EGEN_003, OBS_EREG_005, OBS_EGEN_005 and OBS_EGEN_011 are [tests](../reference/test.md). OBS_EGEN_008 is a [risk signal](../reference/risk-signal.md) with OBS_EGEN_011 as its test: projections at a central estimate are missed in a poor year of wind, sun or water, so a year below them does not by itself contradict the statement. OBS_EGEN_007 stays a test: the test it would open, OBS_EGEN_005, is asked of every power project and cannot wait on it. OBS_EGEN_003 stays a test: a missing connection agreement is a missing right, and nothing short of signing it tests further. OBS_EREG_005 is a test, observed, for the same reason: a plant that does not meet the grid code may be refused connection or disconnected, and nothing short of meeting it tests further.

**What its tests can and cannot establish.** OBS_EGEN_009 shows whether the agreement covers all the energy counted on; its term is left to OBS_CONT_005. OBS_EGEN_010 sets the projections against the independent P50 only where an independent assessment exists, and a plant that burns fuel has none; whether a poor year can be paid is [CAS_ENERGY_RESOURCE_001](CAS_ENERGY_RESOURCE_001.md). A no to OBS_EGEN_005 needs a grid study or the operator's record, and counts only as far as they could have shown curtailment (paper, section 6, "What a test can establish"). OBS_EGEN_011 corrects only for the resource; outages and curtailment in the record stay counted.

**History.** Since version 3.0.1 the power checks apply only to power, and OBS_EGEN_005 is asked whether or not the plant is connected. Version 4 asks a check of version 3 as OBS_FEAS_002. Since version 4.1.0 a project is checked only once the facility `finances` it (CHANGES.md, versions 3.0.1, 4.0.1 and 4.1.0). The rebuild gave the topic a statement type and a basis, added tests of the projections against the independent P50 (OBS_EGEN_010) and of the share the buyer is bound for (OBS_EGEN_009), and made OBS_EGEN_008 a risk signal settled by OBS_EGEN_011 (CHANGES.md, version 5.0.0). For the whole framework, OBS_EREG_005, on the grid code, moved here with its ID from [CAS_ENERGY_REGULATORY_001](CAS_ENERGY_REGULATORY_001.md), beside the grid connection, because it tests delivery rather than the tariff; and the topic also opens where OBS_ACTIVITY_001 finds power sold by a business of another sector (CHANGES.md, version 5.0.0).

**Open points.**

- Not built: treating OBS_EGEN_007 and OBS_EGEN_003 as risk signals, for the reasons under "In the paper's terms".
- The statement joins two statements, delivery and a bound buyer. Whether to split it is decided for the whole framework.
- To confirm: OBS_EGEN_010, the independent P50 as the ceiling of the base case, year by year.
- To confirm: OBS_EGEN_009, the threshold of the whole of the projected energy, taking the lowest year before the agreement ends, and adding up the shares where several signed agreements sell the output.
- To confirm: OBS_EGEN_008 as a risk signal, and OBS_EGEN_011 as its test, with the correction for the resource made by a specialist and outages not set aside.
- To confirm: OBS_EGEN_007, read by the page before as a risk signal, stays a test; and whether `shared` curtailment should count against the statement when its allowance is small.
- To confirm: OBS_EGEN_003, read by the page before as a risk signal, stays a test.
- To confirm: OBS_EREG_005, moved here from [CAS_ENERGY_REGULATORY_001](CAS_ENERGY_REGULATORY_001.md), as a test of delivery, with its new reason and note: a confirmation for the design counts before the plant is built, the grid operator's acceptance once it runs.
- To confirm: the statement type necessary condition with basis observed, given that OBS_EGEN_005, OBS_EGEN_010 and OBS_EGEN_011 rest on a study or a calculation.

**Sources.**

- Paper, sections 5 and 6, and Annex A.1.
- CHANGES.md, versions 3.0.1, 4.0.1, 4.1.0 and 5.0.0.

