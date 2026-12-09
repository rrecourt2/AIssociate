---
title: Evidence quality
about: reference
area: investigating
---

# Evidence quality

## What it is

Evidence quality says how strong and how recent the evidence behind an answer is, against what is ideal at the stage of the deal. An answer below that has limited evidence or evidence outdated, and its assessment topic has work left. [What does the evidence establish?](../explanations/what-does-the-evidence-establish.md) explains this with an example.

## What we know

**In the paper.** Evidence quality covers source independence, scope, limitations, age and conflicts. Several tests that rely on one source are not independent confirmations, and findings that rely on a contradicted source are revisited (paper, section 6). A search that finds nothing counts only with its scope, method, date and limits (paper, Annex A.3).

**In the framework and the tool today.** Each of the 643 checks lists kinds of source under `best`, `supporting` and `stated`: 640 list all three. `bankability/framework/stages.yaml` gives each of the nine stages an `ideal_evidence` and an `ideal_max_age_months`: stated at lead and screening, best at approval, legal documentation and disbursement, supporting otherwise; from 36 months at lead to 6 at disbursement.

In `answered_row` (`aissociate/assess.py`), an answer takes the strongest tier that lists the kind of one of its sources, or `unlisted`. An answer that rests only on entries with the origin `inference` (`information_origin`) is never the best evidence. Below the stage's ideal the answer is flagged `limited_evidence`, an unlisted kind counting as stated. Older than the ideal age it is flagged `evidence_outdated`. An answer against the testable statement is never flagged `limited_evidence`. When an entry gives way to an entry from another source that answers a check differently, each topic with a test resting on the first source is marked review required (`assess_topics`; `CHANGES.md`, version 4.5.0).

In the invented Cedar Foods deal, at the concept stage, OBS_BORROWER_001 has limited evidence: F-002 comes from the teaser, which the check lists as stated.

**In the guide.** A search that found nothing is an entry with `nothing_found`, with the origin `inference`, saying what was searched, where, and what it could not cover (`skill/aissociate/references/recording.md`; `FRAMEWORK.md`, section 8).

## Assumptions and open points

- Whether two answers rest on one source is not tracked, though the paper asks to track common sources (Annex A.1, rule 6). See [Source](source.md).
- An entry marked `disputed` marks nothing else of its source. Proposal: `status` then lists the other current entries of the same source that answer a test. Try it on S-003 in Cedar Foods.

## Sources

- Paper, section 6, Annexes A.1 and A.3
- `bankability/FRAMEWORK.md`, section 8; `bankability/framework/stages.yaml`; `bankability/CHANGES.md`, versions 4.5.0 and 6.0.0
- `aissociate/assess.py`: `answered_row`, `assess_topics`
- `skill/aissociate/references/recording.md`
