---
title: Covenants
about: CAS_COVENANT_DESIGN_001
---

# Covenants

## What it is

The lender relies on its covenants to warn it before cash runs short, to let it stop drawings and call the loan, and to keep cash and assets inside the borrower until then. A covenant that is first breached only once cash has fallen short, a breach that gives no right to act, or a gap that lets cash leave for the owners would show this wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The covenants warn the lender while there is still time to act, give it the right to act, and keep cash and assets from leaving the borrower before it does.
- **Pillar:** The facility. **Asked of:** facility. **Ideally by:** Due diligence.
- **Applies only when:** OBS_TS_011 is answered.
- **Checks:** 1 question, 10 tests. With a condition of their own: 0 of 11.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_COV_001 | question | choice |  | Which financial covenants does the facility carry? |
| OBS_COV_004 | test | choice |  | As results fall from the lender's base case towards the point where cash flow no longer covers debt service, ... |
| OBS_COV_006 | test | yes/no |  | Are the financial covenants tested on the accounts of every party that repayment relies on (consolidated ... |
| OBS_COV_002 | test | yes/no |  | Do the terms of the facility oblige the borrower to deliver audited annual accounts, interim accounts and a ... |
| OBS_COV_003 | test | yes/no |  | Do the terms of the facility forbid the borrower to give security to anyone else (a negative pledge) and ... |
| OBS_COV_007 | test | yes/no |  | Do the terms of the facility make dividends and other payments to the owners, sales of assets, and loans or ... |
| OBS_COV_005 | test | yes/no |  | Does a breach of a financial covenant give the lender the right to stop further drawings and to demand ... |
| OBS_COV_009 | test | yes/no |  | Can the owners cure a breach of a financial covenant with new money without a limit on how often, or in test ... |
| OBS_COV_010 | test | yes/no |  | Do the terms of the facility give the lender the right to demand repayment if control of the borrower passes ... |
| OBS_COV_011 | test | yes/no |  | Does a default under another loan of the borrower, or of a party that repayment relies on, give the lender ... |
| OBS_COV_008 | test | yes/no |  | Does the compliance certificate for the latest test date show every financial covenant within its limit? |
<!-- build:end -->

## What we know

**How it is tested today.** The indicator is asked of the facility once OBS_TS_011 has an answer. No check has a condition, and there is no mitigant. OBS_COV_004 runs the lender's downside case against the financial covenants: any answer but before_cash_falls_short goes against the claim, so a facility without one is caught. A no to OBS_COV_003 leads to [CAS_OTHER_LENDERS_001](../claims/CAS_OTHER_LENDERS_001.md), and a no to OBS_COV_007 to [CAS_RELATED_PARTY_001](../claims/CAS_RELATED_PARTY_001.md).

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), on both bases: OBS_COV_004 is modelled, the other tests read the terms. At stake is the lender's repayment and recovery. OBS_COV_001 is [discovery](../concepts/discovery.md). OBS_COV_004, OBS_COV_002, OBS_COV_005, OBS_COV_007 and OBS_COV_011 are [claim tests](../concepts/claim-test.md). Five are [risk signals](../concepts/risk-signal.md): the borrower's own accounts may still move with those that earn the cash (OBS_COV_006); a cure is visible (OBS_COV_009); another creditor's security changes the ranking, not what leaves the borrower (OBS_COV_003); a change of control is not a warning the claim names (OBS_COV_010); a breach at the latest test date (OBS_COV_008) is the covenant warning, and a reason to look at the cash-flow claims. Today an adverse answer to any of them challenges the claim.

**What its tests can and cannot establish.** OBS_COV_004 holds only under the lender's downside case. Its note asks for the room to each level and the test periods between the first breach and the shortfall, which the choice does not carry (paper, section 6). A right to act does not show that acting would recover the loan.

**History.** OBS_COV_010 came with the two reviews, and answers to OBS_COV_001 and OBS_COV_004 recorded under version 3 are given again (CHANGES.md, version 4.0.1). OBS_COV_011 asks once, of the facility, what was asked before of each other lender (CHANGES.md, version 4.2.0).

## Assumptions and open points

- Proposal: record the headroom and the number of test periods under OBS_COV_004 as numbers beside the choice.
- Our reading: in the paper's terms a covenant is a [mitigant](../concepts/mitigant.md) for other claims (paper, section 4). Here it carries a claim of its own.
- In a group, OBS_COV_007 reaches the borrower only, while the note of OBS_COV_003 extends its limits to the group's members.
- To confirm: whether to widen the claim so that OBS_COV_003 and OBS_COV_010 go against it.

## Sources

- Paper, section 4 (mitigants), section 6 (claim test).
- CHANGES.md, versions 4.0.1 and 4.2.0.
