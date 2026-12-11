---
title: Working capital
about: CAS_WORKING_CAP_001
---

# Working capital

<!-- build:begin description -->
Stock and receivables are where a trading or processing business keeps much of its money, and where a loss can go unnoticed for longest. The topic asks whether they exist, are worth what the accounts say and turn into cash on time, and whether the credit lines that finance them last through the peak of the season.
<!-- build:end -->

## The cash cycle

A business pays for its inputs, holds them as stock while it processes or stores them, sells on credit, and waits to be paid. Its suppliers' credit covers part of that time. The rest has to be financed. The cash cycle measures it in days: days of stock plus days of receivables, less days of payables. A business with 90 days of stock, 45 days of receivables and 30 days of payables has a cycle of 105 days, and every extra unit of sales ties up cash for that long.

The figure is useful mainly by comparison: against the same business in earlier years and against others of its kind. A cycle that lengthens while sales grow often means that stock is building up or customers are paying more slowly, and that profits are not turning into cash. Days of payables that run well beyond the suppliers' terms usually mean the business is paying late, which finances it for a while and strains the relationships it depends on.

## What the accounts do not show

Stock and receivables are the two figures in the balance sheet that the business itself does most to estimate, and the two in which losses can stay hidden longest.

A receivable is worth what will be collected. An average collection period within the agreed terms is reassuring, but an average can hide one large customer who pays months late. The ageing list, which shows each customer's balance by how long it is overdue, is the document that says more. Once an invoice is ninety days past due, IFRS presumes the debtor in default unless the contrary can be shown, and lenders that lend against receivables usually stop counting it. A few such invoices are disputes. A large share is a pattern, and a write-down to come.

Stock is worth what it can be sold for, and only if it is there. A count by the company's own staff, with nobody independent present, leaves both its quantity and its condition resting on the company's records. That is a reason to go and see it, not a sign that it is missing. Stock held at a public warehouse or a processor needs the holder's written confirmation. Stock that has outlived a selling season, or that is carried at a value no current price supports, is likely to be sold at a loss or written off.

## Financing the season

In agriculture and food the need for working capital rises and falls with the harvest, and the year-end balance sheet may be drawn up after the peak need has passed, so that it hides it. Take a maize trader that buys 30,000 tonnes at harvest, between July and September, for 9 million, and finances it with a seasonal line of 8 million. It sells to millers over the following nine months, and they pay in sixty days. If the line comes up for the bank's review in February, the trader has by then sold about half its stock and has collected for rather less. A bank that declines to renew at that moment leaves the season unfinanced, whatever the quality of the maize. A line that runs to the month in which the last receivable is due, or a borrowing base that rises and falls with stock and receivables, matches the financing to the trade.

## How the framework examines it

The condition has to hold in full, so any of its five tests can contradict it on its own: customers that pay later than their terms, more than about a tenth of receivables over ninety days overdue, more than about a tenth of stock old or unsupported by prices, stock that an independent check does not find, and seasonal lines that end or come up for review before the season turns to cash. A question records the cash cycle. The checks on stock are asked only where the business holds stock of trade. Where no independent party counted it, a risk signal leads to a check of the stock by the lender or an inspector during due diligence.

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

Whether the business can pay everything that falls due through its weakest month, and whether its lines are committed, is tested under [Liquidity](CAS_LIQUIDITY_001.md). Advances to farmers, suppliers or customers are a loan book rather than receivables of trade, and are examined under [Financing given to customers and suppliers](CAS_CLIENT_FINANCE_001.md). Insurance of receivables is asked under [Revenue and customers](CAS_REVENUE_001.md), and security over stock under [Security package](CAS_SECURITY_PACKAGE_001.md).

## Limits and open questions

