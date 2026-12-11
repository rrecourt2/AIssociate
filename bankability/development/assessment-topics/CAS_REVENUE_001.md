---
title: Revenue and customers
about: CAS_REVENUE_001
---

# Revenue and customers

<!-- build:begin description -->
Where the revenue comes from, and how much of it rests on a single customer, contract, product or market. Concentration is not a weakness in itself: a long relationship with a strong buyer can be an asset. The question is what would be left of the cash flow if the largest relationship were lost or went unpaid.
<!-- build:end -->

## What a large customer puts at risk

A business that sells a third of its output to one supermarket chain is not for that reason a weak credit. The relationship may be long and the buyer reliable, and its volume may be what keeps the plant efficient. What concentration changes is the shape of the downside. When a large customer leaves, its revenue goes at once, while most costs stay: the plant, the staff and the debt service. What is lost is the customer's contribution, and in a business with high fixed costs that is a larger share of the cash flow than of the sales.

A customer can be lost in two ways. It can stop buying, or it can stop paying, and then the invoices already outstanding go with the future sales. The second is often the larger harm. A customer on long payment terms can owe much more than its share of a year's sales suggests, and in many countries government bodies pay late when budgets are tight: sales to the state, subsidies and tax or duty refunds can sit in receivables for months, and enforcing payment against a public body is slow.

Dependence also hides in products and markets. One product can earn most of the gross profit while making up a modest part of sales, and a business with many customers can still rest on one country or one kind of buyer. A project that sells its whole output to one offtaker depends on that buyer entirely, and the buyer's own credit then becomes the question.

## What the figures show

Listed companies that report under IFRS, or under a national standard that follows it, disclose any customer that brings in a tenth or more of revenue. A private company's accounts may not, and there the absence of such a note shows nothing. Where the note is given, it is the place to start, but it covers only the year of the accounts, and a contract signed since may already have created a new dependence. Customers under common control are one customer. Sales by customer say nothing about what each owes on a given day: the receivables ledger by customer, with its ageing, does.

Revenue that has fallen over three years, or grown more slowly than inflation, suggests that customers, volume or price are already being lost. Revenue that peaks in one quarter makes cash and borrowing swing through the year. Advances from customers fund a business while orders keep coming, but they are a debt owed in goods: when orders stop, the customers who prepaid stand beside the lenders as creditors.

## Reading it in practice

The figure that settles the question is the cash the business would have left in its worst month after losing each large customer in turn, together with what that customer owes. If the balance stays above zero, concentration is a feature of the business and not a threat to the loan. If it does not, receivables backed by a letter of credit, a bank guarantee or credit insurance pass part of the loss to a bank or an insurer, though only for what is already owed. A longer contract, a cash reserve or committed funding from the owners can cover the rest.

In the Cedar Foods example the audited accounts for 2025 name two customers above a tenth of revenue: a supermarket chain with 31% and a distributor with 14%. The CFO adds that the distributor buys under a one-year contract and that three other distributors serve the same region, and that the supermarket chain pays within 45 days, a statement not yet checked against receipts. The files show only these two customers above a tenth; whether a third matters is not recorded. The next step is the receivables ledger and a monthly model, not more percentages.

## How the framework examines it

The assumption is tested above all by a monthly model that takes out each large customer in turn, counting all it owes as unpaid, and records the lowest cash balance against a threshold of zero. It is asked when one customer brings in about a tenth of revenue, or after a risk signal: the three largest carrying over half of revenue, or government bodies owing more than a fifth of receivables. A simpler test, asked of all, takes out the largest customer for a year; two observed tests ask about one product or market and about falling revenue. Most checks wait for sales. A mitigation check on backed receivables follows an adverse answer. The model rests on the lender's base case.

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

A customer large enough to matter is examined in its own right under [Key customer](CAS_OFFTAKER_CREDIT_001.md), where its ability and obligation to pay are tested. The outlook for a product or market that carries most of the profit belongs to [Sector and market](CAS_SECTOR_MARKET_001.md), and a business with no sales yet is examined under [Feasibility](CAS_FEASIBILITY_001.md). Seasonal revenue and long-overdue receivables lead to [Working capital](CAS_WORKING_CAP_001.md), and the money promised in writing that could cover the worst customer case is asked under [Liquidity](CAS_LIQUIDITY_001.md).

## Limits and open questions

