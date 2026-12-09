---
title: Test
about: reference
area: investigating
---

# Test

## What it is

A test is a check whose answer can show a testable statement to be false, or evaluate it under explicit assumptions. What it establishes depends on the statement type, on whether the result is observed or modelled, and on how much of the entity it covered. [What needs to be true?](../explanations/what-needs-to-be-true.md) gives an example.

## What we know

**In the paper.** One counterexample disproves a universal statement; confirmations cannot prove an unbounded one. A statement about every member of a finite set can be verified, but only when every member is covered and the evidence is reliable. An observed result is verified, contradicted, without contradiction within scope, or undetermined. A modelled result holds or fails under its assumptions, with a margin where known, and shows fragility, not a default (paper, section 6). A necessary condition not met means the objective cannot be met as specified; a failed downside test of a resilience assumption does not by itself rule out the investment (paper, section 5). In Example B, one missing guard of twelve contradicts the statement while coverage stays partial (paper, worked examples). A simple yes/no/unknown test comes first where it fits, with headroom and the point of failure where useful (paper, Annex A.1, rules 3 and 6). The paper calls a test a claim test, and a resilience assumption a robustness claim.

**In the framework and the tool today.** A check with an `assumption` that is not a mitigation check is a test or a [risk signal](risk-signal.md): 437 of 643. The 89 risk signals name their test in `follow_up_test_ids`, and give no adverse finding on their own (CHANGES.md, version 5.0.0). Of the 348 tests, 309 are yes/no, with the contradicting answer in `contradicted_by`, and 39 are numbers or choices with a reference point in `flag_when` and its reason in `why`. `against` in `aissociate/assess.py` compares the answer with that field and nothing more. The statement type and its basis are the topic's `statement_type` and `basis`: see [The type of a claim is in the list](../decisions/the-type-of-a-claim-stays-a-reading.md). No field holds coverage. A margin is a number question beside a test, such as OBS_FX_011 beside OBS_FX_009 (`bankability/README.md`, "Writing a testable statement and its checks").

**In the guide.** One case can decide a test against the statement; a favourable answer needs the whole (`skill/aissociate/references/framework.md`, "Judgment").

## Assumptions and open points

- No state shows partial coverage: Example B would show only as an adverse finding. See [Test coverage](test-coverage.md).
- Observed and modelled results look the same in `assess`. The basis is on the assessment topic, not on the test: OBS_FX_009 tests CAS_FX_001, which is `modelled`. Since version 6.0.0 the basis shows only in the kind of adverse finding of a resilience assumption.

## Sources

- Paper, sections 5 and 6, worked example B, Annex A.1
- `bankability/README.md`, "A check" and "Writing a testable statement and its checks"
- `aissociate/assess.py`: `against`, `meets`; `aissociate/pages.py`: `status_of`
- `skill/aissociate/references/framework.md`, "Judgment"
- `bankability/CHANGES.md`, versions 5.0.0 and 6.0.0
