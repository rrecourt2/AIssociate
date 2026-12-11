---
title: Financing given to customers and suppliers
about: CAS_CLIENT_FINANCE_001
---

# Financing given to customers and suppliers

<!-- build:begin description -->
Many agribusinesses and distributors finance the farmers, dealers and suppliers they depend on, through advances, inputs on credit or loans. The topic asks how large these amounts are against the company's own equity, how much is late or has been rolled over, and whether the business could still pay its debts if repayments came in as slowly as in its worst recent season and its largest borrower paid nothing.
<!-- build:end -->

## A loan book inside a trading business

The practice has good commercial reasons. A processor that gives growers seed and fertiliser on credit secures its supply and the quality of the crop. A distributor that gives dealers long terms or instalment loans sells more. A buyer that pays a supplier in advance gets the goods it needs in a tight market. In each case the business becomes a lender, usually without a lender's procedures, and its own creditors are exposed to borrowers they have never seen.

The amounts are easily underestimated. The accounts often carry advances within "trade and other receivables", and in a seasonal business the year-end balance can fall near the lowest point of the year, after the harvest has repaid most of it. The useful figures are the book at its peak, set against the company's tangible equity, how much of it is overdue or has been rescheduled, and how much one borrower, or a group that would fail together, owes. Practice treats exposure to one counterparty as large at about a tenth of capital, following the Basel Committee's framework for banks. A trading company is not bound by it, but the reasoning carries over: the default of one borrower that owes that much takes a part of the equity that matters.

## How such a book goes wrong

The borrowers of one business tend to fail together. Growers who share a region share its weather, and a drought or a fall in the crop price stops many of them at once. An advance rolled into next season's advance, or a loan given a new date, looks current in the books while it is not being repaid. And a book that grows fast is young: its bad loans have not yet had time to show.

Take a cotton ginner with tangible equity of 40 million that supplies inputs on credit worth 16 million at the start of each season, recovered by deducting them from the price of the cotton the growers deliver. In a normal year it recovers nearly everything. In the drought year among its last three it recovered three quarters by the due date. One cooperative owes 5 million. If the next season were like the drought year and that cooperative paid nothing, the ginner would collect about 8 million of the 16 million: a gap of some 8 million in the months when it must also buy the crop and repay its own crop finance. Whether it can bear that depends on its cash and committed lines, and on whether its own borrowing falls due before its book comes back.

## What protects the book

Deduction from the price of deliveries is the most common protection and the weakest in a bad year: a grower whose crop failed, or who sells to a competitor for cash, delivers nothing to deduct from. Security over land or equipment helps only where it is registered and could be enforced at a reasonable cost. A guarantee or credit insurance moves the loss to a third party, within its limits and for the events it names. Lending through cooperatives whose members are jointly liable, setting a ceiling on the book against equity, and timing the business's own repayments to when the book comes back all reduce the risk at its source.

## How the framework examines it

The assumption is that the business would still pay its debts if its own borrowers repaid as badly as in its worst recent year and the largest paid nothing. Four risk signals measure the book: its peak size against tangible equity (about a quarter), advances not returned within a season, the share long overdue or rescheduled (about a tenth), and one borrower or linked group owing more than about a tenth of tangible equity. Any of them leads to the test, which reruns the twelve-month cash forecast with collections at the worst rate of three years and the largest borrower in default. A mitigation check on what would recover the book follows an adverse answer. The thresholds are indicative.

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

The test starts from the monthly forecast examined under [Liquidity](CAS_LIQUIDITY_001.md), and ordinary trade receivables on usual terms are read under [Working capital](CAS_WORKING_CAP_001.md). An advance to one supplier that has not delivered is examined under [Key supplier](CAS_SUPPLIER_LINK_001.md). Where the book comes back too slowly, the amount and repayment dates of the loan are reconsidered under [Terms](CAS_TERM_SHEET_001.md), and credit insurance is examined under [Insurance](CAS_COVERAGE_001.md). The growers' side of the supply is the subject of [Agribusiness: crop, supply and season](CAS_AGRI_SUPPLY_001.md).

## Limits and open questions

- **A bad year from the record, not a worse one.** The test shows whether the business pays through a year as bad as the worst of its last three, with its largest borrower lost. Where the record is short or missing, the rate of collection is the lender's judgment, and the record says so.
- **The forecast carries its own weaknesses.** The case is built on the base-case forecast of Liquidity, so a weakness there is a weakness here.
- **Small books are recorded, not tested.** Below the thresholds no test is asked, and the answers record the amounts. A book measured only at the year end can look smaller than it is. [When is a risk too small to pursue?](../research/when-is-a-risk-too-small-to-pursue.md) discusses the general question.
- **A protection is counted only as far as it would work.** Deduction from payments recovers nothing from a borrower who delivers nothing, so it counts only as far as the bad year of the record shows it recovered.
- **Whoever backs the book is not examined.** A guarantor or insurer of the book carries the loss once it is transferred, and no check here asks whether it could pay.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic opens on the same answers that open [CAS_AGRI_SUPPLY_001](CAS_AGRI_SUPPLY_001.md), and on OBS_ACTIVITY_001 in [CAS_DISCOVERY_SECTOR_001](CAS_DISCOVERY_SECTOR_001.md) recording `finances_customers_or_suppliers`. A party that has lent nothing answers 0, 0, no and no, and the test is not opened. The four risk signals show exposures to one [risk driver](../reference/risk-driver.md), borrowers who do not repay, which one [test](../reference/test.md) takes together (paper, section 4). The paper names this ground: financing given to customers or suppliers calls for loan quality (OBS_WC_009, OBS_CLIENTFIN_002), concentration (OBS_CLIENTFIN_003), and funding and liquidity (the case of OBS_CLIENTFIN_005), even within a non-financial company (paper, section 3). OBS_CLIENTFIN_005 counts a loan of the party that falls due as a payment unless its renewal is signed, so a book funded by borrowing that falls due before the book comes back shows in the case; it counts no protection until OBS_CLIENTFIN_MIT_001, after which the case is run again. In that [mitigation check](../reference/mitigation-measure.md) a deduction and security reduce the loss, and a guarantee and credit insurance transfer it. OBS_SUPPLIER_005 in [CAS_SUPPLIER_LINK_001](CAS_SUPPLIER_LINK_001.md) leads here for advances to one supplier.

**History.** Created by version 5.0.0 for the whole framework, from paper section 3. OBS_WC_009 moved here from [CAS_WORKING_CAP_001](CAS_WORKING_CAP_001.md) with its ID and became a risk signal of OBS_CLIENTFIN_005; OBS_ACTIVITY_001 opens the topic, and OBS_SUPPLIER_005 leads here (`bankability/CHANGES.md`, version 5.0.0).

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

**Sources.** Methodology paper, section 3 ("What is discovered"), section 4 (common risk drivers, mitigation measures), section 5 (statement types) and Annex A.1. [Basel Committee, Supervisory framework for measuring and controlling large exposures (2014)](https://www.bis.org/publ/bcbs283.htm). [A check opens on what is discovered](../decisions/activation-by-feature.md). `bankability/CHANGES.md`, version 5.0.0.
