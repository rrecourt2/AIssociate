---
title: Baseline screening
about: concept
---

# Baseline screening

## What it is

Baseline screening is the set of checks that carry no condition and are asked of every deal. Each is still asked only of the subjects and links its `applies_to` names.

## What we know

**In the paper.** An indicator defines what activates its checks, features found or requirements, including baseline screening (paper, Annex A.1, rule 4). A lender may require sanctions screening or an E&S assessment before any exposure is known (paper, section 3).

**In the list and the tool today.** A check is conditional when it has a `when` or its indicator has an `applies_when` (`bankability/README.md`, "Limits"). 205 of the 551 checks are neither, counted from `aissociate/standard.json`:

| Pillar | Checks | Without a condition |
|---|---|---|
| The opportunity | 42 | 32 |
| Environment | 32 | 9 |
| Business | 81 | 8 |
| People and governance | 74 | 38 |
| Cash flow and debt | 75 | 14 |
| Liquidity and financial risks | 44 | 0 |
| Environmental, social and impact | 42 | 27 |
| Links | 100 | 57 |
| The facility | 61 | 20 |

Of the 205, 51 are asked of the deal itself, 92 of whoever holds a role, 56 of each link of a kind, and 6 of each subject of a kind. Eight of the nine checks of CAS_GUARANTEE_001 carry no condition, and are asked only where a `guarantees` link points at the loan under review. In the invented Cedar Foods deal, 154 of the 205 are asked, in 183 rows. 29 rows wait for the guarantor, P-002, to be named. None waits for an earlier answer.

The limit of 220 is proposed: see [A limit on unconditional checks](../decisions/limit-on-unconditional-checks.md) and [Most checks are conditional](../decisions/most-checks-are-conditional.md).

## Assumptions and open points

- The paper names baseline screening beside features and requirements. The list's baseline is only what carries no condition, and nothing marks which of the 205 a requirement calls for: see [Requirement](requirement.md).
- Liquidity and financial risks has no baseline. Whether a few of its checks belong in every deal is for someone who does credit work to confirm.

## Sources

- Paper, section 3 and Annex A.1 (rule 4)
- `bankability/README.md`, "Limits"
- `aissociate/standard.json`, standard 4.5.0, counted on 1 December 2026
- `aissociate/assess.py`: `targets`, `assess`
