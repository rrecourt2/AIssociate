---
title: Bank: funding and liquidity
about: CAS_FI_LIQUIDITY_001
---

# Bank: funding and liquidity

<!-- build:begin description -->
A bank funds loans that run for years with deposits and borrowings that can leave much sooner. The topic asks what liquid assets the institution holds, how much of its funding comes from a few large depositors or from other banks and lenders, and whether it could meet withdrawals and repay what falls due, in each currency, if wholesale funding were not renewed and its largest depositors withdrew.
<!-- build:end -->

## Who funds the institution, and how quickly they can leave

Turning short funding into long loans is what a bank does, so a maturity mismatch is not a weakness in itself. The question is how much of the funding would leave under strain, how fast, and what the institution holds to pay it.

Funding differs greatly in how it behaves. Many small retail deposits, insured and spread across a branch network, tend to stay even when there is bad news. A handful of large corporate or state depositors can move on one decision. Wholesale lenders, such as other banks, funds, development lenders and the money market, are few, well informed and quick: they do not renew when there is doubt, and funding from abroad can stop for reasons that have nothing to do with the institution, such as a downgrade of the country. A high or rising share owed to other banks usually means that the institution cannot fund itself from its own customers.

On the other side, loans cannot be called in when funding leaves. Where loans exceed deposits, long-term funding and equity together, the difference rests on money that must be renewed within the year. Liquid assets, such as cash, central bank balances above the reserve requirement, short interbank placements and unpledged government securities, are the cushion. Access to a central bank facility helps only where the institution holds eligible collateral that is free today.

## Reading the figures

Regulatory ratios are the starting point, and a breach is serious in its own right because the regulator can act on it. But a ratio is easily dressed for a reporting date, and it is the returns for every month that show the year. Most regulators define liquid assets in their own way, so the regulator's ratio and a ratio worked out on a common definition are best read side by side.

The decisive view is the maturity gap: what comes in and what must be paid out, cumulatively at one, three and twelve months, currency by currency. The currency split matters because local cash cannot be relied on to buy foreign currency when it is scarce, and a central bank usually lends only its own currency.

Take an institution with liquid assets of 180 million against 150 million of wholesale funding due within the year. In total it looks covered. But 100 million of that funding is owed in dollars to development lenders, while only 30 million of its liquid assets and 40 million of the repayments due on its performing loans in the year are in dollars. If those lenders did not renew, it would be 30 million short in dollars, whatever its position in local currency. A longer tenor on the dollar funding, a committed standby line in dollars, or lending fewer dollars to borrowers who do not earn them would each narrow the gap.

A related risk sits in the open currency position. Loans in foreign currency to borrowers who earn local currency close the position in the accounts and reopen it in fact: those borrowers stop paying when the local currency falls.

The institution's own record with its lenders matters too. One that has missed a payment, breached a covenant or asked for more time has shown strain that its ratios may not. A lender's written waiver removes its right to call the loan early for that breach, but it does not undo the breach.

## How the framework examines it

The assumption is that the institution could pay what falls due, in each currency, without selling assets at a loss. Three risk signals look for funding that can leave: concentrated depositors, loans above stable funding, and wholesale funding due within the year above unpledged liquid assets. Any of them leads to a maturity gap test under a stated run-off, and a question records its smallest surplus. Three observed tests can each contradict the assumption on their own: a breach of a regulatory liquidity requirement, a large open currency position, and a record of missed payments or covenant breaches. Mitigation checks on central bank access and on a lender's waiver follow an adverse answer.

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

No check leads elsewhere, but three topics on banks are read with this one. What an open currency position would cost in capital, and whether that capital suffices, is examined under [Bank: capital](CAS_FI_CAPITAL_001.md). Which loans are performing, and so count as repayments in the gap, and the large exposures that include placements with other banks, are examined under [Bank: loan quality](CAS_FI_PORTFOLIO_001.md). The regulator's oversight is examined under [Bank: supervision and governance](CAS_FI_GOVERNANCE_001.md). For a business that is not a bank, the same questions are asked under [Liquidity](CAS_LIQUIDITY_001.md).

