---
title: Profitability
about: CAS_COST_001
---

# Profitability

<!-- build:begin description -->
A margin earned from the ordinary business, and kept through weaker years, is what the rest of the cash flow analysis rests on. The topic looks at gross and operating margins over several years, their lowest point and their recent direction, and at whether costs are mostly fixed or variable. It also separates profit from the core trade from one-off gains such as asset sales, grants or insurance payouts.
<!-- build:end -->

## Two margins and what each shows

The gross margin is gross profit, revenue less the cost of the goods or services sold, as a share of revenue. It shows what the business keeps on each sale before its overheads, and it moves with prices, input costs and the mix of products. The operating margin is operating profit, after overheads and depreciation but before interest and tax, as a share of revenue. It shows whether the whole business, not only the product, earns a profit. Where the accounts show no cost of sales, as in many service businesses, the operating margin before depreciation, close to the EBITDA margin, takes the place of the gross margin.

Neither figure means much on its own. A gross margin of twelve per cent is comfortable for a grain trader and alarming for a software company. The useful comparisons are with the company's own record and with others in the same business. The latest year shows where the business stands; the worst of the last five shows what a bad year looks like for this business, and the distance between the two is the room it has had. A margin that has fallen over the last two years needs its cause found, which often lies with input costs that could not be passed on, or with prices that competitors have pushed down.

Profit also has to come from the trade. A gain on the sale of land, an insurance payout, a grant, a debt forgiven or income from investments raises profit in the year it arrives and will not meet the next instalment. Where such items make up a large share of profit before tax, the ordinary business earns less than the headline figure suggests.

## Why the cost structure matters

How costs behave when sales fall decides how hard a weak year hits. Raw materials, freight and commissions fall with volume. Rent, salaried staff, depreciation and interest stay for at least a year. A business whose costs are mostly fixed carries what is called operating leverage: profit moves much faster than revenue, in both directions.

Take a bakery with revenue of 100, variable costs of 60 and fixed costs of 30, so an operating profit of 10. If its sales fall by fifteen per cent, revenue is 85, variable costs fall to 51, fixed costs stay at 30, and operating profit is 4. A fall of fifteen per cent in sales has removed sixty per cent of the profit. A trader with the opposite structure, almost all of its costs variable, keeps its margin when volume falls but lives on so thin a margin that a small change in prices takes most of it.

Knowing which kind of business it is shapes the downside case, and often the structure. A manufacturer with high fixed costs and a volatile market may need a longer tenor, a sculpted repayment profile or a reserve that covers a bad year. A business whose margin has held through a drought or a price war has shown something that a forecast cannot.

## How the framework examines it

The assumption is that the margin comes from the ordinary business and has held through good years and bad. It is tested on the record of years that have already happened, not on a modelled shock. Three tests can go against it: a gross margin lower than two years earlier, an operating loss in any of the last five years, and items outside the ordinary business above about a quarter of profit before tax. Four questions record the latest gross margin, the lowest of five years, whether costs are mostly fixed, and, only where every year made an operating profit, the lowest operating margin. There is no risk signal and no mitigation check.

<!-- build:begin glance -->
- **Assumption:** The party earns its margin from its ordinary business, and that margin has held through good years and bad.
- **Assessment area:** Cash flow and debt. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, observed.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Matters more when:**
  - OBS_VALUE_CHAIN_001 is `trader`. A trader lives on a thin margin, so a small fall takes most of the profit.
  - OBS_VALUE_CHAIN_001 is `manufacturer`. A manufacturer carries fixed costs, so a fall in volume cuts profit faster than revenue.
  - OBS_CASHFLOW_BASIS_001 is `projected`. A projected margin has to be measured against the margin the party has earned before.
- **Matters less when:**
  - OBS_BORROWER_001 is `spv`. A single-purpose company has few costs of its own, and contracts fix most of them.
- **Looked at again when a new source arrives:**
  - Audited financial statements. A new year can be the new worst year, or show the margin turning.
  - Management accounts. Interim figures show the margin since the last audit.
- **Leads to:**
  - [Projections and downside](CAS_PROJECTIONS_001.md), when OBS_COST_002 is `fixed_dominant`. The downside case should show what a fall in volume does to profit when the costs stay.
  - [Inputs and suppliers](CAS_INPUT_CONC_001.md), when OBS_COST_004 is yes. A falling margin often starts with input costs that could not be passed on.
  - [Sector and market](CAS_SECTOR_MARKET_001.md), when OBS_COST_004 is yes. A falling margin can also come from prices that competition has pushed down.
