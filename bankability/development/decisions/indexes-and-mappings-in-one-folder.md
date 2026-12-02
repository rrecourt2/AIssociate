---
title: An index and a mapping are the same kind of thing, in one folder
about: decision
status: proposed
date: 2026-11-29
---

# An index and a mapping are the same kind of thing, in one folder

## What it is

A mapping is an index: a way into the same claims and tests from somewhere else, such as a data room, a memo template or an outside framework. Both go in `bankability/indexes/`.

## What we know

**Proposed, for the owner to confirm.** Put forward on 29 November 2026.

**Why.** The paper treats them alike (paper, Annex A.4 and Annex B).

**Where it stands.** `dataroom.yaml` and `memo.yaml` are the indexes today, and `memo.yaml` carries a version of its own. A later index or mapping goes beside it, tied to the version of what it maps to.

**Rejected.** A `mappings/` folder.

## Assumptions and open points

- An index never decides which checks apply. A requirement can (paper, Annex A.4 and Annex B).

## Sources

- The handover of 29 November 2026, revised on 30 November against version 76 of the methodology paper. It is not in the repository.
