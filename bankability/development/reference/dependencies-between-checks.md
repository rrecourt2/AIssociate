---
title: Dependencies between checks
about: concept
---

# Dependencies between checks

## What it is

A dependency between checks says how one check bears on another: whether it decides that the other applies, strengthens its evidence, sets its priority, or makes it wait.

## What we know

**In the paper.** There are four kinds. Logical, required: a check declares what activates it and its minimum inputs, and facts are recorded in any order. Evidential, soft: missing evidence is recorded, and blocks nothing. Priority, advisory: failed necessary conditions and near deadlines are flagged, without fixed weights. Procedural: none in the DDQ, since no check waits merely for another check, a stage or a sign-off (paper, Annex A.4).

**In the list and the tool today.**

- *Logical.* `when` on 283 checks and `applies_when` on 30 indicators: see [Applicability](applicability.md).
- *Evidential.* Every check lists kinds of source under `evidence`, by strength: `best`, `supporting`, `stated`. `answered_row` in `aissociate/assess.py` marks an answer `thin` or `old` for the stage, and demands nothing.
- *Priority.* `matters_more_when` on 69 indicators and `matters_less_when` on 2. `show` prints them, and the next list does not use them (`docs/design.md`, section 12). `next_list` puts first the checks the deal's layer marks with `matters`, then orders by stage, nearness to the loan, and how many checks wait on each.
- *Procedural.* No check of the list uses `after` since standard 4.5.0, when OBS_WAYOUT_006 in CAS_REPAYMENT_THESIS_001 lost it (`CHANGES.md`, 4.5.0). A layer of an institution or of a deal can still use it: `assess` shows the check waiting until the named checks are answered, and an answer recorded meanwhile counts. Nothing waits for a stage (`FRAMEWORK.md`, section 9).

`leads_to`, on 157 checks, names an indicator to look at after a given answer. `show` prints it, and nothing acts on it (`docs/design.md`, section 12).

## Assumptions and open points

- What was decided on it on 1 December 2026, and what was rejected: [no check waits merely for another check](../decisions/no-check-waits-for-another.md).
- The paper rules out procedural waits in the DDQ, and does not say whether an institution's layer may add one, as `after` allows.
- Several conditions in a `when` mean any of them. A check that needs two inputs cannot say so.
- Each claim has a type (`CHANGES.md`, version 5.0.0), but `status` does not read it: it lists every challenged claim first, and does not flag a failed necessary condition apart.

## Sources

- Paper, Annex A.4
- `bankability/README.md`, "An indicator" and "A check"
- `bankability/CHANGES.md`, tool 0.11.0 and standard 4.5.0
- `bankability/FRAMEWORK.md`, section 9
- `bankability/ddq/indicators/0-deal/CAS_REPAYMENT_THESIS_001.yaml`
- `aissociate/assess.py`: `assess`, `answered_row`, `next_list`
- `docs/design.md`, section 12
