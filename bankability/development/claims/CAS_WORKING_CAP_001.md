---
title: Working capital
about: CAS_WORKING_CAP_001
---

# Working capital

## What it is

The lender relies on the party's stock and receivables being real, worth their value in the accounts and collected in time, and on the credit lines that finance them lasting through the busiest month. Customers who pay late, old or overvalued stock, or a line that ends before the season's stock is sold would show it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The party's stock and receivables exist, are worth what its accounts say and turn into cash on time, and its working capital is financed through the peak of the season.
- **Pillar:** Liquidity and financial risks. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Checks:** 1 question, 6 tests. With a condition of their own: 2 of 7.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_WC_001 | question | number |  | How many days pass, on average, between the party paying for its inputs and collecting the cash from its ... |
| OBS_WC_002 | test | yes/no |  | Do the party's customers pay, on average, within the credit terms the party gives them (days of receivables ... |
| OBS_WC_005 | test | number |  | What share of the party's trade receivables, by value, is more than ninety days past its due date? |
| OBS_WC_006 | test | yes/no | OBS_VALUE_CHAIN_001 is `primary_producer`; or OBS_VALUE_CHAIN_001 is `manufacturer`; or OBS_VALUE_CHAIN_001 is `trader`; or OBS_VALUE_CHAIN_001 is `distributor`; or OBS_VALUE_CHAIN_001 is `retailer`; or OBS_VALUE_CHAIN_001 is `developer` | Was the stock in the latest annual accounts counted with the auditor or another independent party present, ... |
| OBS_WC_007 | test | yes/no | OBS_VALUE_CHAIN_001 is `primary_producer`; or OBS_VALUE_CHAIN_001 is `manufacturer`; or OBS_VALUE_CHAIN_001 is `trader`; or OBS_VALUE_CHAIN_001 is `distributor`; or OBS_VALUE_CHAIN_001 is `retailer`; or OBS_VALUE_CHAIN_001 is `developer` | Is more than about a tenth of the stock, by value, older than one normal selling season or production cycle, ... |
| OBS_WC_009 | test | yes/no |  | Does the party's balance sheet carry advances paid to suppliers, farmers or contractors that are still ... |
| OBS_WC_008 | test | yes/no |  | Do the credit lines that finance the party's seasonal stock and receivables fall due, or come up for the ... |
<!-- build:end -->

## What we know

**How it is tested today.** OBS_WC_001 measures the cash cycle. Four tests wait for nothing: payment within terms (OBS_WC_002), receivables more than ninety days overdue (OBS_WC_005), advances not returned within a season (OBS_WC_009) and lines that end before the season turns to cash (OBS_WC_008). The two tests on stock, its count and value (OBS_WC_006) and its age (OBS_WC_007), are asked once OBS_VALUE_CHAIN_001 names one of six places in the value chain, such as manufacturer or trader.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed, on the lender's repayment. OBS_WC_001 is [discovery](../concepts/discovery.md). OBS_WC_002, OBS_WC_005 and OBS_WC_007 are [claim tests](../concepts/claim-test.md) of one part of the wording each. OBS_WC_006 is a [risk signal](../concepts/risk-signal.md): a count by the party's own staff alone is a no, yet the stock may exist. OBS_WC_009 is a risk signal too, because the claim does not name advances. So is OBS_WC_008: its note makes a line that only comes up for review mid-season a yes, and the bank may keep it. Today an adverse answer to any of the three marks the claim challenged.

**What its tests can and cannot establish.** The claim speaks of all stock and receivables: full coverage needs the ageing list and the stock list reconciled to the accounts at the seasonal peak. OBS_WC_002 takes an average, which can hide a large customer who pays late. OBS_WC_005 and OBS_WC_007 allow up to a tenth, so a favourable answer does not verify the whole set (paper, section 6).

**History.** OBS_WC_006 replaced a check on whether stock management is documented, which could not fail in a way that matters, and another check moved to OBS_CHG_003 in [CAS_CHANGES_001](CAS_CHANGES_001.md) (CHANGES.md, version 4.0.1).

## Assumptions and open points

- Proposal: name advances to suppliers and farmers in the claim, or move OBS_WC_009 to [CAS_SUPPLIER_LINK_001](CAS_SUPPLIER_LINK_001.md).
- Proposal: split OBS_WC_006, so that a missing independent count is a gap in [evidence quality](../concepts/evidence-quality.md) and a value above the price it can be sold for is the test.
- Proposal: split OBS_WC_008, so that a line that falls due before the season turns to cash is a test and a line that only comes up for review is a signal.
- No mitigant asks about insurance of receivables, security over stock or a borrowing base.
- To confirm: the guides of a tenth overdue (OBS_WC_005) and a tenth of old stock (OBS_WC_007).

## Sources

- Paper, section 5 (claim types), section 6 ("What a test can establish").
- CHANGES.md, version 4.0.1.

