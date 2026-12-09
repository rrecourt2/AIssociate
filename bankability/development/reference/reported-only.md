---
title: Reported only
about: reference
area: investigating
---

# Reported only

## What it is

Reported only is the mark on a favourable answer to a test that rests only on what a party says of itself, or only on evidence the check lists as stated. A testable statement is not supported on it alone. [What does the evidence establish?](../explanations/what-does-the-evidence-establish.md) explains why.

## What we know

**In the paper.** The record should separate what evidence establishes from what is inferred (paper, section 2). Human judgment is kept with its author, date and basis, and is not a verified fact. The lender verifies independently (paper, section 7). The paper has no term for reported only.

**In the framework and the tool today.** An admission stands on the speaker's word, and a favourable statement does not (`FRAMEWORK.md`, section 8). An entry gives its origin in `information_origin` (`aissociate/store.py`). `answered_row` in `aissociate/assess.py` marks an answered test `reported_only` when the answer does not go against the assumption and either its strongest tier is `stated` or every entry behind it has the origin `client`. The mark keeps the reason, shown as "client statement only" or "stated evidence only". In `assess_topics`, a topic whose answered tests are all reported only is not yet tested, shown as "supporting evidence needed", and one with any is not supported by available evidence. A risk signal is settled only when a test it names in `follow_up_test_ids` is answered on more than a report (CHANGES.md, version 4.5.0).

In the invented Cedar Foods deal, F-014 (the CFO said on a call that Bluegate pays within 45 days) answers OBS_OFFTAKER_004 yes. The topic on R-003 shows "supporting evidence needed": one of five tests answered, reported only. F-012, also from the CFO, answers OBS_COST_004 against the assumption, and Profitability has an adverse finding.

**In the guide.** `client` covers what a party says about itself, also in its own report or website. Blaming an outside cause is no admission (`skill/aissociate/references/recording.md`). Stated evidence is reported only "whoever recorded it" (`skill/aissociate/references/framework.md`, "Assessment topics").

## Assumptions and open points

- Since version 6.0.0 the mark names its reason, and only the display of such a topic changed: its status stays `not_yet_tested`.
- `information_origin` is optional. A client's document without it, of a kind the check lists as supporting or best, or does not list, is never reported only.
- An analyst's note is reported only where the check lists `analyst_note` as stated, as OBS_OFFTAKER_004 does. Whether an analyst's own observation should count like a party's word is open.
- Proposal: `show <deal> assessments` names the entries behind answers that are reported only, to show what to ask for. Try it on R-003 in Cedar Foods.

## Sources

- Paper, sections 2 and 7
- `bankability/FRAMEWORK.md`, section 8
- `aissociate/store.py`; `aissociate/assess.py`: `answered_row`, `assess_topics`; `aissociate/pages.py`: `status_of`
- `skill/aissociate/references/framework.md`, `recording.md`
- `bankability/CHANGES.md`, versions 4.5.0 and 6.0.0
