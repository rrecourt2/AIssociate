---
title: Bank: loan quality
about: CAS_FI_PORTFOLIO_001
---

# Bank: loan quality

<!-- build:begin description -->
Reported bad loans are only as reliable as the way a bank counts them. The topic asks how non-performing and restructured loans are defined, whether provisions and collateral cover them, whether write-offs follow a policy and whether recent lending is going bad faster than older loans. It then looks at concentration by sector, region, connected borrowers and foreign-currency lending, and at whether capital would survive a loss in the largest.
<!-- build:end -->

This topic applies only when the borrower, or the source of repayment, is a bank or another financial institution, such as a microfinance institution or a leasing company that takes a credit line to lend on. For such a borrower the loan book is the business: its quality decides earnings, capital and, in the end, whether the line is repaid.

## What the reported figure leaves out

The non-performing loan ratio is the headline of loan quality, and it is a count made by the institution itself. The international convention, the Basel Committee's definition of default, treats a loan as non-performing once a payment is more than ninety days overdue, and counts the whole balance, not only the instalments in arrears. An institution that waits longer, or counts only what is overdue, reports fewer bad loans than it has. The arrears report shows it plainly: the loans more than ninety days overdue should not add up to more than the reported non-performing loans.

Restructuring is the next place where bad loans hide. A loan rescheduled because the borrower could not pay, refinanced with a new loan from the same institution, or given a grace period after it fell into arrears, is often counted as performing again and carries little provision. Write-offs work in both directions. Loans written off early lower the ratio; loans kept beyond the policy overstate the assets. A low ratio after heavy write-offs is not a clean book, and written-off loans sold to a related party deserve a question about the price.

Provisions are the other half. Coverage, provisions as a share of non-performing loans, shows how much of the expected loss is already charged against profit, and collateral counts only where the institution holds a registered charge and a recent independent valuation, taken at what a forced sale would raise. Suppose a bank with a loan book of 1,000 million reports non-performing loans of 40 million and provisions of 24 million, a coverage of 60%. It also carries 60 million of restructured loans as performing. Counted with them, bad loans come to 100 million and coverage to 24%: the same book, well covered on one count and thinly on the other.

Growth hides quality for a while. Loans go bad a year or two after they are made, so a book that has grown fast is young, and its ratio stays low whatever the lending is like. Setting each year's loans against earlier years' at the same age, what analysts call a vintage comparison, shows whether the new lending is worse.

## Where one shock would fall

Concentration is how a sound-looking book loses its capital in one bad year. An agricultural bank in a drought, a regional lender after a local collapse, a few large connected borrowers that fail together: each falls on much of the book at once. Lending in foreign currency to borrowers who earn local currency is a quieter form. The institution's own currency position can be matched, while its borrowers carry the mismatch and return it as bad loans after a devaluation. A concentration is not a fault in itself, since many institutions are built to serve one sector or region. The question is whether capital above the regulatory minimum would absorb a plausible loss in it.

## How the framework examines it

The assumption is that losses in the loan book are no larger than the accounts show, and that no one concentration could take capital below the regulatory minimum. Two tests are asked of every institution: whether provisions, and provisions with collateral, cover the reported non-performing loans, and whether write-offs follow a written policy. Three risk signals ask where bad loans may hide: a looser rule than ninety days, restructured loans above about 5% of the book, and growth above about twice the market. They open a test of coverage on the wider count and a vintage comparison, which rests partly on the analyst's judgment of which years compare. Three risk signals on concentration open one modelled test of a stated loss against capital, and the margin left is recorded. There is no mitigation check.

<!-- build:begin glance -->
- **Assumption:** The losses in the institution's loan book are no larger than its accounts show, and no single sector or group of borrowers could bring a loss that its capital cannot take.
- **Assessment area:** Cash flow and debt. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, observed.
- **Applies only when:** OBS_SECTOR_001 is `financial_institution`.
- **Matters more when:**
  - OBS_LIFECYCLE_001 is `expanding`. A fast-growing loan book is young, and its bad loans have not yet shown.
  - OBS_LIFECYCLE_001 is `distressed`. An institution under strain has every reason to put off recognising its bad loans.
