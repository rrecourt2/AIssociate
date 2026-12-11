---
title: Evidence quality
about: reference
---

# Evidence quality

How strong and how recent the evidence behind an answer is, measured against the target for the stage of the investment. [What evidence can and cannot establish](../explanations/what-does-the-evidence-establish.md) explains the idea with an example. This entry gives the rules.

## Rules

- **Tier of an answer.** Each check lists kinds of source under `best`, `supporting` and `stated`. An answer takes the strongest tier in which the kind of any of its sources is listed. A kind the check does not list is `unlisted`, and counts as stated. An answer that rests only on entries with the origin `inference` is never `best`.
- **Target by stage.** `bankability/framework/stages.yaml` gives each stage an `ideal_evidence` and an `ideal_max_age_months`:

  | Stage | Ideal evidence | Ideal maximum age |
  |---|---|---|
  | Lead | stated | 36 months |
  | Screening | stated | 24 months |
  | Concept note | supporting | 18 months |
  | Due diligence | supporting | 18 months |
  | Approval | best | 12 months |
  | Legal documentation | best | 12 months |
  | Disbursement | best | 6 months |
  | Monitoring | supporting | 18 months |
  | Exit | supporting | 24 months |

- **Flags.** An answer below the target is flagged `limited_evidence`. An answer whose most recent entry is older than the target is flagged `evidence_outdated`. An adverse answer is never flagged `limited_evidence`.
- **Review.** When an entry is replaced by an entry from another source that answers a check differently, each assessment topic that still rests on other current entries from the first source, recorded before the replacement, is marked review required, and those entries are listed.
- **A search that found nothing** is an entry with `nothing_found` and the origin `inference`. It says what was searched, where, and what it could not cover.

## Where it is implemented

- `aissociate/assess.py`: `answered_row` (tier and flags), `assess_topics` (review required).
- 640 of the 643 checks list all three tiers.
- In the invented Cedar Foods deal, at the concept stage, OBS_BORROWER_001 has limited evidence: its entry F-002 comes from the teaser, which the check lists as stated.

## Open points

- The questions of method (independence, coverage, an analyst's own observation and the age of evidence) are set out in three explanations, [What evidence can and cannot establish](../explanations/what-does-the-evidence-establish.md), [When can management information be relied upon?](../explanations/relying-on-management-information.md) and [How complete is the evidence?](../explanations/how-complete-is-the-evidence.md), and under [Open questions](../explanations/open-questions.md). The paper asks for common sources to be tracked (Annex A.1, rule 6), and they are not: see [Source](source.md).
- Proposed, not built: an entry marked `disputed` marks nothing else of its source, and `status` would list the other current entries of the same source that answer a test.

## Sources

- Methodology paper, section 6 and Annexes A.1 and A.3.
- `bankability/FRAMEWORK.md`, section 8; `bankability/framework/stages.yaml`; `bankability/CHANGES.md`, versions 4.5.0 and 6.0.0.
- `skill/aissociate/references/recording.md`.
