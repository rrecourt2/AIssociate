---
title: Projections and downside
about: CAS_PROJECTIONS_001
---

# Projections and downside

<!-- build:begin description -->
Where repayment depends on future results, the forecast deserves the same scrutiny as the accounts. The topic asks whether its assumptions are written down and independently reviewed, how its growth and margins compare with the record, and how well the business met last year's budget. It then tests whether debt service is still paid when revenue, margins and timing are as bad as the business has already seen.
<!-- build:end -->

## How the framework examines it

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

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** OBS_PROJ_001 opens the topic. A yes opens OBS_PROJ_002 and three tests: written assumptions (OBS_PROJ_003), an independent review (OBS_PROJ_004), and growth and margin against the last five years (OBS_PROJ_005). A no does not close the topic: last year's budget (OBS_PROJ_008), the downside case (OBS_PROJ_006) and the room for a fall in revenue (OBS_PROJ_007) are asked either way. OBS_PROJ_006 runs to the final repayment of this loan, records the case and the model's version, and stays open until a downside case is run. A case that stops earlier settles it only if it misses a payment. OBS_PROJ_007 is taken from the same model and base case. A no to OBS_PROJ_006 points to [CAS_TERM_SHEET_001](CAS_TERM_SHEET_001.md). No mitigation check follows.

**In the paper's terms.** The framework holds a [resilience assumption](../reference/testable-statement.md) about the lender's repayment, modelled: OBS_PROJ_006, the downside case, decides it most directly. OBS_PROJ_003, OBS_PROJ_004, OBS_PROJ_005 and OBS_PROJ_008 are observed. OBS_PROJ_001 and OBS_PROJ_002 are [discovery](../reference/discovery.md). OBS_PROJ_007 is a question that records the point of failure for revenue alone, beside OBS_PROJ_006 (paper, Annex A.1, rule 6). The other five checks are [tests](../reference/test.md). An earlier reading made OBS_PROJ_004, OBS_PROJ_005 and OBS_PROJ_008 [risk signals](../reference/risk-signal.md); they stay tests. Each bears on the first half of the statement, that the forecast rests on the party's own record. The only test any of them could open, debt service under a weaker forecast, is asked of every deal already as OBS_PROJ_006, at the worst of five years. A no to OBS_PROJ_004 or a miss in OBS_PROJ_008 does not by itself make the assumptions uncheckable; they count against the statement because no further test could settle what they show.

**What its tests can and cannot establish.** A yes to OBS_PROJ_006 shows payments met in one scenario, the party's worst of five years by default, and nothing of a deeper shock unless the institution sets one. A case that stops before the final repayment can show a missed payment but not that all are paid, so the check stays open and the reason names the years not reached. OBS_PROJ_007 gives the point of failure for revenue only, not for margin or timing. A yes to OBS_PROJ_003 says the assumptions can be checked, not that they were. OBS_PROJ_004, OBS_PROJ_005 and OBS_PROJ_008 can go against the first half of the statement while the downside case still passes.

**History.** The statement was rewritten to say what a lender relies on, and a check of version 3 was dropped because OBS_PROJ_006 asks it (CHANGES.md, version 4.0.1). The rebuild gave the topic its statement type and basis, tied OBS_PROJ_007 to the model of OBS_PROJ_006, and had OBS_PROJ_006 run to the final repayment and record its case (CHANGES.md, version 5.0.0).

**Open points.**

- The statement joins two statements: an observed one about the forecast and a modelled one about the downside. Whether to split it is for the whole framework to decide.
- Not built as a separate test: that the projections reach the final repayment. OBS_PROJ_006 asks for all debt service, and its note now says the case runs to the final repayment and stays open where it stops earlier.
- The downside looks back five years, while OBS_MARKET_002 in [CAS_SECTOR_MARKET_001](CAS_SECTOR_MARKET_001.md) looks back ten and points here. To confirm which horizon to use.
- To confirm: whether the party's own model may settle OBS_PROJ_006. The framework counts it only as supporting.
- To confirm: that OBS_PROJ_004, OBS_PROJ_005 and OBS_PROJ_008 should count against the statement as tests, rather than as risk signals.
- To confirm: that a downside case stopping before the final repayment should leave OBS_PROJ_006 open rather than answer it for the years covered.

**Sources.**

- Paper, sections 5 and 6, and Annex A.1.
- CHANGES.md, versions 4.0.1 and 5.0.0.

