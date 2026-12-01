---
title: Saving the AI assistant's context is a goal of the design
about: decision
status: decided
date: 2026-11-29
---

# Saving the AI assistant's context is a goal of the design

## What it is

What the AI assistant has to read depends on what the deal needs now, not on how large the list or the record has grown.

## What we know

**Decided by the owner.** Recorded on 29 November 2026.

**Why.** The paper points the same way: the wiki exists so that earlier work is reused, which "may reduce token costs by avoiding repeated reading" (paper, section 1), and indexes let an AI assistant retrieve the right context (paper, Annex A.5).

**What already serves it.** The AI assistant never reads the list whole: the tool shows what applies, and one check or claim in full on request. Checks open as the deal is discovered. The guide is split into a short main file and references that are read when needed.

**Not at any price.** Context is not saved by hiding what speaks against the deal: a challenged claim and a disputed fact stay in the summary. It is not saved by thinning the wiki either. The paper calls the loss of details and caveats "context debt" (paper, section 1).

## Assumptions and open points

- Budgets are held in a test, as the limit on lines of code is: the words `status` prints on the Cedar Foods example, and the words in `SKILL.md`. Their numbers are proposed, for the owner to confirm.
- For each change, say what it costs in words read, next to what it costs in lines of code.

## Sources

- The handover of 29 November 2026, revised on 30 November against version 76 of the methodology paper. It is not in the repository.
