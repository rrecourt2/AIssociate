---
title: Check
about: reference
---

# Check

A check says what needs to be known to examine a testable statement, and what evidence would establish it. It is not a task to perform. [When is a check relevant?](../explanations/when-is-a-check-relevant.md) explains this with an example.

## Rules

- **In the methodology paper.** An answer found elsewhere is not asked for again (paper, section 5). A check gives its answer type, unit and period, and keeps three texts: the wording for the company, guidance on how to read it, and what an unknown answer means (paper, Annex A.1 rule 5). One record of each loan can serve a liquidity test and a currency test (paper, section 5).
- **Fields.** Each of the 643 checks has a `question`, an `answer`, `evidence` and one of four [types of check](types-of-check.md) (`bankability/README.md`, "A check").
- **Answer types.** The answer types are `yes_no` (475 checks), `choice` (64, of which 19 allow several options), `number` (87, each with a `unit`) and `text` (17).
- **The three texts.** The three texts the paper asks for are `ask` (381 checks), `note` (591) and `if_unknown` (450, every test among them: `CHANGES.md`, version 5.0.0). The tool computes nothing from them.
- **An `ask` can ask for more.** An `ask` can ask for more than the check takes: OBS_FX_008 is answered yes or no, and its `ask` also asks how much. Its `note` says that where such debt stays below the guide, the amount goes in the reason.
- **One entry, several checks.** An entry of recorded information names every check it answers in its `answers`, so it can answer several (`recording.md`, "Recorded information").
- **Latest answer.** Where entries of different dates answer a check for one entity, the latest counts, and two entries of the latest date that differ give the state `conflicting_evidence`. How the evidence is weighed is on [Evidence quality](evidence-quality.md).

## Where it is implemented

- `aissociate/framework.json`, version 6.1.1: the 643 checks, each with its fields.
- `aissociate/assess.py`: `answers` (the latest entry counts, and `conflicting_evidence`).
- `show <deal> <check>` prints the three texts.

## Open points

- No field holds the period. It is in the question's words, as in OBS_FX_009.
- No answer type holds "unknown". A check without an answer stays open. `if_unknown` says what that means.
- No answer type holds a list of members, such as the guards in the paper's worker safety example (paper, section 6). See [Test coverage](test-coverage.md).
- That a check asks one thing is said only on the proposed decision [A limit on unconditional checks](../decisions/limit-on-unconditional-checks.md). The build does not check it.

## Sources

- Paper, section 5, and Annex A.1 rule 5.
- `bankability/README.md`, "A check".
- `aissociate/framework.json`, version 6.1.1.
- `aissociate/assess.py`, `answers`.
- `skill/aissociate/references/recording.md`, the fields of an entry.
