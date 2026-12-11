---
title: Existing debt
about: CAS_DEBT_001
---

# Existing debt

<!-- build:begin description -->
A new loan has to sit beside everything the company already owes. The topic gathers all borrowing, leases and shareholder loans included, and compares what the company has disclosed with its audited accounts, the security registry and a credit report. It looks for guarantees given for others, and asks whether any payment has been missed, a covenant breached or a loan rescheduled, and whether that has been cured.
<!-- build:end -->

## What the company already owes

The total is broader than bank loans. Leases, loans from shareholders, overdrafts and loans from related companies all draw on the cash that would otherwise service a new loan, and each comes with its own terms: when it falls due, what it is secured on, and what its lender can do if a covenant is missed. A business that borrows seasonally owes most at the peak of its cycle rather than on the date of the balance sheet, so the useful figure is the highest in the year, together with the part that falls due within twelve months.

The list a company gives is a starting point. An omission is often innocent: a loan from the founder that nobody thinks of as debt, a lease booked as a running cost, an overdraft cleared the week before. Sometimes it is not. Either way the list is set against the audited accounts, the security registry of the country where the company is registered and, where the country has one, a credit bureau. Each source sees only part of the picture. The accounts are dated, often by many months. A registry usually records only secured debt, and a credit bureau only what reporting lenders tell it. Borrowing taken on since the accounts may show only in the bank statements. A difference that cannot be explained says something about the debt, and something about those who prepared the list.

The least visible exposure is what the company has promised to pay for others. A guarantee of a sister company's or a shareholder's loan, or an asset pledged for it, does not appear among borrowings, yet if it is called it competes for the same cash. What counts is the full amount guaranteed, not what is drawn today, set against what the company could pay and still service its own debt. A guarantee for a member of the group whose cash repays the loan is different: that debt is already counted as the group's own.

## Reading the payment record

A missed payment, a covenant breach, a waiver, a standstill or a rescheduled loan in recent years is the plainest evidence of how a business behaves under strain. It need not rule out a loan. A breach in a bad year, raised early and settled with the lenders' agreement, can show a management that deals openly with its banks. Two things give it meaning: the lender's own letter confirming the cure or the waiver, and the cause, which tells whether it could recur under the new loan. The cure settles the default, but the breach remains part of the record.

A company that admits a difficulty is believed. One that says there was none is believed once the record bears it out. The auditor's report and the notes on borrowings are the place to look: under IFRS and many national standards, a breach not waived by the balance sheet date usually moves long-term debt into current liabilities, and a waiver is often disclosed. The main lenders or a credit bureau can confirm the rest.

In the Cedar Foods example the audited accounts show borrowings of KES 1,300 million at 31 December 2025, all from Kenyan banks and all in shillings. That answers the first two questions. Nothing has yet been read on the payment record, no registry search or credit report has been made, and nothing is known of guarantees given for others. How Cedar would fund its own share of the new line, with these borrowings already in place, is also open.

## How the framework examines it

The topic applies to companies and projects. Its condition has two halves, a clean payment record and a complete account of debt, and each has a test of its own; together with the test on guarantees for others, any of the three can contradict the condition on its own. The opening question asks whether the party owes anything, and a yes opens the total and the payment record. The search for undisclosed debt is asked whatever that answer is, so the topic cannot close on the party's word, and the guarantees test is not asked of a guarantor. The mitigation check, the lenders' written confirmation of a cure or waiver, is asked only after the payment record has gone against the condition.

<!-- build:begin glance -->
- **Condition:** The party has paid its lenders as agreed, and what it already owes is all known to the lender.
- **Assessment area:** Cash flow and debt. **Asked of:** borrower, repayment_source, guarantor. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Matters more when:**
  - OBS_LIFECYCLE_001 is `distressed`. A business in distress has usually already missed a payment or asked for a waiver.
  - OBS_INVESTOR_ROLE_002 is yes. Other financing is in place, so the new loan has to fit beside it.
- **Looked at again when a new source arrives:**
  - Debt schedule. A new debt schedule shows the debt at a new date.
  - Audited financial statements. New accounts can show borrowings, charges or a breach that were not there before.
- **Leads to:**
  - [Covenants](CAS_COVENANT_DESIGN_001.md), when OBS_DEBT_001 is yes. The new covenants have to fit beside the existing ones.
  - [Other lenders](CAS_OTHER_LENDERS_001.md), when OBS_DEBT_001 is yes. A lender with covenants can call its loan before this lender can act.
- **Checks:** 2 questions, 3 tests, 1 mitigation check. Conditional: 3 of 6.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_DEBT_001 | question | yes/no |  | Does the party owe money to banks, other lenders, lessors or its shareholders? |
| OBS_DEBT_002 | question | number | OBS_DEBT_001 is yes | What is the total debt outstanding, including leases and shareholder loans? |
| OBS_DEBT_008 | test | yes/no | OBS_DEBT_001 is yes | In the last three years, has the party missed a payment, breached a covenant, asked a lender for a waiver or ... |
| OBS_DEBT_007 | test | yes/no |  | Do the audited accounts, the security registry or a credit report show borrowings, leases or charges that the ... |
| OBS_DEBT_009 | test | yes/no |  | Has the party guaranteed the debt of someone else, or given security for it, for amounts that together come ... |
| OBS_DEBT_MIT_001 | mitigation check | yes/no | OBS_DEBT_008 goes against its assumption | Have the lenders concerned confirmed in writing that the missed payment or breach is cured or waived? |
<!-- build:end -->

