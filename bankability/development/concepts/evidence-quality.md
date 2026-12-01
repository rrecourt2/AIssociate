---
title: Evidence quality
about: concept
---

# Evidence quality

## What it is

Evidence quality says how strong and how recent the evidence behind an answer is, against what is ideal at the stage of the deal. An answer below that is thin or old, and its claim has work left.

## What we know

**In the paper.** Evidence quality covers source independence, scope, limitations, age and conflicts. Several tests that rely on one source are not independent confirmations, and findings that rely on a contradicted source are revisited (paper, section 6). A search that finds nothing counts only with its scope, method, date and limits (paper, Annex A.3).

**In the list and the tool today.** Each of the 551 checks lists kinds of source under `best`, `supporting` and `stated`: 548 list all three. `bankability/ddq/stages.yaml` gives each of the nine stages an `ideal_evidence` and an `ideal_max_age_months`: stated at lead and screening, best at approval, legal documentation and disbursement, supporting otherwise; from 36 months at lead to 6 at disbursement.

`answered_row` in `aissociate/assess.py` keeps the facts of the latest `as_of`. The answer takes the strongest tier that lists a kind of their sources, or `unlisted`. What was concluded from a document (`said_by: inference`) is never the best evidence. Below the stage's ideal the answer is `thin`, an unlisted kind counting as stated. Older than the ideal age it is `old`. An answer against the claim is never thin. A claim stands only when no answer is thin, old or unlisted (`claims`).

In the invented Cedar Foods deal, at the concept stage, OBS_BORROWER_001 is thin: F-002 comes from the teaser, which the check lists as stated.

**In the guide.** An unaudited annual report is `annual_report`. A search that found nothing is a fact with `nothing_found`, marked `inference`, saying what was searched, where, and what it could not cover (`skill/aissociate/references/standard.md`, `recording.md`; `FRAMEWORK.md`, section 8).

## Assumptions and open points

- Whether two answers rest on one source is not tracked. See [Source](source.md).
- A disputed fact does not mark the other facts of its source. `status` lists only facts whose source was replaced.
- Proposal: when a fact is marked `disputed`, `status` lists the other current facts of the same source that answer a test. Try it on S-003 in Cedar Foods.

## Sources

- Paper, section 6, Annex A.3
- `bankability/FRAMEWORK.md`, section 8; `bankability/ddq/stages.yaml`
- `aissociate/assess.py`: `answered_row`, `claims`
- `skill/aissociate/references/standard.md`, `recording.md`
