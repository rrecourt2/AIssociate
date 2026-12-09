---
title: Coverage of a set is not built yet
about: decision
status: proposed
date: 2026-12-01
---

# Coverage of a set is not built yet

## What it is

An answer carries no coverage. The guide's rule stays: one case can decide a test against the claim, and a favourable answer needs the whole.

## What we know

**Designed and not built, for the owner to decide.** Put forward on 1 December 2026.

**What the paper asks.** A claim about all members of a set is verified only with full coverage, with the set's boundary and membership defined and reconciled to a register where possible (paper, section 6 and Annex A.1, rules 2 and 6). In worked example B the claim is contradicted while coverage stays partial. See [coverage of a set](../reference/test-coverage.md).

**Why not now.** The design let an answer carry "tested 11 of 12". A favourable answer on part of a set would then be an answer: conditions on other checks read its value, a risk signal would count as settled by it, and the claim could move to stands so far on what was not seen. Today the test stays open, the figures go into a fact, and a note on the open check says what is missing. That is safer, and the tool already prints it. The number of members is also only what the AI assistant types, with nothing that ties it to a register.

**What would call for it.** A case in which an answer against a claim must show how much of the set was seen, as in worked example B, or a favourable answer that is recorded as complete by mistake.

## Assumptions and open points

- The paper does not say whether partial coverage is the headline state of a check or a mark beside it, nor who sets the size of the set: see [paper-feedback.md](../paper-feedback.md).
- Each design was drawn up from the paper and then attacked by three AI assistants, one for fidelity to the paper, one for the code and earlier deal folders, and one from the seat of the analyst and the AI assistant.

## Sources

- The methodology paper, section 6, worked example B, Annex A.1 and Annex A.3.
- `skill/aissociate/references/standard.md`, "Judgement".
