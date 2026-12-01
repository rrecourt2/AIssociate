---
title: Dependencies between checks
about: concept
---

# Dependencies between checks

## What it is

A dependency between checks says how one check bears on another: whether it decides that the other applies, strengthens its evidence, sets its priority, or makes it wait.

## What we know

**In the paper.** There are four kinds. Logical, required: a check declares what activates it and its minimum inputs, and facts are recorded in any order. Evidential, soft: missing evidence is recorded rather than blocking the work. Priority, advisory: failed necessary conditions and near deadlines are flagged, work is suggested by relevance, benefit and effort, without fixed weights. Procedural: none in the DDQ, since no check waits merely for another check, a stage or a sign-off (paper, Annex A.4).

**In the list and the tool today.**

- *Logical.* `when` on 198 checks and `applies_when` on 27 indicators: see [Applicability](applicability.md).
- *Evidential.* All 551 checks list kinds of source as `best`, `supporting` and `stated`. `answered_row` in `aissociate/assess.py` marks an answer `thin` or `old` for the stage, and demands nothing.
- *Priority.* `matters_more_when` on 68 indicators and `matters_less_when` on 2. `show` prints them; the next list does not use them (`docs/design.md`, section 12). `next_list` puts first the checks the deal's layer marks with `matters`, then orders by stage, by nearness to the loan, and by how many checks wait on each.
- *Procedural.* `after` is used once: OBS_WAYOUT_006 in CAS_REPAYMENT_THESIS_001 waits until OBS_WAYOUT_001 and OBS_WAYOUT_005 are answered, whatever the answers. It waits in Cedar Foods. An answer given to it first still counts.

`leads_to`, on 137 checks, names an indicator to look at after a given answer. The build checks the indicator exists, `show` prints it, and nothing acts on it (`docs/design.md`, section 12).

## Assumptions and open points

- `after` is the one procedural wait the paper rules out. In our reading OBS_WAYOUT_006 needs both ways out as inputs, so the wait is logical. `when` cannot say so: several conditions mean any of them.
- Proposal: let a `when` require all its conditions, move OBS_WAYOUT_006 onto two `answered: true` conditions, and drop `after`. Try it on Cedar Foods.
- No claim is marked as a necessary condition, so the next list cannot flag a failed one first.
- Undecided: whether `leads_to` and `matters_more_when` feed the next list.

## Sources

- Paper, Annex A.4
- `bankability/README.md`, "An indicator" and "A check"
- `bankability/ddq/indicators/0-deal/CAS_REPAYMENT_THESIS_001.yaml`
- `aissociate/assess.py`: `assess`, `answered_row`, `next_list`
- `docs/design.md`, section 12
