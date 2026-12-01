---
title: Reassessment
about: concept
---

# Reassessment

## What it is

Reassessment is looking at a result again because something it relies on has changed. The earlier result is kept with its date.

## What we know

**In the paper.** A result is revisited when an input, an assumption, a definition or a requirement it relies on changes (paper, section 3), and when a source it rests on is contradicted (paper, section 6). Results link to what they rely on, by ID and version where supported. Triggers include new sources, links, members and review dates. Affected results are marked for review, and earlier dated results are kept (paper, Annex A.4).

**In the list and the tool today.** Every indicator has `look_again_when`, 182 items: 164 name a kind of new source, such as `hedge_document` for CAS_FX_001, and 18 an answer to a check. In `claims` in `aissociate/assess.py`, a claim is to look at again when such a source or answer came in after the latest fact that answers one of its tests, risk signals or mitigants. In Cedar Foods, CAS_FX_001 is to look at again because an audited annual report came in after its risk signal OBS_FX_008 was answered. When a fact gives way to a fact from another source that answers a check differently, each claim with a test that rests on the first source is to look at again, and the line names the facts to read. Sending their answers again clears it. A figure that another source only makes more precise, with the same answers, contradicts nothing: in Cedar Foods, F-008 from the annual report replaced F-005 from the teaser and reopens nothing (CHANGES.md, tool 0.11.0). The mark `old` shows an answer whose youngest fact is older than the stage allows, such as 18 months at concept. In `aissociate/store.py` nothing is deleted. A replaced fact stays, marked `outdated`, and its answers no longer count. A replaced source stays, marked `replaced`, and `next_list` lists the facts that still rest on it.

**In the guide.** The AI assistant reads the new source against the tests and records a changed answer, or sends the fact again saying what it was read against (`references/standard.md`).

## Assumptions and open points

- What was decided on it on 1 December 2026, and what was rejected: [a contradicted source reopens what else rests on it](../decisions/a-contradicted-source.md).
- A result does not link to its assumptions, definitions or requirements, nor their versions.
- The tool follows a replaced source, and a source contradicted by a fact that replaced one of its facts. A disputed fact that nothing replaces makes its check contested; other facts from its source are not listed.
- The trigger is per claim and subject, not per result, and a new link or member is no trigger.
- Proposal: list, beside a disputed fact, the other current facts that rest on its source. Try it on one source of Cedar Foods.
- What stays fixed at approval: see [Record and wiki](record-and-wiki.md).

## Sources

- Paper, sections 3 and 6, Annex A.4
- `bankability/FRAMEWORK.md`, section 10
- `aissociate/assess.py`: `claims`, `answered_row`, `next_list`
- `aissociate/store.py`
- `skill/aissociate/references/standard.md`; Cedar Foods, `status`
