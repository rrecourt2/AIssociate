---
title: Roadmap
about: concept
---

# Roadmap

## What it is

The Bankability roadmap is advice on what to investigate or improve next on a deal, drawn from the record and the wiki. It is a few reasoned actions, grouped, and it neither activates nor closes a check.

## What we know

**In the paper.** People or an AI assistant suggest a few useful investigations or improvements. Good advice groups related work and says what it could establish or change. Failed necessary conditions and approaching deadlines stay visible, and the reader can change priorities in conversation (paper, section 5). The roadmap recommends work, not single checks or stage targets, may advise against optional work, and is grouped by specialist or source (paper, Annex A.4). A company can have its own, drawn only from what it may see (paper, section 7).

**In the list and the tool today.** The tool has no roadmap. `status` prints every candidate for what comes next, 15 lines a group: claims to look at (`claims` in `aissociate/assess.py`), then from `next_list` open structure, checks, agreed actions, missing documents and open questions. Checks come in order of the analyst's `matters` mark, then `due_by`, then closeness to the loan, then how many checks wait on them. On Cedar Foods 245 lines of checks are listed, and its one agreed action, D-002, covers OBS_HEDGE_003 and is due on 15 December 2026. The AI assistant chooses what to show.

**In the guide.** The AI assistant does not recite the list. It says what the open checks come down to, such as one request to the company, one search and one question to counsel (`skill/aissociate/SKILL.md`, "Follow the deal, not the list").

## Assumptions and open points

- The top-level `README.md` says of the list "It is a roadmap", for its stages. In the paper the roadmap recommends work, not stage targets.
- A failed necessary condition cannot be shown as such: the list has no type of [claim](claim.md).
- Agreed actions come in the order of the record. Proposal: list them by their `due` date, with the days left.
- Proposal: in the README, say "It has stages" in place of "It is a roadmap".

## Sources

- Paper, sections 5 and 7, Annex A.4
- `aissociate/assess.py`: `next_list`, `claims`; Cedar Foods, `status`
- `README.md`, "The Bankability DDQ"
- `skill/aissociate/SKILL.md`, "Follow the deal, not the list"
