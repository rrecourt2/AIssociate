---
title: Feasibility
about: CAS_FEASIBILITY_001
---

# Feasibility

<!-- build:begin description -->
Until a project is built, its studies are all there is to go on. The topic asks what the project is, whether a feasibility study covers its design, site, cost and schedule, and whether its technology and operator have worked at this scale before. It also looks at access to the site, how much of the cost is contracted, open technical risks and an independent expert's review.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Assumption:** The project can be built on its site for the estimated cost and run as planned, with technology that already works at this scale.
- **Assessment area:** Business. **Asked of:** financed_project. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, observed.
- **Matters more when:**
  - OBS_LIFECYCLE_001 is `greenfield`. Nothing has been built yet, so the studies are all there is to rely on.
  - OBS_CASHFLOW_BASIS_001 is `projected`. Repayment rests on cash flows that exist only if the project works as planned.
- **Looked at again when a new source arrives:**
  - Technical feasibility. A new study or engineer's report can change the design, the cost or the risks that are known.
  - EPC contract. A signed construction contract replaces estimates with prices.
- **Leads to:**
  - [Projections and downside](CAS_PROJECTIONS_001.md), when OBS_FEAS_009 is no. A party that learns a new product as it goes needs a slower start of the new line in the lender's case.
  - [Land and supply chain](CAS_LAND_SUPPLY_CHAIN_001.md), when OBS_FEAS_005 is no. A right of way that is not yet secured may still have to be acquired from people who live on the land or use it.
  - [Construction](CAS_ENERGY_CONSTRUCTION_001.md), when OBS_FEAS_006 is no. A cost that is not fixed has to be met from committed funding or from support for overruns.
  - [Builder and operator](CAS_BUILDER_OPERATOR_001.md), when OBS_FEAS_007 is yes. The warranty is worth what the supplier behind it can pay.
