---
title: Development outcomes reached
about: CAS_OUTCOME_TARGET_001
---

# Development outcomes reached

<!-- build:begin description -->
Once the loan is made, each development outcome agreed for it is measured at its target date on the same definition, boundary and method as its baseline, so that a change of method cannot pass for progress. The topic also asks how far the weakest outcome got, and whether a corrective plan has been agreed for any that fell short. The targets themselves are set under Impact and additionality.
<!-- build:end -->

## A target is tested at its date

A development outcome is a statement about the future: by a given date, a figure will have moved from its baseline to its target. It cannot be confirmed or contradicted before that date. An interim figure that lags behind the path to the target is a reason for a conversation with the borrower, not a finding, because many outcomes move late: farmers join a new buyer after a season or two, and a plant reaches its efficiency once it runs at full capacity. At the target date the question is simple and strict. Every outcome agreed for the loan either reached its target or did not, and one that did not is enough to say that the target as a whole was missed.

## Measuring on the same basis

Most disputes about results are disputes about measurement. A change of definition, of boundary or of method can produce progress that never happened. Suppose a feed mill agreed to raise the number of farmers who supply it with grain for at least three months of the year from 1,500 to 3,500 within four years, counted from its purchase records. At the target date it reports 3,600 "registered suppliers". The figure includes farmers who delivered once, and those of a second mill bought in the third year. Neither the definition nor the boundary is the baseline's, so the report answers nothing yet. Counted as the baseline was, the figure is 3,000. The outcome reached three quarters of the change targeted: 1,500 of the 2,000 farmers it set out to add.

Two further points decide whether a reported figure can be used. A figure from the borrower's report is the borrower's statement until it is traced to its records, such as meter readings, payroll or purchase records, or checked by someone independent. And a target reached is not proof that the loan caused it. Prices, weather or another programme may have done the work. Practice keeps the question of attribution apart from the question of whether the target was reached.

## When a target is missed

A missed target is a finding, and stays one. What follows is a corrective plan agreed with the lender: for each outcome that fell short, the actions, who is responsible for each, and a new date by which the target is to be reached. On the new date the outcome is measured again, on the basis of its baseline, and the earlier result remains on the record. A target quietly lowered, or a date moved without such a plan, is not a remedy. How far the weakest outcome got is useful here: an outcome at three quarters of its change needs a different plan from one that barely moved.

## How the framework examines it

This is the framework's only outcome target, tested at monitoring. It is asked only where the lender's mandate requires a development impact, and only once every impact had an indicator, a baseline, a target, a date and a source of data. All three checks are conditional. The single test asks whether every outcome reached its target at its date, measured as its baseline was; one miss contradicts the target, and a result on another basis leaves the outcome open. A question then records how far the weakest outcome got, as a share of the change targeted. A miss asks a mitigation check on a corrective plan. Whether a change of method keeps the same basis is a judgment of the lender's impact or E&S specialist.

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

The outcomes, their indicators, baselines, targets and dates are set before the loan under [Impact and additionality](CAS_IMPACT_001.md), and this topic opens only when that work is complete. The lender's mandate, which decides whether either topic is asked, is recorded in [E&S screening](CAS_ES_SCREENING_001.md).

## Limits and open questions

- **Reached, not caused.** The test says whether each target was reached, not how much of the change the loan caused.
- **One figure for the weakest outcome.** Only the outcome furthest from its target is recorded as a number. The baseline, target and result of every outcome are kept in the reasons, and a target that only keeps a figure at its baseline is left out of the figure, since it has no change to divide by.
- **No early warning.** An interim result that falls behind the path to its target is not examined; nothing here can be tested before the target date.
- **Outcomes outside the agreed set.** The test opens only when every impact had its indicator, baseline, target and date. Where one is missing, the outcomes are not followed here, even those that were properly set. A lender without an impact mandate is not asked this topic, even where its loan agreement sets outcome targets.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic is asked of the deal, due at monitoring, and applies where OBS_ESG_MANDATE_001 is `dfi_impact`, as [CAS_IMPACT_001](CAS_IMPACT_001.md) does. OBS_OUTCOME_001 opens on a yes to OBS_IMPACT_009 and is the [test](../reference/test.md) of an [outcome target](../reference/testable-statement.md), the first of this type in the framework (paper, section 4, "Test development outcomes against dated targets"; section 5; Annex A.1, rule 1; worked example D). It speaks of a finite set, the outcomes OBS_IMPACT_009 found, so a yes needs each measured at its date ([test coverage](../reference/test-coverage.md)) and one miss decides it. A result on another basis is not an answer ([measurement](../reference/measurement.md)), and the borrower's report is [reported only](../reference/reported-only.md) until traced or checked. OBS_OUTCOME_002 records the margin of the test (Annex A.1, rule 6), as the share of the change targeted, so that it serves counts and baselines of zero. OBS_OUTCOME_MIT_001 is a [mitigation check](../reference/mitigation-measure.md) of a remedy: on the new date OBS_OUTCOME_001 is answered again and the earlier answer kept. There is no risk signal, since an interim figure cannot contradict a target not yet due. At stake is the lender's development objective and the people the loan is meant to reach, not repayment (paper, section 3).

**History.** Created in version 5.0.0 from the open point on CAS_IMPACT_001 that its condition says the impact can be measured, not that it is reached, and that the test of an outcome against its dated target belongs in a topic of its own (`bankability/CHANGES.md`, version 5.0.0).

**Open points.**

- Not built: number questions for the baseline, the target and the result of each outcome (Annex A.1 rule 1; worked example D). A deal can have several outcomes, and the framework has no entity for one outcome, so they would hold one figure for many. An entity kind for an outcome is for the owner to decide (`bankability/ontology/`).
- Not built: a risk signal on an interim result that falls behind the path to the target. It would open on a figure that is not a test of the target, and no test could settle it before the target date.
- To confirm: that OBS_OUTCOME_001 opens only on a yes to OBS_IMPACT_009. Where the answer there is no, the test is not applicable and the topic is not assessed, also for outcomes that do have an indicator, a baseline, a target and a date; the gap shows only as a finding against CAS_IMPACT_001 until OBS_IMPACT_009 is answered yes on a later date. Under a mandate other than `dfi_impact` the topic is not asked, also where the facility agreement sets outcome targets, unless an institution's own adjustments make it apply.
- To confirm: OBS_OUTCOME_001 as the test, including that a result on another basis leaves the outcome open rather than counting as a miss, and that one miss at its date is a no at once.
- To confirm: OBS_OUTCOME_002 as the share of the change targeted, rather than a gap in percentage points, so that it also serves targets that are counts, such as people reached, and baselines of zero.
- To confirm: OBS_OUTCOME_MIT_001 as a remedy, and that a target lowered or a date moved without a plan does not count.

**Sources.** Methodology paper, section 3 (whose objective), section 4 ("Test development outcomes against dated targets"), section 5, Annex A.1, rules 1, 6 and 7, worked example D and Annex B. The page of CAS_IMPACT_001, its open point on an outcome test.
