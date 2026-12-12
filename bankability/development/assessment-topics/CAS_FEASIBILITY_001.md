---
title: Feasibility
about: CAS_FEASIBILITY_001
---

# Feasibility

<!-- build:begin description -->
Until a project is built, its studies are all there is to go on. The topic asks what the project is, whether a feasibility study covers its design, site, cost and schedule, and whether its technology and operator have worked at this scale before. It also looks at access to the site, how much of the cost is contracted, open technical risks and an independent expert's review.
<!-- build:end -->

## What a feasibility study has to settle

A feasibility study turns an idea into a plan that can be costed and financed. A good one fixes the design and the capacity, shows that the site can take the plant, sets out a cost estimate with its basis and a schedule, and names the technical risks with what has been done about each. It is written by or for the sponsor, so it is the sponsor's case. Lenders to a project therefore usually appoint a technical adviser of their own, independent of the sponsor, the builder and the equipment suppliers, to review the design, the cost and the schedule. The review often rests largely on the same data as the study, though, so agreement between them may not confirm the facts a second time: its worth depends on how much the adviser has checked for itself. And a study that names no technical risk at all has usually not looked: ground that has not been surveyed, a feedstock that has not been measured or a single route for heavy deliveries are the ordinary findings of a careful one.

## Where new projects fall short

Three weaknesses recur. The first is technology that has not run commercially at this size. A pilot plant, the first of its kind, a familiar process built several times larger, or one run on a new feedstock or in a harsher climate may work in the end, but the first years go on learning, just when the debt has to be served. A supplier's list of references is the supplier's own account. What persuades a specialist is a plant of similar size that has run for a couple of years and whose owner will say how it performs.

The second is the people who will run it. A technology can be proven elsewhere and still fail in the hands of a company that has never used it. An expansion that adds a product the company today buys in, or has made only in a pilot, is a new business inside an established one, unless a partner who has made the product is bound by contract to run the line or train the staff.

The third is cost and access. An estimate built from price lists and indicative quotes is a forecast. One built from signed contracts and binding bids for most of the cost, with a contingency for the rest, has a limit. And a plant without a signed right of way to its site, or without its connections to water and transport for as long as the loan runs, may be built and then stand idle.

## What can be done, and an example

These weaknesses are usually answered by structure rather than by declining the deal. An unproven technology can be backed by the supplier's warranty of output and availability for the first years, with damages if they are not reached, although a warranty from a young company with little capital moves the risk only on paper. A cost not yet fixed calls for committed funding for overruns, or for waiting until the bids are in.

In the Cedar Foods example, an invented dairy processor, the loan would pay for a second UHT line in the hall that houses the first. Cedar already makes UHT milk, so the line adds capacity rather than a new product. Its cost of EUR 14 million, however, is the CFO's figure, given on a call before a supplier has been chosen, and no study has been seen, so the cost has as yet no known limit. The investigation has also raised a question for any study: the line doubles processing capacity, but Cedar receives about a third less milk in the dry months, and nothing read so far shows where the additional milk would come from.

## How the framework examines it

The assumption concerns the future, so an adverse answer shows how the project could fail, not that it will. One question describes the project. Seven tests follow, each able to count against the assumption on its own: the written study, the independent review, the technology, the rights of way and connections, the share of the cost that is fixed, open technical risks, asked once there is a study or review to read, and, only where a business is expanding, whether those who will run the project have made what it makes. The mitigation check, the supplier's warranty, is asked only after the technology is found unproven. Whether a technology is proven and whether a risk is open are technical judgments.

<!-- build:begin glance -->
- **Assumption:** The project can be built on its site for the estimated cost and run as planned, with technology that already works at this scale.
- **Assessment area:** Business. **Asked of:** financed project. **Ideally by:** Due diligence.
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

An unfixed cost and support for overruns are examined under [Construction](CAS_ENERGY_CONSTRUCTION_001.md). A right of way that still has to be acquired from people who live on the land or use it is taken up under [Land and supply chain](CAS_LAND_SUPPLY_CHAIN_001.md). Whether a supplier who gives a warranty can pay, and the record of a builder or operator, are examined under [Builder and operator](CAS_BUILDER_OPERATOR_001.md). A slower start of a new line belongs in the lender's case under [Projections and downside](CAS_PROJECTIONS_001.md).

## Limits and open questions

