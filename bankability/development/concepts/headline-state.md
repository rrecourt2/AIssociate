---
title: Headline state
about: concept
---

# Headline state

## What it is

A headline state is the one word that says where a check stands for a subject, with the details behind it a step away.

## What we know

**In the paper.** The DDQ keeps nine dimensions separate, and shows a headline state for each check with the supporting dimensions available (paper, section 6). One headline per check is enough. It reflects the evidence and shows adverse results and coverage limits. Where the AI assistant disagrees with a reviewed answer, both versions are kept and the difference is flagged (paper, Annex A.1).

**In the list and the tool today.** `assess` in `aissociate/assess.py` gives each check, for each subject it is asked of, one state: `open`, `waiting`, `not relevant`, `answered`, `contested`, `parked` or `off`. `claims` gives each claim, for each subject, one of five: not tested, stands so far, stands, challenged, contested (`FRAMEWORK.md`, section 6). In the invented Cedar Foods deal, Currency risk is challenged on OBS_FX_008.

| Dimension | What the tool has today |
|---|---|
| Applicability | `waiting`, `not relevant`, `parked`, `off`: [Applicability](applicability.md) |
| Test coverage | `open`, `waiting`; "tests answered n of m" on a claim: [Coverage of a set](coverage.md) |
| Basis and outcome | against the assumption or not; no observed or modelled: [Claim test](claim-test.md) |
| Evidence quality | the tier, `thin`, `old`, own word, `contested`: [Evidence quality](evidence-quality.md) |
| Human review | the log names who made each change: [Human review](human-review.md) |
| Materiality | the `matters` mark: [Materiality](materiality.md) |
| Mitigant status | a decision with an owner or a date |
| Mitigant effect | holds, fails or not known, on a challenged claim |
| Decision status | an agreed action, or settled and `off` |

## Assumptions and open points

- `waiting` mixes dimensions: a condition not yet known, an earlier answer, and a seat nobody holds.
- An answer against the claim is `answered`; only the note beside it and the claim show the adverse result.
- Proposal: make the state `answered, against` for such an answer. Try it on OBS_FX_008 in Cedar Foods.
- Undecided: whether partial coverage becomes a state of a check or of a claim.

## Sources

- Paper, section 6 and Annex A.1
- `bankability/FRAMEWORK.md`, section 6
- `aissociate/assess.py`: `assess`, `answered_row`, `claims`
- `skill/aissociate/references/standard.md`
