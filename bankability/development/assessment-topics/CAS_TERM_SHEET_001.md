---
title: Terms
about: CAS_TERM_SHEET_001
---

# Terms

<!-- build:begin description -->
Each instalment should fall due after the cash to pay it has come in. The topic sets the tenor, grace period and instalments against a month-by-month cash flow, and asks whether the final payment depends on a refinancing or a sale. It also asks how settled the terms are, how they compare with similar loans in the sector and country, and whether the price fits the risk.
<!-- build:end -->

## Fitting the schedule to the cash

A repayment schedule is a forecast written into a contract. The tenor fixes how long the business has to repay. The grace period, during which interest is usually paid but no principal, fixes when repayment starts. The profile fixes how the principal is spread: in equal instalments, rising over time, or shaped to the cash flow the business expects.

A schedule that fits the yearly figures can still fail in a particular month. A dairy, a sugar mill or a seed company earns most of its cash in a few months of the year, and an instalment that falls just before the season is paid from the year's thinnest balance. A new plant earns nothing until it is built and has run up to output, so a grace period that ends at completion leaves no room for a delay or a slow start. That is why the fit is read against a monthly or quarterly cash flow over the grace period, the ramp-up and one full season.

Where the monthly cash flow shows a gap, its depth says what kind of remedy is needed. A shortfall of a few weeks' sales can be closed by a reserve funded at drawdown, a longer grace period, or instalments moved to follow the season. A shortfall that runs to a large part of a year's cash flow says that the loan is too large or too short for the business.

## The final instalment

Some loans are not meant to be repaid from cash flow alone. A bullet, or a final instalment larger than the cash flow of its year, is repaid by a new lender or a buyer. That is a common structure, but it moves the risk: repayment depends on how the business and the credit market stand at maturity, and on whether the cash flow and the value of the business are strong enough for another lender to take the loan over. A working-capital line repaid in full from each trading cycle is not in this position. One that is only ever rolled over is.

A cash sweep, which obliges the borrower to use surplus cash to prepay, shrinks the final payment in the years the business does well. Its value lies in the definitions: what counts as surplus cash, and whether dividends are paid before the sweep or after it. It does nothing in a poor year.

## How far the terms have got, and what they cost

Terms move from one side's proposal to an agreed term sheet and then to a signed facility agreement, and they can change at each step. A term marked "to be agreed", or a range in place of a figure, means that the schedule tested may not be the one signed, and is read at its least favourable end until it is fixed. Two further questions are the lender's own. Terms more generous than lenders have agreed for comparable borrowers in the same sector and country need a reason that belongs to this deal. A margin and fees below the return the lender requires for the risk, tenor and rank mean that it carries the risk for less than it costs.

In the Cedar Foods example, the request gives the amount, EUR 12 million, and the tenor, seven years, and no other term. The new line is planned to start in the third quarter of 2027, and in the dry months from January to March the plant receives about a third less milk. A grace period would have to run beyond start-up and the ramp-up after it, and an instalment set in the first quarter would be paid from the leanest months of the year.

## How the framework examines it

The topic holds an assumption: that the tenor and schedule fit the cash flow that repays the loan, which lies in the future and is read from a model. It has no risk signal. Once the terms are on paper, three tests are asked: whether every main term is fixed, whether any instalment falls due before its cash has come in, and whether repayment in full depends on a refinancing or a sale. An adverse answer on timing opens a question on the lowest cash balance. Reliance on a refinancing opens a mitigation check on a cash sweep. Two questions, on comparable loans and on price, rest on the lender's judgment and cannot count against the assumption. The timing test rests on the lender's base case.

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

Whether the business still pays when revenue, margin and timing turn against it is tested under [Projections and downside](CAS_PROJECTIONS_001.md), which also takes over a loan that relies on a refinancing. The protections written into the same terms are examined under [Covenants](CAS_COVENANT_DESIGN_001.md), and what must be in place before drawdown under [Conditions and follow-up](CAS_CONDITIONS_001.md). Both wait, as this topic does, until the terms are on paper.

## Limits and open questions

- **A base case, not a stress.** The timing test and the comparison of the final instalment with its year hold under the assumptions of the base case. No shock is applied here.
- **The nearest month stays hidden.** The lowest cash balance is recorded only when an instalment falls due too early. A favourable answer does not show how close the thinnest month comes.
- **The fine cash flow is short.** The timing test speaks of every instalment, but the monthly reading covers the grace period, the ramp-up and one full season. Later years are read from the yearly figures.
- **Terms still moving.** Answers on proposed or open terms hold only for those terms, and are given again once they are fixed.
- **No guide for comparables or price.** What counts as a comparable loan and what return is required are left to the institution.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** OBS_TS_011 is [discovery](../reference/discovery.md): it has no answer for "none yet", and while it is open every other check waits, as do [CAS_COVENANT_DESIGN_001](CAS_COVENANT_DESIGN_001.md) and [CAS_CONDITIONS_001](CAS_CONDITIONS_001.md). While OBS_TS_002 is no, OBS_TS_007 and OBS_TS_008 are answered on the terms as they stand, a range at its least favourable end, and again once the term is fixed. OBS_TS_002 was once read as a [risk signal](../reference/risk-signal.md), but stays a [test](../reference/test.md): no further test can show that a term not yet fixed will fit, and OBS_TS_007 and OBS_TS_008 are asked anyway. The basis is modelled because OBS_TS_007, read from a projection, decides the topic most directly; OBS_TS_002 and the bullet in OBS_TS_008 are read off the paper. Once OBS_TS_MIT_001 holds, OBS_TS_008 is answered again on a new date with the sweep in the base case, and the earlier answer is kept. OBS_TS_010 concerns another objective, the lender's own return (paper, sections 5 and 6).

**History.** OBS_TS_007 and OBS_TS_008 replaced a check on terms "appropriate for the risk profile" (`bankability/CHANGES.md`, version 4.0.1). OBS_TS_011 replaced a yes/no check on an agreed term sheet, whose honest no at screening left 24 checks unasked (version 4.2.1). Version 5.0.0 gave the topic its statement type and basis, added OBS_TS_012, gave the tests a meaning for unknown and a record of the case used, and said in OBS_TS_MIT_001 what follows once the sweep holds.

**Open points.**

- Our reading: the wait for OBS_TS_011 is for a minimum input, written terms, not merely for another check (paper, Annex A.4).
- Not built: OBS_TS_004 as a risk signal with OBS_TS_007 and OBS_TS_008 in `follow_up_test_ids`. Those tests are asked anyway, a risk signal names one test that it opens, and a no to OBS_TS_004 does not contradict the assumption, so it stays a question.
- Not built: moving OBS_TS_010 to a topic on the lender's return. A move is decided for the whole framework.
- To confirm: the topic as a resilience assumption with a modelled basis, rather than a necessary condition on the terms.
- To confirm: OBS_TS_002 as a test, so that a main term left open gives the topic an adverse finding, rather than a risk signal.
- To confirm: OBS_TS_012, the lowest cash balance read from the case used for OBS_TS_007, carried forward month by month, a shortfall given as a negative figure, counting only reserves already funded in that case.

**Sources.** Methodology paper, sections 4, 5 and 6, Annex A.1 (rules 1, 3, 5, 6 and 7) and Annex A.4. `bankability/CHANGES.md`, versions 4.0.1, 4.2.1 and 5.0.0.
