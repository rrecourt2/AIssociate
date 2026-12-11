---
title: Liquidity
about: CAS_LIQUIDITY_001
---

# Liquidity

<!-- build:begin description -->
A profitable business can still run out of cash. This topic looks twelve months ahead, month by month: what falls due, how much cash is free to use, which credit lines are committed, and whether the weakest month is covered without new borrowing. Cash that is pledged, held where it cannot be brought back or held on behalf of customers is left out.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Assumption:** The party can pay everything that falls due in the next twelve months from its free cash, its committed credit lines and the cash its business brings in, without new borrowing, even in its weakest month.
- **Assessment area:** Liquidity and financial risks. **Asked of:** borrower, repayment_source, guarantor. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, modelled.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Matters more when:**
  - OBS_LIFECYCLE_001 is `distressed`. A business in distress fails on the day it cannot pay, whatever its balance sheet says.
  - OBS_LIFECYCLE_001 is `greenfield`. A business that is not yet selling has no cash coming in, so cash and committed lines are all there is.
  - OBS_BORROWER_001 is `holding_company`. A holding company's cash sits in its subsidiaries and reaches it only as dividends.
- **Looked at again when a new source arrives:**
  - Management accounts. New monthly figures show the cash position at a new date.
  - Debt schedule. New or rescheduled debt changes what falls due in the next twelve months.
  - Facility agreement. A credit line that is signed, renewed or cancelled changes what the party can draw.
- **Leads to:**
  - [Existing debt](CAS_DEBT_001.md), when OBS_LIQ_004 is yes. A party that ran short of cash has often asked its lenders for more time as well.
  - [Support undertaking](CAS_SUPPORT_UNDERTAKING_001.md), when OBS_LIQ_MIT_001 is yes. An owner's undertaking counts only as far as the lender can enforce it and the owner can pay.
- **Checks:** 2 questions, 6 tests, 1 risk signal, 1 mitigation check. Conditional: 4 of 10.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_LIQ_006 | question | number |  | How much cash and bank deposits does the party hold today that it is free to use to pay its own debts? |
| OBS_LIQ_007 | test | yes/no |  | Does a month-by-month cash forecast for the next twelve months show the party paying everything that falls ... |
| OBS_LIQ_009 | question | number | OBS_LIQ_007 is answered | In the month-by-month forecast used for OBS_LIQ_007, what is the party's lowest cash balance over the next ... |
| OBS_LIQ_008 | test | yes/no |  | Is about a fifth or more of the cash in the party's balance sheet out of its reach: pledged or blocked in ... |
| OBS_LIQ_003 | test | yes/no |  | Is every undrawn credit line that the party counts on for the next twelve months committed: the bank is bound ... |
| OBS_DEBT_010 | test | yes/no | OBS_DEBT_001 is yes | Is the party's debt that falls due within twelve months larger than its stock and trade receivables together, ... |
| OBS_LIQ_004 | test | yes/no |  | In the last two years, has the party paid wages, taxes or suppliers late for lack of cash, or needed money ... |
| OBS_LIQ_010 | risk signal | yes/no |  | Could the party have to pay back a customs duty or a tax it was exempted from, or a grant or an incentive it ... |
| OBS_LIQ_011 | test | yes/no | OBS_LIQ_010 goes against its assumption | If the amounts found under OBS_LIQ_010 that could fall due within the next twelve months fell due in full, ... |
| OBS_LIQ_MIT_001 | mitigation check | yes/no | OBS_LIQ_007 or OBS_REV_009 goes against its assumption | Is the shortfall covered by money that is promised in writing and has not been counted: a signed undertaking ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** OBS_LIQ_006, due at screening, records the free cash. OBS_LIQ_008 tests whether cash out of reach was left out, and OBS_LIQ_003 whether every line counted on is committed. The note of OBS_LIQ_007 leaves out cash and lines that fail those two, so they shape the inputs of the monthly forecast it asks for; it also asks for the repayments to be reconciled to the debt schedule and to reported debt, and for the case, its inputs, the model version and the date to be recorded. Once OBS_LIQ_007 is answered, OBS_LIQ_009 records the lowest balance of that forecast. An adverse answer to OBS_LIQ_007 opens the one mitigation check, OBS_LIQ_MIT_001, whose yes calls for a `supports` or `lends_to` relationship and a rerun of the forecast with the promised money. OBS_LIQ_004 looks back two years. Where the party has debt (OBS_DEBT_001 in [CAS_DEBT_001](CAS_DEBT_001.md)), OBS_DEBT_010 asks whether its debt due within twelve months is larger than its stock and trade receivables together. OBS_LIQ_MIT_001 also opens on OBS_REV_009 in [CAS_REVENUE_001](CAS_REVENUE_001.md), the lowest cash after the loss of one large customer, and is then answered by running that case again with the promised money.

