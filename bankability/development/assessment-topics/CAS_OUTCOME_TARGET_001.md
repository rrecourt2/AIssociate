---
title: Development outcomes reached
about: CAS_OUTCOME_TARGET_001
---

# Development outcomes reached

<!-- build:begin description -->
Once the loan is made, each development outcome agreed for it is measured at its target date on the same definition, boundary and method as its baseline, so that a change of method cannot pass for progress. The topic also asks how far the weakest outcome got, and whether a corrective plan has been agreed for any that fell short. The targets themselves are set under Impact and additionality.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Target:** Each development outcome agreed for the loan reaches its target by the agreed date, measured on the same basis as its baseline.
- **Assessment area:** Environmental, social and impact. **Asked of:** deal. **Ideally by:** Monitoring.
- **Statement type:** outcome target, observed.
- **Applies only when:** OBS_ESG_MANDATE_001 is `dfi_impact`.
- **Looked at again when a new source arrives:**
  - Facility agreement. An amendment can change the outcomes agreed, their targets or their dates.
- **Checks:** 1 test, 1 question, 1 mitigation check. Conditional: 3 of 3.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_OUTCOME_001 | test | yes/no | OBS_IMPACT_009 is yes | At its target date, measured on the same definition, boundary and method as its baseline, has every ... |
| OBS_OUTCOME_002 | question | number | OBS_OUTCOME_001 is answered | For the outcome furthest from its target, what share of the change targeted from its baseline did the change ... |
| OBS_OUTCOME_MIT_001 | mitigation check | yes/no | OBS_OUTCOME_001 goes against its assumption | For each outcome that missed its target, has the borrower agreed with the lender a corrective plan, with the ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** The topic is asked of the deal, due at monitoring, and applies where the lender's mandate asks for impact (OBS_ESG_MANDATE_001 is `dfi_impact`), as [CAS_IMPACT_001](CAS_IMPACT_001.md) does. OBS_OUTCOME_001 opens once OBS_IMPACT_009 there is yes: every impact claimed has an indicator, a baseline, a target, a date and a source of data. It asks, at each target date, whether every outcome reached its target, measured on the same definition, boundary and method as its baseline. Once it is answered, OBS_OUTCOME_002 records how far the outcome furthest from its target got, as a share of the change targeted. A no opens OBS_OUTCOME_MIT_001: a corrective plan with actions, a party responsible and a new date. A change to the facility agreement is a reason to review the topic, since it can change the outcomes, their targets or their dates.

**In the paper's terms.** An [outcome target](../reference/testable-statement.md), observed, and the first of this type in the framework (paper, section 5 and Annex A.1 rule 1; worked example D). At stake is the lender's development objective and the people the loan is meant to reach, in their own right, not the lender's repayment (paper, section 3). OBS_OUTCOME_001 is its [test](../reference/test.md): it compares what is measured at the target date with the baseline, on the same basis (paper, section 4, "Test development outcomes against dated targets"). OBS_OUTCOME_002 is a question that records the margin of that test (Annex A.1 rule 6). OBS_OUTCOME_MIT_001 is a [mitigation check](../reference/mitigation-measure.md), a remedy: on the new date OBS_OUTCOME_001 is answered again and the earlier answer is kept. There is no risk signal: an interim figure off track does not contradict a target not yet due, and no check asks for one.

**What its tests can and cannot establish.** OBS_OUTCOME_001 is a statement about a finite set, the outcomes that OBS_IMPACT_009 found, so a yes needs each of them measured at its date ([test coverage](../reference/test-coverage.md)), and one miss decides it. A result measured on another basis is not an answer; whether a change of method keeps the same basis is a judgment of the lender's impact or environmental and social specialist ([measurement](../reference/measurement.md)). The borrower's report is [reported only](../reference/reported-only.md) until it is traced to its records or checked by someone independent. The test says whether the target was reached, not how much of the change the loan caused: the paper keeps impact targets apart from attribution and additionality (paper, Annex B). OBS_OUTCOME_002 takes only the weakest outcome, and leaves out a target that is only to keep a figure at its baseline, which has no change to divide by; the baseline, target and result of each outcome are recorded in the reasons, not as numbers of their own.

**History.** Created in the rebuild from the open point on CAS_IMPACT_001 that its statement says the impact can be measured, not that it is reached, and that the test of an outcome against its dated target belongs in a topic of its own (CHANGES.md, version 5.0.0).

**Open points.**

- Not built: number questions for the baseline, the target and the result of each outcome (Annex A.1 rule 1; worked example D). A deal can have several outcomes, and the framework has no entity for one outcome, so they would hold one figure for many. An entity kind for an outcome is for the owner to decide (bankability/ontology/).
- Not built: a risk signal on an interim result that falls behind the path to the target. It would open on a figure that is not a test of the statement, and no test could settle it before the target date.
- To confirm: that OBS_OUTCOME_001 opens only on a yes to OBS_IMPACT_009. Where the answer there is no, the test is not applicable and the topic is not assessed, also for outcomes that do have an indicator, a baseline, a target and a date; the gap shows only as a finding against CAS_IMPACT_001 until OBS_IMPACT_009 is answered yes on a later date. Under a mandate other than `dfi_impact` the topic is not asked, also where the facility agreement sets outcome targets, unless an institution's own adjustments make it apply.
- To confirm: OBS_OUTCOME_001 as the test, including that a result on another basis leaves the outcome open rather than counting as a miss, and that one miss at its date is a no at once.
- To confirm: OBS_OUTCOME_002 as the share of the change targeted, rather than a gap in percentage points, so that it also serves targets that are counts, such as people reached, and baselines of zero.
- To confirm: OBS_OUTCOME_MIT_001 as a remedy, and that a target lowered or a date moved without a plan does not count.

**Sources.**

- Paper, section 3 (whose objective), section 4 ("Test development outcomes against dated targets"), section 5 and Annex A.1 rules 1, 6 and 7, worked example D, Annex B.
- The page of CAS_IMPACT_001, its open point on an outcome test.
