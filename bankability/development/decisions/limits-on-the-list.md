---
title: Limits on the list
about: decision
status: decided
date: 2026-11-29
---

# Limits on the list

## What it is

The common list holds at most 1,200 checks in at most 100 claims. An institution's own checks and a deal's own checks do not count.

## What we know

**Decided by the owner.** Recorded on 29 November 2026.

**Where it stands.** 640 checks in 72 claims, in version 5.0.0.

**How it is held.** A test in `tests/test_standard.py` fails when the list passes either limit.

## Assumptions and open points

- The proposed limit on checks without a condition is a decision of its own: see [a limit on unconditional checks](limit-on-unconditional-checks.md).

## Sources

- The handover of 29 November 2026, revised on 30 November against version 76 of the methodology paper. It is not in the repository.
