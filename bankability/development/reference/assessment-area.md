---
title: Pillar
about: concept
---

# Pillar

## What it is

A pillar is one of the nine parts into which the list groups its claims, in the order of a credit analysis. Each indicator belongs to one pillar, and each pillar to one [layer](analysis-levels.md).

## What we know

**In the paper.** The paper has no pillars. The nearest thing is an index, a way into the record that decides no check (paper, Annex A.4). See [Index and mapping](index-and-mapping.md).

**In the list and the tool today.** The pillars are in `bankability/ddq/pillars.yaml`, each with an `id`, a `title`, a `layer` and, for seven of them, `asked_of`. Counts from `aissociate/standard.json`, version 5.0.0.

| Pillar (`id`) | Layer | `asked_of` | Claims | Checks |
|---|---|---|---|---|
| The opportunity (`deal`) | deal | none | 5 | 45 |
| Environment (`environment`) | party | perimeter | 4 | 36 |
| Business (`business`) | party | perimeter | 10 | 98 |
| People and governance (`governance`) | party | entity | 11 | 88 |
| Cash flow and debt (`cash_flow`) | party | perimeter | 10 | 84 |
| Liquidity and financial risks (`liquidity`) | party | perimeter | 6 | 58 |
| Environmental, social and impact (`es_impact`) | party | perimeter | 6 | 49 |
| Links (`links`) | link | perimeter | 12 | 112 |
| The facility (`facility`) | facility | none | 8 | 70 |

A pillar orders `show <deal> claims`, `status` and the page of checks, and `status --for <pillar>` keeps to one. The claims in `status` that need attention come by state instead: challenged, then contested, then under a risk signal, then to look at again (CHANGES.md, tool 0.11.0). A pillar's line in `status` counts each claim once, at its worst (`view` in `aissociate/assess.py`). For Cedar Foods, the line of Cash flow and debt reads "1 challenged, 6 not tested".

Through `asked_of`, a pillar also decides who is asked (`targets` in `aissociate/assess.py`). `perimeter` drops a member of a group when the group is itself asked the check. `entity` asks each member of a group in its place, and never the group. See [Perimeter](analysis-scope.md).

## Assumptions and open points

- What was decided on it on 1 December 2026, and what was rejected: [who is asked stays with the pillar](../decisions/who-is-asked-stays-with-the-pillar.md).
- In the paper an index does not decide who is asked. Here the pillar does: see [the stages and the pillars stay with the DDQ](../decisions/stages-and-pillars-stay-with-the-ddq.md).
- `FRAMEWORK.md` section 5 calls pillar 0 "The deal" and gives pillar 6 the layer "Party and deal". `pillars.yaml` has "The opportunity" and `party`.
- Proposal: move `asked_of` from the pillar to the indicator for one pillar, such as `governance`, and compare the checks `status` lists for Cedar Foods before and after.

## Sources

- Paper, Annex A.4
- `bankability/FRAMEWORK.md`, section 5
- `bankability/ddq/pillars.yaml`, `aissociate/standard.json`
- `aissociate/assess.py` (`targets`, `view`), `aissociate/__main__.py`, `aissociate/pages.py`
