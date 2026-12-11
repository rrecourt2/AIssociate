---
title: Operations
about: CAS_OPERATIONS_001
---

# Operations

<!-- build:begin description -->
Projections are only as good as the plant and people behind them. This topic compares the volumes the projections assume with the capacity the business has and has actually used, and with how its output has held up against its own budgets. It also asks what a breakdown at one site, a cut in power, water or transport, or a product recall would do, and what back-up exists.
<!-- build:end -->

## Capacity against the plan

Every set of projections contains a volume: tonnes milled, litres packed, rooms let, kilometres driven. The first question is whether the business can produce it. The useful measure of capacity is the best output it has reached in a full year, not the figure on the manufacturer's plate, which is a design figure rather than a record, and which a plant may never reach in practice. Capacity that does not yet exist counts only if the plan pays for it. A plant already running close to its limit has no room for growth without investment, while one running well below it spreads its fixed costs over little output. Both are worth knowing, and so is the headroom between what the plant can do and the highest volume in the plan: with little room, any stoppage cuts the projected volume.

The record says more than the plan. A business that has fallen short of its own budgets, or lost weeks to power cuts, water shortages or a closed road, can still meet its projections, but only if they count on no better use of the plant than it has actually achieved, the bad years included. Projections that quietly assume the stoppages will not recur can give a sound business an unsound repayment schedule. The business has a reason to understate stoppages, and production records and the cost of stand-by power and fuel tell the story more reliably.

## Where output can stop

Many businesses produce on one site, and some on one line or one machine. That is normal, and it means that a fire, a flood or a breakdown can stop most of the output for as long as a replacement takes to arrive and run, often many months for specialised equipment. What limits the loss is a second site or line, a back-up for power, water or transport, or a contract manufacturer that could carry a good part of normal output within weeks. A back-up that has never carried production is a plan. Insurance pays for rebuilding and for the profit lost meanwhile, if the sums are set at the cost of replacing as new and the cover for lost profit runs as long as the rebuild. It does not keep the customers who went elsewhere while the plant stood still.

Two further exposures are easily overlooked. A recall, a rejected shipment or a product struck off a customer's list shows that quality has already failed once, and in food, pharmaceuticals and components it can end a customer relationship. And a business that produces in someone else's plant, or under someone else's brand, technology or franchise, can lose the right to produce when that contract ends or is terminated.

## A second line in the same hall

In the Cedar Foods example the dairy has one plant in Nakuru, and its CFO says that the first UHT line has run close to full capacity since 2024. That is the reason for the loan: a second line in the same hall, which doubles capacity to 24,000 litres an hour. The investigation draws out two points. A second line protects against the breakdown of one line, but not against a fire or flood in the hall, since both lines stand in it, so the loss of the site remains the question for back-up and insurance. And capacity is not output: the plant receives about a third less milk from January to March, so a plant of twice the size would run partly idle in those months unless more milk is found. The volumes in Cedar's projections are best read against both.

## How the framework examines it

Four tests on observed records can each contradict the assumption on their own: whether the capacity projected is in place or paid for, whether one site, line or machine carries most of the output, whether a product has been recalled or rejected, and whether production depends on another's plant, brand or technology. A fifth is asked only after one of two risk signals, stoppages from power, water or transport or output short of budget: do the projections count on no better use of capacity than the last three years show? Two questions record capacity in use and headroom. Mitigation checks on back-up and on insurance follow an adverse answer. The loss of one asset rests on an engineer's judgment.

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

Volumes that the business has not shown it can produce are cut, or the missing investment added, under [Projections and downside](CAS_PROJECTIONS_001.md). Where one asset carries the output, its condition is examined under [Operating assets](CAS_ASSET_CONDITION_001.md), and the policies that would pay for its loss under [Insurance](CAS_COVERAGE_001.md). A lease, operating contract or licence the business produces under is read as a contract it cannot afford to lose under [Material contract](CAS_CONTRACT_REVIEW_001.md).

## Limits and open questions

