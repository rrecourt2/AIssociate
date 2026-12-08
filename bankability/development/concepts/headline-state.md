---
title: Headline state
about: concept
---

# Headline state

## What it is

A headline state is the one state that says where a check stands for a subject, with the details behind it a step away.

## What we know

**In the paper.** The DDQ keeps nine dimensions separate (paper, section 6). One headline state per check is enough: it reflects the evidence, shows adverse results and coverage limits, and keeps the details accessible (paper, Annex A.1).

**In the list and the tool today.** `assess` gives each check, for each subject it is asked of, one of seven states: `open`, `waiting`, `not relevant`, `answered`, `contested`, `parked`, `off`. `claims` gives each claim, for each subject, one of five: not tested, stands so far, stands, challenged, contested (`FRAMEWORK.md`, section 6). A risk signal against its assumption does not challenge the claim, and `status` prints a line "Risk signal". In the invented Cedar Foods deal on standard 5.1.0, Currency risk is not tested, under the signal OBS_FX_008.

| Dimension | What the tool has today |
|---|---|
| Applicability | `waiting`, `not relevant`, `parked`, `off`: [Applicability](applicability.md) |
| Test coverage | `open`, `waiting`; "tests answered n of m" in `show <deal> claims`: [Coverage of a set](coverage.md) |
| Basis and outcome | against the assumption or not, or a risk signal; the claim's `basis`, `observed` or `modelled` (CHANGES.md, version 5.0.0): [Claim test](claim-test.md) |
| Evidence quality | the tier, `thin`, `old`, own word, `contested`: [Evidence quality](evidence-quality.md) |
| Human review | the log names who made each change: [Human review](human-review.md) |
| Materiality | the `matters` mark: [Materiality](materiality.md) |
| Mitigant status | a decision with an owner or a date |
| Mitigant effect | holds, fails or not known, on a challenged claim |
| Decision status | an agreed action, or settled and `off` |

## Assumptions and open points

- `waiting` mixes dimensions: a condition not yet known, a mitigant not yet called for, and a seat nobody holds.
- An answer against the claim has the state `answered`. Only its mark "against the claim" on the page of checks, and the claim, show the adverse result.
- Proposal: make the state `answered, against` for such an answer. Try it on OBS_COST_004, which challenges Profitability in Cedar Foods.
- Undecided: whether partial coverage becomes a state of a check or of a claim.

## Sources

- Paper, section 6 and Annex A.1
- `bankability/FRAMEWORK.md`, section 6
- `aissociate/assess.py` and `aissociate/pages.py`
- `bankability/CHANGES.md`, standard 4.5.0 and 5.0.0
- `skill/aissociate/references/standard.md`
