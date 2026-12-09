---
title: Assessment area
about: reference
area: framework
---

# Assessment area

## What it is

An assessment area is one of the nine groups into which the framework sorts its assessment topics, in the order of a credit analysis. Each topic belongs to one area, and each area to one [analysis level](analysis-levels.md). [Adapting the framework](../explanations/adapting-the-framework.md) explains this with an example.

## What we know

**In the paper.** The paper has no assessment areas. The nearest thing is an index, a way into the record that decides no check (paper, Annex A.4). See [Index and mapping](index-and-mapping.md).

**In the framework and the tool today.** The areas are in `bankability/framework/assessment-areas.yaml`, each with an `id`, a `title`, an `analysis_level` and, for seven of them, `asked_of`. Counts from `aissociate/framework.json`, version 6.0.0.

| Assessment area (`id`) | `analysis_level` | `asked_of` | Topics | Checks |
|---|---|---|---|---|
| The opportunity (`deal`) | deal | none | 5 | 45 |
| Environment (`environment`) | party | repayment_scope | 4 | 36 |
| Business (`business`) | party | repayment_scope | 10 | 99 |
| People and governance (`governance`) | party | legal_entity | 11 | 88 |
| Cash flow and debt (`cash_flow`) | party | repayment_scope | 10 | 84 |
| Liquidity and financial risks (`liquidity`) | party | repayment_scope | 6 | 60 |
| Environmental, social and impact (`es_impact`) | party | repayment_scope | 6 | 49 |
| Relationships (`relationships`) | relationship | repayment_scope | 12 | 112 |
| The facility (`facility`) | facility | none | 8 | 70 |

An area orders `show <deal> assessments`, `status` and the page of checks, and `status --for <area>` keeps to one. The topics in `status` that need attention come by status instead: adverse finding, then conflicting evidence, then a risk signal, then review required (`CHANGES.md`, version 0.11.0 of the tool). An area's line in `status` counts each topic once, at its worst (`view` in `aissociate/assess.py`). For Cedar Foods, the line of Cash flow and debt reads "1 adverse finding, 6 not yet tested".

Through `asked_of`, an area also decides who is asked (`targets` in `aissociate/assess.py`). `repayment_scope` drops a member of a group when the group is itself asked the check. `legal_entity` asks each member of a group in its place, and never the group. See [Analysis scope](analysis-scope.md).

## Assumptions and open points

- What was decided on it on 1 December 2026, and what was rejected: [Who is asked stays with the pillar](../decisions/who-is-asked-stays-with-the-pillar.md).
- In the paper an index does not decide who is asked. Here the assessment area does: see [The stages and the pillars stay with the DDQ](../decisions/stages-and-pillars-stay-with-the-ddq.md).
- `FRAMEWORK.md` section 5 calls area 0 "The deal" and gives area 6 the level "Party and deal". `assessment-areas.yaml` has "The opportunity" and `party`.
- Proposal: move `asked_of` from the area to the topic for one area, such as `governance`, and compare the checks `status` lists for Cedar Foods before and after.

## Sources

- Paper, Annex A.4
- `bankability/FRAMEWORK.md`, section 5
- `bankability/framework/assessment-areas.yaml`, `aissociate/framework.json`
- `aissociate/assess.py` (`targets`, `view`), `aissociate/__main__.py`, `aissociate/pages.py`
- `bankability/CHANGES.md`, version 6.0.0
