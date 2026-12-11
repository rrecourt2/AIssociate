---
title: Measurement
about: reference
---

# Measurement

A measurement is a value with its entity, definition, unit, date or period and reporting boundary. A stock is kept apart from a flow, and an actual value from a forecast, a scenario or a target. [Addressing risks](../explanations/addressing-risks.md) shows where measurements enter an assessment.

## Rules

- **In the methodology paper.** The common model lists these parts of a value, with its precision where known, and a result cites the exact inputs it used, definitions among them (paper, Annex A.2). Measurements match by entity, definition, boundary and period, not by value (paper, Annex A.3). Worked example D compares electricity per tonne with a baseline on the same basis (paper, section 6).
- **Fields of an entry.** An entry of the recorded information can carry `label`, `value`, `unit` and `as_of`, and its entity is `about`. `as_of` is one date, and `unit` is free text. No field holds the definition, period, boundary or precision, or says whether a value is actual, forecast, scenario or target.
- **Latest date answers.** Where several entries answer one check for one entity, those with the latest `as_of` answer it, and a condition on that check goes by them too. An entry without a date of its own takes the date of its source (CHANGES.md, tool 0.11.0).
- **Conflicting evidence.** Different values at the same date, or an entry in the state `disputed`, give the check the state `conflicting_evidence`.
- **A later figure replaces nothing.** A figure at a later date replaces nothing: both stay current (`docs/design.md`, section 5.2).
- **In the guide.** The same figure at another date takes the same label. Two figures on different definitions are two measures, not conflicting evidence, and each states its definition. An unaudited quarter does not replace an audited year (`skill/aissociate/references/recording.md`).

## Where it is implemented

- `aissociate/store.py`: `TABLES` (the fields `label`, `value`, `unit`, `as_of` and `about` of an entry).
- `aissociate/assess.py`: `answers` (the entries with the latest `as_of` answer a check), `answered_row` (state `conflicting_evidence`).
- All 87 checks that take a number have a `unit`: 51 in percent, 20 in currency.
- In the invented Cedar Foods deal, F-008, revenue of KES 4,060m at 2025-12-31 from the annual report, replaced F-005 from the teaser.

## Open points

- Matching is by check, entity and date. Two entries can share a label on different definitions or boundaries.
- A flow has only its end date in `as_of`. A forecast and the later actual for one year can share a date, and if both answer one check with different values the check has conflicting evidence.
- Proposal: an optional field `basis` with `actual`, `forecast`, `scenario` or `target`, tried on the projections of one invented deal.

## Sources

- Paper, section 6 (worked example D), Annex A.2 ("Events and measurements", "Definitions and test inputs") and A.3.
- `aissociate/store.py` (`TABLES`), `aissociate/assess.py` (`answers`, `answered_row`).
- `docs/design.md`, section 5.2.
- `skill/aissociate/references/recording.md`.