- **Averages and allowances.** Collection within terms is tested on the average, which can hide one large customer who pays late. Up to about a tenth of receivables overdue, or of stock old, is allowed, so a favourable answer does not show that the whole is sound. Both tenths are indicative.
- **A check of the stock covers what was examined.** It shows the stock exists only at the places and lines seen, and only where the stock list agrees with the accounts. A sample gives partial coverage, and one shortfall counts against the condition. The value of the stock is tested against prices, not by the check.
- **The forward-looking parts are tested on present evidence.** Whether cash comes in on time and the season is financed is read from the payment record and the terms of the lines in place. The modelled view of the coming year belongs to Liquidity.
- **A review date counts as an end.** A line that only comes up for the bank's review mid-season counts against the condition, which many seasonal lines would do. Whether that is right is not yet settled.
- **No mitigation check.** Insurance of receivables, security over stock and a borrowing base are not asked here as responses to an adverse answer.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** OBS_WC_001 is [discovery](../reference/discovery.md). OBS_WC_002, OBS_WC_005 and OBS_WC_008 wait for nothing. The checks on stock open once OBS_VALUE_CHAIN_001 names one of six places in the value chain. OBS_WC_006 is a [risk signal](../reference/risk-signal.md) tested by OBS_WC_010: a count by the party's own staff alone is a gap in [evidence quality](../reference/evidence-quality.md), not a finding that stock is missing (paper, section 6). Where OBS_WC_006 is a no only because of the basis of valuation, OBS_WC_010 does not settle it and OBS_WC_007 is the test of value. OBS_WC_008 stays a test: a line that can end mid-season leaves the season unfinanced as the condition words it, and the test that would settle it, OBS_LIQ_007 in [CAS_LIQUIDITY_001](CAS_LIQUIDITY_001.md), is asked on every deal this topic is, so it cannot be opened as a follow-up. Full coverage needs the ageing list and the stock list reconciled to the accounts at the seasonal peak. Advances not returned within a season (OBS_WC_009) are asked in [CAS_CLIENT_FINANCE_001](CAS_CLIENT_FINANCE_001.md).

**History.** OBS_WC_006 replaced a check on whether stock management is documented, which could not fail in a way that matters, and another check moved to OBS_CHG_003 in [CAS_CHANGES_001](CAS_CHANGES_001.md) (`bankability/CHANGES.md`, version 4.0.1). Version 5.0.0 gave the topic its statement type and basis, made OBS_WC_006 a risk signal that opens a new check of the stock (OBS_WC_010), and gave each test what not knowing means. In the same version OBS_WC_009 moved with its ID to [CAS_CLIENT_FINANCE_001](CAS_CLIENT_FINANCE_001.md), where it is a risk signal of the test of the whole book: advances are a loan book, not stock or receivables of trade.

**Open points.**

- Advances to suppliers and farmers left with OBS_WC_009 for [CAS_CLIENT_FINANCE_001](CAS_CLIENT_FINANCE_001.md), not for [CAS_SUPPLIER_LINK_001](CAS_SUPPLIER_LINK_001.md) as this page proposed: they are a loan book, which the supplier link cannot test as a whole. They are now asked of every agribusiness and of a business that grows, buys, processes or trades farm produce at a scale that matters, and of another business only where OBS_ACTIVITY_001 records that it finances its customers or suppliers, no longer of every company and project.
- Proposal, not built: split OBS_WC_008 into a test and a risk signal. Its meaning cannot change, and the test a risk signal would open is OBS_LIQ_007 in [CAS_LIQUIDITY_001](CAS_LIQUIDITY_001.md).
- Not built: a mitigation check for insurance of receivables, security over stock or a borrowing base. Cover of receivables is OBS_REC_SECURITY_001 in [CAS_REVENUE_001](CAS_REVENUE_001.md), security over stock is in [CAS_SECURITY_PACKAGE_001](CAS_SECURITY_PACKAGE_001.md), and a borrowing base is a term of the loan. Opening OBS_REC_SECURITY_001 on OBS_WC_005 as well would change another topic.
- Reading: the condition joins two parts, the quality of stock and receivables and the financing of the season. Whether to split it is decided for the whole framework.
- To confirm: the guides of a tenth overdue (OBS_WC_005) and a tenth of old stock (OBS_WC_007).
- To confirm: OBS_WC_010 as a test, and OBS_WC_006 as the risk signal that opens it. Where OBS_WC_006 is a no only because of the basis of valuation, OBS_WC_010 does not settle it, and OBS_WC_007 is the test of value.
- To confirm: that a line which only comes up for the bank's review mid-season should be a yes to OBS_WC_008, which many seasonal lines would give.
- To confirm: the statement type, necessary condition and observed, for a condition whose parts look forward.

**Sources.** Methodology paper, section 5 (statement types) and section 6 ("What a test can establish"). `bankability/CHANGES.md`, versions 4.0.1 and 5.0.0.
