---
title: Check
about: concept
---

# Check

## What it is

A check says what needs to be known to test a claim, and what evidence would establish it. It is not a task to perform.

## What we know

**In the paper.** An answer found elsewhere is not asked for again (paper, section 5). A check gives its answer type, unit and period, and keeps three texts: the wording for the company, guidance on how to read it, and what an unknown answer means (paper, Annex A.1 rule 5). One record of each loan can serve a liquidity test and a currency test (paper, section 5).

**In the list and the tool today.** Each of the 551 checks has a `question`, an `answer`, `evidence` and one of four [jobs](kinds-of-check.md) (`bankability/README.md`, "A check"). The answer types are `yes_no` (419 checks), `choice` (62, of which 17 allow several options), `number` (53, each with a `unit`) and `text` (17). The three texts the paper asks for are `ask` (309 checks), `note` (481) and `if_unknown` (78). The tool computes nothing from them. `show <deal> <check>` prints them.

A fact names every check it answers in its `answers`, so it can answer several (`recording.md`). Where facts of different dates answer a check for one subject, the latest counts, and two facts of the latest date that differ make it contested (`aissociate/assess.py`, `answers`). How the evidence is weighed is on [Evidence quality](evidence-quality.md). An `ask` can ask for more than the check takes: OBS_FX_008 is answered yes or no, and its `ask` also asks how much. Its `note` says that where such debt stays below the guide, the amount goes in the reason.

## Assumptions and open points

- No field holds the period. It is in the question's words, as in OBS_FX_009.
- No answer type holds "unknown". A check without an answer stays open. `if_unknown` says what that means.
- No answer type holds a list of members, such as the guards in the paper's worker safety example (paper, section 6). See [Coverage of a set](coverage.md).
- That a check asks one thing is said only on the proposed decision [A limit on unconditional checks](../decisions/limit-on-unconditional-checks.md). The build does not check it.
- Proposal: give `if_unknown` to OBS_FX_INPUT_001, the one test of CAS_FX_001 without one, and see on Cedar Foods whether the AI assistant asks differently.

## Sources

- Paper, section 5, and Annex A.1 rule 5.
- `bankability/README.md`, "A check".
- `aissociate/standard.json`, 4.5.0.
- `aissociate/assess.py`, `answers`.
- `skill/aissociate/references/recording.md`, the fields of a fact.
