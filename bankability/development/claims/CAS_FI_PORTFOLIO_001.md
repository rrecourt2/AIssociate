---
title: Bank: loan quality
about: CAS_FI_PORTFOLIO_001
---

# Bank: loan quality

## What it is

The lender relies on a lending institution's accounts showing the full losses in its loan book, and on no single sector or group of borrowers being able to cause a loss larger than its capital. Bad loans that are not provided for, or a sector or group of borrowers whose losses would take the capital, would show it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The losses in the institution's loan book are no larger than its accounts show, and no single sector or group of borrowers could bring a loss that its capital cannot take.
- **Pillar:** Cash flow and debt. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Applies only when:** OBS_SECTOR_001 is `financial_institution`.
- **Checks:** 1 question, 8 tests. With a condition of their own: 0 of 9.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_FIP_001 | question | number |  | What share of the institution's gross loans is non-performing at its latest reporting date? |
| OBS_FIP_008 | test | yes/no |  | Does the institution count as non-performing every loan on which a payment is more than ninety days overdue? |
| OBS_FIP_004 | test | number |  | What share of the gross loan book consists of loans that were rescheduled, refinanced or otherwise ... |
| OBS_FIP_002 | test | yes/no |  | Do the institution's loan-loss provisions alone cover at least about half of its non-performing loans, and do ... |
| OBS_FIP_005 | test | yes/no |  | Does the institution have a written policy that fixes when a non-performing loan must be written off, and do ... |
| OBS_FIP_006 | test | yes/no |  | Over the last three years, has the institution's loan book grown at more than about twice the rate of bank ... |
| OBS_FIP_003 | test | yes/no |  | Does any one economic sector, or any one region, account for more than about a quarter of the loan book? |
| OBS_FIP_007 | test | yes/no |  | Do the institution's ten largest exposures, with connected borrowers counted as one, add up to more than its ... |
| OBS_FIP_009 | test | yes/no |  | Are more than about half of the institution's loans in foreign currency owed by borrowers who do not earn ... |
<!-- build:end -->

## What we know

**How it is tested today.** The indicator applies when OBS_SECTOR_001 is `financial_institution`. Five tests ask whether the accounts show the losses: the ninety-day rule (OBS_FIP_008), restructured loans (OBS_FIP_004), provisions (OBS_FIP_002), write-offs (OBS_FIP_005) and fast growth (OBS_FIP_006). Three ask where one shock could fall on much of the book: a sector or region (OBS_FIP_003), the ten largest exposures (OBS_FIP_007) and foreign-currency loans to borrowers who do not earn it (OBS_FIP_009). No mitigant follows. A no to OBS_FIP_002 points to [CAS_FI_CAPITAL_001](CAS_FI_CAPITAL_001.md).

**In the paper's terms.** Our reading: the claim joins a [necessary condition](../concepts/claim.md) (the accounts show the losses) and a robustness claim (no sector or group of borrowers could take the capital). OBS_FIP_001 is [discovery](../concepts/discovery.md). OBS_FIP_002 is the [claim test](../concepts/claim-test.md): a loss not provided for. The other seven tests are [risk signals](../concepts/risk-signal.md): each shows where bad loans may hide or a shock would fall, and the claim can still be true. OBS_FIP_007 too: ten separate borrowers lost in full is not a shock the claim names. No check tests the second half. Today each adverse answer marks the claim challenged.

**What its tests can and cannot establish.** Full [coverage](../concepts/coverage.md) of the first half needs a list of loans that reconciles to gross loans (paper, Annex A.1). The checks read aggregates and policies. A yes to OBS_FIP_002 rests on loans as the institution classifies them, so it holds only as far as OBS_FIP_008 and OBS_FIP_004 support that classification. OBS_FIP_003 looks at one sector or region at a time, so sectors that share a [driver](../concepts/driver.md) are not tested together (paper, section 4).

**History.** OBS_FIP_009 was added after the two reviews of version 4.0.0, and the five-percent guide of OBS_FIP_004 was listed for a credit reviewer to confirm (CHANGES.md, version 4.0.1).

## Assumptions and open points

- Proposal: split the claim in two, so that a challenge says which half failed.
- Proposal: a claim test of the second half: the capital left after the largest sector, region or connected group goes bad at a stated loss rate. OBS_FIP_003, OBS_FIP_007 and OBS_FIP_009 could then be marked as signals with it in `tested_by`.
- Proposal: a no to OBS_FIP_008 or a flag on OBS_FIP_004 marks a yes to OBS_FIP_002 for [reassessment](../concepts/reassessment.md).
- To confirm: the five-percent guide of OBS_FIP_004, which borrows a level set for all non-performing loans.

## Sources

- Paper, section 4 and Annex A.1.
- CHANGES.md, version 4.0.1.

