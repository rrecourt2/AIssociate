---
title: Working capital
about: CAS_WORKING_CAP_001
---

# Working capital

<!-- build:begin description -->
Stock and receivables are where a trading or processing business keeps much of its money, and where a loss can go unnoticed for longest. The topic asks whether they exist, are worth what the accounts say and turn into cash on time, and whether the credit lines that finance them last through the peak of the season.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Condition:** The party's stock and receivables exist, are worth what its accounts say and turn into cash on time, and its working capital is financed through the peak of the season.
- **Assessment area:** Liquidity and financial risks. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Matters more when:**
  - OBS_VALUE_CHAIN_001 is `trader`. A trader's assets are almost all stock and receivables, financed with short-term debt.
  - OBS_SECTOR_002 is `agribusiness`. Stock builds up over a season and turns into cash from a single harvest.
  - OBS_LIFECYCLE_001 is `expanding`. Growth ties up cash in stock and receivables before the sales are collected.
- **Looked at again when a new source arrives:**
  - Audited financial statements. New accounts show stock, receivables and the provisions against them at a new date.
  - Management accounts. Monthly figures show the seasonal peak, which a year-end balance sheet hides.
- **Checks:** 1 question, 5 tests, 1 risk signal. Conditional: 3 of 7.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_WC_001 | question | number |  | How many days pass, on average, between the party paying for its inputs and collecting the cash from its ... |
| OBS_WC_002 | test | yes/no |  | Do the party's customers pay, on average, within the credit terms the party gives them (days of receivables ... |
| OBS_WC_005 | test | number |  | What share of the party's trade receivables, by value, is more than ninety days past its due date? |
| OBS_WC_006 | risk signal | yes/no | OBS_VALUE_CHAIN_001 is `primary_producer`; or OBS_VALUE_CHAIN_001 is `manufacturer`; or OBS_VALUE_CHAIN_001 is `trader`; or OBS_VALUE_CHAIN_001 is `distributor`; or OBS_VALUE_CHAIN_001 is `retailer`; or OBS_VALUE_CHAIN_001 is `developer` | Was the stock in the latest annual accounts counted with the auditor or another independent party present, ... |
| OBS_WC_010 | test | yes/no | OBS_WC_006 goes against its assumption | When the lender, or an inspector independent of the party, checked the stock during due diligence, was it ... |
| OBS_WC_007 | test | yes/no | OBS_VALUE_CHAIN_001 is `primary_producer`; or OBS_VALUE_CHAIN_001 is `manufacturer`; or OBS_VALUE_CHAIN_001 is `trader`; or OBS_VALUE_CHAIN_001 is `distributor`; or OBS_VALUE_CHAIN_001 is `retailer`; or OBS_VALUE_CHAIN_001 is `developer` | Is more than about a tenth of the stock, by value, older than one normal selling season or production cycle, ... |
| OBS_WC_008 | test | yes/no |  | Do the credit lines that finance the party's seasonal stock and receivables fall due, or come up for the ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** OBS_WC_001 measures the cash cycle. Three tests wait for nothing: payment within terms (OBS_WC_002), receivables more than ninety days overdue (OBS_WC_005) and lines that end or come up for review before the season turns to cash (OBS_WC_008). Advances not returned within a season (OBS_WC_009) are asked in [CAS_CLIENT_FINANCE_001](CAS_CLIENT_FINANCE_001.md). Once OBS_VALUE_CHAIN_001 names one of six places in the value chain, such as manufacturer or trader, two checks on stock are asked: whether someone independent counted it and it is valued at no more than it can be sold for (OBS_WC_006), and its age and support by prices (OBS_WC_007). A no to OBS_WC_006 opens OBS_WC_010: the lender or an independent inspector checks the stock against the stock list during due diligence.

