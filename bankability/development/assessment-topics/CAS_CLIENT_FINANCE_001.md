---
title: Financing given to customers and suppliers
about: CAS_CLIENT_FINANCE_001
---

# Financing given to customers and suppliers

<!-- build:begin description -->
Many agribusinesses and distributors finance the farmers, dealers and suppliers they depend on, through advances, inputs on credit or loans. The topic asks how large these amounts are against the company's own equity, how much is late or has been rolled over, and whether the business could still pay its debts if repayments came in as slowly as in its worst recent season and its largest borrower paid nothing.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Assumption:** The party could still pay its debts when due if the loans and advances it has given to customers and suppliers came back as late and short as in its worst recent year, and the one owing most paid nothing.
- **Assessment area:** Liquidity and financial risks. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, modelled.
- **Applies only when:** OBS_ACTIVITY_001 is `finances_customers_or_suppliers`; or OBS_ACTIVITY_001 is `farm_produce`; or OBS_SECTOR_002 is `agribusiness`.
- **Matters more when:**
  - OBS_SECTOR_002 is `agribusiness`. Advances to farmers come back from a single harvest, and a bad season stops many of them at once.
  - OBS_LIFECYCLE_001 is `expanding`. A book that grows fast is young, and its bad loans have not yet shown.
- **Looked at again when a new source arrives:**
  - Audited financial statements. New accounts show the loans and advances, what is overdue and the provisions at a new date.
  - Management accounts. Monthly figures show the book at its seasonal peak, which a year-end balance sheet hides.
- **Leads to:**
  - [Key supplier](CAS_SUPPLIER_LINK_001.md), when OBS_WC_009 is yes. A supplier that holds the party's money and has not delivered is a credit risk of its own.
  - [Terms](CAS_TERM_SHEET_001.md), when OBS_CLIENTFIN_005 is no. The amount, the repayment profile and the dates of the loan can still be set to when the book comes back.
  - [Insurance](CAS_COVERAGE_001.md), when OBS_CLIENTFIN_MIT_001 is `credit_insurance`. The party now relies on the insurer to pay.
