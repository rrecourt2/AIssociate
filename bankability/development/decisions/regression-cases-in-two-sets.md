---
title: Regression cases come in two sets
about: decision
status: proposed
date: 2026-11-29
---

# Regression cases come in two sets

## What it is

The public set is invented deals in `examples/`, each with what the tool must report and what must not be inferred. The private set is the trials on real companies, kept outside the repository and replayed by hand before and after a change.

## What we know

**Proposed, for the owner to confirm.** Put forward on 29 November 2026.

**Why.** The paper asks that the model be tested before it is expanded, on its worked examples and on inferences that must not be drawn (paper, Annex A.3). The trials cannot be public: see [the trials stay private](trials-stay-private.md).

**How.** For the private set, the counts of checks that `status` prints are recorded before a change and compared after it. For each change, the wiki pages of the Cedar Foods example are also compared before and after.

## Assumptions and open points

- An invented deal is added when a change needs one.

## Sources

- The handover of 29 November 2026, revised on 30 November against version 76 of the methodology paper. It is not in the repository.
