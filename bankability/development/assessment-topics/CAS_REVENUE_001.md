---
title: Revenue and customers
about: CAS_REVENUE_001
---

# Revenue and customers

<!-- build:begin description -->
Where the revenue comes from, and how much of it rests on a single customer, contract, product or market. Concentration is not a weakness in itself: a long relationship with a strong buyer can be an asset. The question is what would be left of the cash flow if the largest relationship were lost or went unpaid.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Assumption:** No single customer, contract or product, if lost or left unpaid, would stop the party from servicing its debt.
- **Assessment area:** Business. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, modelled.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Matters more when:**
  - OBS_CASHFLOW_BASIS_001 is `contracted`. Repayment rests on contracts, so the customers behind those contracts carry the loan.
  - OBS_SECTOR_001 is `project`. A single project usually sells one product to one buyer or one market.
- **Looked at again when a new source arrives:**
  - Audited financial statements. New accounts show another year of revenue, the customers behind it and what they still owe.
  - Offtake agreement. A new or changed sales contract changes how much revenue is fixed and who owes it.
- **Leads to:**
  - [Feasibility](CAS_FEASIBILITY_001.md), when OBS_REV_001 is no. With no sales record, the case for future revenue rests on the feasibility work.
  - [Key customer](CAS_OFFTAKER_CREDIT_001.md), when OBS_BUYER_CONC_001 is yes. The customer's own ability and obligation to pay then decide part of the party's revenue.
  - [Sector and market](CAS_SECTOR_MARKET_001.md), when OBS_REV_007 is yes. The outlook for that one product or market then decides the party's revenue.
  - [Working capital](CAS_WORKING_CAP_001.md), when OBS_REV_005 is yes. Stock, receivables and borrowing peak with the season.
  - [Liquidity](CAS_LIQUIDITY_001.md), when OBS_REV_005 is yes. Cash is thinnest just before the season pays.
- **Checks:** 4 questions, 4 tests, 2 risk signals, 1 mitigation check. Conditional: 8 of 11.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_REV_001 | question | yes/no |  | Does the party earn revenue from sales today? |
| OBS_BUYER_CONC_001 | question | yes/no |  | Does any single customer bring in about a tenth or more of the party's revenue, or would it under contracts ... |
| OBS_REV_008 | test | yes/no |  | If the largest customer stopped buying and its volume were not replaced for twelve months, would the party's ... |
| OBS_REV_003 | risk signal | yes/no | OBS_REV_001 is yes | Do the three largest customers together bring in more than half of the party's revenue? |
| OBS_REV_007 | test | yes/no | OBS_REV_001 is yes | Does one product, or one market (a country or a kind of customer), bring in more than half of the party's ... |
| OBS_REV_004 | test | number | OBS_REV_001 is yes | By what percentage a year did the party's revenue change, on average, over the last three full financial ... |
| OBS_REV_005 | question | yes/no | OBS_REV_001 is yes | Is revenue in the party's strongest quarter of the year regularly at least one and a half times revenue in ... |
| OBS_REC_GOV_001 | risk signal | number | OBS_REV_001 is yes | What share of the party's receivables is owed by government bodies (unpaid sales to the state, subsidies, tax ... |
| OBS_REV_009 | test | number | OBS_BUYER_CONC_001 is yes; or OBS_REV_003 or OBS_REC_GOV_001 goes against its assumption | Taking one at a time each of the three largest customers and each other customer that brings in about a tenth ... |
| OBS_PREPAY_001 | question | number | OBS_REV_001 is yes | What share of a year's revenue has the party collected from customers before delivery (advances received, ... |
| OBS_REC_SECURITY_001 | mitigation check | number | OBS_REV_008 or OBS_REV_003 or OBS_REV_009 or OBS_WC_005 goes against its assumption | What share of the party's trade receivables is backed by a letter of credit, a bank guarantee, credit ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** OBS_REV_001 asks whether the party sells today. A no leads to [CAS_FEASIBILITY_001](CAS_FEASIBILITY_001.md), and most checks wait for a yes. Two are asked either way. OBS_BUYER_CONC_001 finds a customer of about a tenth, calls for a `sells_to` relationship and leads to [CAS_OFFTAKER_CREDIT_001](CAS_OFFTAKER_CREDIT_001.md). OBS_REV_008 takes out the largest customer for twelve months and asks whether cash flow still covers the debt service of the first full repayment year. OBS_REV_009 is opened by a customer of about a tenth, by the three largest carrying more than half of revenue (OBS_REV_003), or by more than a fifth of receivables owed by government bodies (OBS_REC_GOV_001). It runs the lender's base case month by month, takes out each of the three largest customers and each other customer of about a tenth of revenue or of receivables in turn, with every invoice it owes, and records the lowest cash balance in the worst case. OBS_REV_007 and OBS_REV_004 test dependence on one product or market and a fall in revenue. An answer against OBS_REV_008, OBS_REV_003 or OBS_REV_009, or more than about a tenth of receivables more than ninety days overdue (OBS_WC_005 in [CAS_WORKING_CAP_001](CAS_WORKING_CAP_001.md)), opens the one mitigation check here, OBS_REC_SECURITY_001, on backed receivables. Opened by OBS_WC_005, it records also the backed share of the overdue receivables and whether the cover still pays on them. An answer against OBS_REV_009 also opens OBS_LIQ_MIT_001 in [CAS_LIQUIDITY_001](CAS_LIQUIDITY_001.md), money promised in writing, with the worst customer case run again with that money.

