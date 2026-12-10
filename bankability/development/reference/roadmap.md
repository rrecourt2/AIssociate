---
title: Roadmap
about: reference
area: how-it-works
---

# Roadmap

## What it is

The Bankability roadmap is advice on what to investigate or improve next on a deal, drawn from the record and the investment wiki. It is a few reasoned actions, grouped, and it neither activates nor closes a check. [What to investigate next](../explanations/what-to-investigate-next.md) explains it with an example.

## What we know

**In the paper.** People or an AI assistant suggest a few useful investigations or improvements. Good advice groups related work and says what it could establish or change. Necessary conditions not met and approaching deadlines stay visible, and the reader can change priorities in conversation (paper, section 5). The roadmap recommends work, not single checks or stage targets, may advise against optional work, and is grouped by specialist or source (paper, Annex A.4). A company can have its own, drawn only from what it may see (paper, section 7).

**In the framework and the tool today.** The tool has no roadmap. `status` prints, under "Next steps", every candidate for what comes next, 15 lines a group: topics with an adverse finding, conflicting evidence, a risk signal or a review required (`assess_topics` in `aissociate/assess.py`), then open structure, what matters most, checks, agreed actions, missing or unrecorded documents, open questions, entries on a replaced source and empty system fields, most from `next_list`. Checks come in order of the `matters` mark, then `due_by`, then closeness to the loan, then how many checks wait on them. On the Cedar Foods example `status` counts 244 checks to answer or strengthen and shows 15. Its one agreed action, D-002, covers OBS_HEDGE_003 and is due on 15 December 2026. The AI assistant chooses what to show. Every assessment topic has a statement type, which `show` prints, and the guide has the AI assistant name a necessary condition not met first (CHANGES.md, version 5.0.0).

**In the guide and the README.** The AI assistant does not recite the framework. It says what the open checks come down to, such as one request to the company, one search and one question to counsel (`skill/aissociate/SKILL.md`, "Follow the deal, not the framework's order"). The top-level `README.md` calls that advice the roadmap: the tool lists every candidate, and the AI assistant suggests the few pieces of work that matter most, each with its reason.

## Assumptions and open points

- Until version 6.0.0 `status` did not say which topic with an adverse finding is a necessary condition. It now shows "condition not met" for one, but does not put those first. See [Testable statement](testable-statement.md).
- Agreed actions come in the order of the record. Proposal: list them by their `due` date, with the days left.

## Sources

- Paper, sections 5 and 7, Annex A.4
- `aissociate/assess.py`: `next_list`, `assess_topics`; `aissociate/pages.py`: `topic_lines`; Cedar Foods, `status`
- `README.md`, "The due diligence framework"
- `skill/aissociate/SKILL.md`, "Follow the deal, not the framework's order"
- `bankability/CHANGES.md`, versions 5.0.0 and 6.0.0
