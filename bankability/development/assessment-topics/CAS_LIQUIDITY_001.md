---
title: Liquidity
about: CAS_LIQUIDITY_001
---

# Liquidity

<!-- build:begin description -->
A profitable business can still run out of cash. This topic looks twelve months ahead, month by month: what falls due, how much cash is free to use, which credit lines are committed, and whether the weakest month is covered without new borrowing. Cash that is pledged, held where it cannot be brought back or held on behalf of customers is left out.
<!-- build:end -->

## Where the shortfall comes from

Profit is earned when goods are sold, and cash arrives when customers pay. In between, the business pays for materials, wages, taxes and the instalments on its loans, and the dates of those payments seldom match the dates of its receipts. A business that is growing, seasonal or investing can report good profits and still find that in one month more falls due than it has. Failure often starts there: not with a loss, but with a payment that cannot be made on the day.

That is why the useful view is month by month over the coming year. A balance sheet at the year end may show ample cash in a business whose lowest point comes in the middle of the year, after it has bought its season's stock and before its customers pay for the goods. The figure to look for is the lowest balance in the year, and how far it stands above zero.

A record of the recent past is a check on the forecast. A business that has paid wages, taxes or suppliers late in the last two years, or needed its owners or its bank to step in at short notice, has already shown where its limit lies.

## What can be counted

Three things can meet what falls due: cash, credit lines and the cash the business brings in. Each is easily overstated.

Cash in the balance sheet is not always cash the business can use. Part of it may be pledged to a lender in a reserve account, held by a subsidiary in a country that restricts payments abroad, or held for customers as deposits. The notes to the accounts and the loan agreements usually show this; the face of the balance sheet often does not.

A credit line counts only if the bank is bound to pay out when asked. An overdraft repayable on demand, or a line the bank reviews each year at its discretion, tends to be withdrawn just when it is needed, because the bank sees the same weakening as everyone else. Even a committed line often cannot be drawn while a covenant is breached.

Debt that falls due within the year is a payment unless its renewal is signed. Short-term debt that finances stock and receivables repays itself as goods are sold and customers pay. Short-term debt that paid for a building or covered a loss has nothing turning into cash behind it.

Some obligations sit outside the debt altogether. A duty exemption, a grant or an incentive given on condition of exports, investment or jobs by a set date can become repayable, with interest, if the condition is missed. The accounts show it in a note on contingent liabilities, and a forecast built from the debt schedule does not see it.

Take a fruit packer that ends its year with 40 million in cash and an overdraft of 50 million. Its forecast shows a low point of 5 million in May, when it pays growers before its export customers pay, after drawing 20 million of the overdraft. Read more closely, 15 million of the cash is pledged to a lender, and the bank renews the overdraft each year at its discretion. Without either, May is 30 million short. The packer is not unprofitable: its funding does not match its season. A committed seasonal facility sized to the payments to growers, or an owner's signed undertaking to pay in cash, would carry it through that month.

## How the framework examines it

The assumption is tested mainly by a month-by-month forecast on the lender's base case, built without cash out of reach or uncommitted lines, and a question records its lowest balance. Four observed tests can each contradict the assumption on their own: cash out of reach, a line that is not committed, short-term debt above stock and receivables (asked where there is debt), and late payments in the last two years. A risk signal on benefits repayable on a missed condition leads to a test that reruns the forecast with them paid. A mitigation check, asked after an adverse forecast or after the worst customer case of the revenue topic, counts money promised in writing. A guarantor is asked only three of the observed tests.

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

A party that has paid late for lack of cash is asked about its lenders under [Existing debt](CAS_DEBT_001.md), and an owner's promise of money is examined under [Support undertaking](CAS_SUPPORT_UNDERTAKING_001.md). Whether cash flow covers debt service in a bad year, year by year rather than month by month, is tested under [Cash flow against debt service](CAS_DEBT_SERVICE_001.md). The loss of a large customer, which can also open the mitigation check here, is modelled under [Revenue and customers](CAS_REVENUE_001.md), and the cycle of stock, receivables and payables that drives the monthly balance under [Working capital](CAS_WORKING_CAP_001.md).

