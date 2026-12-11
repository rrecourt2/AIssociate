---
title: Assessment area
about: reference
---

# Assessment area

An assessment area is one of the nine groups into which the framework sorts its assessment topics, in the order of a credit analysis. [Adapting the framework to an institution](../explanations/adapting-the-framework.md) explains this with an example.

## Rules

- **In the methodology paper.** The paper has no assessment areas. The nearest thing is an index, a way into the record that decides no check (paper, Annex A.4). See [Index and mapping](index-and-mapping.md).
- **Membership.** Each topic belongs to one area, and each area to one [analysis level](analysis-levels.md).
- **Fields.** Each area has an `id`, a `title`, an `analysis_level` and, for seven of them, `asked_of`.
- **Order.** An area orders `show <deal> assessments`, `status` and the page of checks, and `status --for <area>` keeps to one. The topics in `status` that need attention come by status instead: adverse finding, then conflicting evidence, then a risk signal, then review required (`CHANGES.md`, version 0.11.0 of the tool).
- **Count by area.** An area's line in `status` counts each topic once, at its worst.
- **Who is asked.** Through `asked_of`, an area also decides who is asked. `repayment_scope` drops a member of a group when the group is itself asked the check. `legal_entity` asks each member of a group in its place, and never the group. See [Analysis scope](analysis-scope.md).

## Where it is implemented

- `bankability/framework/assessment-areas.yaml`: the areas, with their fields.
- `aissociate/framework.json`, version 6.1.0: the counts below.
- `aissociate/assess.py`: `view` (the count of each topic once, at its worst), `targets` (who is asked through `asked_of`).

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

- For Cedar Foods, the line of Cash flow and debt in `status` reads "1 adverse finding, 6 not yet tested".

## Open points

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
