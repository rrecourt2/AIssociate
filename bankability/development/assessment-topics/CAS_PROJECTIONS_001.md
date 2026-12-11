---
title: Projections and downside
about: CAS_PROJECTIONS_001
---

# Projections and downside

<!-- build:begin description -->
Where repayment depends on future results, the forecast deserves the same scrutiny as the accounts. The topic asks whether its assumptions are written down and independently reviewed, how its growth and margins compare with the record, and how well the business met last year's budget. It then tests whether debt service is still paid when revenue, margins and timing are as bad as the business has already seen.
<!-- build:end -->

## What makes a forecast credible

A financial model is a set of assumptions run through arithmetic. The arithmetic can be checked mechanically; the assumptions carry the risk. A credible forecast states each of them, volumes, prices, input costs, capital spending, working capital, interest and exchange rates, and says where it comes from: a contract, the company's own history, a market study. A figure typed into the model with no source is a hope, however precise it looks. A model audit or an independent adviser's review tests both the arithmetic and the sources, and the signature of the company's auditor on past accounts does neither.

The company's own record is the natural benchmark. Revenue growth and margins within the range of the last five years ask the lender to believe in the business as it has been. A forecast above the best of those years asks it to believe in an improvement: a new line, a new market, a turnaround. Such a forecast is not wrong for that, but repayment then depends on the improvement happening, and the case for it has to be made separately. A business with no history can be compared only with others of the same kind.

The best evidence of how far a forecast can be trusted is the forecaster's record. A company that missed last year's approved budget for revenue or operating profit by a wide margin is asking for trust in the next one. Comparing the budget approved before the year began with the outcome often teaches more about management than any presentation.

## The downside case and the room for error

The base case is what the business expects. The downside case asks what happens when revenue, margin and the timing of cash are as bad as the business has already seen, with the new facility drawn in full and the existing debt in place, year by year to the final repayment. A case that trims the base case by a few per cent is not a downside. A case that stops before the last repayment can show a missed payment but cannot show that all are met.

A single figure summarises the room for error: how far revenue can fall below the base case, with costs behaving as they have in the past, before a payment is missed. Take a company whose base case shows revenue of 100, variable costs of 55, and fixed costs and upkeep of 15, leaving, with tax left aside, 30 to meet debt service of 24. Each unit of lost revenue removes 0.45 of cash, so revenue can fall by about 13 per cent before the 6 of headroom is gone. If the company's revenue has fallen by 18 per cent in a single year before, the loan as proposed does not survive a repeat.

That answer is the start of a better structure rather than the end of the deal. A smaller amount, a longer tenor, a grace period that matches the ramp-up of new capacity, or repayments sculpted to the seasons can bring the downside case back into line, and the amount and profile of the loan can still be changed at this stage.

## How the framework examines it

The assumption joins two parts: that the forecast rests on assumptions that can be checked against the company's record, and that debt service is still paid in a downside case. Where projections exist, three tests examine the first part: written assumptions, an independent review, and growth and margin against the last five years. A miss of more than about a tenth against last year's budget is always tested. The decisive test is the downside case, set no better than the worst of five years, which is a guide an institution can deepen. The lender's own case or an independent adviser's is better evidence than the party's model, and the test stays open until such a case is run to the final repayment. A question records how far revenue can fall. There is no mitigation check.

<!-- build:begin glance -->
- **Assumption:** The projections rest on assumptions that can be checked against the party's own record, and debt service is still paid when revenue, margin and timing are as bad as the party has seen.
- **Assessment area:** Cash flow and debt. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, modelled.
- **Matters more when:**
  - OBS_CASHFLOW_BASIS_001 is `projected`. The primary source of repayment is a forecast, so the forecast is what the lender is lending against.
  - OBS_LIFECYCLE_001 is `greenfield`. A new business has no record to hold the forecast against.
  - OBS_CAPEX_PLAN_001 is yes. Repayment counts on capacity that is not yet built.
- **Looked at again when a new source arrives:**
  - Financial model. A new version of the model can change the assumptions and the downside.
  - Audited financial statements. A new year of actual figures shows whether the forecast was met.
  - Management accounts. Interim figures show whether the current year is on budget.
- **Leads to:**
  - [Terms](CAS_TERM_SHEET_001.md), when OBS_PROJ_006 is no. The amount and the profile of the loan can still be changed.
