---
title: Stage
about: reference
area: how-it-works
---

# Stage

## What it is

A stage is a point in the life of a deal, from the first lead to exit, that sets an evidence target. It says how strong and how recent the evidence for an answer ideally is by then. Nothing waits for a stage. [What to investigate next](../explanations/what-to-investigate-next.md) shows how stages shape the next steps.

## What we know

**In the paper.** Stages set evidence targets, not the order of work, and no check waits merely for a stage (paper, Annex A.4). Decision points say what needs to be known, not the order of finding it out (paper, section 7). The paper names five uses, from origination to monitoring and restructuring, and lists no stages.

**In the framework and the tool today.** `bankability/framework/stages.yaml` has nine stages: `lead`, `screening`, `concept`, `diligence`, `approval`, `legal`, `disbursement`, `monitoring` and `exit`. Each has an `ideal_evidence` (`stated`, `supporting` or `best`) and an `ideal_max_age_months`, between 6 and 36. Every assessment topic has a `due_by`, and 253 checks carry their own. By `due_by`, 89 checks are due at screening, 159 at concept, 364 at due diligence, and 31 later.

A set of changes moves the deal with `{"deal": {"stage": "concept"}}`. In `answered_row` in `aissociate/assess.py`, a favourable answer on evidence weaker than the stage's ideal gets the flag `limited_evidence`, and an answer older than the stage's ideal age gets `evidence_outdated`: see [Evidence quality](evidence-quality.md). `status` counts open checks by the stage each is due by, and the next steps order checks by `due_by` after the `matters` mark. A `not_now` switch-off gives the state `deferred`, which lasts until the stage changes or a check it follows gets a new answer. No command refuses an answer for its stage.

An institution names the stages in its own adjustments. `examples/institution.example.json` calls `stage:concept` "CIP" and `stage:approval` "FP", so Cedar Foods is at "stage CIP". The ID stays.

**In the guide.** Stages are targets, not gates (`skill/aissociate/references/framework.md`, "Stages").

## Assumptions and open points

- `FRAMEWORK.md`, section 9, has four rows. Lead has none, and the five stages from approval to exit share one.
- Each stage's `purpose` describes activities more than a target. A reading of ours.
- An institution's system field names its `gate` in free text, such as "CIP", not by a stage ID.
- Where the stages live: [The stages and the pillars stay with the DDQ](../decisions/stages-and-pillars-stay-with-the-ddq.md), proposed.

## Sources

- Paper, section 7 and Annex A.4
- `bankability/framework/stages.yaml`; `bankability/FRAMEWORK.md`, section 9
- `aissociate/assess.py`: `answered_row`, `next_list`
- `examples/institution.example.json`; Cedar Foods, `status`
- `bankability/CHANGES.md`, version 6.0.0
