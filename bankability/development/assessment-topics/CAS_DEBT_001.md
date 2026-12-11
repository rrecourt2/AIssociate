---
title: Existing debt
about: CAS_DEBT_001
---

# Existing debt

<!-- build:begin description -->
A new loan has to sit beside everything the company already owes. The topic gathers all borrowing, leases and shareholder loans included, and compares what the company has disclosed with its audited accounts, the security registry and a credit report. It looks for guarantees given for others, and asks whether any payment has been missed, a covenant breached or a loan rescheduled, and whether that has been cured.
<!-- build:end -->

## How the framework examines it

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

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** The topic applies once OBS_SECTOR_001 says the credit is corporate or a project. OBS_DEBT_001, due at screening, asks whether the party owes anything. A yes calls for a `lends_to` relationship to each lender and opens the total (OBS_DEBT_002) and the record of payment (OBS_DEBT_008). A breach asks for the lenders' written cure or waiver (OBS_DEBT_MIT_001), which keeps the earlier answer beside it. Two tests are asked in any case: borrowing the party did not mention (OBS_DEBT_007), which does not wait for OBS_DEBT_001 so that the topic cannot close on one answer, and, except of a guarantor, guarantees for others (OBS_DEBT_009). Each test says in `if_unknown` what not knowing means.

**In the paper's terms.** The framework holds it as a [necessary condition](../reference/testable-statement.md), observed. The lender's repayment is at stake. OBS_DEBT_001 and OBS_DEBT_002 are questions ([discovery](../reference/discovery.md)). OBS_DEBT_008 and OBS_DEBT_007 are [tests](../reference/test.md), one for each half of the statement. OBS_DEBT_009 stays a test: a disclosed guarantee leaves both halves true, but no test in this topic settles that exposure against this topic. Whether the party could pay a guarantee that is called belongs to debt service. OBS_DEBT_MIT_001 tests a remedy. A cure does not undo the past breach, and the tool keeps the adverse finding on the topic while it shows the [mitigation check](../reference/mitigation-measure.md).

**What its tests can and cannot establish.** "All known" is a statement about a finite set, the party's borrowings, leases, shareholder loans and charges at the date of the search. The note of OBS_DEBT_007 asks for the loans recorded as `lends_to` relationships to be set against OBS_DEBT_002 and the accounts, and names the searches a no needs: the accounts, the security registry and a credit bureau where one exists. Full [test coverage](../reference/test-coverage.md) needs that reconciliation (paper, section 5). Outside the party's own figures, debt taken on after the date of the accounts shows only in the registry, a credit report or the bank statements, and the registry shows only secured debt. A no to OBS_DEBT_008 is reported only until the accounts or a lender bear it out (FRAMEWORK.md, section 8); its note says what to read. A yes to OBS_DEBT_009 gives the topic an adverse finding although it shows an exposure rather than a failure of the statement. Since version 5.1.0 its note points to Liquidity (OBS_LIQ_010) for what the party could have to pay back if it misses a condition, such as an incentive. A trial found such obligations in the accounts with no check to answer; they were not put here, because they leave both halves of the statement true.

**History.** OBS_DEBT_009 now asks about an amount that matters and leaves out guarantees within the group that repayment relies on, after such a guarantee overstated an adverse finding in a trial (CHANGES.md, version 4.1.0). The rebuild gave the topic its statement type and basis, gave each test an `if_unknown`, and wrote into the notes of OBS_DEBT_007 and OBS_DEBT_008 the set, the reconciliation and the searches that a no needs, and wrote into the note of OBS_DEBT_MIT_001 that a cure is a remedy that keeps the earlier answer (CHANGES.md, version 5.0.0). OBS_DEBT_010, short-term debt that finances fixed assets, losses or loans to others, moved with its ID to [CAS_LIQUIDITY_001](CAS_LIQUIDITY_001.md): it says nothing of the payment record or of whether all debt is known, and bears on paying what falls due without new borrowing (CHANGES.md, version 5.0.0).

**Open points.**

- Not built: a separate test that sets the recorded `lends_to` relationships against OBS_DEBT_002 and the accounts. OBS_DEBT_007 already asks whether the accounts show debt not mentioned; its note now asks for the reconciliation.
- Not built: OBS_DEBT_009 as a risk signal. The test that would settle it answers another topic (Cash flow against debt service), not this one, so here it stays a test. Moving it is left to the owner, since it is not asked of a guarantor and its new home would need a test of debt service with the guarantees called.
- The statement joins two statements, a record of payment and a complete account of debt. A split is for the whole framework to decide.
- OBS_DEBT_007 has no mitigation check. None is built: once debt is found it is known, and the finding of concealment should stand.
- To confirm: three years as the window of OBS_DEBT_008, and about a tenth as the guide of OBS_DEBT_009.
- To confirm: that OBS_DEBT_009 should give this topic an adverse finding, or move to the statement it tests.
- To confirm: the searches that the note of OBS_DEBT_007 asks for a no (accounts, security registry, credit bureau where one exists).

**Sources.**

- Paper, section 5 (reconcile to reported debt), Annex A.3 (searches).
- FRAMEWORK.md, section 8 (an admission stands on the speaker's word).
- Paper, section 6 (a statement about a finite set needs full coverage), Annex A.1, rule 1 (type and basis).
- CHANGES.md, versions 4.1.0 and 5.0.0.