- **Checks:** 3 questions, 5 tests. Conditional: 4 of 8.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_PROJ_001 | question | yes/no |  | Has the party prepared financial projections (a financial model, a business plan with figures, or a budget ... |
| OBS_PROJ_002 | question | choice | OBS_PROJ_001 is yes | What period do the projections cover? |
| OBS_PROJ_003 | test | yes/no | OBS_PROJ_001 is yes | Are the assumptions behind the projections written down, so that each can be checked against a source: ... |
| OBS_PROJ_004 | test | yes/no | OBS_PROJ_001 is yes | Has someone independent of the party, and of whoever built the projections, reviewed them: the arithmetic of ... |
| OBS_PROJ_005 | test | choice | OBS_PROJ_001 is yes | How do the revenue growth and the margin in the projections compare with what the party achieved in the last ... |
| OBS_PROJ_008 | test | yes/no |  | Did the party's revenue or operating profit in the last financial year fall short of its own budget or ... |
| OBS_PROJ_006 | test | yes/no |  | Is all debt service still paid when due in a downside case that sets revenue, margin and timing no better ... |
| OBS_PROJ_007 | question | number |  | By what share can revenue fall below the base case, with costs behaving as they did in the party's past, ... |
<!-- build:end -->

An adverse downside case leads to [Terms](CAS_TERM_SHEET_001.md), where the amount and profile of the loan can still be changed. Last year's cover and the worst of five years are worked out under [Cash flow against debt service](CAS_DEBT_SERVICE_001.md), which sends a worst year that would not have paid here. Costs that are mostly fixed, found under [Profitability](CAS_COST_001.md), should show in the downside case, and [Sector and market](CAS_SECTOR_MARKET_001.md) looks back ten years at the market's own swings.

## Limits and open questions

- **One scenario.** A downside case that is met shows payments met in one scenario, by default the company's worst of five years, and nothing about a deeper shock unless the institution sets one. The figure for the room for error covers a fall in revenue alone, not in margin or timing.
- **Checkable is not checked.** Written assumptions show that the forecast can be checked, not that it was. A forecast can fail the tests of its credibility while the downside case still passes.
- **Five years or ten.** The downside looks back five years, while the examination of the sector looks back ten. Which horizon to use is undecided.
- **Whose model.** The company's own model counts only as supporting evidence for the downside case. Whether it may settle the test is undecided. The tenth for a missed budget is indicative.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** OBS_PROJ_001 opens the topic. A yes opens OBS_PROJ_002, OBS_PROJ_003, OBS_PROJ_004 and OBS_PROJ_005. A no does not close it: OBS_PROJ_008, OBS_PROJ_006 and OBS_PROJ_007 are asked either way. OBS_PROJ_006 runs to the final repayment, records the case and the model's version, and stays open until a downside case is run; a case that stops earlier settles it only if it misses a payment. OBS_PROJ_007 is taken from the same model and base case, and records the point of failure for revenue beside OBS_PROJ_006 (paper, Annex A.1, rule 6). The basis is modelled because OBS_PROJ_006 decides the topic most directly; OBS_PROJ_003, OBS_PROJ_004, OBS_PROJ_005 and OBS_PROJ_008 are observed. An earlier reading made OBS_PROJ_004, OBS_PROJ_005 and OBS_PROJ_008 [risk signals](../reference/risk-signal.md); they stay tests. Each bears on the first half of the assumption, and the only test any could open, debt service under a weaker forecast, is already asked of every deal as OBS_PROJ_006. A no to OBS_PROJ_004 or a miss in OBS_PROJ_008 does not by itself make the assumptions uncheckable; they count against the assumption because no further test could settle what they show.

**History.** The testable statement was rewritten to say what a lender relies on, and a check of version 3 was dropped because OBS_PROJ_006 asks it (`bankability/CHANGES.md`, version 4.0.1). Version 5.0.0 gave the topic its statement type and basis, tied OBS_PROJ_007 to the model of OBS_PROJ_006, and had OBS_PROJ_006 run to the final repayment and record its case.

**Open points.**

- The assumption joins two statements: an observed one about the forecast and a modelled one about the downside. Whether to split it is for the whole framework to decide.
- Not built as a separate test: that the projections reach the final repayment. OBS_PROJ_006 asks for all debt service, and its note now says the case runs to the final repayment and stays open where it stops earlier.
- The downside looks back five years, while OBS_MARKET_002 in [CAS_SECTOR_MARKET_001](CAS_SECTOR_MARKET_001.md) looks back ten and points here. To confirm which horizon to use.
- To confirm: whether the party's own model may settle OBS_PROJ_006. The framework counts it only as supporting.
- To confirm: that OBS_PROJ_004, OBS_PROJ_005 and OBS_PROJ_008 should count against the assumption as tests, rather than as risk signals.
- To confirm: that a downside case stopping before the final repayment should leave OBS_PROJ_006 open rather than answer it for the years covered.

**Sources.** Methodology paper, sections 5 and 6, and Annex A.1. `bankability/CHANGES.md`, versions 4.0.1 and 5.0.0.
