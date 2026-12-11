---
title: Covenants
about: CAS_COVENANT_DESIGN_001
---

# Covenants

<!-- build:begin description -->
Covenants give early warning and the right to act on it. What counts is how far results can fall before a financial covenant is breached, and how long that leaves before debt service is missed. It also matters whose accounts are tested, whether a breach, a change of control or a default elsewhere lets the lender call the loan, and whether dividends, new debt and related-party dealings need consent.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Condition:** The covenants warn the lender while there is still time to act, give it the right to act, and keep cash and assets from leaving the borrower before it does.
- **Assessment area:** The facility. **Asked of:** facility. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Applies only when:** OBS_TS_011 is answered.
- **Matters more when:**
  - OBS_COLLATERAL_001 is `unsecured`. Without security the covenants are the lender's only hold on the borrower.
  - OBS_BORROWER_003 is yes. In a group, cash and assets can move to members that the covenants do not reach.
  - OBS_INVESTOR_ROLE_002 is yes. Other lenders have covenants of their own, and theirs may be breached first.
- **Looked at again when a new source arrives:**
  - Term sheet. A new draft can change the covenants or their levels.
  - Facility agreement. The signed agreement can differ from the term sheet, most often in definitions, exceptions and cure rights.
  - Financial model. New cases move the room between the covenant levels and the figures.
- **Leads to:**
  - [Other lenders](CAS_OTHER_LENDERS_001.md), when OBS_COV_003 is no. Nothing stops another lender from ranking ahead.
  - [Related parties](CAS_RELATED_PARTY_001.md), when OBS_COV_007 is no. Money can reach related parties without the lender knowing.
  - [Cash flow against debt service](CAS_DEBT_SERVICE_001.md), when OBS_COV_012 is no. The borrower's cash flow no longer covers its debt service.