- **Looked at again when a new source arrives:**
  - Audited financial statements. New accounts show the classification of loans, the provisions and the write-offs at a new date.
  - Regulatory document. An inspection can reclassify loans and order more provisions.
  - Company record. A new portfolio report shows arrears and restructured loans at a new date.
- **Leads to:**
  - [Bank: capital](CAS_FI_CAPITAL_001.md), when OBS_FIP_002 or OBS_FIP_010 is no. What is not provided for comes out of capital.
- **Checks:** 2 questions, 6 risk signals, 5 tests. Conditional: 4 of 13.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_FIP_001 | question | number |  | What share of the institution's gross loans is non-performing at its latest reporting date? |
| OBS_FIP_008 | risk signal | yes/no |  | Does the institution count as non-performing every loan on which a payment is more than ninety days overdue? |
| OBS_FIP_004 | risk signal | number |  | What share of the gross loan book consists of loans that were rescheduled, refinanced or otherwise ... |
| OBS_FIP_002 | test | yes/no |  | Do the institution's loan-loss provisions alone cover at least about half of its non-performing loans, and do ... |
| OBS_FIP_010 | test | yes/no | OBS_FIP_008 or OBS_FIP_004 goes against its assumption | Once every loan more than ninety days overdue, and every loan restructured because the borrower could not ... |
| OBS_FIP_005 | test | yes/no |  | Does the institution have a written policy that fixes when a non-performing loan must be written off, and do ... |
| OBS_FIP_006 | risk signal | yes/no |  | Over the last three years, has the institution's loan book grown at more than about twice the rate of bank ... |
| OBS_FIP_011 | test | yes/no | OBS_FIP_006 goes against its assumption | At the same age, have the loans made in each of the last three years fallen more than ninety days overdue, or ... |
| OBS_FIP_003 | risk signal | yes/no |  | Does any one economic sector, or any one region, account for more than about a quarter of the loan book? |
| OBS_FIP_007 | risk signal | yes/no |  | Do the institution's ten largest exposures, with connected borrowers counted as one, add up to more than its ... |
| OBS_FIP_009 | risk signal | yes/no |  | Are more than about half of the institution's loans in foreign currency owed by borrowers who do not earn ... |
| OBS_FIP_012 | test | yes/no | OBS_FIP_003 or OBS_FIP_007 or OBS_FIP_009 goes against its assumption | If, at once, about a fifth of the loans in a concentration found by OBS_FIP_003 or OBS_FIP_009 were lost, or ... |
| OBS_FIP_013 | question | number | OBS_FIP_012 is answered | After the loss of OBS_FIP_012 in the concentration that costs most, by how many percentage points does the ... |
<!-- build:end -->

What provisions do not cover comes out of capital, which is examined under [Bank: capital](CAS_FI_CAPITAL_001.md); the same calculation and the same regulatory minimum serve the test of concentration here. What the loan book earns after its losses is read under [Bank: earnings](CAS_FI_EARNINGS_001.md), and how the institution funds the book under [Bank: funding and liquidity](CAS_FI_LIQUIDITY_001.md).

## Limits and open questions

