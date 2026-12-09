---
title: Regression case
about: concept
---

# Regression case

## What it is

A regression case is a deal with what the tool must report on it and what must not be inferred from it. It is replayed before and after a change to the list or the tool.

## What we know

**In the paper.** The worked examples and representative cases test expected results and [inferences that must not be drawn](limits-of-inference.md), and also reviewed answers, changed inputs, an adverse finding after a remedy, and access restrictions (paper, Annex A.3). Retesting earlier cases shows what improves. Missed risks, unjustified challenges, unnecessary questions, analyst effort and cost tell more than the completion rate (paper, Annex A.1).

**In the list and the tool today.** One public case exists: the invented Cedar Foods deal in `examples/cedar-foods`. It has three documents (a teaser, an extract of the 2025 annual report, notes of a call with the CFO), five change files (one filing, three additions, one adjustment) and three wiki pages (the deal, the borrower, the second UHT line).

`tests/test_tool.py` builds the deal once and runs 26 tests on it. Among what they assert:

- CAS_FX_001 is not tested, under the [risk signal](risk-signal.md) OBS_FX_008, with the deal's decision record D-002 as its action. An answer to OBS_FX_009 on a document settles the signal, and one on the client's word does not.
- A fact that gives way to one from another source that answers a check differently makes CAS_FX_001 to look at again, with the facts to read.
- OBS_COST_004 goes against CAS_COST_001 although it rests on the CFO's word: an answer against a claim is believed.
- CAS_OFFTAKER_CREDIT_001 on the link to Bluegate is not tested, because OBS_OFFTAKER_004 rests on the seller's [own word](reported-only.md).
- OBS_FIC_001, for banks, is not asked. OBS_INS_001 is parked until the stage changes.
- `check` finds no problems, and `status` stays within 1,600 words.

## Assumptions and open points

- None of the paper's worked examples is a case yet. How the cases are split and replayed is on [regression cases come in two sets](../decisions/regression-cases-in-two-sets.md).
- No public case holds two parties of one name, a facility missing from a list of debts, or group cash.
- What must be reported lives only in the test code, not beside the example.
- Proposal: worked example B as an invented case: twelve guards, one missing, one not inspected. Expect the claim challenged, and expect no report of full [coverage](test-coverage.md).
- Proposal: a second invented deal, record only, for what Cedar Foods does not show: a borrower inside a group, a parent that guarantees and lives on the borrower's dividends, two parties of one name, a signal settled by its test, and a source that another source contradicts. What the tool must print goes into its tests. The inferences that an AI assistant must not draw go into a note beside the deal, for judging trials: the tool draws none of them.
- Undecided: how to record the measures of Annex A.1, such as unnecessary questions and analyst effort, when a case is replayed.

## Sources

- Paper, Annex A.1 ("Learn by doing"), Annex A.3 ("Test the model before expanding it"), worked examples
- `examples/cedar-foods/`
- `tests/test_tool.py`
- `bankability/development/decisions/regression-cases-in-two-sets.md`