- **Capacity is not demand.** A plant that can produce the projected volume says nothing about whether the volume will be sold or supplied. The headroom recorded shows only how much room the plan leaves.
- **A clean record is not tested against the past.** The projections are held to the record of the last three years only where stoppages or missed budgets have been found. A cautious budget passes the comparison with budget.
- **Quality enters through one search.** A recall or rejection over three years is the only test of quality, and finding none counts only within what was searched.
- **No period is named.** The assumption says the business can keep producing and is read as for the life of the loan.
- **Thresholds are indicative.** Half the output, a month, a week of stoppages and a tenth below budget are guides, and an institution sets its own.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** A [resilience assumption](../reference/testable-statement.md), observed: a failed test shows how output might fall short without ruling the deal out. OBS_OPS_003 is the nearest to modelled, an engineer's judgment; a no needs every site, line and machine set against output, and a yes, the usual answer for a party with one plant, calls for the asset. OBS_OPS_004 and OBS_OPS_005 are [risk signals](../reference/risk-signal.md) that both name OBS_OPS_008: past stoppages and missed budgets leave the assumption intact if the projections count on no better than the record that includes them. An earlier reading also took OBS_OPS_003, OBS_OPS_006 and OBS_OPS_007 for risk signals. They stay [tests](../reference/test.md) because nothing a lender could answer here would show the exposure harmless: the likelihood of losing the asset is examined in [CAS_ASSET_CONDITION_001](CAS_ASSET_CONDITION_001.md), a recall is a finding against the quality the assumption names, and a lease or licence is tested in [CAS_CONTRACT_REVIEW_001](CAS_CONTRACT_REVIEW_001.md). OBS_OPS_MIT_001 is a [mitigation check](../reference/mitigation-measure.md): a buffer after the loss of a site, and a remedy, retested in OBS_OPS_008, after failures of power, water or transport. OBS_OPS_MIT_002 is a transfer to the insurer; its note sends the sums insured and the cost of replacing as new to OBS_INS_003 of [CAS_COVERAGE_001](CAS_COVERAGE_001.md), recorded once for all assets, and answers here from the same figures for one site or line.

**History.** The reviews of version 4.0.1 added OBS_OPS_MIT_002. OBS_OPS_003 goes against the assumption in many sound deals by design, so that the mitigation check is asked (`bankability/CHANGES.md`, version 4.0.1). Version 5.0.0 gave the topic a statement type and a basis, made OBS_OPS_004 and OBS_OPS_005 risk signals with OBS_OPS_008 as their test, added the headroom in OBS_OPS_009, opened OBS_OPS_MIT_001 on OBS_OPS_003 too, defined the set behind OBS_OPS_003, said what not knowing means for four tests and a risk signal, and had the note of OBS_OPS_MIT_002 answer from the figures set out for OBS_INS_003.

**Open points.**

- Where a utility is the critical input, OBS_OPS_004 and OBS_INPUT_005 can record the same event, as its note says. Two tests on one event are not two findings.
- The topic is not asked of the financed project, whose operation belongs to [CAS_FEASIBILITY_001](CAS_FEASIBILITY_001.md).
- The assumption names no period. "Keep producing" is read as for the life of the loan; the wording is left as it is.
- To confirm: the statement type, a resilience assumption, where the earlier reading was a necessary condition.
- To confirm: OBS_OPS_008 as a new test, with the average use of capacity over three years as its guide (the weakest year would be the stricter reference against a repeat of the stoppages), and OBS_OPS_004 and OBS_OPS_005 as the risk signals that open it.
- To confirm: that OBS_OPS_003, OBS_OPS_006 and OBS_OPS_007 stay tests, though an earlier reading took them for risk signals. A party that produces under a franchise or on a leased plant is given an adverse finding by OBS_OPS_007 even where the contract runs past the loan.
- Both OBS_OPS_MIT_002 and OBS_INS_003 stay: earlier folders hold answers to each, OBS_OPS_MIT_002 is the mitigation check this topic needs after OBS_OPS_003, and its question is about one site or line and the time its rebuild takes, where OBS_INS_003 takes all assets and at least twelve months.
- To confirm: "half" and "a month" in OBS_OPS_003 and OBS_OPS_MIT_001 as guides, "a week" in OBS_OPS_004 and "about a tenth" in OBS_OPS_005.

**Sources.** Methodology paper, section 5 (statement types) and section 6 ("What a test can establish"). `bankability/CHANGES.md`, versions 4.0.1 and 5.0.0.