- **Checks:** 3 questions, 10 tests, 1 risk signal. Conditional: 3 of 14.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_COV_001 | question | choice |  | Which financial covenants does the facility carry? |
| OBS_COV_004 | test | choice |  | As results fall from the lender's base case towards the point where cash flow no longer covers debt service, ... |
| OBS_COV_013 | question | number | OBS_COV_004 is `before_cash_falls_short` | In the lender's downside case, by what percentage does cash flow available for debt service have to fall ... |
| OBS_COV_014 | question | number | OBS_COV_004 is `before_cash_falls_short` | In the lender's downside case, how many months pass from the first test date at which a financial covenant is ... |
| OBS_COV_006 | test | yes/no |  | Are the financial covenants tested on the accounts of every party that repayment relies on (consolidated ... |
| OBS_COV_002 | test | yes/no |  | Do the terms of the facility oblige the borrower to deliver audited annual accounts, interim accounts and a ... |
| OBS_COV_003 | test | yes/no |  | Do the terms of the facility forbid the borrower to give security to anyone else (a negative pledge) and ... |
| OBS_COV_007 | test | yes/no |  | Do the terms of the facility make dividends and other payments to the owners, sales of assets, and loans or ... |
| OBS_COV_005 | test | yes/no |  | Does a breach of a financial covenant give the lender the right to stop further drawings and to demand ... |
| OBS_COV_009 | test | yes/no |  | Can the owners cure a breach of a financial covenant with new money without a limit on how often, or in test ... |
| OBS_COV_010 | test | yes/no |  | Do the terms of the facility give the lender the right to demand repayment if control of the borrower passes ... |
| OBS_COV_011 | test | yes/no |  | Does a default under another loan of the borrower, or of a party that repayment relies on, give the lender ... |
| OBS_COV_008 | risk signal | yes/no |  | Does the compliance certificate for the latest test date show every financial covenant within its limit? |
| OBS_COV_012 | test | yes/no | OBS_COV_008 goes against its assumption | At the first test date at which a financial covenant was breached, did the borrower's own cash flow over that ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** The topic is asked of the facility once OBS_TS_011 has an answer. OBS_COV_004 runs the lender's downside case against the financial covenants: any answer but before_cash_falls_short goes against the statement, so a facility without one is caught. Where it passes, OBS_COV_013 records how far cash flow can fall below the base case before the first breach, and OBS_COV_014 the months between that breach and the first payment that cash flow does not cover. The terms are read by eight yes/no tests (OBS_COV_006, OBS_COV_002, OBS_COV_003, OBS_COV_007, OBS_COV_005, OBS_COV_009, OBS_COV_010, OBS_COV_011). At monitoring, a breach in the latest compliance certificate (OBS_COV_008) is a risk signal: it opens OBS_COV_012, which asks whether cash flow still covered debt service at the first test date at which a covenant was breached. A no to OBS_COV_003 leads to [CAS_OTHER_LENDERS_001](CAS_OTHER_LENDERS_001.md), a no to OBS_COV_007 to [CAS_RELATED_PARTY_001](CAS_RELATED_PARTY_001.md), and a no to OBS_COV_012 to [CAS_DEBT_SERVICE_001](CAS_DEBT_SERVICE_001.md). There is no mitigation check.

**In the paper's terms.** A [necessary condition](../reference/testable-statement.md), observed: the lender approves the loan on these protections, and most tests read the terms. OBS_COV_004 and its two margins are modelled, on the lender's downside case. At stake is the lender's repayment and recovery. OBS_COV_001 is [discovery](../reference/discovery.md); OBS_COV_013 and OBS_COV_014 are questions that record the margin of OBS_COV_004. OBS_COV_004, OBS_COV_006, OBS_COV_002, OBS_COV_003, OBS_COV_007, OBS_COV_005, OBS_COV_009, OBS_COV_010, OBS_COV_011 and OBS_COV_012 are [tests](../reference/test.md). OBS_COV_008 is a [risk signal](../reference/risk-signal.md) tested by OBS_COV_012: a breach is the warning the statement expects, and does not by itself show that it came too late. The earlier reading took four more as risk signals; they stay tests because no test in this topic could show that the exposure leaves the statement intact. Covenants measured on the wrong accounts may not warn at all (OBS_COV_006). Cures without limit can keep the breach from ever giving the right to act (OBS_COV_009). Security or debt for another creditor takes assets ahead of the lender, and what that costs is a topic of its own, [CAS_OTHER_LENDERS_001](CAS_OTHER_LENDERS_001.md) (OBS_COV_003). Nothing here could show a change of control to be harmless (OBS_COV_010).

**What its tests can and cannot establish.** OBS_COV_004 and its margins hold only under the lender's downside case; OBS_COV_014 gives the months between the first breach and the shortfall, and its note what is left of them once the certificate's delivery and any cure period are taken off; whether that is long enough is for the lender to judge, since no guide figure is set. OBS_COV_012 shows after the event, on the borrower's own figures, whether a breach warned in time. A right to act does not show that acting would recover the loan.

**History.** OBS_COV_010 came with the two reviews, and answers to OBS_COV_001 and OBS_COV_004 recorded under version 3 are given again (CHANGES.md, version 4.0.1). OBS_COV_011 asks once, of the facility, what was asked before of each other lender (CHANGES.md, version 4.2.0). The rebuild gave the topic its statement type and basis, added the two margins of OBS_COV_004 (OBS_COV_013, OBS_COV_014), made OBS_COV_008 a risk signal with the new test OBS_COV_012, and gave every test of the terms its meaning of unknown (CHANGES.md, version 5.0.0).

**Open points.**

- Our reading: in the paper's terms a covenant is a [mitigation measure](../reference/mitigation-measure.md) for other topics (paper, section 4). Here it carries a topic of its own.
- In a group, OBS_COV_007 reaches the borrower only, while the note of OBS_COV_003 extends its limits to the group's members. Not changed: extending OBS_COV_007 would change what a yes means for earlier answers.
- Not built: widening the statement so that OBS_COV_003 and OBS_COV_010 go against it more plainly. The statement is not reworded to fit a check; whether they belong here is left for the review of the whole framework.
- To confirm: that the statement is a necessary condition rather than a resilience assumption, given that its "in time" limb is tested by a model.
- To confirm: OBS_COV_012, the new test, and its rule that debt service met, wholly or in part, from the owners' new money, a reserve or new borrowing counts as not covered.
- To confirm: OBS_COV_008 as a risk signal, so that a breach no longer gives the topic an adverse finding until OBS_COV_012 is answered.
- To confirm: OBS_COV_013 and OBS_COV_014, measured on cash flow available for debt service and in months; no guide figure is set for either.
- To confirm: OBS_COV_006, OBS_COV_009, OBS_COV_003 and OBS_COV_010 kept as tests, though the earlier reading took them as risk signals.

**Sources.**

- Paper, section 4 (mitigation measures), section 5 (statement types), section 6 (test), Annex A.1 (rules 1, 3 and 6).
- CHANGES.md, versions 4.0.1, 4.2.0 and 5.0.0.
