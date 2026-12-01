---
title: No check waits merely for another check
about: decision
status: proposed
date: 2026-12-01
---

# No check waits merely for another check

## What it is

The list uses no `after`, and a check that waits can always be answered. A condition goes by the latest answer.

## What we know

**Built on the working branch, for the owner to confirm.** Put forward on 1 December 2026.

**Why.** The paper allows a check to depend on what activates it and on its inputs, and rules out a wait that is only an order of work: no check waits merely for another check, a stage or a sign-off, and facts are recorded in any order (paper, Annex A.4).

**What changed.** `OBS_WAYOUT_006` lost `after`, the only use of it in the list. A check with a condition still shows as waiting until the condition is known. That was never a block: an answer to a waiting check counts, and a test now holds it. A condition on a check now goes by the latest-dated answer to it, as the check itself does. The guide and the README of the list say "decides which checks apply" where they said "comes first".

**Rejected.** Renaming the state `waiting`: it is the tool's word on the page of checks, and the wiki of a deal stays as it is. Dropping an answer from its claim once the condition of its check fails: that could hide an answer that goes against the claim. Such an answer still counts, and `status` lists it as an answer to a check that is not relevant there.

## Assumptions and open points

- The paper does not say what becomes of a result when it later turns out that the check did not apply: see [paper-feedback.md](../paper-feedback.md).
- The larger question is what activates a check: see [a check opens on what is discovered](activation-by-feature.md).

## Sources

- The methodology paper, Annex A.4.
- `bankability/CHANGES.md`, standard 4.5.0 and tool 0.11.0.