**In the paper's terms.** A [resilience assumption](../reference/testable-statement.md), modelled, as in the paper's Example A, with the lender's repayment at stake. The shock is the loss of one customer, contract or product, or its failure to pay. OBS_REV_001, OBS_BUYER_CONC_001, OBS_REV_005 and OBS_PREPAY_001 are [discovery](../reference/discovery.md). OBS_REV_008 and OBS_REV_009 are the modelled [tests](../reference/test.md); OBS_REV_009 decides the topic most directly. OBS_REV_007 and OBS_REV_004 are tests on an observed basis. OBS_REV_003 and OBS_REC_GOV_001 are [risk signals](../reference/risk-signal.md) tested by OBS_REV_009: three customers carrying half the revenue, or a state that owes a fifth of receivables, leave the topic open until the loss of each is modelled. OBS_REV_007 stays a test: no test here shows whether the party could lose its main product or market, and that outlook sits in [CAS_SECTOR_MARKET_001](CAS_SECTOR_MARKET_001.md). OBS_REV_004 stays a test: no test here shows whether a fall would continue to the point of stopping debt service. OBS_BUYER_CONC_001 stays a question, as decided in version 4.0.1; it opens OBS_REV_009. OBS_REC_SECURITY_001 is a [mitigation check](../reference/mitigation-measure.md), a transfer: where it holds, OBS_REV_009 is answered again with the backed invoices counted as collected when, and as far as, the cover would pay. OBS_LIQ_MIT_001 is the buffer of Example A for the same test, asked in the liquidity topic so that funding is asked once.

**What its tests can and cannot establish.** OBS_REV_009 covers the customers that matter most, not every customer: each of the three largest and each other of about a tenth of revenue or of receivables, with unpaid invoices counted as lost, and its answer gives the headroom or the shortfall. A favourable answer holds only under the base case and for the customers it names. A customer that owes a tenth of receivables does not by itself open it. A contract is tested through the customer that holds it. The loss of a product or a market is tested only by an observed share of gross profit (OBS_REV_007), not by a model. OBS_REV_008 still tests only the largest customer, over a year, and leaves out what it owes.

**History.** OBS_BUYER_CONC_001 was a test that gave an adverse finding on almost every sound deal, and became a question, with OBS_REV_008 as the test (CHANGES.md, version 4.0.1). An answer to OBS_REV_008 against the statement on today's debt is recorded at once (CHANGES.md, version 4.1.0). The topic was given a statement type and a basis, OBS_REV_009 was added to model each large customer with its unpaid invoices as in Example A, and OBS_REV_003 and OBS_REC_GOV_001 became risk signals that open it (CHANGES.md, version 5.0.0). For the whole framework, OBS_REC_SECURITY_001 now opens also on long-overdue receivables (OBS_WC_005), which backed receivables answer as a transfer, and OBS_LIQ_MIT_001 now opens on OBS_REV_009 (CHANGES.md, version 5.0.0).

**Open points.**

- By its note, a party that sells all its output to one buyer fails OBS_REV_008 and OBS_REV_009, however sound the buyer. The buyer's soundness is examined in [CAS_OFFTAKER_CREDIT_001](CAS_OFFTAKER_CREDIT_001.md).
- To confirm: OBS_REV_009, a new test, with its threshold of zero cash and its scope (each of the three largest, each other customer of about a tenth of revenue or of receivables, government bodies of one state as one).
- To confirm: OBS_REV_003 and OBS_REC_GOV_001 as risk signals tested by OBS_REV_009, so that a yes no longer gives the topic an adverse finding on its own.
- To confirm: OBS_REV_007 and OBS_REV_004 as tests, though the page read them as risk signals: neither has a test here that could clear it.
- To confirm: that OBS_REC_SECURITY_001, opened by OBS_WC_005, is still read against its guide of a half of all receivables, while what matters there is the backed share of the overdue ones, which its note asks to record.
- To confirm: twelve months without replacement, and the loss of all that a customer owes, as the shock, a severity the paper leaves to the institution (paper, Annex A.1).

**Sources.**

- Paper, section 4 (mitigation measures), section 5 (statement types), section 6 ("What a test can establish", Example A), Annex A.1 (rules 3, 5 and 6).
- CHANGES.md, versions 4.0.1, 4.1.0 and 5.0.0.
