---
title: Bank: funding and liquidity
about: CAS_FI_LIQUIDITY_001
---

# Bank: funding and liquidity

## What it is

The lender relies on a bank or other lending institution having enough liquid money to pay depositors and its own lenders as they leave or fall due, in each currency, without a forced sale of its assets. Outflows over a period that its liquid assets and the loan repayments coming in could not meet would show it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The institution can meet withdrawals and repay the funding that falls due, in each currency it owes, without selling assets at a loss.
- **Pillar:** Liquidity and financial risks. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Applies only when:** OBS_SECTOR_001 is `financial_institution`.
- **Checks:** 2 questions, 6 tests, 2 mitigants. With a condition of their own: 2 of 10.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_FIL_001 | question | number |  | What are the institution's liquid assets (cash, balances at the central bank above the required reserve, ... |
| OBS_FIL_006 | test | yes/no |  | Has the institution met every liquidity requirement its regulator sets (such as a liquid asset ratio, a ... |
| OBS_FIL_002 | test | yes/no |  | Do the twenty largest depositors hold more than about a quarter of the institution's deposits? |
| OBS_FIL_003 | test | yes/no |  | Are the institution's loans larger than its customer deposits, its funding with more than a year left to run ... |
| OBS_FIL_007 | test | yes/no |  | Does the wholesale funding that falls due within twelve months (loans from banks, funds and development ... |
| OBS_FIL_005 | question | number |  | What share of the institution's total funding (all its liabilities) is owed to other banks: interbank ... |
| OBS_FIL_008 | test | yes/no |  | Is the institution's net open position in foreign currency, all currencies taken together and with items off ... |
| OBS_FIL_009 | test | yes/no |  | In the last three years, has the institution missed a payment to a lender, breached a financial covenant in a ... |
| OBS_FIL_004 | mitigant | yes/no | OBS_FIL_006 or OBS_FIL_002 or OBS_FIL_003 or OBS_FIL_007 goes against its assumption | Is the institution admitted to a standing lending facility of its central bank, and does it hold unpledged ... |
| OBS_FIL_010 | mitigant | yes/no | OBS_FIL_009 goes against its assumption | Have the lenders concerned confirmed in writing that the breach is cured or waived? |
<!-- build:end -->

## What we know

**How it is tested today.** OBS_FIL_001, due at screening, and OBS_FIL_005 describe the cushion and the share owed to other banks. Six tests follow, none waiting for another: the regulator's ratios at every reporting date (OBS_FIL_006), depositor concentration (OBS_FIL_002), loans against funding that stays (OBS_FIL_003), wholesale funding due within the year against unpledged liquid assets (OBS_FIL_007), the open currency position (OBS_FIL_008) and the record with its own lenders (OBS_FIL_009). An adverse answer to one of the first four opens access to the central bank (OBS_FIL_004). A breach under OBS_FIL_009 opens the lenders' written cure or waiver (OBS_FIL_010).

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), to be tested by a model, for the lender's repayment. OBS_FIL_001 and OBS_FIL_005 are [discovery](../concepts/discovery.md). All six tests are [risk signals](../concepts/risk-signal.md): each leaves the claim possibly true. Today their adverse answer marks the claim challenged. OBS_FIL_007 comes nearest, but leaves out the loan repayments that come in. A shortfall needs scheduled loan receipts set against funding payments under stated assumptions (paper, section 5), and no check does that. OBS_FIL_004 tests a buffer and OBS_FIL_010 a remedy, as [mitigants](../concepts/mitigant.md).

**What its tests can and cannot establish.** Most favourable answers rest on figures at reporting dates, and several can rest on the same prudential return, so they are not independent confirmations (paper, section 6). The claim speaks of each currency it owes, a set: only the note of OBS_FIL_007 asks to record foreign-currency funding and liquid assets apart. OBS_FIL_004 answers no shortage of foreign currency, as its note says.

**History.** OBS_FIL_009 was added by the two reviews of version 4 (CHANGES.md, version 4.0.1).

## Assumptions and open points

- Proposal: add a claim test that sets maturing assets against maturing funding, month by month, for each main currency, under a run-off the institution chooses.
- Proposal: once that test exists, mark the six as signals with `tested_by` naming it, as OBS_FX_008 is marked (CHANGES.md, version 4.5.0). None can be marked today: the build refuses a signal with no test of its own indicator.
- OBS_FIL_008 measures a loss of capital ([CAS_FI_CAPITAL_001](CAS_FI_CAPITAL_001.md)), and its note overlaps OBS_FIP_009 in [CAS_FI_PORTFOLIO_001](CAS_FI_PORTFOLIO_001.md).
- To confirm: the guides of twenty depositors and a quarter (OBS_FIL_002) and a fifth of capital (OBS_FIL_008).

## Sources

- Paper, section 5 (claim types, the liquidity shortfall), section 6 ("What a test can establish").
- CHANGES.md, versions 4.0.1 and 4.5.0.

