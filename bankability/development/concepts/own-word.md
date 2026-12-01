---
title: Own word
about: concept
---

# Own word

## What it is

Own word is the mark on a favourable answer to a test that rests only on what a party says of itself, or only on evidence the check lists as stated. A claim does not stand on it alone, while an answer against the claim is believed whoever gave it.

## What we know

**In the paper.** A reviewer should be able to tell what the evidence establishes from what is inferred (paper, section 2). Human judgement is kept with its author, date and basis, and is not a verified fact. The lender verifies independently (paper, section 7). The paper has no term for own word.

**In the list and the tool today.** An admission stands on the speaker's word, and a favourable statement does not (`FRAMEWORK.md`, section 8). A fact has `said_by`: `document`, `client`, `analyst`, `third_party` or `inference` (`aissociate/store.py`). `answered_row` in `aissociate/assess.py` marks an answered test `own_word` when the answer does not go against the assumption and either its strongest tier is `stated` or every fact behind it is `said_by: client`. A question is never marked. In `claims`, a claim whose answered tests are all own word is not tested, and one with any cannot stand.

In the invented Cedar Foods deal, F-014 (the CFO said on a call that Bluegate pays within 45 days) answers OBS_OFFTAKER_004 yes. The claim on link R-003 is not tested: one of five tests answered, on someone's own word. F-012, also the CFO's word, answers OBS_COST_004 against the claim, and Profitability is challenged.

**In the guide.** `client` covers what a party says about itself, also in its own report or website. An explanation that blames an outside cause is not an admission (`skill/aissociate/references/recording.md`). Set `said_by` on every fact (`references/standard.md`, "Claims").

## Assumptions and open points

- `said_by` is optional. A fact without it, from a kind the check lists as supporting, is never own word.
- A favourable answer from an analyst's note is own word where the check lists `analyst_note` as stated, as OBS_OFFTAKER_004 does. That this treats the analyst like a party is our reading.
- Proposal: `show <deal> claims` names the facts behind own word answers, so the analyst sees what to ask for. Try it on R-003 in Cedar Foods.

## Sources

- Paper, sections 2 and 7
- `bankability/FRAMEWORK.md`, section 8
- `aissociate/store.py`; `aissociate/assess.py`: `answered_row`, `claims`
- `skill/aissociate/references/standard.md`, `recording.md`
