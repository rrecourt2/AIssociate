---
title: Operations
about: CAS_OPERATIONS_001
---

# Operations

<!-- build:begin description -->
Projections are only as good as the plant and people behind them. This topic compares the volumes the projections assume with the capacity the business has and has actually used, and with how its output has held up against its own budgets. It also asks what a breakdown at one site, a cut in power, water or transport, or a product recall would do, and what back-up exists.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Assumption:** The party can keep producing and delivering at the volume and quality its projections assume.
- **Assessment area:** Business. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, observed.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Matters more when:**
  - OBS_VALUE_CHAIN_001 is `manufacturer`. A manufacturer earns only while its plant runs.
  - OBS_COLLATERAL_001 is `single_asset`. The asset that secures the loan is also the one that earns the money to repay it.
  - OBS_CASHFLOW_BASIS_001 is `projected`. Repayment rests on a volume that the party has not yet reached.
- **Looked at again when a new source arrives:**
  - Technical feasibility. An engineer's report can change the view of capacity and of the weak points.
  - Financial model. New projections can assume a different volume.
- **Leads to:**
  - [Projections and downside](CAS_PROJECTIONS_001.md), when OBS_OPS_002 or OBS_OPS_008 is no. The volumes in the projections then have to be cut, or the missing investment added. The volumes in the projections then have to be cut to what the party has shown it can produce.
  - [Operating assets](CAS_ASSET_CONDITION_001.md), when OBS_OPS_003 is yes. The condition of that one asset then decides the party's output.
  - [Insurance](CAS_COVERAGE_001.md), when OBS_OPS_003 or OBS_OPS_MIT_002 is yes. Cover for the asset and for lost profit counts most where everything hangs on one asset. The cover counts only if the policies are in force, the peril is not excluded and the insurer can pay.
  - [Material contract](CAS_CONTRACT_REVIEW_001.md), when OBS_OPS_007 is yes. The lease, the operating contract or the licence is then a contract the party cannot afford to lose.
