---
title: Stage of the business
about: CAS_DISCOVERY_LIFECYCLE_001
---

# Stage of the business

## What it is

The lender relies on repayment that rests on the business as it runs today, or else on a planned step that is recorded and examined as a project. Projections that need a business that does not yet exist, with no project in the structure to carry the step, show the claim wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** Repayment is shown on what the business earns today, or the step from today to the projected business is in the structure as a project.
- **Pillar:** The opportunity. **Asked of:** deal. **Ideally by:** Screening.
- **Checks:** 2 questions, 2 tests, 1 mitigant. With a condition of their own: 2 of 5.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_LIFECYCLE_001 | question | choice |  | What stage is the business in? |
| OBS_CAPEX_PLAN_001 | question | yes/no |  | Is a capital spending programme planned or under way that the business cannot pay for from one year of its ... |
| OBS_LIFECYCLE_CONFIRM_002 | test | choice |  | Do the projections show the loan repaid by the business as it is today (current_state), by today's business ... |
| OBS_LIFECYCLE_003 | test | yes/no | OBS_LIFECYCLE_001 is `established`; or OBS_LIFECYCLE_001 is `expanding` | Did the business make a loss in its latest financial year or in the current year to date, or is it paying ... |
| OBS_LIFECYCLE_MIT_001 | mitigant | yes/no | OBS_LIFECYCLE_CONFIRM_002 goes against its assumption | Is the step from today's business to the projected business set out as a project, with a budget, a timetable ... |
<!-- build:end -->

## What we know

**How it is tested today.** OBS_LIFECYCLE_001 opens the topic, and `greenfield` calls for a project. OBS_CAPEX_PLAN_001 calls for one where a large programme is planned or under way. OBS_LIFECYCLE_CONFIRM_002, due by the concept stage, goes against the claim on `future_state`, and both `future_state` and `blended` call for a project. That adverse answer opens the mitigant, OBS_LIFECYCLE_MIT_001. OBS_LIFECYCLE_003 is asked only of a business recorded as `established` or `expanding`, and a loss or late payment goes against the claim.

**In the paper's terms.** Our reading: a [discovery](../concepts/discovery.md) topic, observed, about the lender's repayment. The claim has two arms joined by "or". OBS_LIFECYCLE_001 and OBS_CAPEX_PLAN_001 are discovery. OBS_LIFECYCLE_CONFIRM_002 is a [risk signal](../concepts/risk-signal.md): `future_state` denies the first arm, and the claim is still true if the step is in the structure as a project. OBS_LIFECYCLE_MIT_001 tests that second arm, so it is the [claim test](../concepts/claim-test.md). OBS_LIFECYCLE_003 is a risk signal too, and a cross-check of OBS_LIFECYCLE_001, as its note says. Today both mark the claim challenged, while the paper has a risk signal guide the search only (paper, Annex A.1, rule 5).

**What its tests can and cannot establish.** `blended` holds only where today's business alone covers debt service in every projected year. That is a calculation, and the choice hides its result and its margin (paper, section 6). A yes to OBS_LIFECYCLE_MIT_001 shows that a budget, a timetable and a responsible party exist, not that they are sound: [CAS_FEASIBILITY_001](../claims/CAS_FEASIBILITY_001.md) examines that.

**History.** A check of version 3 is now asked through OBS_CAPEX_PLAN_001, and the options of OBS_LIFECYCLE_001 changed, so an answer recorded under version 3 is given again (CHANGES.md, version 4.0.1).

## Assumptions and open points

- A `future_state` answer marks the claim challenged even when the step is a defined project. Proposal: make OBS_LIFECYCLE_CONFIRM_002 a question and OBS_LIFECYCLE_MIT_001 the test.
- Proposal: record the lowest cover of debt service by today's business alone as the fact behind a `blended` answer.
- The note of OBS_LIFECYCLE_003 asks to look at the stage again on a yes, but `look_again_when` does not list that answer.
- Someone who does credit work should confirm that one loss year should challenge the claim, and the size in OBS_CAPEX_PLAN_001.

## Sources

- Paper, section 6 ("What a test can establish"), Annex A.1 (rule 5).
- FRAMEWORK.md, section 7.
- CHANGES.md, version 4.0.1.
