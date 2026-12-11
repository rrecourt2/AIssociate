---
title: Information and inference
about: reference
---

# Information and inference

The record keeps what a source says apart from what someone concludes from it. Each entry of recorded information says where it came from, and a judgment stays with its author, date and basis without becoming an established fact. What is known is kept apart from what exists.

[What evidence can and cannot establish](../explanations/what-does-the-evidence-establish.md) explains this with an example.

## Rules

- **In the methodology paper.** A reviewer can tell what the evidence establishes from what the analyst infers (paper, section 2). An interpretation, such as that cash is legally blocked, is recorded with who made it and why (paper, section 5). A human judgment is kept with its author, date and basis and is not a verified fact (paper, section 7). Worked example C records a suspicion as judgment. A statement can be disputed or superseded without deleting the entity it is about, and a documented relationship differs from an inferred one (paper, Annex A.3).
- **Origin.** Every entry has an origin, `information_origin`: `document`, `client`, `analyst`, `third_party` or `inference` (`ORIGINS`).
- **Inference alone.** An answer resting only on inferences never counts as the best [evidence](evidence-quality.md).
- **Client or stated evidence alone.** A favourable answer resting only on the client, or only on stated evidence, is [reported only](reported-only.md), "client statement only" or "stated evidence only".
- **Nothing is deleted.** An entry is `current`, `outdated` or `disputed`; a source `current` or `replaced`; an entity `current` or `ended`; a relationship `proposed`, `confirmed` or `ended` (`STATES`).
- **An ended entity.** It keeps its recorded information and is asked nothing (`docs/design.md`, section 5.3).
- **In the guide.** Say who said it, and only what the document says. A relationship that is an inference stays `proposed` and names the entry it rests on (`skill/aissociate/SKILL.md`, "Rules"; `references/recording.md`, "Entities and relationships").

## Where it is implemented

- `aissociate/store.py`: `ORIGINS` (the five origins) and `STATES` (the states of entries, sources, entities and relationships).
- `aissociate/assess.py`: the rules for answers resting only on inferences, the client or stated evidence.
- In the invented Cedar Foods deal, the CFO's explanation of the fall in margin (F-012) has the origin `client`, and that a euro loan meets sales in Kenya (F-007) has the origin `inference`.

## Open points

- The paper asks for the author and basis of a judgment. A decision has `by`, `reason` and `rests_on`. An entry from the analyst rests on a source of kind `analyst_note`, with a date and the analyst's words in `note`. No field holds the basis of a judgment.
- An inference names the entries it rests on in its statement, not in a field.

## Sources

- Paper, sections 2, 5 and 7, worked example C, Annex A.3.
- `aissociate/store.py` (`ORIGINS`, `STATES`), `aissociate/assess.py`.
- `docs/design.md`, sections 5.2 and 5.3.
- `skill/aissociate/SKILL.md`, "Rules"; `skill/aissociate/references/recording.md`.
- `bankability/CHANGES.md`, version 6.0.0.
