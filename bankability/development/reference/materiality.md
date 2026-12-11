---
title: Materiality
about: reference
---

# Materiality

Materiality says whether a risk matters for this deal: material, immaterial or uncertain. Finding a risk immaterial is a finding of its own.

[Addressing risks](../explanations/addressing-risks.md) explains this with an example.

## Rules

- **In the methodology paper.** Finding a risk immaterial needs evidence of its own, with criteria and scope recorded (paper, section 3), and uncertainty is left open (paper, Annex A.1, rule 4). Materiality is material, immaterial or uncertain, with evidence, scope and criteria. The size of a risk signal guides priority, not exclusion (paper, section 6). In worked example B, worker safety matters whatever its effect on returns.
- **No weights, no scores.** The framework has none (`FRAMEWORK.md`, section 6).
- **Topic guidance.** Topics may carry `matters_more_when` and `matters_less_when`, each with a reason. The tool only checks that they name known checks (`aissociate/framework.py`).
- **What matters in a deal.** `adjust` marks a check as what matters with a sentence in `matters`. The page of checks starts with the marked checks, `status` lists them under "What matters most", and next steps put them first.
- **Too small to matter.** Where the thing a test asks about is too small to matter, the answer is the favourable one and the entry says how small (`FRAMEWORK.md`, section 6).
- **Closed by decision.** A decision that covers a check for one entity, with no owner and no date, settles it there, with the state `closed_by_decision` (section 9).
- **In the guide.** Mark the ten to twenty checks the decision turns on, each with why (`skill/aissociate/references/framework.md`, "The page of checks").

## Where it is implemented

- `aissociate/framework.py`: checks that `matters_more_when` and `matters_less_when` name known checks. The framework has 69 assessment topics with `matters_more_when` and two with `matters_less_when` (CAS_BOARD_001 and CAS_COST_001, for an SPV borrower).
- `aissociate/assess.py`: `next_list` puts the marked checks first.
- In the invented Cedar Foods deal, no check is marked. D-001 records that Lakeside, at 14% of revenue, gets no checks, and rests on F-009 and F-015.

## Open points

- Nothing is recorded as immaterial or uncertain. A check without a mark may be unjudged or judged ordinary: the record does not tell them apart.
- A favourable answer given because the exposure is small reads like one with no exposure. Only the statement of the entry tells them apart.
- `matters_more_when` and `matters_less_when` change nothing in the assessment.
- Proposal: `status` lists the topics whose `matters_more_when` holds, for the AI assistant to mark or leave. Try it on Cedar Foods.

## Sources

- Paper, sections 3 and 6, worked example B, Annex A.1
- `bankability/FRAMEWORK.md`, sections 6 and 9
- `aissociate/assess.py`, `aissociate/framework.py`
- `skill/aissociate/references/framework.md`
