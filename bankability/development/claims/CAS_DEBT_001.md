---
title: Existing debt
about: CAS_DEBT_001
---

# Existing debt

## What it is

The lender relies on the party having paid its lenders as agreed, and on knowing everything the party already owes. A missed payment, a breach, a waiver or a rescheduling in recent years, or borrowing that the party did not mention, would show it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The party has paid its lenders as agreed, and what it already owes is all known to the lender.
- **Pillar:** Cash flow and debt. **Asked of:** borrower, repayment_source, guarantor. **Ideally by:** Due diligence.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Checks:** 2 questions, 4 tests, 1 mitigant. With a condition of their own: 4 of 7.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_DEBT_001 | question | yes/no |  | Does the party owe money to banks, other lenders, lessors or its shareholders? |
| OBS_DEBT_002 | question | number | OBS_DEBT_001 is yes | What is the total debt outstanding, including leases and shareholder loans? |
| OBS_DEBT_008 | test | yes/no | OBS_DEBT_001 is yes | In the last three years, has the party missed a payment, breached a covenant, asked a lender for a waiver or ... |
| OBS_DEBT_007 | test | yes/no |  | Do the audited accounts, the security registry or a credit report show borrowings, leases or charges that the ... |
| OBS_DEBT_009 | test | yes/no |  | Has the party guaranteed the debt of someone else, or given security for it, for amounts that together come ... |
| OBS_DEBT_010 | test | yes/no | OBS_DEBT_001 is yes | Is the party's debt that falls due within twelve months larger than its stock and trade receivables together, ... |
| OBS_DEBT_MIT_001 | mitigant | yes/no | OBS_DEBT_008 goes against its assumption | Have the lenders concerned confirmed in writing that the missed payment or breach is cured or waived? |
<!-- build:end -->

## What we know

**How it is tested today.** The indicator applies once OBS_SECTOR_001 says the credit is corporate or a project. OBS_DEBT_001, due at screening, asks whether the party owes anything. A yes calls for a `lends_to` link to each lender and opens the total (OBS_DEBT_002), the record of payment (OBS_DEBT_008) and short-term debt against stock and receivables (OBS_DEBT_010). A breach asks for the lenders' written cure or waiver (OBS_DEBT_MIT_001). Two tests are asked in any case: borrowing the party did not mention (OBS_DEBT_007), which does not wait for OBS_DEBT_001 so that the topic cannot close on one answer, and, except of a guarantor, guarantees for others (OBS_DEBT_009).

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed. The lender's repayment is at stake. OBS_DEBT_001 and OBS_DEBT_002 are [discovery](../concepts/discovery.md). OBS_DEBT_008 and OBS_DEBT_007 are [claim tests](../concepts/claim-test.md), one for each half of the claim. OBS_DEBT_009 and OBS_DEBT_010 are [risk signals](../concepts/risk-signal.md): a disclosed guarantee, or short-term debt that paid for a building, leaves both halves true. Today their yes marks the claim challenged. OBS_DEBT_MIT_001 tests a remedy. A cure does not undo the past breach, and the tool keeps the claim challenged while it shows the [mitigant](../concepts/mitigant.md).

**What its tests can and cannot establish.** "All known" is a claim about a finite set, the party's debts. Full [coverage](../concepts/coverage.md) needs the debts recorded as links reconciled to the debt in the accounts (paper, section 5). A search under OBS_DEBT_007 that finds nothing counts only with what was searched, where and when (paper, Annex A.3). A no to OBS_DEBT_008 is the party's own word until the accounts or a lender bear it out (FRAMEWORK.md, section 8).

**History.** OBS_DEBT_009 now asks about an amount that matters and leaves out guarantees within the group that repayment relies on, after such a guarantee overstated a challenge in a trial (CHANGES.md, version 4.1.0).

## Assumptions and open points

- Proposal: a test that sets the recorded `lends_to` links against the total in OBS_DEBT_002 and the accounts, as the coverage test of "all known".
- Proposal: treat OBS_DEBT_009 and OBS_DEBT_010 as risk signals that do not mark the claim challenged.
- OBS_DEBT_007 has no mitigant.
- To confirm: three years as the window of OBS_DEBT_008, and about a tenth as the guide of OBS_DEBT_009.

## Sources

- Paper, section 5 (reconcile to reported debt), Annex A.3 (searches).
- FRAMEWORK.md, section 8 (an admission stands on the speaker's word).
- CHANGES.md, version 4.1.0.

