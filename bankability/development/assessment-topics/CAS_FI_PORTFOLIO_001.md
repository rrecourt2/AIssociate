---
title: Bank: loan quality
about: CAS_FI_PORTFOLIO_001
---

# Bank: loan quality

<!-- build:begin description -->
Reported bad loans are only as reliable as the way a bank counts them. The topic asks how non-performing and restructured loans are defined, whether provisions and collateral cover them, whether write-offs follow a policy and whether recent lending is going bad faster than older loans. It then looks at concentration by sector, region, connected borrowers and foreign-currency lending, and at whether capital would survive a loss in the largest.
<!-- build:end -->

## How the framework examines it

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

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** The topic applies when OBS_SECTOR_001 is `financial_institution`. OBS_FIP_001 records the non-performing ratio. Two tests are asked of every bank: provisions against the loans the institution counts as non-performing (OBS_FIP_002) and write-offs under a fixed rule (OBS_FIP_005). Three risk signals ask where bad loans may hide: the ninety-day rule (OBS_FIP_008), restructured loans (OBS_FIP_004) and fast growth (OBS_FIP_006). A no to OBS_FIP_008 or a flag on OBS_FIP_004 opens OBS_FIP_010, the same coverage worked out with those loans counted as non-performing. Fast growth opens OBS_FIP_011, which sets each year's loans against earlier loans at the same age. Three risk signals ask where one shock could fall on much of the book: a sector or region (OBS_FIP_003), the ten largest exposures (OBS_FIP_007) and foreign-currency loans to borrowers who do not earn it (OBS_FIP_009). Any of them opens OBS_FIP_012, which takes each concentration alone at a guide loss rate off capital, as in OBS_FIC_006, and OBS_FIP_013 records the capital ratio left above the minimum. No mitigation check follows. A no to OBS_FIP_002 or OBS_FIP_010 points to [CAS_FI_CAPITAL_001](CAS_FI_CAPITAL_001.md).

**In the paper's terms.** A [resilience assumption](../reference/testable-statement.md), observed: a wrong answer shows how the lender's repayment might fail, not that it will (paper, section 5). The two halves are of one type: bad loans the accounts do not show, and a concentration that capital cannot take, are both losses against capital. The basis is that of the tests of the first half, which rest on accounts, returns and the institution's own records; OBS_FIP_012 and its margin OBS_FIP_013 are modelled, a calculation under a stated loss. OBS_FIP_001 and OBS_FIP_013 are questions. OBS_FIP_008, OBS_FIP_004, OBS_FIP_006, OBS_FIP_003, OBS_FIP_007 and OBS_FIP_009 are [risk signals](../reference/risk-signal.md): each leaves the statement possibly true, and each opens a test that settles the same exposure from figures a lender can get by diligence (paper, section 6). The three concentration risk signals share one test (paper, section 4). OBS_FIP_002, OBS_FIP_010, OBS_FIP_005, OBS_FIP_011 and OBS_FIP_012 are [tests](../reference/test.md). OBS_FIP_005, read before as a risk signal, stays a test: no further test a lender can answer would show that losses are fully shown once write-offs depart from a fixed rule, or written-off loans went to a related party.

**What its tests can and cannot establish.** Full [test coverage](../reference/test-coverage.md) of the first half needs a list of loans that reconciles to gross loans (paper, Annex A.1). The checks read aggregates and policies. A yes to OBS_FIP_002 rests on loans as the institution classifies them; OBS_FIP_010 widens the count only where OBS_FIP_008 or OBS_FIP_004 goes against its assumption, and it still rests on the institution's arrears report. OBS_FIP_011 shows whether the new lending is worse than the old, not what it will lose. OBS_FIP_012 takes each concentration alone, so a shock that falls on a sector and on foreign-currency borrowers at once is not tested together (paper, section 4), and it shows the effect of a stated loss, not that the loss will happen. All favourable answers rest largely on the same accounts and returns, so they are not independent confirmations (paper, section 6).

**History.** OBS_FIP_009 was added after the two reviews of version 4.0.0, and the five-percent guide of OBS_FIP_004 was listed for a credit reviewer to confirm (CHANGES.md, version 4.0.1). The rebuild gave the topic its statement type and basis, made six tests risk signals, added the tests OBS_FIP_010, OBS_FIP_011 and OBS_FIP_012 with the margin OBS_FIP_013, and gave every test and risk signal an answer for not knowing (CHANGES.md, version 5.0.0).

**Open points.**

- Proposal not built here: split the topic in two, so that an adverse finding says which half failed. A split makes a new topic, which is decided for the whole framework.
- The page proposed that a no to OBS_FIP_008 or a flag on OBS_FIP_004 mark a yes to OBS_FIP_002 for [reassessment](../reference/reassessment.md). It is built as the test OBS_FIP_010 instead, which leaves the earlier answer to OBS_FIP_002 as it is.
- The statement's "a loss that its capital cannot take" is read in OBS_FIP_012 as a loss that takes the capital ratio below the regulatory minimum, as in [CAS_FI_CAPITAL_001](CAS_FI_CAPITAL_001.md).
- To confirm: OBS_FIP_010, and that adding every restructured loan to the non-performing loans is the right wider count.
- To confirm: OBS_FIP_011, and that a lender can get arrears by year of lending from an ordinary bank, not only from a microfinance institution.
- To confirm: OBS_FIP_012 and its guide loss rates: a fifth of the loans of the largest sector, region or foreign-currency borrowers who do not earn the currency, and half of what the three largest connected groups owe; that the statement's "group of borrowers" may be read, as in the assumption of OBS_FIP_007, as a handful of large borrowers rather than one connected group; and that the loss falls at once, with no profit counted to absorb it.
- To confirm: that OBS_FIP_008, OBS_FIP_004, OBS_FIP_006, OBS_FIP_003, OBS_FIP_007 and OBS_FIP_009 no longer give the topic an adverse finding by themselves.
- To confirm: the five-percent guide of OBS_FIP_004, which borrows a level set for all non-performing loans.

**Sources.**

- Paper, sections 4, 5 and 6, and Annex A.1.
- CHANGES.md, versions 4.0.1 and 5.0.0.

