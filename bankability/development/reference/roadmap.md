---
title: Roadmap
about: concept
---

# Roadmap

## What it is

The Bankability roadmap is advice on what to investigate or improve next on a deal, drawn from the record and the wiki. It is a few reasoned actions, grouped, and it neither activates nor closes a check.

## What we know

**In the paper.** People or an AI assistant suggest a few useful investigations or improvements. Good advice groups related work and says what it could establish or change. Failed necessary conditions and approaching deadlines stay visible, and the reader can change priorities in conversation (paper, section 5). The roadmap recommends work, not single checks or stage targets, may advise against optional work, and is grouped by specialist or source (paper, Annex A.4). A company can have its own, drawn only from what it may see (paper, section 7).

**In the list and the tool today.** The tool has no roadmap. `status` prints every candidate for what comes next, 15 lines a group: claims that go against, are under a risk signal or are to look at again (`claims` in `aissociate/assess.py`), then from `next_list` open structure, checks, agreed actions, missing documents, open questions, facts on a replaced source and empty system fields. Checks come in order of the `matters` mark, then `due_by`, then closeness to the loan, then how many checks wait on them. On the Cedar Foods example `status` counts 243 checks to answer or strengthen and shows 15. Its one agreed action, D-002, covers OBS_HEDGE_003 and is due on 15 December 2026. The AI assistant chooses what to show. Every claim has a type, which `show` prints, and the guide has the AI assistant name a challenged necessary condition first (CHANGES.md, version 5.0.0).

**In the guide and the README.** The AI assistant does not recite the list. It says what the open checks come down to, such as one request to the company, one search and one question to counsel (`skill/aissociate/SKILL.md`, "Follow the deal, not the list"). The top-level `README.md` calls that advice the roadmap: the tool lists every candidate, and the AI assistant suggests the few pieces of work that matter most, each with its reason.

## Assumptions and open points

- `status` does not say which challenged [claim](testable-statement.md) is a necessary condition.
- Agreed actions come in the order of the record. Proposal: list them by their `due` date, with the days left.

## Sources

- Paper, sections 5 and 7, Annex A.4
- `aissociate/assess.py`: `next_list`, `claims`; Cedar Foods, `status`
- `README.md`, "The Bankability DDQ"
- `skill/aissociate/SKILL.md`, "Follow the deal, not the list"
