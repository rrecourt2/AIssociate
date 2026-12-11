---
title: Dependencies between checks
about: reference
---

# Dependencies between checks

A dependency between checks says how one check bears on another: whether it decides that the other applies, strengthens its evidence, sets its priority, or makes it wait. [When is a check relevant?](../explanations/when-is-a-check-relevant.md) explains this with an example.

## Rules

- **In the methodology paper.** There are four kinds. Logical, required: a check declares what activates it and its minimum inputs, and information is recorded in any order. Evidential, soft: missing evidence is recorded, and blocks nothing. Priority, advisory: necessary conditions not met and near deadlines are flagged, without fixed weights. Procedural: none in the framework, since no check waits merely for another check, a stage or a sign-off (paper, Annex A.4).
- **Logical.** `when` on 285 checks and `applies_when` on 30 assessment topics: see [Applicability](applicability.md).
- **Evidential.** Every check lists kinds of source under `evidence`, by strength: `best`, `supporting`, `stated`. `answered_row` flags an answer `limited_evidence` or `evidence_outdated` for the stage, and demands nothing.
- **Priority.** `matters_more_when` on 69 topics and `matters_less_when` on 2. `show` prints them, and next steps do not use them (`docs/design.md`, section 12). `next_list` puts first the checks an adjustment marks with `matters`, then orders by stage, nearness to the loan, and how many checks wait on each.
- **Procedural.** No check of the base framework uses `after` since version 4.5.0, when OBS_WAYOUT_006 in CAS_REPAYMENT_THESIS_001 lost it (`CHANGES.md`, version 4.5.0). The institution's or the deal's adjustments can still use it: `assess` shows the check as awaiting an earlier answer until the named checks are answered, and an answer recorded meanwhile counts. Nothing waits for a stage (`FRAMEWORK.md`, section 9).
- **`leads_to`.** On 158 checks, it names an assessment topic to look at after a given answer, in `assessment_topic_id`. `show` prints it, and nothing acts on it (`docs/design.md`, section 12).

## Where it is implemented

- `aissociate/assess.py`: `assess` (checks awaiting an earlier answer), `answered_row` (evidence flags), `next_list` (priority order).

## Open points

- What was decided on it on 1 December 2026, and what was rejected: [no check waits merely for another check](../decisions/no-check-waits-for-another.md).
- The paper rules out procedural waits in the framework, and does not say whether the institution's adjustments may add one, as `after` allows.
- Several conditions in a `when` mean any of them. A check that needs two inputs cannot say so.
- Each topic has a statement type (`CHANGES.md`, version 5.0.0). Since version 6.0.0 `status` reads it to name the kind of an adverse finding, such as "condition not met". It still lists every adverse finding first, and does not put a necessary condition not met ahead of the others.

## Sources

- Paper, Annex A.4
- `bankability/README.md`, "An assessment topic" and "A check"
- `bankability/CHANGES.md`, version 0.11.0 of the tool, and versions 4.5.0 and 6.0.0
- `bankability/FRAMEWORK.md`, section 9
- `bankability/framework/assessment-topics/0-deal/CAS_REPAYMENT_THESIS_001.yaml`
- `aissociate/assess.py`: `assess`, `answered_row`, `next_list`
- `docs/design.md`, section 12