- **The customers that matter most, not all of them.** The model covers each of the three largest customers and any other that brings in or owes about a tenth. A favourable answer holds under the base case and for the customers it names, and a contract is tested only through the customer that holds it.
- **Products and markets are observed, not modelled.** The loss of a main product or market is tested only by its share of gross profit. Whether that product or market could be lost is a question of its outlook.
- **One buyer for the whole output.** A party that sells everything to one buyer fails the test of the largest customer, however sound the buyer, and the monthly model run on that buyer is likely, though not certain, to show a shortfall. Whether the buyer is sound is a separate examination, and the two answers have to be read together.
- **The severity is a convention.** Twelve months without replacing the customer, the loss of all it owes, a tenth, a half and a fifth are indicative thresholds. An institution sets its own.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** A [resilience assumption](../reference/testable-statement.md), modelled, as in the paper's Example A. OBS_REV_001 opens the topic; OBS_BUYER_CONC_001 and OBS_REV_008 are asked either way, since a business with no sales can already depend on one buyer. OBS_BUYER_CONC_001 stays a [question](../reference/discovery.md) (version 4.0.1): it calls for a `sells_to` relationship and opens OBS_REV_009. OBS_REV_003 and OBS_REC_GOV_001 are [risk signals](../reference/risk-signal.md) tested by OBS_REV_009, which decides the topic most directly; OBS_REV_008 takes out only the largest customer and leaves out what it owes. OBS_REV_007 and OBS_REV_004 stay [tests](../reference/test.md) because nothing here could clear them: the outlook for a product or market sits in [CAS_SECTOR_MARKET_001](CAS_SECTOR_MARKET_001.md). A customer that owes a tenth of receivables does not by itself open OBS_REV_009.

OBS_REC_SECURITY_001 is a [mitigation check](../reference/mitigation-measure.md), a transfer, opened also by OBS_WC_005 in [CAS_WORKING_CAP_001](CAS_WORKING_CAP_001.md). Where it holds, OBS_REV_009 is answered again with the backed invoices counted as collected when, and as far as, the cover would pay. An adverse OBS_REV_009 also opens OBS_LIQ_MIT_001 in [CAS_LIQUIDITY_001](CAS_LIQUIDITY_001.md), the buffer of Example A, so that funding is asked once.

**History.** OBS_BUYER_CONC_001 was a test that gave an adverse finding on almost every sound deal, and became a question, with OBS_REV_008 as the test (`bankability/CHANGES.md`, version 4.0.1). An answer to OBS_REV_008 against the assumption on today's debt is recorded at once (version 4.1.0). Version 5.0.0 gave the topic a statement type and a basis, added OBS_REV_009 to model each large customer with its unpaid invoices as in Example A, made OBS_REV_003 and OBS_REC_GOV_001 risk signals that open it, opened OBS_REC_SECURITY_001 also on OBS_WC_005, and opened OBS_LIQ_MIT_001 on OBS_REV_009.

**Open points.**

- By its note, a party that sells all its output to one buyer fails OBS_REV_008 and OBS_REV_009, however sound the buyer. The buyer's soundness is examined in [CAS_OFFTAKER_CREDIT_001](CAS_OFFTAKER_CREDIT_001.md).
- To confirm: OBS_REV_009, a new test, with its threshold of zero cash and its scope (each of the three largest, each other customer of about a tenth of revenue or of receivables, government bodies of one state as one).
- To confirm: OBS_REV_003 and OBS_REC_GOV_001 as risk signals tested by OBS_REV_009, so that a yes no longer gives the topic an adverse finding on its own.
- To confirm: OBS_REV_007 and OBS_REV_004 as tests, though the page read them as risk signals: neither has a test here that could clear it.
- To confirm: that OBS_REC_SECURITY_001, opened by OBS_WC_005, is still read against its guide of a half of all receivables, while what matters there is the backed share of the overdue ones, which its note asks to record.
- To confirm: twelve months without replacement, and the loss of all that a customer owes, as the shock, a severity the paper leaves to the institution (paper, Annex A.1).

**Sources.** Methodology paper, section 4 (mitigation measures), section 5 (statement types), section 6 ("What a test can establish", Example A) and Annex A.1 (rules 3, 5 and 6). `bankability/CHANGES.md`, versions 4.0.1, 4.1.0 and 5.0.0.
