---
title: A limit on unconditional checks
about: decision
status: proposed
date: 2026-11-29
---

# A limit on unconditional checks

## What it is

At most 220 checks of the common list carry no condition, so that the list grows by conditional checks only.

## What we know

**Proposed, for the owner to confirm.** Put forward on 29 November 2026.

**Where it stands.** 199 of the 640 checks are asked of every deal, in version 5.0.0. The paper calls that baseline screening, and gives two reasons for any other check to apply: what is discovered, and what a requirement calls for (paper, section 3 and Annex A.1).

**What it gives.** At 1,200 checks, more than four in five would be conditional.

**What it must not do.** A check still asks one thing. Two checks are not merged, and a condition is not hung on a check that every deal needs, to fit under a limit.

## Assumptions and open points

- The number 220 is for the owner to confirm. A test in `tests/test_standard.py` holds it.

## Sources

- The handover of 29 November 2026, revised on 30 November against version 76 of the methodology paper. It is not in the repository.