Where the party already borrows, the new terms have to fit beside the old: the existing covenants are read under [Covenants](CAS_COVENANT_DESIGN_001.md), and what another lender could do before this one can act under [Other lenders](CAS_OTHER_LENDERS_001.md). Whether cash flow carries all the debt, and a guarantee if it were called, is tested under [Cash flow against debt service](CAS_DEBT_SERVICE_001.md). Short-term debt that finances long-term needs, and sums the party could have to pay back if it misses a condition of an incentive, belong to [Liquidity](CAS_LIQUIDITY_001.md).

## Limits and open questions

- **What the searches cannot see.** A complete account holds at the date of the search. The registry shows only secured debt, and borrowing taken on since the accounts shows only in a credit report or the bank statements, so a clean search narrows the gap without closing it.
- **A guarantee is an exposure, not a failure.** A disclosed guarantee for others leaves both halves of the condition true, yet a large one gives the topic an adverse finding, because nothing here settles whether the party could pay it. Whether it should stay here or move to debt service is undecided.
- **Indicative thresholds.** Three years for the payment record and about a tenth of the party's own debt for guarantees are guides. An institution can set its own.
- **Two conditions in one.** A record of payment and a complete account of debt are joined in one condition. Whether to split them is for the whole framework to decide.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic applies once OBS_SECTOR_001 is `corporate` or `project`. OBS_DEBT_001, due at screening, calls for a `lends_to` relationship to each lender and opens OBS_DEBT_002 and OBS_DEBT_008. OBS_DEBT_008 and OBS_DEBT_007 are [tests](../reference/test.md), one for each half of the condition; OBS_DEBT_007 does not wait for OBS_DEBT_001 so that a "no" cannot close the topic. Its note defines "all known" as a finite set (borrowings, leases, shareholder loans and charges at the date of the search) and asks for the reconciliation of the `lends_to` relationships with OBS_DEBT_002 and the accounts that full [test coverage](../reference/test-coverage.md) needs (paper, section 5) and the searches a no needs. A no to OBS_DEBT_008 is reported only until the accounts or a lender bear it out (FRAMEWORK.md, section 8). OBS_DEBT_009 stays a test although a disclosed guarantee leaves the condition true: no test in this topic settles that exposure. OBS_DEBT_MIT_001 tests a remedy; the tool keeps the adverse finding on the topic and shows the [mitigation check](../reference/mitigation-measure.md) beside it. Since version 5.1.0 the note of OBS_DEBT_009 points to OBS_LIQ_010 for sums repayable if a condition such as an incentive is missed: a trial found such obligations unanswered, and they leave both halves of the condition true.

**History.** OBS_DEBT_009 now asks about an amount that matters and leaves out guarantees within the group that repayment relies on, after such a guarantee overstated an adverse finding in a trial (`bankability/CHANGES.md`, version 4.1.0). Version 5.0.0 gave the topic its statement type and basis, gave each test an `if_unknown`, wrote into the notes of OBS_DEBT_007 and OBS_DEBT_008 the set, the reconciliation and the searches a no needs, and into the note of OBS_DEBT_MIT_001 that a cure keeps the earlier answer. In the same version OBS_DEBT_010, short-term debt that finances fixed assets, losses or loans to others, moved with its ID to [CAS_LIQUIDITY_001](CAS_LIQUIDITY_001.md): it bears on paying what falls due without new borrowing, not on the payment record or on whether all debt is known (`bankability/CHANGES.md`, version 5.0.0).

**Open points.**

- Not built: a separate test that sets the recorded `lends_to` relationships against OBS_DEBT_002 and the accounts. OBS_DEBT_007 already asks whether the accounts show debt not mentioned; its note now asks for the reconciliation.
- Not built: OBS_DEBT_009 as a risk signal. The test that would settle it answers another topic (Cash flow against debt service), not this one, so here it stays a test. Moving it is left to the owner, since it is not asked of a guarantor and its new home would need a test of debt service with the guarantees called.
- The statement joins two statements, a record of payment and a complete account of debt. A split is for the whole framework to decide.
- OBS_DEBT_007 has no mitigation check. None is built: once debt is found it is known, and the finding of concealment should stand.
- To confirm: three years as the window of OBS_DEBT_008, and about a tenth as the guide of OBS_DEBT_009.
- To confirm: that OBS_DEBT_009 should give this topic an adverse finding, or move to the statement it tests.
- To confirm: the searches that the note of OBS_DEBT_007 asks for a no (accounts, security registry, credit bureau where one exists).

**Sources.** Methodology paper, section 5 (reconcile to reported debt), section 6 (a statement about a finite set needs full coverage), Annex A.1, rule 1 (type and basis), and Annex A.3 (searches). FRAMEWORK.md, section 8 (an admission stands on the speaker's word). `bankability/CHANGES.md`, versions 4.1.0 and 5.0.0.
