---
title: Applicability
about: concept
---

# Applicability

## What it is

Applicability says whether a check is relevant to a subject of the deal, excluded, or still open, and why. A check applies because of what is discovered, or because an applicable requirement calls for it.

## What we know

**In the paper.** While it is not known whether a check applies, it stays open. Excluding a check needs evidence of its own, with criteria and scope (paper, section 3). An indicator defines its activating features or requirements, and leaves uncertainty open (paper, Annex A.1, rule 4). Facts can be recorded in any order, even while applicability is unresolved (paper, Annex A.4). The second reason has its own page: [Requirement](requirement.md).

**In the list and the tool today.** `applies_to` names who or what a check is asked about: the deal, a role, a kind of subject or a kind of link (`bankability/README.md`), and `targets` resolves it. `applies_when`, on 30 indicators, and `when`, on 283 checks, hold the conditions. In `assess`, a check is `waiting` while no condition holds and one is unanswered, and `not relevant` once all are false. An indicator whose `applies_when` conditions are all false is not asked at all. A condition goes by the latest-dated answer to the check it names (`CHANGES.md`, 4.5.0). In the invented Cedar Foods deal, the answer to OBS_FX_001 makes OBS_FX_002 and OBS_FX_003 not relevant. A check is also switched off (`parked` for not now, `off` for this deal), or settled for one subject by a decision without an owner or a date.

**Conditional does not mean blocked.** `assess` reads a recorded answer before it looks at the conditions, so an answer to a waiting check counts. An answer to a check that is not relevant is kept, and `status` names it. See [Most checks are conditional](../decisions/most-checks-are-conditional.md).

## Assumptions and open points

- What was decided on it on 1 December 2026, and what was rejected: [a check opens on what is discovered, not on the kind of credit](../decisions/activation-by-feature.md).
- `not relevant` rests on a recorded answer, so on a sourced fact. A switch-off rests on a reason only. A settling decision may omit `rests_on`: `add` accepts it, and `check` reports it.
- The paper calls a check of unknown applicability open. The tool calls it `waiting`, the word it also uses for a seat nobody holds and for a mitigant not yet called for.

## Sources

- Paper, section 3, Annex A.1 (rule 4) and Annex A.4
- `bankability/README.md`, "An indicator" and "A check"
- `aissociate/assess.py`: `targets`, `answers`, `assess`, `stray`; `aissociate/__main__.py`: `check`
- `bankability/CHANGES.md`, standard 4.5.0
- [Most checks are conditional](../decisions/most-checks-are-conditional.md)
