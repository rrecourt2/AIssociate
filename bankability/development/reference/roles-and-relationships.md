---
title: Roles and relationships
about: reference
area: understanding
---

# Roles and relationships

## What it is

A relationship records how two entities of a deal relate, and a role is the end of a relationship. A party stays one record when its role changes, and the checks follow the role. [Understanding the investment](../explanations/understanding-the-investment.md) shows roles and relationships on an invented deal.

## What we know

**In the paper.** A relationship has an identity of its own, with participants in named roles, an object, terms, an effective period and evidence (paper, Annex A.2 and A.3). A documented relationship is not an inferred dependency, and owning shares does not establish control or access to cash (paper, Annex A.3).

**In the framework and the tool today.** `bankability/ontology/relationship-types.yaml` holds 21 types of relationship. 14 give a role through `role_from` or `role_to`, such as borrower from `borrows`. Seven give none, such as `member_of`. [Sources of repayment](sources-of-repayment.md) gives the checks each brings. `counts_for` is set on six types: `borrows`, `guarantees`, `supports` and `secures` count for a facility, `completion_support` for a facility or a project, `owns` for a party or a group. A relationship gives its role only where neither it nor an end has ended and it points at a kind it counts for (`aissociate/assess.py`). So a `guarantees` relationship from a person to the borrower, for debt that already exists, gives no guarantor role (`tests/test_tool.py`, `test_who_is_asked`).

A relationship has an ID starting with `R`, a `from`, a `type` and a `to`, and may have `state`, `why`, `source` and `note` (`aissociate/store.py`). It starts `proposed`, becomes `confirmed` or `ended`, and counts while proposed. Since version 6.0.0 the record keeps them in the table `relationships`. In Cedar Foods, `R-002`, a guarantee from the unnamed `P-002`, is proposed.

**In the guide.** A relationship needs a `why`. A relationship that is the AI assistant's inference stays `proposed`, says so and names its entry (`skill/aissociate/references/recording.md`).

## Assumptions and open points

- A relationship has two ends. A guarantee of existing debt has no identity of its own: it is an entry about a `lends_to` relationship (paper, Annex A.3).
- A relationship has no effective period or terms of its own: they are entries about it.
- A reading: `proposed` holds both a documented relationship not yet confirmed and an inferred dependency, which the paper keeps apart.
- Proposal: a field on a relationship saying documented or inferred, tried on one invented deal.
- Distributions and exposure to a risk driver have no type of relationship. See [Risk driver](risk-driver.md) and [the ontology in one flat folder](../decisions/ontology-one-flat-folder.md).

## Sources

- Paper, Annex A.2 and A.3.
- `bankability/ontology/relationship-types.yaml`.
- `aissociate/assess.py`, `aissociate/store.py`, `tests/test_tool.py`.
- `docs/design.md`, section 5.3.
- `skill/aissociate/references/recording.md`, "Entities and relationships".
- `bankability/CHANGES.md`, version 6.0.0.
