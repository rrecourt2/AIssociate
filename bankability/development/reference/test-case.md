---
title: Test case
about: reference
---

# Test case

A test case is a deal with what the tool must report on it and what must not be inferred from it. It is replayed before and after a change to the framework or the tool. In engineering it is a regression test.

[System design](../explanations/system-design.md) explains where test cases fit.

## Rules

- **In the methodology paper.** The worked examples and representative cases test expected results and the [limits of inference](limits-of-inference.md), the inferences that must not be drawn, and also reviewed answers, changed inputs, an adverse finding after a remedy, and access restrictions (paper, Annex A.3). Retesting earlier cases shows what improves. Missed risks, unjustified adverse findings, unnecessary questions, analyst effort and cost tell more than the completion rate (paper, Annex A.1). The paper calls a test case a regression case.
- **What the tests on Cedar Foods assert.** The tests in `tests/test_tool.py` (see below) assert, among other things:
  - CAS_FX_001 is not yet tested, under the [risk signal](risk-signal.md) OBS_FX_008, with the deal's decision record D-002 as its action. An answer to OBS_FX_009 on a document settles the risk signal, and one that is a client statement does not.
  - An entry that gives way to one from another source that answers a check differently gives CAS_FX_001 a review required, with the entries to read.
  - OBS_COST_004 gives CAS_COST_001 an adverse finding although it rests on what the CFO said: an answer against a testable statement is believed.
  - CAS_OFFTAKER_CREDIT_001 on the relationship to Bluegate is not yet tested, shown as "supporting evidence needed", because OBS_OFFTAKER_004 is [reported only](reported-only.md): a client statement of the seller.
  - OBS_FIC_001, for banks, is not asked. OBS_INS_001 is deferred until the stage changes.
  - `check` finds no problems, and `status` stays within 1,600 words.

## Where it is implemented

- `examples/cedar-foods`: the one public case, the invented Cedar Foods deal. It has three documents (a teaser, an extract of the 2025 annual report, notes of a call with the CFO), five change files (one filing, three additions, one adjustment) and three investment wiki pages (the deal, the borrower, the second UHT line).
- `tests/test_tool.py`: builds the deal once and runs 29 tests on it.
- Since version 6.0.0, seven more tests in the same file replay a deal folder of record format 1, kept in `tests/fixtures/format-1/`, through `upgrade`.

## Open points

- None of the paper's worked examples is a case yet. How the cases are split and replayed is on [Regression cases come in two sets](../decisions/regression-cases-in-two-sets.md).
- No public case holds two parties of one name, a facility missing from a list of debts, or group cash.
- What must be reported lives only in the test code, not beside the example.
- Proposal: worked example B as an invented case: twelve guards, one missing, one not inspected. Expect an adverse finding, and expect no report of full [test coverage](test-coverage.md).
- Proposal: a second invented deal, record only, for what Cedar Foods does not show: a borrower inside a group, a parent that guarantees and lives on the borrower's dividends, two parties of one name, a risk signal settled by its test, and a source that another source contradicts. What the tool must print goes into its tests. The inferences that an AI assistant must not draw go into a note beside the deal, for judging trials: the tool draws none of them.
- Undecided: how to record the measures of Annex A.1, such as unnecessary questions and analyst effort, when a case is replayed.

## Sources

- Paper, Annex A.1 ("Learn by doing"), Annex A.3 ("Test the model before expanding it"), worked examples
- `examples/cedar-foods/`
- `tests/test_tool.py`; `tests/fixtures/format-1/`
- `bankability/development/decisions/regression-cases-in-two-sets.md`
- `bankability/CHANGES.md`, version 6.0.0