**In the paper's terms.** A [necessary condition](../reference/testable-statement.md), observed, on the lender's repayment (paper, section 5). The parts of the statement that look forward (cash on time, financing through the peak) are tested on present evidence: the payment record and the terms of the lines in place. The modelled test of the coming twelve months is OBS_LIQ_007 in [CAS_LIQUIDITY_001](CAS_LIQUIDITY_001.md). OBS_WC_001 is [discovery](../reference/discovery.md). OBS_WC_002, OBS_WC_005, OBS_WC_007, OBS_WC_008 and OBS_WC_010 are [tests](../reference/test.md). OBS_WC_006 is a [risk signal](../reference/risk-signal.md) tested by OBS_WC_010: a count by the party's own staff alone is a gap in [evidence quality](../reference/evidence-quality.md), not a finding that the stock is missing (paper, section 6). OBS_WC_008 stays a test: a line that can end mid-season leaves the season unfinanced as the statement words it, and the test that would settle it, whether the party pays through its weakest month without that line, is OBS_LIQ_007, which is asked on every deal this topic is.

**What its tests can and cannot establish.** The statement speaks of all stock and receivables: full coverage needs the ageing list and the stock list reconciled to the accounts at the seasonal peak. OBS_WC_002 takes an average, which can hide a large customer who pays late. OBS_WC_005 and OBS_WC_007 allow up to a tenth, so a favourable answer does not verify the whole set (paper, section 6). OBS_WC_010 verifies existence only for the places and lines examined, and only where the stock list reconciles to the stock in the accounts; a sample gives partial coverage, and one shortfall contradicts the statement. Value against prices rests on OBS_WC_007, not on OBS_WC_010.

**History.** OBS_WC_006 replaced a check on whether stock management is documented, which could not fail in a way that matters, and another check moved to OBS_CHG_003 in [CAS_CHANGES_001](CAS_CHANGES_001.md) (CHANGES.md, version 4.0.1). The rebuild gave the topic its statement type and basis, made OBS_WC_006 a risk signal that opens a new check of the stock (OBS_WC_010), and gave each test what not knowing means (CHANGES.md, version 5.0.0). For the whole framework, OBS_WC_009 moved with its ID to [CAS_CLIENT_FINANCE_001](CAS_CLIENT_FINANCE_001.md), where it is a risk signal of the test of the whole book: advances are a loan book, not stock or receivables of trade (CHANGES.md, version 5.0.0).

**Open points.**

- Advances to suppliers and farmers left with OBS_WC_009 for [CAS_CLIENT_FINANCE_001](CAS_CLIENT_FINANCE_001.md), not for [CAS_SUPPLIER_LINK_001](CAS_SUPPLIER_LINK_001.md) as this page proposed: they are a loan book, which the supplier link cannot test as a whole. They are now asked of every agribusiness and of a business that grows, buys, processes or trades farm produce at a scale that matters, and of another business only where OBS_ACTIVITY_001 records that it finances its customers or suppliers, no longer of every company and project.
- Proposal, not built: split OBS_WC_008 into a test and a risk signal. Its meaning cannot change, and the test a risk signal would open is OBS_LIQ_007 in [CAS_LIQUIDITY_001](CAS_LIQUIDITY_001.md).
- Not built: a mitigation check for insurance of receivables, security over stock or a borrowing base. Cover of receivables is OBS_REC_SECURITY_001 in [CAS_REVENUE_001](CAS_REVENUE_001.md), security over stock is in [CAS_SECURITY_PACKAGE_001](CAS_SECURITY_PACKAGE_001.md), and a borrowing base is a term of the loan. Opening OBS_REC_SECURITY_001 on OBS_WC_005 as well would change another topic.
- Reading: the statement joins two statements, the quality of stock and receivables and the financing of the season. Whether to split it is decided for the whole framework.
- To confirm: the guides of a tenth overdue (OBS_WC_005) and a tenth of old stock (OBS_WC_007).
- To confirm: OBS_WC_010 as a test, and OBS_WC_006 as the risk signal that opens it. Where OBS_WC_006 is a no only because of the basis of valuation, OBS_WC_010 does not settle it, and OBS_WC_007 is the test of value.
- To confirm: that a line which only comes up for the bank's review mid-season should be a yes to OBS_WC_008, which many seasonal lines would give.
- To confirm: the statement type, necessary condition and observed, for a statement whose parts look forward.

**Sources.**

- Paper, section 5 (statement types), section 6 ("What a test can establish").
- CHANGES.md, versions 4.0.1 and 5.0.0.