## Limits and open questions

- **A guide run-off, not a forecast.** The gap test shows fragility under one stated case: no wholesale funding renewed, the twenty largest depositors withdrawing all they can and about a tenth of other deposits leaving in the first month. An adverse answer is not an actual shortfall, and an institution sets its own severity.
- **Lending stops in the case.** The gap counts repayments on performing loans and no new lending, so it says nothing about whether the institution could keep its customers while it stopped lending.
- **Each currency on its own.** A favourable answer needs every currency in which funding is owed worked out. Central bank access does not answer a shortage of foreign currency.
- **Figures at reporting dates.** Most answers rest on prudential returns or gap reports, and several can rest on the same one, so they are not independent confirmations of each other.
- **Indicative thresholds.** Twenty depositors and a quarter of deposits, and a fifth of capital for the open currency position where the regulator sets no limit, are guides.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** OBS_FIL_001, due at screening, and OBS_FIL_005 describe the cushion and the share owed to other banks. OBS_FIL_002, OBS_FIL_003 and OBS_FIL_007 are [risk signals](../reference/risk-signal.md), all tested by OBS_FIL_011: each shows one way funding can leave, leaves the assumption possibly true, and the run-off of OBS_FIL_011 takes that very outflow in. OBS_FIL_011 is the comparison of scheduled loan receipts with funding payments under stated assumptions that the paper names for a liquidity shortfall (section 5). An earlier reading took all six tests for risk signals. Three stay [tests](../reference/test.md): OBS_FIL_006 is a breach of prudential rules, which the regulator can act on whatever the gap; OBS_FIL_009 is a missed payment or breach already observed, which the gap case cannot undo; OBS_FIL_008 measures a loss of capital from a move in the exchange rate, which a gap at today's rates does not test. OBS_FIL_004 is a buffer: where OBS_FIL_011 has been run, it is worked out again with central bank borrowing and the pledged securities taken out of liquid assets, so nothing is counted twice. OBS_FIL_010 is a remedy; a waiver leaves the answer to OBS_FIL_009 on record.

**History.** OBS_FIL_009 was added by the two reviews of version 4 (`bankability/CHANGES.md`, version 4.0.1). Version 5.0.0 gave the topic its statement type and basis, added the gap test OBS_FIL_011 with its margin OBS_FIL_012, made OBS_FIL_002, OBS_FIL_003 and OBS_FIL_007 risk signals tested by it, and had OBS_FIL_004 rerun the gap without counting collateral twice.

**Open points.**

- Not built: marking OBS_FIL_006, OBS_FIL_008 and OBS_FIL_009 as risk signals. They stay tests for the reasons above.
- OBS_FIL_008 measures a loss of capital ([CAS_FI_CAPITAL_001](CAS_FI_CAPITAL_001.md)), and its note overlaps OBS_FIP_009 in [CAS_FI_PORTFOLIO_001](CAS_FI_PORTFOLIO_001.md). Whether it moves is decided for the whole framework.
- To confirm: the statement type resilience assumption and the basis modelled, where an earlier reading took it for a necessary condition tested by a model.
- To confirm: OBS_FIL_011, the new test, and its guide run-off: no wholesale funding renewed, the twenty largest depositors withdrawing all they can, about a tenth of other deposits leaving in the first month, repayments only on performing loans and no new lending.
- To confirm: OBS_FIL_002, OBS_FIL_003 and OBS_FIL_007 made risk signals, so an adverse answer no longer gives the topic an adverse finding until OBS_FIL_011 is answered.
- To confirm: OBS_FIL_012 as the margin, given as a percentage of total funding.
- To confirm: OBS_FIL_006, OBS_FIL_008 and OBS_FIL_009 kept as tests.
- To confirm: the guides of twenty depositors and a quarter (OBS_FIL_002) and a fifth of capital (OBS_FIL_008).

**Sources.** Methodology paper, section 5 (statement types, the liquidity shortfall), section 6 ("What a test can establish") and Annex A.1. `bankability/CHANGES.md`, versions 4.0.1, 4.5.0 and 5.0.0.
