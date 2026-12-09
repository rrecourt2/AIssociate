---
title: Record and wiki
about: reference
area: knowledge
---

# Record and wiki

## What it is

The record holds what is known about a deal, and the investment wiki explains what is understood and cites the record. Only the tool writes the record. The wiki can hold a hypothesis without treating it as a finding. [How knowledge accumulates](../explanations/how-knowledge-accumulates.md) explains how the two grow together.

## What we know

**In the paper.** Facts, test results, contradictions and open checks belong in the record, which the program checks and writes. The wiki explains findings and links back to them. The program holds the record to explicit rules of consistency. It does not judge whether a finding is sound (paper, section 2). The wiki needs less structure than the record (paper, Annex A.5). Findings and source versions used at approval are kept (paper, section 7).

**In the framework and the tool today.** The record is `Internal/record/record.json`, in format 2: sources, recorded information, entities, relationships, decisions, questions and a log (`docs/design.md`, section 5). Only the tool's commands write it. An entry of the recorded information needs `about`, `statement` and `source` (`aissociate/store.py`). Nothing is deleted: an entry becomes `outdated` or `disputed`. A fingerprint in each log entry shows a change made outside the tool. Test results and open checks are not stored: the tool computes them on each run.

The AI assistant writes the pages under `Internal/wiki`, and the tool writes their marked parts and the contents page. `check` reports a citation of a missing record, a page with text and no citation, a number no cited record holds, an unmarked citation of an outdated or disputed entry, and a quotation not in its source. It does not check meaning.

**In the guide.** An entry comes from a source, never from a wiki page or a draft (`skill/aissociate/SKILL.md`). An assumption goes under "Assumptions and open points" with what it rests on and what would test it (`skill/aissociate/references/pages.md`).

## Assumptions and open points

- The investment wiki stays as it is: [The wiki of a deal stays as it is](../decisions/the-deal-wiki-stays.md).
- That an entry never comes from a wiki page is a rule of the guide. The tool does not enforce it.
- The log shows when the deal moved to a stage, and what each change replaced. Nothing marks the revision on which approval was given.
- Proposal: record the revision at approval in a decision, and read later changes with `status --since`. Try it on Cedar Foods.
- The paper's policy wiki has no counterpart: an institution's requirements are in its adjustments, see [Customising the framework](customising-the-framework.md).

## Sources

- Paper, sections 2 and 7, Annex A.5
- `docs/design.md`, section 5; `aissociate/store.py`; `aissociate/pages.py`
- `README.md`, "What it does not do"
- `skill/aissociate/SKILL.md`; `skill/aissociate/references/pages.md`
- `bankability/CHANGES.md`, version 6.0.0