**Amounts owed on a missed condition.** Since version 5.1.0 a risk signal, OBS_LIQ_010, asks whether the party could have to pay back a large benefit it received on a condition, such as a customs duty it was exempted from or an incentive, with interest, if it misses a target of exports, investment or jobs. Its test, OBS_LIQ_011, runs the forecast of OBS_LIQ_007 again with the amounts that could fall due within the twelve months paid in the weakest month; an amount that cannot fall due by then is left out, with its earliest date recorded. A trial showed the need: the accounts disclosed two such obligations in their note on contingent liabilities, one larger than a year's profit, and the framework had no check they answered, so the draft left them out of the risks. The risk signal has no condition of its own beyond the statement's: it is asked of every party the statement is made about. It was first built to open where a tax regime (OBS_TAX_008) or another government measure (OBS_MARKET_006) goes against its assumption. A review showed that a party which meets its conditions today answers no to both, so the risk signal was switched off in the very case the trial found. No other answer in the framework shows that a benefit was granted on a condition. The note of OBS_DEBT_009, read with the same note of the accounts, points to it. It leaves out what guarantees, tax assessments and court cases already count, and contracts to buy, which the forecast counts as committed spending. Obligations that fall due on any other event, such as a warranty or a bank guarantee for the party's own contract, are not asked. It sits here and not in [CAS_DEBT_001](CAS_DEBT_001.md), because such an obligation leaves "paid as agreed and all known" true: the risk is whether the party could pay it, which is what this topic says.

**In the paper's terms.** The framework holds it as a [resilience assumption](../reference/testable-statement.md), modelled: it is a statement about the coming year, and OBS_LIQ_007, the test that decides it most directly, is a forecast on the lender's base case. OBS_LIQ_008, OBS_LIQ_003, OBS_DEBT_010 and OBS_LIQ_004 are observed. OBS_LIQ_006 is [discovery](../reference/discovery.md), and OBS_LIQ_009 records the margin of OBS_LIQ_007. OBS_LIQ_007, OBS_LIQ_008, OBS_LIQ_003, OBS_DEBT_010 and OBS_LIQ_004 are [tests](../reference/test.md). An earlier reading took OBS_LIQ_008, OBS_LIQ_003 and OBS_LIQ_004 for [risk signals](../reference/risk-signal.md); they stay tests because the only test that could settle them, OBS_LIQ_007, is asked anyway and cannot open on them, and a guarantor is not asked it at all. OBS_DEBT_010 is a test here for the same reason: short-term debt that paid for fixed assets or losses has no stock or receivables turning into cash to repay it, so the party must find the money elsewhere or borrow again, and only OBS_LIQ_007 could show which, while it cannot open on it. OBS_LIQ_MIT_001 is a [mitigation check](../reference/mitigation-measure.md) of the buffer kind.

**What its tests can and cannot establish.** OBS_LIQ_007 runs on the lender's base case: a yes says nothing of a weaker year unless the institution runs a weaker case of its own. Debt service ([CAS_DEBT_SERVICE_001](CAS_DEBT_SERVICE_001.md)) tests a bad year, but year by year and for debt service only, not month by month for everything that falls due. OBS_LIQ_009 shows how close the base case comes to running out. Treating cash as blocked is a classification: the note of OBS_LIQ_008 asks who made it and on what basis (paper, section 5; [Information and inference](../reference/information-and-inference.md)). A yes to OBS_LIQ_007 needs every loan in the forecast; what could not be reconciled limits its coverage. An adverse answer to OBS_LIQ_008, OBS_LIQ_003, OBS_DEBT_010 or OBS_LIQ_004 gives the topic an adverse finding even where the forecast, built without that cash or line, still holds. OBS_DEBT_010 sets short-term debt against stock and receivables only, so a party whose free cash covers the difference is given an adverse finding too. For a guarantor, OBS_LIQ_007, OBS_LIQ_009, OBS_LIQ_004 and the mitigation check are not asked, so the topic rests there on OBS_LIQ_008, OBS_LIQ_003 and OBS_DEBT_010 alone.

