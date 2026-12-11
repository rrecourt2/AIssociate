---
title: Stage of the business
about: CAS_DISCOVERY_LIFECYCLE_001
---

# Stage of the business

<!-- build:begin description -->
New ventures, growing companies, mature businesses and those in difficulty are repaid in different ways. The topic asks what stage the business is in, whether it is making losses or paying late, and whether a large capital programme is planned or under way. Where projections rely on the business it will become, it asks whether that step is a project with a budget, a timetable and someone answerable for completion.
<!-- build:end -->

## How much of the story has already happened

A business that has run steadily for years can be judged on its record: its accounts show what it earns and how it has paid. A new venture has no record, and every figure about it is a plan. Between the two sits the business that operates today but is in the middle of a large expansion. Part of its repayment rests on what it already earns, and part on what it is about to build. A business in difficulty is different again: the cash flow that a lender would count on is already failing, and new money is often wanted to pay those who are already owed.

The stage a client gives is often the more favourable one. A business that calls itself established may have made a loss in the current year, or be paying suppliers or taxes late. The last audited year can look sound while the management accounts and the ageing list of amounts owed to suppliers tell a different story. A business that loses money or pays late today has not shown that it can carry more debt, whatever stage it is said to be in.

## Today's business and the planned one

The sharper question is what the projections rely on. Setting the first projected year beside the last audited year shows it: revenue, capacity or margin that the model has and the accounts do not belong to the business as it will be, not as it is. Three cases follow. The loan may be repaid by today's business alone. It may be repaid by today's business with the plan on top, while today's business would still cover debt service in every year. Or it may be repaid only once the plan is carried out. In the middle case, the lowest cover of debt service by today's business alone, and the year it falls in, show how close it comes to the third.

In the third case the investment rests on the step from today's business to the planned one, and that step has to be more than an intention. A step that has its own budget, a timetable and a named party that answers for finishing it can be examined, monitored and, where needed, supported by a completion undertaking. A step described only in a business plan cannot. The same holds for any capital programme that the business could not pay for from about one year of its own operating cash flow, or that the projected revenue depends on: it is examined as a project, whatever the stage.

In the Cedar Foods example the business operates and plans a large expansion. Its first UHT line has run close to full since 2024, and the second line, costing EUR 14 million, would double capacity, with start-up planned for the third quarter of 2027. No supplier has been chosen. Revenue was KES 4,060 million in 2025, but no figures for profit, cash flow or debt service have yet been read. When the model arrives, the first thing to establish is whether today's business alone would carry the euro loan, or whether its service depends on the volumes of the second line. If it depends on them, the line will need a budget, a timetable and a party answerable for completion in documents, and not only in the CFO's description.

## How the framework examines it

The condition holds if repayment rests on today's business, or if the step to the planned business is a defined project. Two questions record the stage and whether a large capital programme is planned or under way. Projections that repay the loan only from the planned business are a risk signal, and lead to the test of the second arm: whether the step is set out in documents with a budget, a timetable and a party answerable for completion. The other test, asked of an established or expanding business, can contradict the condition on its own: a loss in the latest year or the current year, or late payment today. Which case the projections show is the analyst's reading of the model against the accounts.

<!-- build:begin glance -->
- **Condition:** Repayment is shown on what the business earns today, or the step from today to the projected business is in the structure as a project.
- **Assessment area:** The opportunity. **Asked of:** deal. **Ideally by:** Screening.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_CASHFLOW_BASIS_001 is `projected`. Repayment then rests wholly on the step from today's business to the projected one.
  - OBS_SECTOR_001 is `project`. A project has no other business to fall back on if it is late or over budget.
- **Looked at again when a new source arrives:**
  - Financial model. A new model can move repayment from today's business to the business that is planned.
  - Management accounts. New management accounts can show that the business has slipped into losses or late payment.
- **Looked at again when another check is answered:**
  - OBS_CAPEX_PLAN_001 is yes. A new capital spending programme changes the stage of the business.
  - OBS_LIFECYCLE_003 is yes. A loss or late payment can mean that the business is now in distress, so its stage is answered again.
- **Leads to:**
  - [Feasibility](CAS_FEASIBILITY_001.md), when OBS_LIFECYCLE_001 is `greenfield`. A business that does not operate yet rests on its feasibility.
  - [Liquidity](CAS_LIQUIDITY_001.md), when OBS_LIFECYCLE_001 is `distressed`. A business in distress fails first for lack of cash.
  - [Projections and downside](CAS_PROJECTIONS_001.md), when OBS_LIFECYCLE_CONFIRM_002 is `future_state`. The projections describe a business that does not exist yet.
  - [Feasibility](CAS_FEASIBILITY_001.md), when OBS_LIFECYCLE_CONFIRM_002 is `future_state`. Whether the planned business can be built and run as projected is examined there.
  - [Liquidity](CAS_LIQUIDITY_001.md), when OBS_LIFECYCLE_003 is yes. Late payment is the first sign that cash is short.
  - [Existing debt](CAS_DEBT_001.md), when OBS_LIFECYCLE_003 is yes. A business that pays late has often already missed a payment to a lender.