- **Checks:** 4 questions, 3 tests. Conditional: 1 of 7.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_COST_001 | question | number |  | What was the party's gross margin in the latest financial year (gross profit as a share of revenue)? |
| OBS_COST_006 | question | number |  | What was the party's lowest gross margin in any of the last five financial years? |
| OBS_COST_002 | question | choice |  | Are the party's costs mostly fixed or mostly variable? |
| OBS_COST_004 | test | yes/no |  | Is the party's gross margin in the latest financial year lower than it was two years earlier? |
| OBS_COST_007 | test | yes/no |  | Did the party make an operating profit (before interest and tax, and without one-off items) in each of the ... |
| OBS_COST_009 | question | number | OBS_COST_007 is yes | What was the party's lowest operating margin (operating profit before one-off items, as a share of revenue) ... |
| OBS_COST_008 | test | yes/no |  | In any of the last three years, did items outside the ordinary business make up more than about a quarter of ... |
<!-- build:end -->

Costs that are mostly fixed lead to [Projections and downside](CAS_PROJECTIONS_001.md), whose downside case should show what a fall in volume does to profit. A falling margin leads to [Inputs and suppliers](CAS_INPUT_CONC_001.md), for input costs that could not be passed on, and to [Sector and market](CAS_SECTOR_MARKET_001.md), for prices that competition has pushed down. A large move in margin in one year is first examined for its cause under [Changes that need a cause](CAS_CHANGES_001.md), and gains that brought in no cash, such as revaluations, under [The accounts](CAS_ACCOUNTS_001.md).

## Limits and open questions

- **No level for the fall.** How far the margin fell in the worst year is read from the latest margin against the lowest. No check sets a limit, and none records the margins of others in the same business, against which the figures are best read.
- **Five years may not span a cycle.** A party with fewer years of accounts gives a shorter record still, and its answers say so.
- **A margin that held is not a forecast.** The forward case, and what a stress does to it, is examined under Projections and downside.
- **Two years, and a quarter, are guides.** The test of a falling margin compares two years only, so a fall that came and went between them passes it, although the worst-year figures still show it. The quarter of profit before tax for one-off items is indicative.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic applies once OBS_SECTOR_001 says the credit is corporate or a project; OBS_CHG_002 in [CAS_CHANGES_001](CAS_CHANGES_001.md) leads here. It is a [resilience assumption](../reference/testable-statement.md), observed: it concerns how the margin fared in bad years, and those years have already happened, so its tests rest on the accounts (paper, section 5). A loss in one year shows how the loan might fail and does not by itself rule out repayment. OBS_COST_001, OBS_COST_006, OBS_COST_002 and OBS_COST_009 are [discovery](../reference/discovery.md); OBS_COST_009 is the margin beside OBS_COST_007 (paper, Annex A.1, rule 6). This page once read OBS_COST_004 as a [risk signal](../reference/risk-signal.md). It stays a test: a fall may leave a margin that has broadly held, but no test a lender could answer from the accounts would show that a given fall leaves the assumption standing, so a risk signal would have nothing to open (paper, section 6 and Annex A.1, rule 5). The example deal also relies on its yes giving the topic an adverse finding. OBS_COST_004 can rest on the client's word, and a yes is believed as an admission. "Margin" in the assumption covers both the gross margin of OBS_COST_004 and the operating profit of OBS_COST_007 and OBS_COST_008.

**History.** Version 5.0.0 gave the topic its statement type and basis; OBS_COST_007 and OBS_COST_008 said what not knowing means and that a favourable answer needs every year read; and OBS_COST_009 was added to record the lowest operating margin where every year made a profit (`bankability/CHANGES.md`, version 5.0.0).

**Open points.**

- Proposal: record the gap between OBS_COST_001 and OBS_COST_006 as the measure of whether the margin "held". Not built: both figures are already recorded, so a third check would ask the same thing again; the room in the worst year is now OBS_COST_009.
- Proposal: treat OBS_COST_004 as a risk signal. Not built: no test a lender can answer would show a given fall harmless to the assumption, and the example deal relies on its answer giving the topic an adverse finding.
- The assumption speaks of margin, while OBS_COST_007 and OBS_COST_008 test profit after overheads. Left as it is: "margin" covers operating as well as gross margin; a rewording to "margin and profit" is for the owner.
- To confirm: OBS_COST_004 as a test rather than a risk signal.
- To confirm: the statement type resilience assumption for a record of bad years already past, observed rather than a stated shock.
- To confirm: OBS_COST_009, the lowest operating margin of five years, asked where every year made a profit.
- To confirm: a quarter in OBS_COST_008, and two years in OBS_COST_004.

**Sources.** Methodology paper, section 5 (statement types), section 6 ("What a test can establish") and Annex A.1 (rules 5 and 6). `bankability/CHANGES.md`, version 5.0.0.
