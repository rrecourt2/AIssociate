---
title: Own word
about: concept
---

# Own word

## What it is

Own word is the mark on a favourable answer to a test that rests only on what a party says of itself, or only on evidence the check lists as stated. A claim does not stand on it alone.

## What we know

**In the paper.** The record should separate what evidence establishes from what is inferred (paper, section 2). Human judgement is kept with its author, date and basis, and is not a verified fact. The lender verifies independently (paper, section 7). The paper has no term for own word.

**In the list and the tool today.** An admission stands on the speaker's word, and a favourable statement does not (`FRAMEWORK.md`, section 8). A fact says who said it in `said_by` (`aissociate/store.py`). `answered_row` in `aissociate/assess.py` marks an answered test `own_word` when the answer does not go against the assumption and either its strongest tier is `stated` or every fact behind it is `said_by: client`. In `claims`, a claim whose answered tests are all own word is not tested, and one with any cannot stand. A risk signal is settled only when a test it names in `tested_by` is answered on more than own word (`CHANGES.md`, 4.5.0).

In the invented Cedar Foods deal, F-014 (the CFO said on a call that Bluegate pays within 45 days) answers OBS_OFFTAKER_004 yes. The claim on link R-003 is not tested: one of five tests answered, on own word. F-012, also the CFO's word, answers OBS_COST_004 against the claim, and Profitability is challenged.

**In the guide.** `client` covers what a party says about itself, also in its own report or website. Blaming an outside cause is no admission (`skill/aissociate/references/recording.md`). Stated evidence is own word "whoever recorded it" (`references/standard.md`, "Claims").

## Assumptions and open points

- `said_by` is optional. A client's document without it, of a kind the check lists as supporting or best, or does not list, is never own word.
- An analyst's note is own word where the check lists `analyst_note` as stated, as OBS_OFFTAKER_004 does. Whether an analyst's own observation should count like a party's word is open.
- Proposal: `show <deal> claims` names the facts behind own word answers, to show what to ask for. Try it on R-003 in Cedar Foods.

## Sources

- Paper, sections 2 and 7
- `bankability/FRAMEWORK.md`, section 8
- `aissociate/store.py`; `aissociate/assess.py`: `answered_row`, `claims`
- `skill/aissociate/references/standard.md`, `recording.md`
