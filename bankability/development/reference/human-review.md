---
title: Human review
about: reference
---

# Human review

Human review is the record of who checked an answer, when and on what scope, kept apart from who wrote it. A reviewed answer is protected: a later proposal by an AI assistant does not replace it silently. [From findings to decisions](../explanations/from-findings-to-decisions.md) explains this with an example.

## Rules

- **In the methodology paper.** Human review keeps author, review status, reviewer, date and scope, and reviewed answers are preserved when an AI assistant proposes a change (paper, section 6). Where an AI assistant disagrees with a reviewed answer, both versions are kept and the difference is flagged (paper, Annex A.1, closing paragraph). Model inputs, results and versions should be traceable with who reviewed them (paper, section 2). The program should protect reviewed answers (paper, Annex A.3).
- **Origin, not review.** An entry of recorded information says where it came from, in `information_origin`, not who checked it. A decision may name who took it, in `by`.
- **The log.** `record` adds to the log who made each change, when, what was added and the earlier value of each changed field. "Who" is what the caller says, and the tool authenticates no one (`docs/audit.md`, "The record of changes").
- **Sending an entry again.** An entry sent again with its ID takes the new values, and the earlier ones stay only in the log.
- **No protection.** Nothing stops an AI assistant from changing an entry the analyst gave, and nothing flags it.
- **The `checked` line.** A page of the investment wiki has a `checked` line. The tool writes it empty and reads it nowhere. Only a person marks a page as checked, and nobody has to (`docs/design.md`, section 5.4).
- **In the guide.** Leave `checked` empty (`skill/aissociate/references/pages.md`). Settle a check for one entity on the analyst's word (`references/framework.md`, "A decision that covers a check").

## Where it is implemented

- `aissociate/store.py`: `TABLES`, `ORIGINS` (where `by` and `information_origin` are held), `record` (the log).
- `aissociate/pages.py`: writes the `checked` line empty.
- Cedar Foods: three log entries are `by: assistant`, and D-002 is `by: analyst`.

## Open points

- What was decided on it on 1 December 2026, and what was rejected: [human review waits for three answers](../decisions/human-review-waits-for-three-answers.md).
- No entry, answer or assessment topic carries a review status, a reviewer or a scope.
- Proposal: `add` prints a `Note:` when a set whose `by` is not `analyst` changes or replaces an entry with the origin `analyst`. Try it on a copy of Cedar Foods with one entry from the analyst.
- Undecided: what a review is of: an entry, one answer for one entity, or an assessment topic.

## Sources

- Paper, sections 2 and 6, Annexes A.1 and A.3
- `aissociate/store.py`: `TABLES`, `ORIGINS`, `record`; `aissociate/pages.py`
- `docs/audit.md`, "The record of changes"; `docs/design.md`, section 5.4
- `skill/aissociate/references/pages.md`, `framework.md`
- `bankability/CHANGES.md`, version 6.0.0