## Limits and open questions

- **The base case only.** The forecast runs on the lender's base case. A yes says nothing about a weaker year unless the institution runs a weaker case of its own, and the topic has no stress case for a month in which receipts are delayed or a line is withdrawn.
- **Indicative thresholds.** About a fifth of cash out of reach, and about a tenth of a year's profit before tax for amounts repayable on a missed condition, are guides. What counts is whether the business could still pay without that cash, or if those amounts fell due.
- **Blocked cash is a judgment.** Whether cash can be brought back from a subsidiary or a country, or is free of a lender's pledge, is a classification. The record keeps who made it and on what basis, and counsel is asked where it turns on the law.
- **The observed tests are strict.** Cash out of reach, an uncommitted line, short-term debt above stock and receivables, or a record of late payment each count against the assumption even where the forecast, built without them, still holds. The comparison of short-term debt with stock and receivables leaves free cash out.
- **A guarantor is examined in part.** It is not asked for a forecast or its payment record, so for a guarantor the topic rests on three observed tests.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** OBS_LIQ_006, due at screening, records free cash. OBS_LIQ_008 and OBS_LIQ_003 shape the inputs of OBS_LIQ_007: its note leaves out cash and lines that fail them, reconciles repayments to the debt schedule and to reported debt, and records the case, inputs, model version and date. OBS_LIQ_009 records the margin of that forecast. OBS_LIQ_MIT_001 opens on an adverse OBS_LIQ_007 or on OBS_REV_009 (the worst customer case in [CAS_REVENUE_001](CAS_REVENUE_001.md)); its yes calls for a `supports` or `lends_to` relationship and a rerun of the case with the promised money. An earlier reading took OBS_LIQ_008, OBS_LIQ_003 and OBS_LIQ_004 for [risk signals](../reference/risk-signal.md). They stay [tests](../reference/test.md) because the only test that could settle them, OBS_LIQ_007, is asked anyway, cannot open on them, and is not asked of a guarantor. OBS_DEBT_010 is a test for the same reason: short-term debt that paid for fixed assets or losses has nothing turning into cash behind it. OBS_LIQ_010 has no `when`, because OBS_TAX_008 and OBS_MARKET_006 are answered no by a party that meets its conditions today, so a risk signal opened by them was switched off in the very case a trial found. It sits here and not in [CAS_DEBT_001](CAS_DEBT_001.md): such an obligation leaves "paid as agreed and all known" true, and the risk is whether it could be paid.

**History.** OBS_LIQ_004 had been asked only where there were no cash reserves, and is now always asked (`bankability/CHANGES.md`, version 3.0.1). OBS_LIQ_006 replaced a yes or no on "cash reserves", and two questions whose answer nothing used were dropped (version 4.0.1). Version 5.0.0 gave the topic its statement type and basis, added OBS_LIQ_009, added to the notes the reconciliation and record of the forecast, the base case as a default, the basis of blocked cash and the rerun of the mitigation check, and said for OBS_LIQ_008, OBS_LIQ_003 and OBS_LIQ_004 what not knowing means. In the same version OBS_DEBT_010 moved here from [CAS_DEBT_001](CAS_DEBT_001.md) with its ID, and OBS_LIQ_MIT_001 began to open on OBS_REV_009, the funding step of Example A. Version 5.1.0 added OBS_LIQ_010 and OBS_LIQ_011 after a trial in which the accounts disclosed two conditional obligations in their note on contingent liabilities, one larger than a year's profit, and no check took them up.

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

**Sources.** Methodology paper, section 5 (statement types, the example of blocked cash), section 6 with Example A, and Annex A.1. `bankability/CHANGES.md`, versions 3.0.1, 4.0.1, 4.5.0, 5.0.0 and 5.1.0.
