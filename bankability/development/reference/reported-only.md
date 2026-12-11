---
title: Reported only
about: reference
---

# Reported only

Reported only is the mark on a favourable answer to a test that rests only on what a party says of itself, or only on evidence the check lists as stated. A testable statement is not supported on it alone. [When can management information be relied upon?](../explanations/relying-on-management-information.md) explains why.

## Rules

- **In the methodology paper.** The record should separate what evidence establishes from what is inferred (paper, section 2). Human judgment is kept with its author, date and basis, and is not a verified fact. The lender verifies independently (paper, section 7). The paper has no term for reported only.
- **An admission.** An admission stands on the speaker's word, and a favourable statement does not (`FRAMEWORK.md`, section 8).
- **Origin.** An entry gives its origin in `information_origin` (`aissociate/store.py`).
- **The mark.** An answered test is marked `reported_only` when the answer does not go against the assumption and either its strongest tier is `stated` or every entry behind it has the origin `client` (`answered_row` in `aissociate/assess.py`). The mark keeps the reason, shown as "client statement only" or "stated evidence only".
- **The topic.** A topic whose answered tests are all reported only is not yet tested, shown as "supporting evidence needed", and one with any is not supported by available evidence (`assess_topics` in `aissociate/assess.py`).
- **A risk signal is settled** only when a test it names in `follow_up_test_ids` is answered on more than a report (CHANGES.md, version 4.5.0).
- **In the guide.** `client` covers what a party says about itself, also in its own report or website. Blaming an outside cause is no admission (`skill/aissociate/references/recording.md`). Stated evidence is reported only "whoever recorded it" (`skill/aissociate/references/framework.md`, "Assessment topics").

## Where it is implemented

- `aissociate/store.py`: `information_origin` of an entry.
- `aissociate/assess.py`: `answered_row` marks a test `reported_only`; `assess_topics` sets the status of a topic.
- `aissociate/pages.py`: `status_of` shows a topic that is `not_yet_tested` and has tests as "supporting evidence needed".
- In the invented Cedar Foods deal, F-014 (the CFO said on a call that Bluegate pays within 45 days) answers OBS_OFFTAKER_004 yes. The topic on R-003 shows "supporting evidence needed": one of five tests answered, reported only. F-012, also from the CFO, answers OBS_COST_004 against the assumption, and Profitability has an adverse finding.

## Open points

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
