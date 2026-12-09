---
title: Stage of the business
about: CAS_DISCOVERY_LIFECYCLE_001
---

# Stage of the business

## What it is

The lender relies on repayment that rests on the business as it runs today, or else on a planned step that is recorded and examined as a project. Projections that need a business that does not yet exist, with no project in the structure to carry the step, show the statement wrong.

## At a glance

<!-- build:begin glance -->
- **Testable statement:** Repayment is shown on what the business earns today, or the step from today to the projected business is in the structure as a project.
- **Assessment area:** The opportunity. **Asked of:** deal. **Ideally by:** Screening.
- **Statement type:** necessary condition, observed.
- **Checks:** 2 questions, 1 risk signal, 2 tests. With a condition of their own: 2 of 5.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_LIFECYCLE_001 | question | choice |  | What stage is the business in? |
| OBS_CAPEX_PLAN_001 | question | yes/no |  | Is a capital spending programme planned or under way that the business cannot pay for from one year of its ... |
| OBS_LIFECYCLE_CONFIRM_002 | risk signal | choice |  | Do the projections show the loan repaid by the business as it is today (current_state), by today's business ... |
| OBS_LIFECYCLE_003 | test | yes/no | OBS_LIFECYCLE_001 is `established`; or OBS_LIFECYCLE_001 is `expanding` | Did the business make a loss in its latest financial year or in the current year to date, or is it paying ... |
| OBS_LIFECYCLE_MIT_001 | test | yes/no | OBS_LIFECYCLE_CONFIRM_002 goes against its assumption | Is the step from today's business to the projected business set out as a project, with a budget, a timetable ... |
<!-- build:end -->

## What we know

**How it is tested today.** OBS_LIFECYCLE_001 opens the topic, and `greenfield` calls for a project. OBS_CAPEX_PLAN_001 calls for one where a large programme is planned or under way. OBS_LIFECYCLE_CONFIRM_002, due by the concept stage, is a risk signal on `future_state` and opens OBS_LIFECYCLE_MIT_001; both `future_state` and `blended` call for a project, and a `blended` answer records the lowest cover of debt service by today's business alone. OBS_LIFECYCLE_MIT_001 goes against the statement when the step has no budget, timetable or party that answers for it in documents. OBS_LIFECYCLE_003 is asked only of a business recorded as `established` or `expanding`; a loss or late payment goes against the statement and reopens it.

**In the paper's terms.** A [necessary condition](../reference/testable-statement.md), observed, about the lender's repayment: repayment rests on a business that exists, or on a step to the planned business that is a defined project. OBS_LIFECYCLE_001 and OBS_CAPEX_PLAN_001 are discovery. OBS_LIFECYCLE_CONFIRM_002 is a [risk signal](../reference/risk-signal.md): `future_state` denies the first arm while the statement can still hold by the second, which OBS_LIFECYCLE_MIT_001 tests from documents the lender holds by diligence. OBS_LIFECYCLE_MIT_001 is therefore a [test](../reference/test.md), not a mitigation check: a defined project does not limit damage, it is what the statement relies on. OBS_LIFECYCLE_003 stays a test, though an earlier reading took it for a risk signal: a business that loses money or pays late today is a finding against repayment from today's earnings, and no test here could show that this exposure does not matter. OBS_LIFECYCLE_CONFIRM_002 reads a model, but it is a classification of what the projections show; the tests that decide the topic are observed.

**What its tests can and cannot establish.** A `blended` answer rests on a calculation; the lowest cover recorded with it shows how close it came to `future_state`. A yes to OBS_LIFECYCLE_MIT_001 shows that a budget, a timetable and a responsible party exist in documents, not that they are sound: [CAS_FEASIBILITY_001](CAS_FEASIBILITY_001.md) examines that. A no to OBS_LIFECYCLE_003 holds only for the accounts, ageing list and clearances named in its reason. A `distressed` answer to OBS_LIFECYCLE_001 goes against no test here; it leads to [CAS_LIQUIDITY_001](CAS_LIQUIDITY_001.md).

**History.** A check of version 3 is now asked through OBS_CAPEX_PLAN_001, and the options of OBS_LIFECYCLE_001 changed, so an answer recorded under version 3 is given again (CHANGES.md, version 4.0.1). The rebuild gave the topic a statement type and a basis, made OBS_LIFECYCLE_CONFIRM_002 a risk signal tested by OBS_LIFECYCLE_MIT_001, which became the test, and added a reopening trigger on OBS_LIFECYCLE_003 (CHANGES.md, version 5.0.0).

## Assumptions and open points

- A `distressed` answer to OBS_LIFECYCLE_001 gives no adverse finding in this topic, and OBS_LIFECYCLE_003 is not asked then. Not built: OBS_LIFECYCLE_001 is protected, and asking OBS_LIFECYCLE_003 would only repeat the answer; for the owner to decide.
- The lowest cover behind a `blended` answer is recorded in the reason of OBS_LIFECYCLE_CONFIRM_002, not as a number question of its own, since nothing else reuses it.

**To confirm**

- That a `future_state` answer should only risk signal, and that OBS_LIFECYCLE_MIT_001 (a budget, a timetable and a party that answers for completion, in documents) is the right test of the second arm.
- That OBS_LIFECYCLE_003 stays a test rather than a risk signal, and that one loss year should give the topic an adverse finding, even for an `expanding` business whose step is a defined project.
- The size in OBS_CAPEX_PLAN_001 (more than one year of operating cash flow).

## Sources

- Paper, section 5, section 6 ("What a test can establish"), Annex A.1 (rules 1 and 5).
- FRAMEWORK.md, section 7.
- CHANGES.md, versions 4.0.1 and 5.0.0.
