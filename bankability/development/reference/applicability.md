---
title: Applicability
about: reference
---

# Applicability

Applicability says whether a check is relevant to an entity of the deal, excluded, or still unresolved, and why. [When is a check relevant?](../explanations/when-is-a-check-relevant.md) explains this with an example.

## Rules

- **In the methodology paper.** While it is not known whether a check applies, it stays open. Excluding a check needs evidence of its own, with criteria and scope (paper, section 3). An assessment topic defines its activating features or requirements, and leaves uncertainty open (paper, Annex A.1, rule 4; the paper says "indicator"). Information can be recorded in any order, even while applicability is unresolved (paper, Annex A.4). The second reason (an applicable requirement) has its own page: [Requirement](requirement.md).
- **Two reasons to apply.** A check applies because of what is discovered, or because an applicable requirement calls for it.
- **Who is asked.** `applies_to` names who or what a check is asked about: the deal, a role, a kind of entity or a type of relationship (`bankability/README.md`, "A check"), and `targets` resolves it.
- **Conditions.** `applies_when`, on 30 assessment topics, and `when`, on 285 checks, hold the conditions.
- **States.** In `assess`, a check is `awaiting_applicability` (shown as "awaiting an earlier answer") while no condition holds and one is unanswered, and `not_applicable` once all are false. A check asked of an entity that is not named yet is `awaiting_entity`. A topic whose `applies_when` conditions are all false is not asked at all.
- **Which answer counts.** A condition goes by the latest-dated answer to the check it names (`CHANGES.md`, version 4.5.0).
- **Set aside or settled.** A check can also be set aside by an adjustment (`deferred` with `not_now`, `excluded` with `not_for_this_deal`), or settled for one entity by a decision without an owner or a date (`closed_by_decision`).
- **Conditional does not mean blocked.** `assess` reads a recorded answer before it looks at the conditions, so an answer to a check that is awaiting an earlier answer counts. An answer to a check that is not applicable is kept, and `status` names it. See [Most checks are conditional](../decisions/most-checks-are-conditional.md).

## Where it is implemented

- `aissociate/assess.py`: `targets` (resolves `applies_to`), `assess` (the states above).
- `applies_when` on 30 assessment topics and `when` on 285 checks hold the conditions.
- In the invented Cedar Foods deal, the answer to OBS_FX_001 makes OBS_FX_002 and OBS_FX_003 not applicable.

## Open points

- What was decided on it on 1 December 2026, and what was rejected: [a check opens on what is discovered, not on the kind of credit](../decisions/activation-by-feature.md).
- `not_applicable` rests on a recorded answer, so on a sourced entry. Setting a check aside rests on a reason only. A settling decision may omit `rests_on`: `add` accepts it, and `check` reports it.
- The paper calls a check of unknown applicability open. Until version 6.0.0 the tool called it `waiting`, the word it also used for a seat nobody holds and for a mitigation check not yet called for. Since version 6.0.0 the seat nobody holds has its own state, `awaiting_entity`. The tool still calls the check "awaiting an earlier answer", and a mitigation check not yet called for shares that state.

## Sources

- Paper, section 3, Annex A.1 (rule 4) and Annex A.4
- `bankability/README.md`, "An assessment topic" and "A check"
- `aissociate/assess.py`: `targets`, `answers`, `assess`, `stray`; `aissociate/__main__.py`: `check`
- `bankability/CHANGES.md`, versions 4.5.0 and 6.0.0
- [Most checks are conditional](../decisions/most-checks-are-conditional.md)
