---
title: Bank: funding and liquidity
about: CAS_FI_LIQUIDITY_001
---

# Bank: funding and liquidity

<!-- build:begin description -->
A bank funds loans that run for years with deposits and borrowings that can leave much sooner. The topic asks what liquid assets the institution holds, how much of its funding comes from a few large depositors or from other banks and lenders, and whether it could meet withdrawals and repay what falls due, in each currency, if wholesale funding were not renewed and its largest depositors withdrew.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Assumption:** The institution can meet withdrawals and repay the funding that falls due, in each currency it owes, without selling assets at a loss.
- **Assessment area:** Liquidity and financial risks. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, modelled.
- **Applies only when:** OBS_SECTOR_001 is `financial_institution`.
- **Matters more when:**
  - OBS_LIFECYCLE_001 is `distressed`. Depositors and other banks leave first when there is doubt, and a bank fails on the day it cannot pay them.
  - OBS_INVESTOR_ROLE_001 is `senior_unsecured`. An unsecured lender is repaid from the same liquid assets that depositors draw on.
- **Looked at again when a new source arrives:**
  - Regulatory document. A new prudential return shows the liquidity ratios and the open currency position at a new date.
  - Audited financial statements. The maturity table and the funding notes show who funds the institution and until when.
  - Management accounts. Monthly figures show deposits leaving before the annual accounts do.
