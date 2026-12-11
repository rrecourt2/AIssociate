---
title: Covenants
about: CAS_COVENANT_DESIGN_001
---

# Covenants

<!-- build:begin description -->
Covenants give early warning and the right to act on it. What counts is how far results can fall before a financial covenant is breached, and how long that leaves before debt service is missed. It also matters whose accounts are tested, whether a breach, a change of control or a default elsewhere lets the lender call the loan, and whether dividends, new debt and related-party dealings need consent.
<!-- build:end -->

## Where the level should sit

Financial covenants come in two families. Those built on cash flow, such as debt service cover or interest cover, move as soon as trading weakens. Those built on the balance sheet, such as leverage, net worth or a loan-to-value ratio, often move later, sometimes for reasons unrelated to the ability to pay.

A covenant is useful only if it is breached at the right moment. Set too close to the business plan, it is breached in an ordinary year, waived, and soon means nothing. Set too far from it, it is breached only once the borrower has stopped paying, and tells the lender what it already knows. The level belongs between the two, and the way to find out where it sits is to run the lender's downside case with the covenant's own definitions and see when the first breach comes.

Take a packaging manufacturer whose base case gives cash flow available for debt service of 10 million a year against debt service of 6 million, a cover of about 1.67. A covenant at 1.20 is breached once cash flow falls to 7.2 million, 28% below the base case. Cash flow no longer covers debt service at 6 million, 40% below. The gap between those two falls is the lender's warning. Whether it amounts to months or weeks depends on how fast results decline, and on two delays written into the agreement: a compliance certificate due 45 days after the quarter and a 30-day cure period together take two and a half months off it.

## What turns a breach into a right to act

The ratio is only half the covenant package. It must be measured on the accounts of the company that earns the cash: a test on a holding company's own accounts says little about the subsidiary that pays, and the reverse. The borrower must be obliged to deliver audited accounts, interim accounts and a compliance certificate with the calculations, each by a stated date. And a breach must give the lender the right to stop further drawings and demand repayment. A breach that only blocks dividends, or obliges the borrower to present a plan, does not.

Several clauses weaken that right. An equity cure that the owners may use without limit, or in consecutive periods, can keep a breach from ever becoming a default, especially where the new money is counted as cash flow rather than applied to repay debt. A cross-default clause lets the lender act when another lender can; a cross-acceleration clause only once another lender already has, which leaves it one step behind. A change of control clause should catch a sale of shares higher up the chain of ownership, and give a right to repayment rather than a duty to inform.

## Keeping value inside the borrower

The other half of the package stops cash and assets leaving before the lender can act. A negative pledge and a limit on new debt keep other creditors from ranking ahead, and every exception for permitted security or permitted debt needs a cap, or it undoes the rule. Dividends, repayments of shareholder loans, fees to the owners, sales of assets, and loans or guarantees to related parties should need the lender's consent or meet a stated test. In a group, they are worth most when they bind the members that hold the cash.

Once the loan is running, a breach is the warning the covenants were designed to give. What matters is whether it came while the borrower's own cash flow still paid its debt service, or only after.

## How the framework examines it

The topic holds a condition, and ten of its fourteen checks are tests, each able to contradict it on its own. One runs the lender's downside case against the covenant levels, and a facility with no financial covenant fails it. When the first breach comes before cash falls short, two questions record the margin: the fall in cash flow before the breach, and the months from breach to shortfall. The other tests read the terms. During monitoring, a breach in the latest compliance certificate is a risk signal, and opens a test of whether cash flow still covered debt service at that date. The downside run rests on the lender's model. There is no mitigation check.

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

Where nothing stops another creditor from taking security or lending ahead, [Other lenders](CAS_OTHER_LENDERS_001.md) examines what that costs. Where money can reach related parties without the lender's consent, [Related parties](CAS_RELATED_PARTY_001.md) takes it up. A breach that came only after cash flow fell short leads to [Cash flow against debt service](CAS_DEBT_SERVICE_001.md). The schedule the covenants protect is examined under [Terms](CAS_TERM_SHEET_001.md), and the topic waits, as that one does, until the terms are on paper.

