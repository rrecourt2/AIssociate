---
title: Initial screening
about: reference
---

# Initial screening

Initial screening is the set of checks that carry no condition and are asked of every deal. Each is still asked only of the entities and relationships its `applies_to` names.

[When is a check relevant?](../explanations/when-is-a-check-relevant.md) explains this with an example.

## Rules

- **In the methodology paper.** An assessment topic defines what activates its checks, features found or requirements, including initial screening (paper, Annex A.1, rule 4). The paper says "baseline screening". A lender may require sanctions screening or an E&S assessment before any exposure is known (paper, section 3).
- **Conditional and unconditional.** A check is conditional when it has a `when` or its topic has an `applies_when` (`bankability/README.md`, "Limits"). Checks that carry neither a `when` nor an `applies_when` are initial screening.
- **Whom it is asked of.** Eight of the nine checks of CAS_GUARANTEE_001 carry no condition, and are asked only where a `guarantees` relationship points at the loan under review.
- **The limit of 220** is proposed: see [A limit on unconditional checks](../decisions/limit-on-unconditional-checks.md) and [Most checks are conditional](../decisions/most-checks-are-conditional.md).

## Where it is implemented

- `aissociate/framework.json`: 199 of the 643 checks have neither a `when` nor a topic `applies_when`, counted from it:

  | Assessment area | Checks | Without a condition |
  |---|---|---|
  | The opportunity | 45 | 33 |
  | Environment | 36 | 9 |
  | Business | 99 | 8 |
  | People and governance | 88 | 38 |
  | Cash flow and debt | 84 | 14 |
  | Liquidity and financial risks | 60 | 0 |
  | Environmental, social and impact | 49 | 20 |
  | Relationships | 112 | 57 |
  | The facility | 70 | 20 |

  Of the 199, 45 are asked of the deal itself, 92 of whoever holds a role, 56 of each relationship of a type, and 6 of each entity of a kind.

- `aissociate/assess.py`: `targets` says whom or what a check is asked about (the deal, holders of a role, entities of a kind, or relationships of a type); `assess` gives one row per check and per entity it is asked about, with its state.
- In the invented Cedar Foods deal, 148 of the 199 are asked, in 177 rows. 29 rows are awaiting a named entity, the guarantor P-002. None is awaiting an earlier answer.

## Open points

- The paper names initial screening beside features and requirements. The framework's initial screening is only what carries no condition, and nothing marks which of the 199 a requirement calls for: see [Requirement](requirement.md).
- Liquidity and financial risks has no initial screening. Whether a few of its checks belong in every deal is for someone who does credit work to confirm.

## Sources

- Paper, section 3 and Annex A.1 (rule 4)
- `bankability/README.md`, "Limits"
- `aissociate/framework.json`, version 6.0.0, counted on 9 December 2026
- `aissociate/assess.py`: `targets`, `assess`
