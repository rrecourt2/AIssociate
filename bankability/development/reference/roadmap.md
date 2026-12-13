---
title: Roadmap
about: reference
---

# Roadmap

The Bankability roadmap is advice on what to investigate or improve next on a deal, drawn from the record and the investment wiki. [What to investigate next](../explanations/what-to-investigate-next.md) explains it with an example.

## Rules

- **In the methodology paper.** People or an AI assistant suggest a few useful investigations or improvements. Good advice groups related work and says what it could establish or change. Necessary conditions not met and approaching deadlines stay visible, and the reader can change priorities in conversation (paper, section 5). The roadmap recommends work, not single checks or stage targets, may advise against optional work, and is grouped by specialist or source (paper, Annex A.4). A company can have its own, drawn only from what it may see (paper, section 7).
- **Advice, not a check.** The roadmap is a few reasoned actions, grouped, and it neither activates nor closes a check.
- **The tool has no roadmap.** `status` prints, under "Next steps", every candidate for what comes next, 15 lines a group: topics with an adverse finding, conflicting evidence, a risk signal or a review required, then open structure, what matters most, checks, agreed actions, missing or unrecorded documents, open questions, entries on a replaced source and empty system fields.
- **Order of checks.** Checks come in order of the `matters` mark, then `due_by`, then closeness to the loan, then how many checks wait on them. Checks that are equal on all four come in the order of the framework file: the assessment areas in their order, the topics of an area by identifier, and the checks of a topic as its file lists them.
- **Statement type.** Every assessment topic has a statement type, which `show` prints, and the guide has the AI assistant name a necessary condition not met first (CHANGES.md, version 5.0.0).
- **What is shown.** The AI assistant chooses what to show.
- **In the guide and the README.** The AI assistant does not recite the framework. It says what the open checks come down to, such as one request to the company, one search and one question to counsel (`skill/aissociate/SKILL.md`, "Follow the deal, not the framework's order"). The top-level `README.md` calls that advice the roadmap: the tool lists every candidate, and the AI assistant suggests the few pieces of work that matter most, each with its reason.

## Where it is implemented

- `aissociate/assess.py`: `assess_topics` (topics with an adverse finding, conflicting evidence, a risk signal or a review required); `next_list` (most of the other candidates).
- `aissociate/pages.py`: `topic_lines` lists the topics that need attention, one per line, an adverse finding first, with a count of the others.
- On the Cedar Foods example `status` counts 244 checks to answer or strengthen and shows 15. Its one agreed action, D-002, covers OBS_HEDGE_003 and is due on 15 December 2026.

## Open points

- Until version 6.0.0 `status` did not say which topic with an adverse finding is a necessary condition. It now shows "condition not met" for one, but does not put those first. See [Testable statement](testable-statement.md).
- Agreed actions come in the order of the record. Proposal: list them by their `due` date, with the days left.
- The topics of an assessment area stand in two orders: by identifier in the framework file, and in a reading order in the complete index of this wiki (`topic_order` in `wiki.json`). Only the first reaches the tool. Measured on the Cedar Foods example on 12 December 2026, with the framework file written in the reading order: 4 of the 15 checks that `status` shows under "Checks to answer or strengthen" are others, `status` grows from 1,456 to 1,468 words, and the page of the checks in the investment wiki holds the same lines in another order. A view of the framework for readers can follow the reading order without a change to the framework file, and the website's page of the framework has done so since 13 December 2026. Proposed: leave the framework file as it is. One order for both would be a new version of the framework, to be tried on the earlier cases first. For the owner to decide.

## Sources

- Paper, sections 5 and 7, Annex A.4
- `aissociate/assess.py`: `next_list`, `assess_topics`; `aissociate/pages.py`: `topic_lines`; Cedar Foods, `status`
- `README.md`, "The due diligence framework"
- `skill/aissociate/SKILL.md`, "Follow the deal, not the framework's order"
- `bankability/CHANGES.md`, versions 5.0.0 and 6.0.0