## Limits and open questions

- **The downside case decides the timing.** Whether a covenant warns in time is read from the lender's own downside case, and holds only under its assumptions.
- **No guide to how much warning is enough.** The fall before the first breach and the months before the shortfall are recorded, with the delays for reporting and cure taken off, but no figure is set for either. The lender judges whether the time is long enough.
- **A right is not a recovery.** The tests show that the lender can act. They do not show that acting would get the loan repaid.
- **The test of a breach comes after the event.** Whether a breach warned in time is read from the borrower's own figures once it has happened.
- **Groups.** The limit on payments to owners and related parties reaches the borrower only, while the limits on security and new debt are read as reaching the group's members too.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic applies once OBS_TS_011 has an answer. OBS_COV_001 is [discovery](../reference/discovery.md); an answer of none is caught by OBS_COV_004, whose every option but `before_cash_falls_short` goes against the condition. Only that answer opens OBS_COV_013 and OBS_COV_014, which record the margin of OBS_COV_004 on its run. The condition is observed, as most tests read the terms; OBS_COV_004 and its two margins are modelled on the lender's downside case. OBS_COV_008 is a [risk signal](../reference/risk-signal.md) tested by OBS_COV_012, its observed counterpart: a breach is the warning the condition expects, and does not by itself show that it came too late. An earlier reading took four more checks as risk signals. They stay [tests](../reference/test.md) because no test in this topic could show the exposure harmless: covenants on the wrong accounts may not warn at all (OBS_COV_006), cures without limit can keep a breach from ever giving the right to act (OBS_COV_009), security or debt for another creditor is a topic of its own, [CAS_OTHER_LENDERS_001](CAS_OTHER_LENDERS_001.md) (OBS_COV_003), and nothing here could show a change of control to be harmless (OBS_COV_010).

**History.** OBS_COV_010 came with the two reviews, and answers to OBS_COV_001 and OBS_COV_004 recorded under version 3 are given again (`bankability/CHANGES.md`, version 4.0.1). OBS_COV_011 asks once, of the facility, what was asked before of each other lender (version 4.2.0). Version 5.0.0 gave the topic its statement type and basis, added OBS_COV_013 and OBS_COV_014, made OBS_COV_008 a risk signal with the new test OBS_COV_012, and gave every test of the terms its meaning of unknown.

**Open points.**

- Our reading: in the paper's terms a covenant is a [mitigation measure](../reference/mitigation-measure.md) for other topics (paper, section 4). Here it carries a topic of its own.
- In a group, OBS_COV_007 reaches the borrower only, while the note of OBS_COV_003 extends its limits to the group's members. Not changed: extending OBS_COV_007 would change what a yes means for earlier answers.
- Not built: widening the condition so that OBS_COV_003 and OBS_COV_010 go against it more plainly. The condition is not reworded to fit a check; whether they belong here is left for the review of the whole framework.
- To confirm: that the topic is a necessary condition rather than a resilience assumption, given that its "in time" limb is tested by a model.
- To confirm: OBS_COV_012, the new test, and its rule that debt service met, wholly or in part, from the owners' new money, a reserve or new borrowing counts as not covered.
- To confirm: OBS_COV_008 as a risk signal, so that a breach no longer gives the topic an adverse finding until OBS_COV_012 is answered.
- To confirm: OBS_COV_013 and OBS_COV_014, measured on cash flow available for debt service and in months; no guide figure is set for either.
- To confirm: OBS_COV_006, OBS_COV_009, OBS_COV_003 and OBS_COV_010 kept as tests, though the earlier reading took them as risk signals.

**Sources.** Methodology paper, section 4 (mitigation measures), section 5 (statement types), section 6 (test) and Annex A.1 (rules 1, 3 and 6). `bankability/CHANGES.md`, versions 4.0.1, 4.2.0 and 5.0.0.
