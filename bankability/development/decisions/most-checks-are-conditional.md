---
title: Most checks are conditional
about: decision
status: decided
date: 2026-11-29
---

# Most checks are conditional

## What it is

Most checks of the list are conditional: a check is not put in front of the AI assistant until something calls for it.

## What we know

**Decided by the owner.** Recorded on 29 November 2026.

**Why.** The owner asked that most checks be conditional, so that the list does not use up the context of the AI assistant.

**Conditional does not mean blocked.** The paper says that no check waits merely for another check, a stage or a sign-off, and that a fact can be recorded in any order, even while it is not yet known whether a check applies (paper, Annex A.4). The tool keeps to that: an answer to a check that is still waiting is recorded and counts.

**Where it stands.** 444 of the 643 checks are conditional, in version 5.1.0: 285 by a condition of their own, and 159 because their claim has one. A check counts as conditional when it has a `when` or its claim has an `applies_when`.

## Assumptions and open points

- The paper gives two reasons for a check to apply: what is discovered, and what an applicable requirement calls for (paper, section 3). The list has conditions for the first. It has no way yet to name a requirement that calls for a check.

## Sources

- The handover of 29 November 2026, revised on 30 November against version 76 of the methodology paper. It is not in the repository.