- **Checks:** 4 risk signals, 1 test, 1 mitigation check. Conditional: 2 of 6.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_CLIENTFIN_001 | risk signal | number |  | At its highest point in the last twelve months, how large was the amount the party had lent or advanced to ... |
| OBS_WC_009 | risk signal | yes/no |  | Does the party's balance sheet carry advances paid to suppliers, farmers or contractors that are still ... |
| OBS_CLIENTFIN_002 | risk signal | number |  | What share of the loans and advances, by value, is more than ninety days past its due date, or was ... |
| OBS_CLIENTFIN_003 | risk signal | yes/no |  | Does any one borrower, or group of linked borrowers (such as the members of one cooperative or the companies ... |
| OBS_CLIENTFIN_005 | test | yes/no | OBS_CLIENTFIN_001 or OBS_WC_009 or OBS_CLIENTFIN_002 or OBS_CLIENTFIN_003 goes against its assumption | If, over the next twelve months, the party's loans and advances came back no faster and no fuller than in its ... |
| OBS_CLIENTFIN_MIT_001 | mitigation check | choice | OBS_CLIENTFIN_001 or OBS_WC_009 or OBS_CLIENTFIN_002 or OBS_CLIENTFIN_003 or OBS_CLIENTFIN_005 goes against its assumption | What would recover the loans and advances if the borrowers did not repay: deduction from what the party pays ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** The topic opens when OBS_ACTIVITY_001 in [CAS_DISCOVERY_SECTOR_001](CAS_DISCOVERY_SECTOR_001.md) records `finances_customers_or_suppliers` or `farm_produce`, or when the sector is agribusiness, the same answers that open [CAS_AGRI_SUPPLY_001](CAS_AGRI_SUPPLY_001.md): a business that grows, buys, processes or trades farm produce commonly advances cash or inputs to growers, and the first risk signal measures whether it does. A party that has lent and advanced nothing answers 0 to OBS_CLIENTFIN_001 and OBS_CLIENTFIN_002 and no to OBS_WC_009 and OBS_CLIENTFIN_003, and the test is not opened. It is asked of the borrower and of a party that repays. Four risk signals look at the book: its size at its highest point against tangible equity (OBS_CLIENTFIN_001, about a quarter), advances not returned within a season (OBS_WC_009), the share more than ninety days overdue or rescheduled (OBS_CLIENTFIN_002, about a tenth), and one borrower or linked group owing more than about a tenth of tangible equity (OBS_CLIENTFIN_003). Any of them opens OBS_CLIENTFIN_005: the month-by-month forecast of OBS_LIQ_007 in [CAS_LIQUIDITY_001](CAS_LIQUIDITY_001.md), with collections at the worst rate of the last three years or seasons and the largest borrower paying nothing. It counts a loan of the party that falls due as a payment unless its renewal is signed, so a book funded by borrowing that falls due before the book comes back shows in the case. An adverse risk signal or test opens the mitigation check OBS_CLIENTFIN_MIT_001: deduction from what the party pays the same borrowers, security, a guarantee or credit insurance; once one holds, the case is run again with it. Credit insurance leads to [CAS_COVERAGE_001](CAS_COVERAGE_001.md). OBS_SUPPLIER_005 in [CAS_SUPPLIER_LINK_001](CAS_SUPPLIER_LINK_001.md) leads here for advances to one supplier.

**In the paper's terms.** A [resilience assumption](../reference/testable-statement.md), modelled, with the lender's repayment at stake: it says what a shock to collections would do, and OBS_CLIENTFIN_005, a case run on the forecast, decides it. OBS_CLIENTFIN_001, OBS_WC_009, OBS_CLIENTFIN_002 and OBS_CLIENTFIN_003 are [risk signals](../reference/risk-signal.md): with each adverse the party may still pay, and they show exposures to one risk driver, borrowers who do not repay, which one [test](../reference/test.md) takes together (paper, section 4). The paper names this ground: financing provided to customers or suppliers calls for loan quality, funding, liquidity and concentration, even within a non-financial company (paper, section 3). Loan quality is OBS_WC_009 and OBS_CLIENTFIN_002, concentration OBS_CLIENTFIN_003, and funding and liquidity are the case of OBS_CLIENTFIN_005. OBS_CLIENTFIN_MIT_001 is a [mitigation check](../reference/mitigation-measure.md): a deduction from payments and security reduce the loss, a guarantee and credit insurance transfer it.

**What its tests can and cannot establish.** OBS_CLIENTFIN_005 shows whether the party pays through a year as bad as one in its own record of three years with its largest borrower lost, not through a worse one; a party with a short record or none rests on a rate the lender chose, and the note says so. It runs on the lender's base case of OBS_LIQ_007, so a weakness of that forecast is a weakness of this case. The risk signals measure the book at its highest point, so a book measured only at the year-end can look smaller than it is. Below the guides no test is asked, and the answers record the amounts. OBS_CLIENTFIN_MIT_001 records that a protection exists; the case run again shows what it would recover in the bad year, and a deduction from payments recovers nothing from a borrower who delivers nothing. A guarantor that backs the book is not checked here: the framework has no role for whoever provides protection.

**History.** Created by the rebuild for the whole framework, from paper section 3. OBS_WC_009 moved here from [CAS_WORKING_CAP_001](CAS_WORKING_CAP_001.md) with its ID and became a risk signal of OBS_CLIENTFIN_005; the discovery question OBS_ACTIVITY_001 opens the topic, and OBS_SUPPLIER_005 leads here (CHANGES.md, version 5.0.0).

**Open points.**

- Not built: a risk signal on how the book is funded, proposed by the design of the framework. The case of OBS_CLIENTFIN_005 already counts each loan of the party that falls due as a payment unless its renewal is signed, OBS_WC_008 asks whether the lines that finance the season fall due before it turns to cash, and OBS_LIQ_007 tests the twelve months on every company.
- OBS_CLIENTFIN_003 measures one borrower against tangible equity, not against the book as the design proposed: the default of one borrower matters by what it takes from the party, and the guide of a tenth of capital has a published source.
- Before the move, OBS_WC_009 was asked of every company and project. It is now asked wherever [CAS_AGRI_SUPPLY_001](CAS_AGRI_SUPPLY_001.md) is (the sector is agribusiness, or the party grows, buys, processes or trades farm produce at a scale that matters), and of another business only once OBS_ACTIVITY_001 records that it finances its customers or suppliers. The note of OBS_ACTIVITY_001 sends the reader to the notes of the accounts on advances and loans given, and asks that `none` be recorded only once they are read. OBS_AGRI_011 in [CAS_AGRI_SUPPLY_001](CAS_AGRI_SUPPLY_001.md) takes its advances from the records asked under OBS_WC_009.
- A financial institution's lending is examined in [CAS_FI_PORTFOLIO_001](CAS_FI_PORTFOLIO_001.md), and the note of OBS_ACTIVITY_001 keeps this option for other businesses; `applies_when` cannot also require a company or a project.
- To confirm: asking the whole topic, four risk signals on a book, of every agribusiness and every party with `farm_produce`, also a grower that advances nothing, rather than only OBS_WC_009. `applies_when` is read for the deal, so in such a deal it is also asked of a party that repays and is not itself in farm produce, as CAS_AGRI_SUPPLY_001 is.
- To confirm: the statement, and OBS_CLIENTFIN_005 as its test, with its case: collections at the worst rate of three years or seasons, the largest borrower paying nothing, new lending of the base case carried as payments, and no protection counted until the mitigation check.
- To confirm: the four risk signals, and their guides: a quarter of tangible equity (OBS_CLIENTFIN_001, set for this framework and taken from no standard), a tenth overdue or rescheduled (OBS_CLIENTFIN_002, the guide of OBS_WC_005), and a tenth of tangible equity for one borrower (OBS_CLIENTFIN_003, after the Basel Committee's framework for large exposures).
- To confirm: OBS_WC_009, a test of working capital before, as a risk signal here.
- To confirm: OBS_CLIENTFIN_MIT_001, and that a deduction from payments counts only as far as the bad year of the record shows it recovered.

**Sources.**

- Paper, section 3 ("What is discovered"), section 4 (common risk drivers, mitigation measures), section 5 (statement types), Annex A.1.
- [Basel Committee, Supervisory framework for measuring and controlling large exposures (2014)](https://www.bis.org/publ/bcbs283.htm).
- [A check opens on what is discovered](../decisions/activation-by-feature.md).
- CHANGES.md, version 5.0.0.
