---
title: Bank: earnings
about: CAS_FI_EARNINGS_001
---

# Bank: earnings

<!-- build:begin description -->
Earnings are a bank's first defence against loan losses and its main source of new capital. The test is whether profit before loan-loss charges would absorb a year as bad as the worst of recent years, once gains that need not recur and interest booked but not received in cash are set aside. Return on assets, the trend in the interest margin and the cost-to-income ratio are followed as well.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Assumption:** The institution's lasting earnings cover its loan losses, in a bad year too, and leave a profit that adds to its capital.
- **Assessment area:** Cash flow and debt. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, modelled.
- **Applies only when:** OBS_SECTOR_001 is `financial_institution`.
- **Matters more when:**
  - OBS_LIFECYCLE_001 is `expanding`. A growing institution needs its profit as capital for the new lending.
  - OBS_INVESTOR_ROLE_001 is `subordinated`. A subordinated lender is paid only while the institution earns enough to keep its capital whole.
- **Looked at again when a new source arrives:**
  - Audited financial statements. A new year of earnings and loan-loss charges can be the new worst year.
  - Interim financial statements. Half-year figures show a turn in the margin or in loan losses before the annual accounts do.
- **Looked at again when another check is answered:**
  - OBS_FIP_002 is no. Short provisions mean the past loan-loss charges understate the cost of a bad year, so a yes to OBS_FIE_002 or OBS_FIE_007 needs another look.
- **Leads to:**
  - [Bank: capital](CAS_FI_CAPITAL_001.md), when OBS_FIE_002 or OBS_FIE_007 is no. A loss comes straight out of capital.
  - [Bank: funding and liquidity](CAS_FI_LIQUIDITY_001.md), when OBS_FIE_003 is `narrowed`. Dearer funding is a common cause of a narrowing margin, and it shows which funding the institution has to pay up for.
- **Checks:** 3 questions, 2 tests, 2 risk signals. Conditional: 1 of 7.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_FIE_001 | question | number |  | What was the institution's return on average assets (profit after tax as a percentage of average total ... |
| OBS_FIE_002 | test | yes/no |  | Would the institution's profit before loan-loss charges and tax of the last financial year have covered a ... |
| OBS_FIE_003 | question | choice |  | Over the last three financial years, has the institution's net interest margin (net interest income as a ... |
| OBS_FIE_004 | question | number |  | What was the institution's cost-to-income ratio (operating costs before loan-loss charges, as a percentage of ... |
| OBS_FIE_005 | risk signal | yes/no |  | Did more than about a third of the institution's profit before tax in the last financial year come from gains ... |
| OBS_FIE_006 | risk signal | yes/no |  | In the last financial year, was more than about a tenth of the institution's interest income booked but not ... |
| OBS_FIE_007 | test | yes/no | OBS_FIE_005 or OBS_FIE_006 goes against its assumption | Leaving out the gains that need not come again and the interest booked but not received in cash, would the ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** The topic applies when OBS_SECTOR_001 is `financial_institution`. OBS_FIE_001 opens it at screening. OBS_FIE_002, the test asked in any case, applies the heaviest loan-loss charge of the last five years to today's book and asks whether last year's profit before that charge, as reported, would have covered it. Two risk signals look at the quality of that profit: OBS_FIE_005 for gains that need not recur, OBS_FIE_006 for interest booked and not received in cash. Either opens OBS_FIE_007, which asks the same question of the profit that is left once those are taken out. OBS_FIE_003, on the interest margin, and OBS_FIE_004, on costs, test nothing. A narrowing margin points to [CAS_FI_LIQUIDITY_001](CAS_FI_LIQUIDITY_001.md). A no to OBS_FIE_002 or OBS_FIE_007 points to [CAS_FI_CAPITAL_001](CAS_FI_CAPITAL_001.md). A no to OBS_FIP_002, on provisions, marks the topic for review. No mitigation check follows an adverse finding.

**In the paper's terms.** A [resilience assumption](../reference/testable-statement.md), modelled, about the lender's repayment: both tests apply the institution's own worst year of the last five as the shock to today's book, a default case that an institution can make heavier (paper, section 5 and Annex A.1, rule 3). The two risk signals are observed. OBS_FIE_001, OBS_FIE_003 and OBS_FIE_004 are [discovery](../reference/discovery.md). OBS_FIE_002 and OBS_FIE_007 are [tests](../reference/test.md). OBS_FIE_005 and OBS_FIE_006 are [risk signals](../reference/risk-signal.md): profit of lower quality leaves the statement possibly true, and OBS_FIE_007 settles whether the profit that lasts still covers a bad year. OBS_FIE_003 reads as a trend in the paper's sense but stays a question: last year's margin is already in the profit both tests use, and a narrowing margin is followed up in [CAS_FI_LIQUIDITY_001](CAS_FI_LIQUIDITY_001.md).

**What its tests can and cannot establish.** Both tests ask for cover without a loss. They show that a bad year leaves the institution without a loss, not that the profit keeps pace with the growth of the book, which [CAS_FI_CAPITAL_001](CAS_FI_CAPITAL_001.md) tests. The scenario is the institution's own past, which may not yet hold its worst year, and short provisions (OBS_FIP_002) understate it. Where neither risk signal goes against its assumption, OBS_FIE_002 rests on profit as reported, with one-off gains and unpaid interest below the guides. Once OBS_FIE_007 opens, it takes out both amounts, and a loss without one-off gains (OBS_FIE_005) answers it no. The margin by which the charge was covered is recorded in the reason of each test, not as a number of its own.

**History.** The rebuild gave the topic its statement type and basis, made OBS_FIE_005 and OBS_FIE_006 risk signals that open the new test OBS_FIE_007 on the profit that lasts, asked both tests to record their margin, and added OBS_FIP_002 as a reason for review (CHANGES.md, version 5.0.0).

**Open points.**

- Proposal not built: a test that retained profit raises capital at least as fast as risk-weighted assets grow. It asks more than the statement says, and the growth of capital is the ground of [CAS_FI_CAPITAL_001](CAS_FI_CAPITAL_001.md) (OBS_FIC_003, OBS_FIC_005).
- To confirm: OBS_FIE_007, the new test, and that taking out all interest income not received in cash is not too harsh where loans under a grace period accrue interest by design, or where the worst year's charge already wrote off such interest.
- To confirm: the worst of the last five years as the default case of both tests.
- To confirm: OBS_FIE_005 and OBS_FIE_006 as risk signals rather than findings against the statement.
- To confirm: whether a third of profit and a tenth of interest income are sound guides for a lender to a bank.

**Sources.**

- Paper, sections 5 and 6, and Annex A.4.
- CHANGES.md, version 5.0.0.

