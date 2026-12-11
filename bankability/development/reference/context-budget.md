---
title: Context budget
about: reference
---

# Context budget

## What it is

The context budget is how much an AI assistant has to read to work on a deal. The design keeps it to what the deal needs now, not to the size of the framework or the record. [How knowledge accumulates](../explanations/how-knowledge-accumulates.md) explains this with an example.

## What we know

**In the paper.** Reusing wiki pages may reduce token costs by avoiding repeated reading, and details lost as drafts evolve are "context debt" (paper, section 1). Indexes help retrieve the right context, and comparing analyses can show their token cost (paper, Annex A.5).

**In the framework and the tool today.** `aissociate/framework.json` is 1,174,637 bytes, about 152,400 words. The AI assistant never reads it whole: `show` prints one check or assessment topic. On the Cedar Foods example, `show` prints 422 words for OBS_FX_008, and 1,565 for CAS_FX_001 with its checks.

Checks open as the deal is discovered: 444 of 643 are conditional. On a new deal, `status` prints 1,086 words, with 45 checks open and 27 awaiting an earlier answer; 189 checks wait on OBS_SECTOR_001 alone. On the Cedar Foods example, built as the tests build it, `status` prints 1,473 words, with 238 checks open, 194 awaiting an earlier answer, 59 awaiting a named entity, 10 deferred and 25 answered, each counted once for every entity it is asked of. `status` shows 15 lines a group; `--all` prints 11,985 words. `show <deal> memo` prints 1,212 words there, and about 5,300 on a deal with 390 entries of recorded information.

The guide is split. `skill/aissociate/SKILL.md` has 2,499 words, counted as the test counts them. Its references, read when needed: `drafting.md` 1,566, `pages.md` 2,692, `recording.md` 4,603, `framework.md` 3,035: 14,395 words in all. It had 13,352 before a trial on a listed company: see [what the trial taught](../research/a-trial-on-a-listed-company.md).

The tests hold three budgets, all proposed: 2,500 words in `SKILL.md` and 14,400 in the whole guide (`tests/test_audit.py`), and 1,600 words of `status` on the Cedar Foods example (`tests/test_tool.py`).

This wiki has a contents page, `contents.md`, with one line a page.

**What makes `status` grow.** Measured on 30 November 2026, on the Cedar Foods example grown with invented parties. With 49 more entities and relationships, `status` went from 1,438 to 2,251 words: the list of the structure alone went from 85 to 900, because every entity and every relationship has a line and that list has no limit. With 20 more topics that need attention it reached 2,999 words: the fifteen lines of those topics held 854 words, about 55 each, because each line repeats the topic's testable statement. The fifteen checks to answer hold about 630 words on any deal.

**In the guide.** "Load little": read `status`, the contents page and the page of the opportunity, then only what the task needs (`skill/aissociate/SKILL.md`).

## Assumptions and open points

- The budgets, and what context is not saved by: [saving the AI assistant's context](../decisions/saving-context.md); [most checks are conditional](../decisions/most-checks-are-conditional.md).
- The paper counts tokens. The tests count words.
- Cedar Foods is at 1,456 of 1,600 words, `SKILL.md` at 2,499 of 2,500, and the guide at 14,395 of 14,400, measured on 11 December 2026.
- Proposal: for one session on Cedar Foods, count the words the AI assistant reads from each command and page.
- Proposal: in `status`, list the loan and the entities with a main role, and count the others by role, as the page of the opportunity does.
- Proposal: leave the testable statement out of the line of a topic that needs attention. `show` has it.

## Sources

- Paper, section 1 and Annex A.5
- `skill/aissociate/SKILL.md`, "Load little"
- `tests/test_audit.py`, `tests/test_tool.py`
- `aissociate/framework.json`; `status` on a new deal and on Cedar Foods
