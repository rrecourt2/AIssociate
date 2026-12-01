---
title: Context budget
about: concept
---

# Context budget

## What it is

The context budget is how much an AI assistant has to read to work on a deal. The design keeps it to what the deal needs now, not to the size of the list or the record.

## What we know

**In the paper.** Reusing wiki pages may reduce token costs by avoiding repeated reading, and details lost as drafts evolve are "context debt" (paper, section 1). Indexes help retrieve the right context, and comparing analyses can show their token cost (paper, Annex A.5).

**In the list and the tool today.** `aissociate/standard.json` is 830,746 bytes, about 101,700 words. The AI assistant never reads it whole: `show` prints one check or claim. On Cedar Foods, OBS_FX_008 is 416 words, and CAS_FX_001 with its checks 1,306.

Checks open as the deal is discovered: 346 of 551 are conditional. On a new deal, `status` prints 1,062 words, with 50 checks open and 15 waiting; 157 checks wait on OBS_SECTOR_001 alone. On the built copy of Cedar Foods, `status` prints 1,438 words, with 241 checks open, 198 waiting and 24 answered, each counted once for every subject it is asked of. `status` shows 15 lines a group; `--all` prints 11,756 words.

The guide is split. `skill/aissociate/SKILL.md` has 2,361 words. Its references, read when needed: `drafting.md` 999, `pages.md` 2,658, `recording.md` 4,342, `standard.md` 2,657.

The tests hold two budgets, both proposed: 2,500 words in `SKILL.md` (`tests/test_audit.py`), and 1,600 words of `status` on the Cedar Foods example (`tests/test_tool.py`).

This wiki has a contents page, `index.md`, with one line a page: 1,563 words while these pages were written.

**In the guide.** "Load little": read `status`, the contents page and the page of the opportunity, then only what the task needs (`skill/aissociate/SKILL.md`).

## Assumptions and open points

- The budgets, and what context is not saved by: [saving the AI assistant's context](../decisions/saving-context.md); [most checks are conditional](../decisions/most-checks-are-conditional.md).
- The paper counts tokens. The tests count words.
- Cedar Foods is at 1,438 of 1,600 words, and `SKILL.md` at 2,361 of 2,500.
- Proposal: for one session on Cedar Foods, count the words the AI assistant reads from each command and page.

## Sources

- Paper, section 1 and Annex A.5
- `skill/aissociate/SKILL.md`, "Load little"
- `tests/test_audit.py`, `tests/test_tool.py`
- `aissociate/standard.json`; `status` on a new deal and on Cedar Foods
