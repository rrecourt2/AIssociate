---
title: Bank: earnings
about: CAS_FI_EARNINGS_001
---

# Bank: earnings

## What it is

The lender relies on a lending institution earning enough, year after year, to pay for its loan losses, even in a bad year, and still keep a profit that adds to its capital. A year of loan losses as heavy as its worst recent one, which its profit before those losses could not absorb, would show it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The institution's lasting earnings cover its loan losses, in a bad year too, and leave a profit that adds to its capital.
- **Pillar:** Cash flow and debt. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Applies only when:** OBS_SECTOR_001 is `financial_institution`.
- **Checks:** 3 questions, 3 tests. With a condition of their own: 0 of 6.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_FIE_001 | question | number |  | What was the institution's return on average assets (profit after tax as a percentage of average total ... |
| OBS_FIE_002 | test | yes/no |  | Would the institution's profit before loan-loss charges and tax of the last financial year have covered a ... |
| OBS_FIE_003 | question | choice |  | Over the last three financial years, has the institution's net interest margin (net interest income as a ... |
| OBS_FIE_004 | question | number |  | What was the institution's cost-to-income ratio (operating costs before loan-loss charges, as a percentage of ... |
| OBS_FIE_005 | test | yes/no |  | Did more than about a third of the institution's profit before tax in the last financial year come from gains ... |
| OBS_FIE_006 | test | yes/no |  | In the last financial year, was more than about a tenth of the institution's interest income booked but not ... |
<!-- build:end -->

## What we know

**How it is tested today.** The indicator applies when OBS_SECTOR_001 is `financial_institution`. OBS_FIE_001 opens it at screening. Three tests can go against the claim. OBS_FIE_002 applies the heaviest loan-loss charge of the last five years to today's book and asks whether last year's profit before that charge would have covered it. OBS_FIE_005 looks for profit from gains that need not recur, and OBS_FIE_006 for interest booked and not received in cash. OBS_FIE_003, on the interest margin, and OBS_FIE_004, on costs, test nothing. A narrowing margin points to [CAS_FI_LIQUIDITY_001](CAS_FI_LIQUIDITY_001.md). A no to OBS_FIE_002 points to [CAS_FI_CAPITAL_001](CAS_FI_CAPITAL_001.md), because the loss comes out of capital. No mitigant follows a challenge.

**In the paper's terms.** Our reading: a [robustness claim](../concepts/claim.md), observed and modelled, about the lender's repayment. OBS_FIE_001 and OBS_FIE_004 are [discovery](../concepts/discovery.md). OBS_FIE_002 is the [claim test](../concepts/claim-test.md), modelled, with the institution's own worst year as the shock. OBS_FIE_005 and OBS_FIE_006 are [risk signals](../concepts/risk-signal.md): profit of lower quality says where to look, and the lasting earnings can still cover the losses. Today their adverse answers mark the claim challenged. OBS_FIE_003 is a risk signal in the paper's sense, a trend, but the list holds it as a question, so a narrowing margin challenges nothing.

**What its tests can and cannot establish.** OBS_FIE_002 asks for cover without a loss. It does not test the second half of the claim, a profit left to add to capital. It uses last year's profit as reported, which can include the one-off gains that OBS_FIE_005 looks for, so a yes can rest on them. The scenario is the institution's own past, which may not yet hold its worst year, and short provisions (OBS_FIP_002) understate it. A yes or no hides the margin by which the charge was covered (paper, section 6).

## Assumptions and open points

- Proposal: take the gains that OBS_FIE_005 counts out of the profit that OBS_FIE_002 uses, so that the claim test rests on lasting earnings.
- Proposal: a test of the second half of the claim: retained profit raises capital at least as fast as risk-weighted assets grow.
- Proposal: declare OBS_FIP_002 as an input of OBS_FIE_002, so that a no there marks a yes here for [reassessment](../concepts/reassessment.md) (paper, Annex A.4).
- To confirm: whether a third of profit and a tenth of interest income are sound guides for a lender to a bank.

## Sources

- Paper, section 6 and Annex A.4.

