---
title: Profitability
about: CAS_COST_001
---

# Profitability

## What it is

The lender relies on the party earning its margin from its ordinary business, and on that margin having held through the bad years as well as the good. An operating loss in any of the last five years, or profit that rests on one-off gains, would show it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The party earns its margin from its ordinary business, and that margin has held through good years and bad.
- **Pillar:** Cash flow and debt. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Checks:** 3 questions, 3 tests. With a condition of their own: 0 of 6.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_COST_001 | question | number |  | What was the party's gross margin in the latest financial year (gross profit as a share of revenue)? |
| OBS_COST_006 | question | number |  | What was the party's lowest gross margin in any of the last five financial years? |
| OBS_COST_002 | question | choice |  | Are the party's costs mostly fixed or mostly variable? |
| OBS_COST_004 | test | yes/no |  | Is the party's gross margin in the latest financial year lower than it was two years earlier? |
| OBS_COST_007 | test | yes/no |  | Did the party make an operating profit (before interest and tax, and without one-off items) in each of the ... |
| OBS_COST_008 | test | yes/no |  | In any of the last three years, did items outside the ordinary business make up more than about a quarter of ... |
<!-- build:end -->

## What we know

**How it is tested today.** The indicator applies once OBS_SECTOR_001 says the credit is corporate or a project. Three questions set the figures: the latest gross margin (OBS_COST_001), the lowest of five years (OBS_COST_006) and whether costs are mostly fixed (OBS_COST_002, which leads to [CAS_PROJECTIONS_001](CAS_PROJECTIONS_001.md) when they are). Three tests can go against the claim: a gross margin lower than two years earlier (OBS_COST_004, which leads to [CAS_INPUT_CONC_001](CAS_INPUT_CONC_001.md) and [CAS_SECTOR_MARKET_001](CAS_SECTOR_MARKET_001.md)), an operating loss in any of five years (OBS_COST_007), and items outside the ordinary business above about a quarter of profit before tax (OBS_COST_008). No check has a condition, and there is no mitigant. OBS_CHG_002 in [CAS_CHANGES_001](CAS_CHANGES_001.md) leads here.

**In the paper's terms.** Our reading: a [robustness claim](../concepts/claim.md), observed: the bad year is one that has already happened. The lender's repayment from operating cash flow is at stake. OBS_COST_001, OBS_COST_006 and OBS_COST_002 are [discovery](../concepts/discovery.md). OBS_COST_007 and OBS_COST_008 are [claim tests](../concepts/claim-test.md): a loss in a bad year, or profit from a sale or a grant, contradicts the wording. OBS_COST_004 is a [risk signal](../concepts/risk-signal.md): a margin a little lower than two years ago can still have held. Today its yes marks the claim challenged.

**What its tests can and cannot establish.** OBS_COST_001 and OBS_COST_006 are not tests, so how far the margin fell in the worst year is left to the analyst. OBS_COST_001's reason says to read it against others in the same business, and no check here records their margin. Five years may not span a full cycle. A margin that held in the past does not show that it will hold: the forward case is in [CAS_PROJECTIONS_001](CAS_PROJECTIONS_001.md). OBS_COST_004 compares two years only, so a fall that came and went between them passes. A yes to OBS_COST_007 hides how close to a loss the worst year came.

## Assumptions and open points

- Proposal: record the gap between OBS_COST_001 and OBS_COST_006 as the measure of whether the margin "held".
- Proposal: treat OBS_COST_004 as a risk signal.
- The claim speaks of margin, while OBS_COST_007 and OBS_COST_008 test profit after overheads.
- To confirm: a quarter in OBS_COST_008, and two years in OBS_COST_004.

## Sources

- Paper, section 5 (claim types), section 6 ("What a test can establish").