- **Checks:** 2 questions, 1 risk signal, 2 tests. Conditional: 2 of 5.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_LIFECYCLE_001 | question | choice |  | What stage is the business in? |
| OBS_CAPEX_PLAN_001 | question | yes/no |  | Is a capital spending programme planned or under way that the business cannot pay for from one year of its ... |
| OBS_LIFECYCLE_CONFIRM_002 | risk signal | choice |  | Do the projections show the loan repaid by the business as it is today (current_state), by today's business ... |
| OBS_LIFECYCLE_003 | test | yes/no | OBS_LIFECYCLE_001 is `established`; or OBS_LIFECYCLE_001 is `expanding` | Did the business make a loss in its latest financial year or in the current year to date, or is it paying ... |
| OBS_LIFECYCLE_MIT_001 | test | yes/no | OBS_LIFECYCLE_CONFIRM_002 goes against its assumption | Is the step from today's business to the projected business set out as a project, with a budget, a timetable ... |
<!-- build:end -->

Whether the planned business can be built and run as projected is examined under [Feasibility](CAS_FEASIBILITY_001.md), and the projections themselves under [Projections and downside](CAS_PROJECTIONS_001.md). A business in distress or paying late is examined under [Liquidity](CAS_LIQUIDITY_001.md), and its record with its lenders under [Existing debt](CAS_DEBT_001.md).

## Limits and open questions

- **A project on paper.** The test of the step shows that a budget, a timetable and a responsible party exist in documents, not that they are sound.
- **Distress gives no adverse finding here.** A business recorded as in distress is sent on to the examination of its liquidity, and no test in this topic counts against it. Whether that is right is undecided.
- **One loss year counts.** A single loss year gives the topic an adverse finding, even for an expanding business whose step is a defined project. This is to be confirmed.
- **Indicative sizes and judged readings.** One year of operating cash flow as the size of a large programme is indicative. The middle case rests on a calculation from the model, and a finding of no loss and no late payment holds only for the accounts, ageing list and clearances read.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** OBS_LIFECYCLE_001 opens the topic, and `greenfield` calls for a project; OBS_CAPEX_PLAN_001 calls for one where a large programme is planned or under way. OBS_LIFECYCLE_CONFIRM_002, due by the concept stage, flags on `future_state` and opens OBS_LIFECYCLE_MIT_001; both `future_state` and `blended` call for a project, and a `blended` answer records the lowest cover by today's business alone in its reason. `future_state` denies the first arm of the condition while the second can still hold, which OBS_LIFECYCLE_MIT_001 tests from documents held by diligence. It is therefore a [test](../reference/test.md), not a [mitigation check](../reference/mitigation-measure.md): a defined project does not limit damage, it is what the condition relies on. OBS_LIFECYCLE_003 stays a test, though an earlier reading took it for a [risk signal](../reference/risk-signal.md): a loss or late payment today is a finding against repayment from today's earnings, and no test here could show that it does not matter. A yes reopens the stage. OBS_LIFECYCLE_CONFIRM_002 reads a model but classifies what it shows, so the basis stays observed.

**History.** A check of version 3 is now asked through OBS_CAPEX_PLAN_001, and the options of OBS_LIFECYCLE_001 changed, so an answer recorded under version 3 is given again (version 4.0.1). Version 5.0.0 gave the topic a statement type and a basis, made OBS_LIFECYCLE_CONFIRM_002 a risk signal tested by OBS_LIFECYCLE_MIT_001, which became the test, and added a reopening trigger on OBS_LIFECYCLE_003. Both in `bankability/CHANGES.md`.

**Open points.**

- A `distressed` answer to OBS_LIFECYCLE_001 gives no adverse finding in this topic, and OBS_LIFECYCLE_003 is not asked then. Not built: OBS_LIFECYCLE_001 is protected, and asking OBS_LIFECYCLE_003 would only repeat the answer; for the owner to decide.
- The lowest cover behind a `blended` answer is recorded in the reason of OBS_LIFECYCLE_CONFIRM_002, not as a number question of its own, since nothing else reuses it.

To confirm:

- That a `future_state` answer should only be a risk signal, and that OBS_LIFECYCLE_MIT_001 (a budget, a timetable and a party that answers for completion, in documents) is the right test of the second arm.
- That OBS_LIFECYCLE_003 stays a test rather than a risk signal, and that one loss year should give the topic an adverse finding, even for an `expanding` business whose step is a defined project.
- The size in OBS_CAPEX_PLAN_001 (more than one year of operating cash flow).

**Sources.** Methodology paper, section 5, section 6 ("What a test can establish") and Annex A.1 (rules 1 and 5). FRAMEWORK.md, section 7. `bankability/CHANGES.md`, versions 4.0.1 and 5.0.0.
