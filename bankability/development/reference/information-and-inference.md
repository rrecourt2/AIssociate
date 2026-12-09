---
title: Fact and interpretation
about: concept
---

# Fact and interpretation

## What it is

The record keeps what a source says apart from what someone concludes from it. Each statement says who made it, and a judgement stays with its author, date and basis without becoming a verified fact. What is known is kept apart from what exists.

## What we know

**In the paper.** A reviewer can tell what the evidence establishes from what the analyst infers (paper, section 2). An interpretation, such as that cash is legally blocked, is recorded with who made it and why (paper, section 5). A human judgement is kept with its author, date and basis and is not a verified fact (paper, section 7). Worked example C records a suspicion as judgement. A statement can be disputed or superseded without deleting its subject, and a documented link differs from an inferred one (paper, Annex A.3).

**In the list and the tool today.** Every fact has `said_by`: `document`, `client`, `analyst`, `third_party` or `inference` (`aissociate/store.py`, `SAID_BY`). An answer resting only on inferences never counts as the best [evidence](evidence-quality.md), and a favourable answer resting only on the client, or only on stated evidence, is [own word](reported-only.md) (`aissociate/assess.py`).

Nothing is deleted. A fact is `current`, `outdated` or `disputed`; a source `current` or `replaced`; a subject `current` or `ended`; a link `proposed`, `confirmed` or `ended` (`STATES`). An ended subject keeps its facts and is asked nothing (`docs/design.md`, section 5.3).

In the invented Cedar Foods deal, the CFO's explanation of the fall in margin (F-012) is `client`, and that a euro loan meets sales in Kenya (F-007) is `inference`.

**In the guide.** Say who said it, and only what the document says. A link that is an inference stays `proposed` and names the fact it rests on (`skill/aissociate/SKILL.md`, "Rules"; `references/recording.md`).

## Assumptions and open points

- The paper asks for the author and basis of a judgement. A decision has `by`, `reason` and `rests_on`. A fact of the analyst rests on a source of kind `analyst_note`, with a date and the analyst's words in `note`. No field holds the basis of a judgement.
- An inference names the facts it rests on in its statement, not in a field.

## Sources

- Paper, sections 2, 5 and 7, worked example C, Annex A.3.
- `aissociate/store.py` (`SAID_BY`, `STATES`), `aissociate/assess.py`.
- `docs/design.md`, sections 5.2 and 5.3.
- `skill/aissociate/SKILL.md`, "Rules"; `skill/aissociate/references/recording.md`.