- **Checks:** 2 questions, 5 tests, 2 risk signals, 2 mitigation checks. Conditional: 4 of 11.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_OPS_001 | question | number |  | What share of its production or delivery capacity did the party use over the last full financial year? |
| OBS_OPS_002 | test | yes/no |  | Can the party's existing plant, equipment and staff produce the highest yearly volume in the projections, ... |
| OBS_OPS_009 | question | number | OBS_OPS_002 is yes | By what share does the output that the party can produce, as counted in OBS_OPS_002, exceed the highest ... |
| OBS_OPS_003 | test | yes/no |  | Would the loss of one site, one production line or one machine stop more than half of the party's output for ... |
| OBS_OPS_004 | risk signal | yes/no |  | In the last 24 months, did a failure of power, water or transport (grid outages, a water shortage, a closed ... |
| OBS_OPS_005 | risk signal | yes/no |  | In any of the last three financial years, did the party's output or deliveries fall short of its own budget ... |
| OBS_OPS_008 | test | yes/no | OBS_OPS_004 or OBS_OPS_005 goes against its assumption | In every year of the projections, is the share of its capacity that the party is assumed to use no higher ... |
| OBS_OPS_006 | test | yes/no |  | In the last three years, because of quality or safety, was a product of the party recalled, a whole batch or ... |
| OBS_OPS_007 | test | yes/no |  | Does the party's production depend on a plant that someone else owns or runs, or on a brand, a technology or ... |
| OBS_OPS_MIT_001 | mitigation check | yes/no | OBS_OPS_003 or OBS_OPS_004 or OBS_OPS_008 goes against its assumption | Does the party have a second site or line, or a back-up (stand-by power, a second water source, another route ... |
| OBS_OPS_MIT_002 | mitigation check | yes/no | OBS_OPS_003 goes against its assumption | Do property and business interruption policies in force cover the cost of rebuilding the site or line as new ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** OBS_OPS_001 records the share of capacity in use. OBS_OPS_002 sets the highest projected volume against what the party can produce, counting new capacity only where the plan pays for it. A no leads to [CAS_PROJECTIONS_001](CAS_PROJECTIONS_001.md), and a yes opens OBS_OPS_009, the headroom between the two. OBS_OPS_003 asks whether one site, line or machine carries most of the output; a yes calls for the asset and leads to [CAS_ASSET_CONDITION_001](CAS_ASSET_CONDITION_001.md) and [CAS_COVERAGE_001](CAS_COVERAGE_001.md). Failures of power, water or transport (OBS_OPS_004) and output short of budget (OBS_OPS_005) each open OBS_OPS_008, which asks whether the projections count on no greater use of capacity than the party achieved on average over three years; a no leads to CAS_PROJECTIONS_001. OBS_OPS_006 asks about recalls and rejections, and OBS_OPS_007 about production on someone else's plant, technology or brand, leading to [CAS_CONTRACT_REVIEW_001](CAS_CONTRACT_REVIEW_001.md). The back-up in OBS_OPS_MIT_001 is asked after OBS_OPS_003, OBS_OPS_004 or OBS_OPS_008 goes against its assumption, and the insurance in OBS_OPS_MIT_002 after OBS_OPS_003. The note of OBS_OPS_MIT_002 sends the sums insured and the cost of replacing the assets as new to OBS_INS_003 of [CAS_COVERAGE_001](CAS_COVERAGE_001.md), where they are recorded once for all the party's operating assets, and answers here from the same figures for the one site or line, with the months of cover for lost profit set against the time to rebuild it.

**In the paper's terms.** The framework holds a [resilience assumption](../reference/testable-statement.md), observed, with the lender's repayment at stake: that the party can keep producing is a statement about the future, and a failed test shows how output might fall short without ruling the deal out. Its tests rest on records, reports and contracts. OBS_OPS_003 is the nearest to modelled: an engineer's judgment of what the loss of one asset would do. OBS_OPS_001 and OBS_OPS_009 are [questions](../reference/discovery.md). OBS_OPS_002, OBS_OPS_003, OBS_OPS_008, OBS_OPS_006 and OBS_OPS_007 are [tests](../reference/test.md). OBS_OPS_004 and OBS_OPS_005 are [risk signals](../reference/risk-signal.md) that both name OBS_OPS_008: past stoppages and missed budgets leave the statement intact if the projections count on no better than the record that includes them. An earlier reading also took OBS_OPS_003, OBS_OPS_006 and OBS_OPS_007 for risk signals. They stay tests because no test in this topic that a lender could answer would show the exposure harmless: the likelihood of losing the single asset is examined in CAS_ASSET_CONDITION_001, a recall or a sale stopped by an authority is a finding against the quality the statement names, and the term and the termination rights of a lease or licence are tested in CAS_CONTRACT_REVIEW_001. OBS_OPS_MIT_001 is a [mitigation check](../reference/mitigation-measure.md): a buffer after the loss of a site, and a remedy, retested in OBS_OPS_008, after failures of power, water or transport. OBS_OPS_MIT_002 is a transfer to the insurer.

**What its tests can and cannot establish.** A yes to OBS_OPS_002 shows capacity, not that it will be used; OBS_OPS_009 records how much room it leaves. OBS_OPS_008 holds the projections to the record only where a risk signal has gone against; a party with a clean record is not asked it. Quality enters only through OBS_OPS_006, a search over three years: finding no recall counts only within what was searched (paper, section 6). OBS_OPS_005 measures against the party's own budget, so a cautious budget passes. OBS_OPS_003 is a statement about a set: a no needs every site, line and machine set against output.

**History.** The reviews of version 4.0.1 added OBS_OPS_MIT_002. OBS_OPS_003 goes against the statement in many sound deals by design, so that the mitigation check is asked (CHANGES.md, version 4.0.1). The rebuild gave the topic a statement type and a basis, made OBS_OPS_004 and OBS_OPS_005 risk signals with OBS_OPS_008 as their test, added the headroom in OBS_OPS_009, opened OBS_OPS_MIT_001 on OBS_OPS_003 too, defined the set behind OBS_OPS_003 and said what not knowing means for four tests and a risk signal (CHANGES.md, version 5.0.0). For the whole framework, the note of OBS_OPS_MIT_002 now says to answer from the figures set out for OBS_INS_003, which asks the same comparison of all the party's operating assets (CHANGES.md, version 5.0.0).

**Open points.**

- Where a utility is the critical input, OBS_OPS_004 and OBS_INPUT_005 can record the same event, as its note says. Two tests on one event are not two findings.
- The topic is not asked of the financed project, whose operation belongs to [CAS_FEASIBILITY_001](CAS_FEASIBILITY_001.md).
- The statement names no period. "Keep producing" is read as for the life of the loan; the wording is left as it is.
- To confirm: the statement type, a resilience assumption, where the earlier reading was a necessary condition.
- To confirm: OBS_OPS_008 as a new test, with the average use of capacity over three years as its guide (the weakest year would be the stricter reference against a repeat of the stoppages), and OBS_OPS_004 and OBS_OPS_005 as the risk signals that open it.
- To confirm: that OBS_OPS_003, OBS_OPS_006 and OBS_OPS_007 stay tests, though an earlier reading took them for risk signals. A party that produces under a franchise or on a leased plant is given an adverse finding by OBS_OPS_007 even where the contract runs past the loan.
- Both OBS_OPS_MIT_002 and OBS_INS_003 stay: earlier folders hold answers to each, OBS_OPS_MIT_002 is the mitigation check this topic needs after OBS_OPS_003, and its question is about one site or line and the time its rebuild takes, where OBS_INS_003 takes all assets and at least twelve months.
- To confirm: "half" and "a month" in OBS_OPS_003 and OBS_OPS_MIT_001 as guides, "a week" in OBS_OPS_004 and "about a tenth" in OBS_OPS_005.

**Sources.**

- Paper, section 5 (statement types), section 6 ("What a test can establish").
- CHANGES.md, versions 4.0.1 and 5.0.0.
