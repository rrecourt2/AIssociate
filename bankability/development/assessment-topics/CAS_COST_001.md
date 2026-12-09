---
title: Profitability
about: CAS_COST_001
---

# Profitability

## What it is

The lender relies on the party earning its margin from its ordinary business, and on that margin having held through the bad years as well as the good. An operating loss in any of the last five years, or profit that rests on one-off gains, would show it wrong.

## At a glance

<!-- build:begin glance -->
- **Testable statement:** The party earns its margin from its ordinary business, and that margin has held through good years and bad.
- **Assessment area:** Cash flow and debt. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, observed.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Checks:** 4 questions, 3 tests. With a condition of their own: 1 of 7.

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

## What we know

**How it is tested today.** The topic applies once OBS_SECTOR_001 says the credit is corporate or a project. Three questions set the figures: the latest gross margin (OBS_COST_001), the lowest of five years (OBS_COST_006) and whether costs are mostly fixed (OBS_COST_002, which leads to [CAS_PROJECTIONS_001](CAS_PROJECTIONS_001.md) when they are). Three tests can go against the statement: a gross margin lower than two years earlier (OBS_COST_004, which leads to [CAS_INPUT_CONC_001](CAS_INPUT_CONC_001.md) and [CAS_SECTOR_MARKET_001](CAS_SECTOR_MARKET_001.md)), an operating loss in any of five years (OBS_COST_007), and items outside the ordinary business above about a quarter of profit before tax in any of three years (OBS_COST_008). Each test says what not knowing means, and OBS_COST_007 and OBS_COST_008 say that a favourable answer needs every year read and named. Where OBS_COST_007 finds a profit in every year, OBS_COST_009 records the lowest operating margin of the five, so that the room left in the worst year shows. There is no mitigation check. OBS_CHG_002 in [CAS_CHANGES_001](CAS_CHANGES_001.md) leads here.

**In the paper's terms.** The framework holds a [resilience assumption](../reference/testable-statement.md), observed: it is about how the margin fared in bad years, and the bad years have already happened, so its tests rest on the accounts (paper, section 5). A loss in one year shows how the loan might fail and does not by itself rule out repayment, which is the lender's objective at stake. OBS_COST_001, OBS_COST_006, OBS_COST_002 and OBS_COST_009 are [discovery](../reference/discovery.md) questions; OBS_COST_009 is the margin beside OBS_COST_007 (paper, Annex A.1, rule 6). OBS_COST_004, OBS_COST_007 and OBS_COST_008 are [tests](../reference/test.md). This page once read OBS_COST_004 as a [risk signal](../reference/risk-signal.md). It stays a test: a fall that its note counts may still leave a margin that has broadly held, but no test in the framework, and none a lender could answer from the accounts, would show that a given fall leaves the statement standing, so a risk signal would have nothing to open (paper, section 6 and Annex A.1, rule 5). The example deal also relies on its yes giving the topic an adverse finding. "Margin" in the statement covers both the gross margin of OBS_COST_004 and the operating profit of OBS_COST_007 and OBS_COST_008.

**What its tests can and cannot establish.** How far the gross margin fell in the worst year is read from OBS_COST_001 against OBS_COST_006; no check states a limit. OBS_COST_001's reason says to read it against others in the same business, and no check here records their margin. Five years may not span a full cycle, and a party with fewer years of accounts gives a shorter record, which its answers say. A margin that held in the past does not show that it will hold: the forward case is in [CAS_PROJECTIONS_001](CAS_PROJECTIONS_001.md). OBS_COST_004 compares two years only, so a fall that came and went between them passes it, though OBS_COST_006, OBS_COST_007 and OBS_COST_009 still show the worst year. OBS_COST_004 can rest on the client's word, and a yes is believed as an admission.

**History.** The topic was given its statement type and basis; OBS_COST_007 and OBS_COST_008 said what not knowing means and that a favourable answer needs every year read; and OBS_COST_009 was added to record the lowest operating margin where every year made a profit (CHANGES.md, version 5.0.0).

## Assumptions and open points

- Proposal: record the gap between OBS_COST_001 and OBS_COST_006 as the measure of whether the margin "held". Not built: both figures are already recorded, so a third check would ask the same thing again; the room in the worst year is now OBS_COST_009.
- Proposal: treat OBS_COST_004 as a risk signal. Not built: no test a lender can answer would show a given fall harmless to the statement, and the example deal relies on its answer giving the topic an adverse finding.
- The statement speaks of margin, while OBS_COST_007 and OBS_COST_008 test profit after overheads. Left as it is: "margin" covers operating as well as gross margin; a rewording to "margin and profit" is for the owner.
- To confirm: OBS_COST_004 as a test rather than a risk signal.
- To confirm: the statement type resilience assumption for a record of bad years already past, observed rather than a stated shock.
- To confirm: OBS_COST_009, the lowest operating margin of five years, asked where every year made a profit.
- To confirm: a quarter in OBS_COST_008, and two years in OBS_COST_004.

## Sources

- Paper, section 5 (statement types), section 6 ("What a test can establish"), Annex A.1 (rule 6, margins).