- **Checks:** 1 question, 7 tests, 1 mitigation check. Conditional: 3 of 9.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_FEAS_008 | question | text |  | What is the project: what is built or bought, where, for how much, by when, who pays for it, and what does it ... |
| OBS_FEAS_001 | test | yes/no |  | Is there a written feasibility study for the project that covers its design, its site, its cost and its ... |
| OBS_FEAS_002 | test | yes/no |  | Is the project's core technology in commercial operation elsewhere, at about the scale of this project and ... |
| OBS_FEAS_009 | test | yes/no | OBS_LIFECYCLE_001 is `expanding` | Has the company that will run the project, or a technical partner bound by contract to run the plant or to ... |
| OBS_FEAS_005 | test | yes/no |  | Does the project hold the rights of way and the connections it needs (the way in to the site, and the ... |
| OBS_FEAS_006 | test | yes/no |  | Does the cost estimate rest on signed contracts or binding bids for the larger part of the cost, and carry a ... |
| OBS_FEAS_003 | test | yes/no |  | Has a technical expert who is independent of the sponsor, the builder and the equipment suppliers reviewed ... |
| OBS_FEAS_004 | test | yes/no | OBS_FEAS_001 or OBS_FEAS_003 is yes | Does the feasibility study or the independent expert's review name a technical risk that is still open, with ... |
| OBS_FEAS_007 | mitigation check | yes/no | OBS_FEAS_002 goes against its assumption | Does the supplier of the technology warrant the plant's output and availability for at least two years after ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** OBS_FEAS_008 describes the project and tests nothing. OBS_FEAS_001 asks for a written study and OBS_FEAS_003 for an independent expert who confirms it. A yes to either opens OBS_FEAS_004, on a technical risk left open. OBS_FEAS_002 asks whether the technology is proven at this scale; a no opens a mitigation check, the supplier's performance warranty (OBS_FEAS_007). OBS_FEAS_005 asks for every right of way to the site and connection to water and transport, signed beyond the final maturity, and OBS_FEAS_006 whether most of the cost is fixed, with a contingency for the rest. A no to OBS_FEAS_006 leads to [CAS_ENERGY_CONSTRUCTION_001](CAS_ENERGY_CONSTRUCTION_001.md), and a no to OBS_FEAS_005 to [CAS_LAND_SUPPLY_CHAIN_001](CAS_LAND_SUPPLY_CHAIN_001.md). An adverse answer to any of the tests gives the topic an adverse finding.

**The company's own experience.** Since version 5.1.0, where the business is expanding, OBS_FEAS_009 asks whether the company that will run the project, or a technical partner under contract, has already made each product the project adds, by the same process, at a commercial scale. A trial showed the gap: the largest item of an expansion was a product the borrower had never made, OBS_FEAS_002 asks only whether the technology works elsewhere, and [CAS_BUILDER_OPERATOR_001](CAS_BUILDER_OPERATOR_001.md) was not asked, because a company that builds and runs its own expansion has no builder or operator relationship. It is a test, not a risk signal: no test in this topic could settle the exposure, and a slower start of the new line belongs to the projections.

**In the paper's terms.** The framework holds a [resilience assumption](../reference/testable-statement.md), observed, with the lender's repayment at stake: that the project can be built for its cost and run as planned is a statement about the future, and a failed test shows how the project might fail without ruling it out. Its tests rest on documents: studies, reviews, contracts and reference plants. OBS_FEAS_008 is [discovery](../reference/discovery.md). OBS_FEAS_001, OBS_FEAS_002, OBS_FEAS_009, OBS_FEAS_005, OBS_FEAS_006, OBS_FEAS_003 and OBS_FEAS_004 are [tests](../reference/test.md). An earlier reading took all but OBS_FEAS_002 for [risk signals](../reference/risk-signal.md). They stay tests because no test a lender could answer would show that the exposure each finds leaves the statement intact: the study and the independent review are themselves that evidence, a right that is missing is a finding against the statement, an open risk has nothing further to test here, and the test that would settle a cost not fixed, an independent estimate of the cost to complete (OBS_ECON_005), sits in CAS_ENERGY_CONSTRUCTION_001, where a risk signal here cannot point. OBS_FEAS_007 is a [mitigation check](../reference/mitigation-measure.md), a transfer to the supplier, whose ability to pay is examined in [CAS_BUILDER_OPERATOR_001](CAS_BUILDER_OPERATOR_001.md) where it also builds or runs the plant.

**What its tests can and cannot establish.** Each part of the statement has a test: the technology in OBS_FEAS_002 and, for an expansion, the experience of whoever runs it in OBS_FEAS_009, the cost in OBS_FEAS_006, the site and its connections in OBS_FEAS_005, and the whole plan in OBS_FEAS_001, OBS_FEAS_003 and OBS_FEAS_004. Most of them test the evidence behind the plan, not the outcome. A study and its review rest on the same design and cost data, so two yeses are not independent confirmations (paper, section 6). No open risk in OBS_FEAS_004 counts only if the study could have found one. OBS_FEAS_005 is a statement about a set: a yes needs every right and connection that the design needs examined. So is OBS_FEAS_009: a yes needs every new product and process examined. OBS_FEAS_006 now records the share of the cost that is fixed beside the contingency.

**History.** OBS_FEAS_003 is asked of every project since version 3.0.1, and before only when technical risks were found. OBS_FEAS_002 took over the question of a dropped power check (CHANGES.md, checks that were dropped). Since 4.1.0 the topic is asked of the financed project, and OBS_FEAS_008 is new. The rebuild gave the topic a statement type and a basis, said what not knowing means for four tests, defined the set behind OBS_FEAS_005, recorded the share fixed in OBS_FEAS_006 and said what follows from the warranty in OBS_FEAS_007 (CHANGES.md, version 5.0.0).

**Open points.**

- A cost that is not fixed, or a right not signed, opens no mitigation check here. Not built: support for an overrun is examined in CAS_ENERGY_CONSTRUCTION_001, and the remedy for a missing right is to answer OBS_FEAS_005 again once it is signed.
- Proposal not built: count OBS_FEAS_001 and OBS_FEAS_003 as evidence behind the other tests, not as tests that give the topic an adverse finding. A risk signal needs a test of its own to open, and here the study and the review are that evidence.
- "Run as planned" is tested through the study, the review, the technology, the rights and, for an expansion, the company's own experience (OBS_FEAS_009). [CAS_OPERATIONS_001](CAS_OPERATIONS_001.md) is asked of the borrower and the repayment source, not of the financed project.
- To confirm: OBS_FEAS_009 asked only of an expanding business. A greenfield project run by its own company relies on management's record (OBS_MGMT_001, measured against the business as it will be) and, where there is one, on the operator's record in CAS_BUILDER_OPERATOR_001.
- To confirm: the statement type, a resilience assumption, where the earlier reading was a necessary condition.
- To confirm: that OBS_FEAS_001, OBS_FEAS_005, OBS_FEAS_006, OBS_FEAS_003 and OBS_FEAS_004 stay tests, though an earlier reading took them for risk signals.
- To confirm: two years of operation at several plants as the guide for proven technology (OBS_FEAS_002), and "the larger part" of the cost as the guide in OBS_FEAS_006.

**Sources.**

- Paper, section 5 (statement types), section 6 ("What a test can establish").
- CHANGES.md, versions 3.0.1, 4.0.1, 4.1.0 and 5.0.0.