**History.** OBS_LIQ_006 replaced a yes or no on "cash reserves", and two questions whose answer nothing used were dropped (CHANGES.md, version 4.0.1). OBS_LIQ_004 had been asked only where there were no cash reserves, and is now always asked (CHANGES.md, version 3.0.1). The rebuild gave the topic its statement type and basis, added OBS_LIQ_009 for the lowest balance, added to the notes the reconciliation and record of the forecast, the base case as a default, the basis of blocked cash and the rerun of the mitigation check, and said for OBS_LIQ_008, OBS_LIQ_003 and OBS_LIQ_004 what not knowing means (CHANGES.md, version 5.0.0). For the whole framework, OBS_DEBT_010 moved here from [CAS_DEBT_001](CAS_DEBT_001.md) with its ID, since it tests paying what falls due without new borrowing and not the debt record, and OBS_LIQ_MIT_001 now also opens on OBS_REV_009, the funding step of Example A (CHANGES.md, version 5.0.0).

**Open points.**

- Not built: a test of the lowest balance under a shock the institution chooses (paper, section 6, Example A). A shock with no named risk driver would add little to the weaker case an institution can already run in OBS_LIQ_007; each risk driver is tested with its own shock in its own topic, such as the currency in [CAS_FX_001](CAS_FX_001.md), and a bad year for debt service in [CAS_DEBT_SERVICE_001](CAS_DEBT_SERVICE_001.md).
- To confirm: whether monthly liquidity needs a stress case of its own (receipts delayed, a line withdrawn), beyond the cases other topics run for a single risk driver.
- Not built: OBS_LIQ_008 and OBS_LIQ_003 as risk signals naming OBS_LIQ_007. OBS_LIQ_007 is asked of every borrower anyway and cannot open on them, and a guarantor is not asked it.
- To confirm: whether a guarantor's liquidity needs a test of its own here, or belongs to [CAS_GUARANTOR_CAPACITY_001](CAS_GUARANTOR_CAPACITY_001.md).
- To confirm: the guide of a fifth of cash out of reach in OBS_LIQ_008.
- To confirm: that OBS_LIQ_008, OBS_LIQ_003 and OBS_LIQ_004, which an earlier reading took for risk signals, should give the topic an adverse finding, as tests do.
- To confirm: the statement type resilience assumption, modelled, where the earlier reading had a necessary condition.
- To confirm: that OBS_LIQ_009, the lowest balance of the base-case forecast, is the margin a credit analyst would record.
- To confirm: OBS_DEBT_010 as a test of this topic, and whether free cash should count with stock and receivables in its comparison. Its question is left as it is, since earlier folders hold answers to it.
- To confirm: that money promised in writing (OBS_LIQ_MIT_001) is the mitigation check a credit analyst would ask for after the worst customer case of OBS_REV_009, as in Example A.
- To confirm: for OBS_LIQ_010 and OBS_LIQ_011, the guide of a tenth of a year's profit before tax, and the severe case of paying in the weakest month. And that OBS_LIQ_010 has no `when`: the rules ask one of every new check, and here it would hide the check where it is needed. It is one more check to answer on every deal. Not built: OBS_LIQ_MIT_001 opening on OBS_LIQ_011 as well, and a case over the life of the loan for an amount that cannot fall due within twelve months, which belongs to [CAS_DEBT_SERVICE_001](CAS_DEBT_SERVICE_001.md).

**Sources.**

- Paper, section 5 (statement types, the blocked-cash example), section 6, Example A, Annex A.1.
- CHANGES.md, versions 3.0.1, 4.0.1, 4.5.0 and 5.0.0.

