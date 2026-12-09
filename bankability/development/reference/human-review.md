---
title: Human review
about: concept
---

# Human review

## What it is

Human review is the record of who checked an answer, when and on what scope, kept apart from who wrote it. A reviewed answer is protected: a later proposal by an AI assistant does not replace it silently.

## What we know

**In the paper.** Human review keeps author, review status, reviewer, date and scope, and reviewed answers are preserved when an AI assistant proposes a change (paper, section 6). Where an AI assistant disagrees with a reviewed answer, both versions are kept and the difference is flagged (paper, Annex A.1, closing paragraph). Model inputs, results and versions should be traceable with who reviewed them (paper, section 2). The program should protect reviewed answers (paper, Annex A.3).

**In the list and the tool today.** A fact says who said it, in `said_by`, not who checked it. A decision may name who took it, in `by` (`aissociate/store.py`, `TABLES`, `SAID_BY`). `record` adds to the log who made each change, when, what was added and the earlier value of each changed field. "Who" is what the caller says, and the tool authenticates no one (`docs/audit.md`, "The record of changes"). A fact sent again with its ID takes the new values, and the earlier ones stay only in the log. Nothing stops an AI assistant from changing a fact the analyst gave, and nothing flags it.

A page of the deal's wiki has a `checked` line. The tool writes it empty and reads it nowhere (`aissociate/pages.py`). Only a person marks a page as checked, and nobody has to (`docs/design.md`, section 5.4).

In the invented Cedar Foods deal, three log entries are `by: assistant`, and D-002 is `by: analyst`.

**In the guide.** Leave `checked` empty (`skill/aissociate/references/pages.md`). Settle a check for one subject on the analyst's word (`references/standard.md`).

## Assumptions and open points

- What was decided on it on 1 December 2026, and what was rejected: [human review waits for three answers](../decisions/human-review-waits-for-three-answers.md).
- No fact, answer or claim carries a review status, a reviewer or a scope.
- Proposal: `add` prints a `Note:` when a set whose `by` is not `analyst` changes or replaces a fact with `said_by: analyst`. Try it on a copy of Cedar Foods with one analyst fact.
- Undecided: what a review is of: a fact, one answer for one subject, or a claim.

## Sources

- Paper, sections 2 and 6, Annexes A.1 and A.3
- `aissociate/store.py`: `TABLES`, `SAID_BY`, `record`; `aissociate/pages.py`
- `docs/audit.md`, "The record of changes"; `docs/design.md`, section 5.4
- `skill/aissociate/references/pages.md`, `standard.md`
