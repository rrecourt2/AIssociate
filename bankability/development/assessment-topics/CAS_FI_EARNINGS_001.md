---
title: Bank: earnings
about: CAS_FI_EARNINGS_001
---

# Bank: earnings

<!-- build:begin description -->
Earnings are a bank's first defence against loan losses and its main source of new capital. The test is whether profit before loan-loss charges would absorb a year as bad as the worst of recent years, once gains that need not recur and interest booked but not received in cash are set aside. Return on assets, the trend in the interest margin and the cost-to-income ratio are followed as well.
<!-- build:end -->

This topic applies only when the borrower, or the source of repayment, is a bank or another financial institution. For a lender to such an institution, its earnings matter twice: they absorb loan losses before capital has to, and the profit kept each year is the cheapest way to raise the capital that new lending needs.

## Where a bank's profit comes from

Most of a bank's profit starts with the net interest margin, net interest income as a share of the assets that earn it. A margin that narrows over a few years usually means one of three things: funding has become dearer, lending has become cheaper under competition, or more loans have stopped paying interest. Each points to a different part of the institution, and dearer funding in particular says which depositors or lenders it has had to pay up for. A margin that widens quickly deserves a question too, since it can mean that the bank has moved into riskier lending.

Costs decide how much of that income is left. The cost-to-income ratio, operating costs as a share of operating income before loan-loss charges, varies by kind of institution: a branch network serving small borrowers costs more to run than a bank that lends to large companies, so the ratio is read against similar institutions in the same market. Return on average assets sums the result up. Where inflation is high, a return below it shrinks capital in real terms, and profit that does not keep pace with the growth of the balance sheet does not build capital at the rate the growth requires.

## Profit that lasts, and a bad year

Not all reported profit will come again. Trading and revaluation gains, currency gains, the sale of a building or a subsidiary, and the release of earlier provisions can make up a large part of a year's profit and pay for none of next year's losses. A gain that appears every year under a different name is still not income from lending.

Interest is the subtler case. A bank books interest as it accrues, whether or not the borrower pays it, and on loans in arrears, under a grace period or with unpaid interest added to the balance, the income is on paper only. It grows fastest when borrowers are in trouble. Setting the interest in the income statement against the interest received in the cash flow statement shows the gap. Some lending, to farmers or to projects under construction, accrues interest by design, and what happened when earlier grace periods ended is the best evidence of whether it will be paid.

The practical test is a bad year that has already happened. Suppose a bank with a loan book of 800 million earned 30 million last year before loan-loss charges and tax. Its worst year in the last five cost 3.5% of loans, which on today's book is 28 million: covered, narrowly. But 8 million of the 30 came from selling its head office, and 4 million was interest accrued on loans in arrears and not received. The profit that lasts is 18 million, and the same bad year would now leave a loss of 10 million, taken from capital. The headline return on assets would have shown none of this.

## How the framework examines it

The assumption is tested against a modelled bad year: the heaviest loan-loss charge of the last five years, as a share of loans, applied to today's book. The first test asks whether last year's profit before loan-loss charges and tax, as reported, would have covered it. Two risk signals look at the quality of that profit, gains that need not recur above about a third of profit before tax and interest not received in cash above about a tenth of interest income; either opens a second test on the profit that lasts. Keeping in interest under a grace period there is a judgment that has to be shown. Three questions record return on assets, the trend in the margin and the cost-to-income ratio. Short provisions under loan quality send both tests back for another look. There is no mitigation check.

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

A bad year that earnings cannot absorb comes out of capital, which is examined under [Bank: capital](CAS_FI_CAPITAL_001.md), together with whether retained profit keeps pace with the growth of the book. A narrowing margin that comes from dearer funding is followed under [Bank: funding and liquidity](CAS_FI_LIQUIDITY_001.md). Whether past loan-loss charges can be trusted as a guide depends on the provisions, read under [Bank: loan quality](CAS_FI_PORTFOLIO_001.md).

## Limits and open questions

- **No loss is not the same as building capital.** Both tests ask only that a bad year leaves no loss. Whether profit adds to capital as fast as the book grows, which the assumption also speaks of, is tested under the capital topic.
- **The institution's own past as the case.** The worst of the last five years may not be the worst the institution will meet, and where provisions have been short the past charges understate it. The case is a default; an institution can set a heavier one.
- **Indicative thresholds.** A third of profit from gains that need not recur and a tenth of interest income not received in cash are guides, and whether they suit a lender to a bank is still to be confirmed.
- **Interest by design.** Taking out all interest not received in cash may be harsh where loans under a grace period accrue interest by design. It may be kept in where earlier grace periods show it paid, and the answer then says how much was kept and whether it changed the result.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic applies when OBS_SECTOR_001 is `financial_institution`; OBS_FIE_001 opens it at screening. The case of OBS_FIE_002 and OBS_FIE_007 is the institution's own worst year of the last five, a default an institution can make heavier (paper, section 5 and Annex A.1, rule 3); the two [risk signals](../reference/risk-signal.md) are observed. OBS_FIE_005 and OBS_FIE_006 leave the assumption possibly true, and OBS_FIE_007 settles whether the profit that lasts still covers a bad year. It takes off both amounts even where only one went above its guide, and a loss without one-off gains answers it no. Where neither signal goes against its assumption, OBS_FIE_002 rests on profit as reported. OBS_FIE_003 reads as a trend in the paper's sense but stays a question: last year's margin is already in the profit both tests use, and a narrowing margin is followed up in [CAS_FI_LIQUIDITY_001](CAS_FI_LIQUIDITY_001.md). A no to OBS_FIE_002 or OBS_FIE_007 points to [CAS_FI_CAPITAL_001](CAS_FI_CAPITAL_001.md), and a no to OBS_FIP_002 marks the topic for [review](../reference/reassessment.md). The margin by which the charge was covered is recorded in the reason of each [test](../reference/test.md), not as a number of its own.

**History.** Version 5.0.0 gave the topic its statement type and basis, made OBS_FIE_005 and OBS_FIE_006 risk signals that open the new test OBS_FIE_007 on the profit that lasts, asked both tests to record their margin, and added OBS_FIP_002 as a reason for review (`bankability/CHANGES.md`, version 5.0.0).

**Open points.**

- Proposal not built: a test that retained profit raises capital at least as fast as risk-weighted assets grow. It asks more than the statement says, and the growth of capital is the ground of [CAS_FI_CAPITAL_001](CAS_FI_CAPITAL_001.md) (OBS_FIC_003, OBS_FIC_005).
- To confirm: OBS_FIE_007, the new test, and that taking out all interest income not received in cash is not too harsh where loans under a grace period accrue interest by design, or where the worst year's charge already wrote off such interest.
- To confirm: the worst of the last five years as the default case of both tests.
- To confirm: OBS_FIE_005 and OBS_FIE_006 as risk signals rather than findings against the statement.
- To confirm: whether a third of profit and a tenth of interest income are sound guides for a lender to a bank.

**Sources.** Methodology paper, sections 5 and 6, and Annex A.4. `bankability/CHANGES.md`, version 5.0.0.