- **Checks:** 3 questions, 4 tests, 3 risk signals, 2 mitigation checks. Conditional: 4 of 12.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_FIL_001 | question | number |  | What are the institution's liquid assets (cash, balances at the central bank above the required reserve, ... |
| OBS_FIL_006 | test | yes/no |  | Has the institution met every liquidity requirement its regulator sets (such as a liquid asset ratio, a ... |
| OBS_FIL_002 | risk signal | yes/no |  | Do the twenty largest depositors hold more than about a quarter of the institution's deposits? |
| OBS_FIL_003 | risk signal | yes/no |  | Are the institution's loans larger than its customer deposits, its funding with more than a year left to run ... |
| OBS_FIL_007 | risk signal | yes/no |  | Does the wholesale funding that falls due within twelve months (loans from banks, funds and development ... |
| OBS_FIL_011 | test | yes/no | OBS_FIL_002 or OBS_FIL_003 or OBS_FIL_007 goes against its assumption | If none of the institution's wholesale funding were renewed, its twenty largest depositors withdrew all they ... |
| OBS_FIL_012 | question | number | OBS_FIL_011 is answered | In the case of OBS_FIL_011, what is the institution's smallest cumulative surplus, at any of the three ... |
| OBS_FIL_005 | question | number |  | What share of the institution's total funding (all its liabilities) is owed to other banks: interbank ... |
| OBS_FIL_008 | test | yes/no |  | Is the institution's net open position in foreign currency, all currencies taken together and with items off ... |
| OBS_FIL_009 | test | yes/no |  | In the last three years, has the institution missed a payment to a lender, breached a financial covenant in a ... |
| OBS_FIL_004 | mitigation check | yes/no | OBS_FIL_006 or OBS_FIL_002 or OBS_FIL_003 or OBS_FIL_007 or OBS_FIL_011 goes against its assumption | Is the institution admitted to a standing lending facility of its central bank, and does it hold unpledged ... |
| OBS_FIL_010 | mitigation check | yes/no | OBS_FIL_009 goes against its assumption | Have the lenders concerned confirmed in writing that the breach is cured or waived? |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** The topic applies when OBS_SECTOR_001 is `financial_institution`. OBS_FIL_001, due at screening, and OBS_FIL_005 describe the cushion and the share owed to other banks. Three tests are asked of every such deal: the regulator's ratios at every reporting date (OBS_FIL_006), the open currency position (OBS_FIL_008) and the record with its own lenders (OBS_FIL_009). Three risk signals are asked too: depositor concentration (OBS_FIL_002), loans against funding that stays (OBS_FIL_003) and wholesale funding due within the year against unpledged liquid assets (OBS_FIL_007). An adverse answer to any of them opens OBS_FIL_011, which sets the unpledged liquid assets and the repayments on performing loans against what falls due at one, three and twelve months, in each currency owed, if no wholesale funding is renewed, the twenty largest depositors withdraw all they can and about a tenth of other deposits leave in the first month. OBS_FIL_012 records the smallest cumulative surplus of that case. An adverse answer to OBS_FIL_006, to a risk signal or to OBS_FIL_011 opens access to the central bank (OBS_FIL_004), which works OBS_FIL_011 out again with that borrowing where that case has been run. A breach under OBS_FIL_009 opens the lenders' written cure or waiver (OBS_FIL_010).

**In the paper's terms.** A [resilience assumption](../reference/testable-statement.md), modelled, about the lender's repayment: whether the institution could pay if its funding left is a statement about what a shock would do (paper, section 5 and Annex A.1). It decides most directly on OBS_FIL_011, the comparison of scheduled loan receipts with funding payments under stated assumptions that the paper names for a liquidity shortfall (section 5). OBS_FIL_006, OBS_FIL_008 and OBS_FIL_009 are observed. OBS_FIL_001, OBS_FIL_005 and OBS_FIL_012 are [questions](../reference/discovery.md). OBS_FIL_006, OBS_FIL_011, OBS_FIL_008 and OBS_FIL_009 are [tests](../reference/test.md). OBS_FIL_002, OBS_FIL_003 and OBS_FIL_007 are [risk signals](../reference/risk-signal.md), all tested by OBS_FIL_011: each shows one way funding can leave, leaves the statement possibly true, and the run-off of OBS_FIL_011 takes that very outflow in. An earlier reading took all six tests for risk signals. Three stay tests: OBS_FIL_006 is a breach of prudential rules, which the regulator can act on whatever the gap; OBS_FIL_009 is a missed payment or breach already observed, and the gap case cannot undo it; OBS_FIL_008 measures a loss of capital from a move in the exchange rate, which a gap at today's rates does not test. OBS_FIL_004 tests a buffer and OBS_FIL_010 a remedy, as [mitigation checks](../reference/mitigation-measure.md).

**What its tests can and cannot establish.** OBS_FIL_011 shows fragility under a guide run-off, not an actual shortfall, and its severity is the lender's to set (paper, section 6 and Annex A.1). It counts each currency on its own, so a yes needs every currency in which the institution owes funding worked out. It counts only performing loans and no new lending, and so says nothing about whether the institution could keep its customers while it stops lending. Most favourable answers rest on figures at reporting dates, and several can rest on the same prudential return or gap report, so they are not independent confirmations. OBS_FIL_004 answers no shortage of foreign currency, as its note says. A waiver under OBS_FIL_010 leaves the answer to OBS_FIL_009 on record.

**History.** OBS_FIL_009 was added by the two reviews of version 4 (CHANGES.md, version 4.0.1). The rebuild gave the topic its statement type and basis, added the gap test OBS_FIL_011 with its margin OBS_FIL_012, made OBS_FIL_002, OBS_FIL_003 and OBS_FIL_007 risk signals tested by it, and had OBS_FIL_004 rerun the gap without counting collateral twice (CHANGES.md, version 5.0.0).

**Open points.**

- Not built: marking OBS_FIL_006, OBS_FIL_008 and OBS_FIL_009 as risk signals. They stay tests for the reasons above.
- OBS_FIL_008 measures a loss of capital ([CAS_FI_CAPITAL_001](CAS_FI_CAPITAL_001.md)), and its note overlaps OBS_FIP_009 in [CAS_FI_PORTFOLIO_001](CAS_FI_PORTFOLIO_001.md). Whether it moves is decided for the whole framework.
- To confirm: the statement type resilience assumption and the basis modelled, where an earlier reading took the statement for a necessary condition tested by a model.
- To confirm: OBS_FIL_011, the new test, and its guide run-off: no wholesale funding renewed, the twenty largest depositors withdrawing all they can, about a tenth of other deposits leaving in the first month, repayments only on performing loans and no new lending.
- To confirm: OBS_FIL_002, OBS_FIL_003 and OBS_FIL_007 made risk signals, so an adverse answer no longer gives the topic an adverse finding until OBS_FIL_011 is answered.
- To confirm: OBS_FIL_012 as the margin, given as a percentage of total funding.
- To confirm: OBS_FIL_006, OBS_FIL_008 and OBS_FIL_009 kept as tests.
- To confirm: the guides of twenty depositors and a quarter (OBS_FIL_002) and a fifth of capital (OBS_FIL_008).

**Sources.**

- Paper, section 5 (statement types, the liquidity shortfall), section 6 ("What a test can establish").
- Paper, Annex A.1.
- CHANGES.md, versions 4.0.1, 4.5.0 and 5.0.0.

