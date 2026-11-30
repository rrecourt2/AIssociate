---
title: One repository with two parts
about: decision
status: decided
date: 2026-11-29
---

# One repository with two parts

## What it is

Bankability and AIssociate live in one repository, as two visible parts: `bankability/` on one side, and the tool, the guide and the examples on the other.

## What we know

**Decided by the owner.** Recorded on 29 November 2026.

**Why.** An earlier separation into repositories and packages of their own failed on the plumbing between the parts, not on the idea of separating them: several packages, version files to keep in step by hand, and more than one licence. One repository keeps the separation the paper asks for (paper, executive summary: "The standard can be used without the plugin"). The list keeps its own version, sits outside the tool's code, and is built into one file that any tool can read.

**Rejected.** A second repository. A second package. Version numbers kept in step by hand. A website.

## Assumptions and open points

- A split becomes worth its cost only when something forces it: a second implementation, an institution that wants the list without the tool, or different owners for the two parts.
- The two parts cross in one place. `bankability/build.py` uses the tool's own check of the list, `aissociate.standard.problems`. That check belongs on Bankability's side once another tool needs to read the list.

## Sources

- The handover of 29 November 2026, revised on 30 November against version 76 of the methodology paper. It is not in the repository.