- **The evidence, not the outcome.** Most of the tests examine the evidence behind the plan rather than how the project will perform. A study and its review often share much of their data, so two favourable answers may not be two independent confirmations, and "no open risk" means something only if the study could have found one.
- **Indicative guides.** Two years of operation at several plants for a proven technology, "the larger part" of the cost for a cost that is fixed, and about a year of making and selling a product at this scale for commercial experience are guides. An institution sets its own.
- **Running as planned.** It is tested through the study, the review, the technology, the rights and, for an expansion, the company's own experience. The examination of operations is asked of the borrower and the source of repayment, not of the project, and a new project run by its own company relies on management's record.
- **No remedy here for cost or rights.** A cost that is not fixed, or a right that is not signed, opens no mitigation check in this topic. Support for overruns is examined under Construction, and a missing right is answered again once it is signed.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** OBS_FEAS_008 opens the topic and tests nothing. A yes to OBS_FEAS_001 or OBS_FEAS_003 opens OBS_FEAS_004, which needs a document to read. A no to OBS_FEAS_002 opens OBS_FEAS_007, a transfer to the supplier ([mitigation check](../reference/mitigation-measure.md)); OBS_FEAS_002 keeps its answer. An earlier reading took all the tests but OBS_FEAS_002 for [risk signals](../reference/risk-signal.md). They stay [tests](../reference/test.md) because no test a lender could answer would show that the exposure each finds leaves the assumption intact: the study and the review are themselves that evidence, a missing right is a finding, an open risk has nothing further to test here, and the test that would settle an unfixed cost, an independent estimate of the cost to complete (OBS_ECON_005), sits in CAS_ENERGY_CONSTRUCTION_001, where a risk signal here cannot point. OBS_FEAS_009 is a test for the same reason, and a slower start belongs to the projections. OBS_FEAS_005 and OBS_FEAS_009 are statements about a set: a yes needs every right and connection, or every new product and process, examined. OBS_FEAS_006 records the share fixed beside the contingency.

**History.** OBS_FEAS_003 is asked of every project since version 3.0.1, and before only when technical risks were found. OBS_FEAS_002 took over the question of a dropped power check (`bankability/CHANGES.md`, checks that were dropped). Since 4.1.0 the topic is asked of the financed project, and OBS_FEAS_008 is new. Version 5.0.0 gave the topic a statement type and a basis, said what not knowing means for four tests, defined the set behind OBS_FEAS_005, recorded the share fixed in OBS_FEAS_006 and said what follows from the warranty in OBS_FEAS_007 (`bankability/CHANGES.md`, version 5.0.0). Version 5.1.0 added OBS_FEAS_009 after a trial in which the largest item of an expansion was a product the borrower had never made: OBS_FEAS_002 asks only whether the technology works elsewhere, and CAS_BUILDER_OPERATOR_001 was not asked, because a company that builds and runs its own expansion has no builder or operator relationship.

**Open points.**

- A cost that is not fixed, or a right not signed, opens no mitigation check here. Not built: support for an overrun is examined in CAS_ENERGY_CONSTRUCTION_001, and the remedy for a missing right is to answer OBS_FEAS_005 again once it is signed.
- Proposal not built: count OBS_FEAS_001 and OBS_FEAS_003 as evidence behind the other tests, not as tests that give the topic an adverse finding. A risk signal needs a test of its own to open, and here the study and the review are that evidence.
- "Run as planned" is tested through the study, the review, the technology, the rights and, for an expansion, the company's own experience (OBS_FEAS_009). [CAS_OPERATIONS_001](CAS_OPERATIONS_001.md) is asked of the borrower and the repayment source, not of the financed project.
- To confirm: OBS_FEAS_009 asked only of an expanding business. A greenfield project run by its own company relies on management's record (OBS_MGMT_001, measured against the business as it will be) and, where there is one, on the operator's record in CAS_BUILDER_OPERATOR_001.
- To confirm: the topic's type, a resilience assumption, where the earlier reading was a necessary condition.
- To confirm: that OBS_FEAS_001, OBS_FEAS_005, OBS_FEAS_006, OBS_FEAS_003 and OBS_FEAS_004 stay tests, though an earlier reading took them for risk signals.
- To confirm: two years of operation at several plants as the guide for proven technology (OBS_FEAS_002), and "the larger part" of the cost as the guide in OBS_FEAS_006.

**Sources.** Methodology paper, section 5 (statement types) and section 6 ("What a test can establish"). `bankability/CHANGES.md`, versions 3.0.1, 4.0.1, 4.1.0, 5.0.0 and 5.1.0.
