---
title: Terms
about: CAS_TERM_SHEET_001
---

# Terms

<!-- build:begin description -->
Each instalment should fall due after the cash to pay it has come in. The topic sets the tenor, grace period and instalments against a month-by-month cash flow, and asks whether the final payment depends on a refinancing or a sale. It also asks how settled the terms are, how they compare with similar loans in the sector and country, and whether the price fits the risk.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Assumption:** The loan's tenor and repayment schedule fit the cash flow that repays it.
- **Assessment area:** The facility. **Asked of:** facility. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, modelled.
- **Matters more when:**
  - OBS_LIFECYCLE_001 is `greenfield`. No cash comes in until the project is built and running, so the grace period and the first instalments carry the whole schedule.
  - OBS_CASHFLOW_BASIS_001 is `projected`. Terms fitted to a forecast fit only as well as the forecast holds.
- **Looked at again when a new source arrives:**
  - Term sheet. A new draft can change the amount, the tenor or the schedule.
  - Facility agreement. The signed agreement can differ from the term sheet that was approved.
  - Financial model. A new model moves the cash flow the terms were fitted to.
- **Leads to:**
  - [Projections and downside](CAS_PROJECTIONS_001.md), when OBS_TS_008 is yes. The cash flow and the value at maturity have to be strong enough for another lender to take the loan over.
- **Checks:** 4 questions, 3 tests, 1 mitigation check. Conditional: 7 of 8.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_TS_011 | question | choice |  | How far have the terms of the facility got on paper: proposed by one side, agreed in a term sheet or heads of ... |
| OBS_TS_002 | test | yes/no | OBS_TS_011 is answered | Does the term sheet state the amount, the currency, the tenor, the grace period, the repayment schedule, the ... |
| OBS_TS_007 | test | yes/no | OBS_TS_011 is answered | Set against a month-by-month cash flow, does any repayment fall due before the cash to pay it has come in ... |
| OBS_TS_012 | question | number | OBS_TS_007 goes against its assumption | In the cash flow used for OBS_TS_007, what is the lowest cash balance once the repayments that fall due are ... |
| OBS_TS_008 | test | yes/no | OBS_TS_011 is answered | Does repayment in full depend on a refinancing or a sale at maturity: a bullet, or a final instalment larger ... |
| OBS_TS_004 | question | yes/no | OBS_TS_011 is answered | Are the proposed tenor, grace period and repayment profile within what lenders have agreed for comparable ... |
| OBS_TS_010 | question | yes/no | OBS_TS_011 is answered | Does the price of the loan (margin and fees together) meet the return the lender requires for a credit of ... |
| OBS_TS_MIT_001 | mitigation check | yes/no | OBS_TS_008 goes against its assumption | Do the loan terms require the borrower to use surplus cash to prepay this loan (a cash sweep), so that the ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** OBS_TS_011 asks whether the terms are proposed, agreed or signed. Its tests and questions wait until it is answered, and so do [CAS_COVENANT_DESIGN_001](CAS_COVENANT_DESIGN_001.md) and [CAS_CONDITIONS_001](CAS_CONDITIONS_001.md). OBS_TS_002 asks whether every main term is written down; while one is open, the tests are answered on the terms as they stand, a range at its least favourable end, and again once it is fixed. The fit is tested by OBS_TS_007, timing against a monthly or quarterly cash flow, the lender's base case where there is one, and OBS_TS_008, reliance on a refinancing or a sale. A yes to OBS_TS_007 opens OBS_TS_012, the lowest cash balance in that cash flow once repayments are paid. A yes to OBS_TS_008 opens the cash sweep OBS_TS_MIT_001 and leads to [CAS_PROJECTIONS_001](CAS_PROJECTIONS_001.md); once the sweep holds, OBS_TS_008 is answered again with it in the base case. OBS_TS_004 (comparable loans) and OBS_TS_010 (price) are questions, with no assumption.

**In the paper's terms.** The framework holds a [resilience assumption](../reference/testable-statement.md) (`statement_type: resilience_assumption`): the cash flow that repays the loan lies in the future, so the fit holds under the lender's base case, not as a fact. The basis is modelled (`basis: modelled`): OBS_TS_007, which sets the schedule against a projected monthly cash flow, decides the topic most directly. OBS_TS_002 rests on what is observed on paper, and so does the bullet in OBS_TS_008. The lender's repayment is at stake. OBS_TS_011 is [discovery](../reference/discovery.md), and OBS_TS_012, OBS_TS_004 and OBS_TS_010 are questions. OBS_TS_002, OBS_TS_007 and OBS_TS_008 are [tests](../reference/test.md). OBS_TS_002 was read as a [risk signal](../reference/risk-signal.md), but it stays a test: no further test can show that a term not yet fixed will fit, and re-running OBS_TS_007 and OBS_TS_008, which are asked anyway, would add nothing. OBS_TS_MIT_001 is a [mitigation check](../reference/mitigation-measure.md), a remedy that shrinks the final payment. OBS_TS_010 concerns another objective, the lender's own return.

**What its tests can and cannot establish.** OBS_TS_007 speaks of every instalment over the tenor, but its note asks for the fine cash flow over the grace period, the ramp-up and one full season only. Its answer, like the yearly comparison in OBS_TS_008, holds under the base case's assumptions and is a result, not an observation (paper, section 6); no shock is applied here, and the downside is tested in [CAS_PROJECTIONS_001](CAS_PROJECTIONS_001.md). OBS_TS_012 now gives the lowest cash balance, and so how short the cash is, when OBS_TS_007 goes the wrong way; a favourable answer still hides how close the nearest month comes (paper, section 5). Answers on proposed or open terms hold only for those terms.

**History.** OBS_TS_007 and OBS_TS_008 replaced a check on terms "appropriate for the risk profile" (CHANGES.md, version 4.0.1). OBS_TS_011 replaced a yes/no check on an agreed term sheet, whose honest no at screening left 24 checks unasked (CHANGES.md, version 4.2.1). The rebuild gave the topic its statement type and basis, added OBS_TS_012 for the lowest cash balance behind a yes to OBS_TS_007, gave the tests a meaning for unknown and a record of the case used, and said in OBS_TS_MIT_001 what follows once the sweep holds (CHANGES.md, version 5.0.0).

**Open points.**

- Our reading: the wait for OBS_TS_011 is for a minimum input, written terms, not merely for another check (paper, Annex A.4).
- Not built: OBS_TS_004 as a risk signal with OBS_TS_007 and OBS_TS_008 in `follow_up_test_ids`. Those tests are asked anyway, a risk signal names one test that it opens, and a no to OBS_TS_004 does not contradict the statement, so it stays a question.
- Not built: moving OBS_TS_010 to a topic on the lender's return. A move is decided for the whole framework.
- To confirm: the statement as a resilience assumption with a modelled basis, rather than a necessary condition on the terms.
- To confirm: OBS_TS_002 as a test, so that a main term left open gives the topic an adverse finding, rather than a risk signal.
- To confirm: OBS_TS_012, the lowest cash balance read from the case used for OBS_TS_007, carried forward month by month, a shortfall given as a negative figure, counting only reserves already funded in that case.

**Sources.**

- Paper, section 4, section 5, section 6, Annex A.1, rules 1, 3, 5, 6 and 7, Annex A.4.
- CHANGES.md, versions 4.0.1, 4.2.1 and 5.0.0.
