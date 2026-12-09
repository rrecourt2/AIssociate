---
title: Claim test
about: concept
---

# Claim test

## What it is

A claim test is a check whose answer can show a claim to be false. What it establishes depends on the kind of claim, on whether the result is observed or modelled, and on how much of the subject it covered.

## What we know

**In the paper.** One counterexample disproves a universal claim; confirmations cannot prove an unbounded one. A claim about every member of a finite set can be verified, but only when every member is covered and the evidence is reliable. An observed result is verified, contradicted, without contradiction within scope, or undetermined. A modelled result holds or fails under its assumptions, with a margin where known, and shows fragility, not a default (paper, section 6). A failed necessary condition means the objective cannot be met as specified; a failed robustness test does not by itself rule out the investment (paper, section 5). In Example B, one missing guard of twelve contradicts the claim while coverage stays partial (paper, worked examples). A simple yes/no/unknown test comes first where it fits, with headroom and the point of failure where useful (paper, Annex A.1, rules 3 and 6).

**In the list and the tool today.** A check with an `assumption` that is not a mitigant is a test or a [signal](risk-signal.md): 434 of 640. The 88 signals name their test in `tested_by`, and do not go against the claim (CHANGES.md, version 5.0.0). Of the 346 tests, 307 are yes/no, with the disproving answer in `disproved_by`, and 39 are numbers or choices with a reference point in `flag_when` and its reason in `why`. `against` in `aissociate/assess.py` compares the answer with that field and nothing more. The type of the claim and its basis are fields of the indicator: see [the type of a claim is in the list](../decisions/the-type-of-a-claim-stays-a-reading.md). No field holds coverage. A margin is a number question beside a test, such as OBS_FX_011 beside OBS_FX_009 (`bankability/README.md`, "Writing a claim and its checks").

**In the guide.** One case can decide a test against the claim; a favourable answer needs the whole (`references/standard.md`, "Judgement").

## Assumptions and open points

- No state shows partial coverage: Example B would show only as challenged. See [Coverage of a set](test-coverage.md).
- Observed and modelled results look the same in `assess`. The basis is on the claim, not on the test: OBS_FX_009 tests CAS_FX_001, which is `modelled`.

## Sources

- Paper, sections 5 and 6, worked example B, Annex A.1
- `bankability/README.md`, "A check" and "Writing a claim and its checks"
- `aissociate/assess.py`: `against`, `meets`
- `skill/aissociate/references/standard.md`, "Judgement"