- **Aggregates, not loans.** The checks read ratios, policies and the institution's own arrears report. Full coverage of the first half of the assumption would need a list of loans that reconciles to gross loans, and even the wider count of bad loans rests on how the institution records arrears.
- **One shock at a time.** Each concentration is taken alone, so a shock that falls on a sector and on foreign-currency borrowers at once is not tested together. The test shows the effect of a stated loss, not that the loss will happen.
- **The new lending.** The vintage comparison shows whether recent loans go bad faster than older ones, not what they will lose, and an ordinary bank may not be able to give arrears by year of lending.
- **Indicative thresholds.** Half of non-performing loans covered by provisions alone, restructured loans at 5% of the book, a quarter in one sector or region, a fifth of a concentration lost and half of what the three largest groups owe are guides. An institution sets its own.
- **One source behind many answers.** The favourable answers rest largely on the same accounts and prudential returns, so they do not confirm one another independently.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic applies when OBS_SECTOR_001 is `financial_institution`. OBS_FIP_001 records the ratio, with write-offs beside it. A no to OBS_FIP_008 or a flag on OBS_FIP_004 opens OBS_FIP_010; OBS_FIP_006 opens OBS_FIP_011; OBS_FIP_003, OBS_FIP_007 and OBS_FIP_009 share one test, OBS_FIP_012 (paper, section 4), which takes each concentration alone off capital and risk-weighted assets as in OBS_FIC_006, and OBS_FIP_013 records the margin. A no to OBS_FIP_002 or OBS_FIP_010 points to [CAS_FI_CAPITAL_001](CAS_FI_CAPITAL_001.md). The two halves are of one type: hidden bad loans and a concentration capital cannot take are both losses against capital. The basis is that of the first half, accounts, returns and the institution's records; OBS_FIP_012 and OBS_FIP_013 are a calculation under a stated loss. Each [risk signal](../reference/risk-signal.md) leaves the assumption possibly true and opens a [test](../reference/test.md) that settles the same exposure from figures a lender can get by diligence (paper, section 6). OBS_FIP_005, read before as a risk signal, stays a test: no further test would show losses fully shown once write-offs depart from a fixed rule, or written-off loans went to a related party. Full [test coverage](../reference/test-coverage.md) of the first half needs a loan list that reconciles to gross loans (paper, Annex A.1).

**History.** OBS_FIP_009 was added after the two reviews of version 4.0.0, and the five-percent guide of OBS_FIP_004 was listed for a credit reviewer to confirm (`bankability/CHANGES.md`, version 4.0.1). Version 5.0.0 gave the topic its statement type and basis, made six tests risk signals, added the tests OBS_FIP_010, OBS_FIP_011 and OBS_FIP_012 with the margin OBS_FIP_013, and gave every test and risk signal an answer for not knowing.

**Open points.**

- Proposal not built here: split the topic in two, so that an adverse finding says which half failed. A split makes a new topic, which is decided for the whole framework.
- The page proposed that a no to OBS_FIP_008 or a flag on OBS_FIP_004 mark a yes to OBS_FIP_002 for [reassessment](../reference/reassessment.md). It is built as the test OBS_FIP_010 instead, which leaves the earlier answer to OBS_FIP_002 as it is.
- The statement's "a loss that its capital cannot take" is read in OBS_FIP_012 as a loss that takes the capital ratio below the regulatory minimum, as in [CAS_FI_CAPITAL_001](CAS_FI_CAPITAL_001.md).
- To confirm: OBS_FIP_010, and that adding every restructured loan to the non-performing loans is the right wider count.
- To confirm: OBS_FIP_011, and that a lender can get arrears by year of lending from an ordinary bank, not only from a microfinance institution.
- To confirm: OBS_FIP_012 and its guide loss rates: a fifth of the loans of the largest sector, region or foreign-currency borrowers who do not earn the currency, and half of what the three largest connected groups owe; that the statement's "group of borrowers" may be read, as in the assumption of OBS_FIP_007, as a handful of large borrowers rather than one connected group; and that the loss falls at once, with no profit counted to absorb it.
- To confirm: that OBS_FIP_008, OBS_FIP_004, OBS_FIP_006, OBS_FIP_003, OBS_FIP_007 and OBS_FIP_009 no longer give the topic an adverse finding by themselves.
- To confirm: the five-percent guide of OBS_FIP_004, which borrows a level set for all non-performing loans.

**Sources.** Methodology paper, sections 4, 5 and 6, and Annex A.1. `bankability/CHANGES.md`, versions 4.0.1 and 5.0.0.
