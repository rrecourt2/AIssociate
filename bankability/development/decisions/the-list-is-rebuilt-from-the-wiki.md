---
title: The list is rebuilt from the wiki
about: decision
status: decided
date: 2026-12-01
---

# The list is rebuilt from the wiki

## What it is

Version 5.0.0 rebuilt every claim of the Bankability DDQ from its page in this wiki, so that the list follows the methodology paper: checks were updated, and new checks and new claims were created.

## What we know

**Decided by the owner on 1 December 2026.** The pages of the claims held proposals, and the list itself had hardly changed. He said that the idea had been to create new indicators and checks and to update the old ones, from the wiki.

**How it was done.** One AI assistant rebuilt each claim from its page, the paper and the file, by written rules. A second one then tried to show the rebuild wrong, and put right what was. A script checked every file: the build's own checks, no ID used again, no check removed, no kind of answer changed, and no more checks asked of every deal. Each claim was committed by itself. Changes that no single claim could make, such as a new claim or a check that moves, were designed for the whole list and then made the same way. The rules are in `bankability/README.md`, "Writing a claim and its checks", and hold for later changes.

**What a trial run changed.** The first rules were tried on three claims and attacked by three AI assistants. Too many tests became risk signals: a manager who had led a business into default no longer showed, because the signal pointed at a test that is asked anyway. So a check is a signal only where a test opens on it, settles that very exposure, and can be answered by a lender. One claim grew to 92 words to make its checks fit. So a claim is reworded only to repair a defect. See [a risk signal names the test that settles it](a-risk-signal-names-its-test.md).

**What it changed.** The list went from 551 checks in 70 claims to 640 in 72. Every claim has a type and a basis: see [the type of a claim is in the list](the-type-of-a-claim-stays-a-reading.md). 88 checks are risk signals. No check was removed, and no ID changed. `bankability/CHANGES.md`, version 5.0.0, has the rest, and [what the rebuild changed](../research/rebuild-5-0-0.md) has every change with its reason.

**Rejected.** Writing the list anew: each wording carries what a trial showed, so the rebuild kept every check and every ID. See [no wholesale regeneration](no-wholesale-regeneration.md). Asking the owner before each change, as first proposed: he asked for the result.

## Assumptions and open points

- Every change is the work of AI assistants, read by a second one. Nobody who does credit work has read it. Each page lists under "To confirm" what such a reader should look at first.
- The three private trials were not replayed on version 5.0.0. `upgrade` lists the checks that changed.
- Many claims were reported as joining two claims. None is split in this version. A split of [Owner and group](../assessment-topics/CAS_GROUP_LINK_001.md) into support coming down and cash coming up was built and taken back after the final review: for a lender to the company, a shortfall then read as the failure of a claim that lender does not rely on. The others are listed in [what the rebuild changed](../research/rebuild-5-0-0.md).

## Sources

- The owner's words of 1 December 2026.
- The methodology paper, version 76, Annex A.1.
- `bankability/CHANGES.md`, version 5.0.0.
