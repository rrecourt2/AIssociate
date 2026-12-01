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

**How it is tested today.** The indicator is asked of the facility once OBS_TS_011 has an answer. OBS_COV_001 opens it: which financial covenants. OBS_COV_004 is the central test. The lender's downside case is run with the covenants' own definitions, and any answer other than before_cash_falls_short goes against the claim, no_financial_covenant included, which is how a facility without covenants is caught. OBS_COV_006 and OBS_COV_002 ask whether the covenants are measured where the cash is earned and whether the lender gets the figures. The right to act is tested by OBS_COV_005, OBS_COV_010 and OBS_COV_011, and weakened cures by OBS_COV_009. OBS_COV_003 and OBS_COV_007 test the hold on cash and assets, and a no to either leads to [CAS_OTHER_LENDERS_001](../claims/CAS_OTHER_LENDERS_001.md) or [CAS_RELATED_PARTY_001](../claims/CAS_RELATED_PARTY_001.md). OBS_COV_008, due by monitoring, reads the latest compliance certificate. No check has a condition, and there is no mitigant.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), on both bases: OBS_COV_004 is modelled, the other tests are observed in the terms. At stake is the lender's repayment and recovery, through its power to act early. OBS_COV_001 is [discovery](../concepts/discovery.md). OBS_COV_004, OBS_COV_002, OBS_COV_005, OBS_COV_003, OBS_COV_007, OBS_COV_010 and OBS_COV_011 are [claim tests](../concepts/claim-test.md). OBS_COV_006 is a [risk signal](../concepts/risk-signal.md): covenants on the borrower's own accounts may still move with those that earn the cash. OBS_COV_009 is one too, since a cure is visible to the lender. OBS_COV_008 does not test this claim: a breach at the latest test date shows a covenant warning, as the claim says it should. Today an adverse answer to any of the three marks the claim challenged.

**What its tests can and cannot establish.** OBS_COV_004 holds only under the lender's downside case and the covenants' definitions, and says nothing of a fall of another shape. Its note asks for the room between each level and the base case and the number of test periods between the first breach and the shortfall, which the choice answer does not carry (paper, section 6). OBS_COV_007 needs all three kinds of outflow covered, and OBS_COV_006 every party that repayment relies on. Terms read in a term sheet can change in the signed agreement, which makes the tool look at the claim again. A right to act does not show that acting would recover the loan.

**History.** OBS_COV_011 asks once, of the facility, what was asked before of each other lender in turn (CHANGES.md, version 4.2.0). OBS_COV_010, the right to leave when control changes, came with the two reviews, among the checks on owners. The options of OBS_COV_001 and OBS_COV_004 changed, so answers recorded under version 3 have to be given again (CHANGES.md, version 4.0.1). The gate on terms is described on [CAS_CONDITIONS_001](../claims/CAS_CONDITIONS_001.md) (CHANGES.md, versions 4.2.0 and 4.2.1).

## Assumptions and open points

- Proposal: move OBS_COV_008 to a claim on the borrower's own results, or let a breach reopen the cash-flow claims, since a breach shows this claim holding.
- Proposal: record the headroom and the number of test periods under OBS_COV_004 as numbers beside the choice.
- In the paper's terms covenants limit damage for other claims ([mitigant](../concepts/mitigant.md); paper, section 4). Here they carry a claim of their own. Which reading the list should follow is open.
- The claim does not say whose cash it means. OBS_COV_007 asks of the borrower only, and its note does not extend it to the group, as the note of OBS_COV_003 does.
- To confirm: that a cross-acceleration clause counts as a no under OBS_COV_011, as its note says.

## Sources

- Paper, section 4 (mitigants), section 6 ("What a test can establish").
- CHANGES.md, versions 4.0.1, 4.2.0 and 4.2.1.

