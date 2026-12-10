---
title: A small tool
about: decision
status: decided
date: 2026-11-29
---

# A small tool

## What it is

The tool never passes 3,000 lines of Python, and ideally stays well under. Seven files, and no function longer than 100 lines.

## What we know

**Decided by the owner.** Recorded on 29 November 2026.

**Why.** The owner asked for simple code, with nothing in it that is not needed, and without excess tests. A security reviewer at a bank must be able to read all of it (`docs/design.md`, principle 7). The paper says the same of the program: "There is value in keeping the program small", and "a rule is worth automating when it is stable, repeatable and useful to enforce" (paper, Annex A.3).

**How it is held.** `tests/test_audit.py` holds the working limit, 2,900 lines today: it was raised from 2,600 on 1 December 2026 for the memo view and for what a trial asked of `check` and `add`, and from 2,750 on 9 December 2026 for reading a record of the earlier format and for the longer names. The tool stands at 2,900. That number is raised only in the commit that needs the room, and the owner is told. He said on 10 December 2026 that it can go to 3,000. It never passes 3,000 without his word.

## Assumptions and open points

- For each change, say what it costs in lines of code, next to what it costs in words read: see [saving the AI assistant's context](saving-context.md).

## Sources

- The handover of 29 November 2026, revised on 30 November against version 76 of the methodology paper. It is not in the repository.
