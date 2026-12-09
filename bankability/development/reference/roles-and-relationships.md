---
title: Role and link
about: concept
---

# Role and link

## What it is

A link records how two subjects of a deal relate, and a role is the end of a link. A party stays one record when its role changes, and the checks follow the role.

## What we know

**In the paper.** A relationship has an identity of its own, with participants in named roles, an object, terms, an effective period and evidence (paper, Annex A.2 and A.3). A documented link is not an inferred dependency, and owning shares does not establish control or access to cash (paper, Annex A.3).

**In the list and the tool today.** `bankability/ontology/link-types.yaml` holds 21 kinds of link. 14 give a role through `role_from` or `role_to`, such as borrower from `borrows`. Seven give none, such as `member_of`. [Reliance](sources-of-repayment.md) gives the checks each brings. `counts_for` is set on six kinds: `borrows`, `guarantees`, `supports` and `secures` count for a facility, `completion_support` for a facility or a project, `owns` for a party or a group. A link gives its role only where neither it nor an end has ended and it points at a kind it counts for (`aissociate/assess.py`). So a `guarantees` link from a person to the borrower, for debt that already exists, gives no guarantor role (`tests/test_tool.py`, `test_who_is_asked`).

A link has an ID starting with `R`, a `from`, a `type` and a `to`, and may have `state`, `why`, `source` and `note` (`aissociate/store.py`). It starts `proposed`, becomes `confirmed` or `ended`, and counts while proposed. In Cedar Foods, `R-002`, a guarantee from the unnamed `P-002`, is proposed.

**In the guide.** A link needs a `why`. A link that is the AI assistant's inference stays `proposed`, says so and names its fact (`references/recording.md`).

## Assumptions and open points

- A link has two ends. A guarantee of existing debt has no identity of its own: it is a fact about a `lends_to` link (paper, Annex A.3).
- A link has no effective period or terms of its own: they are facts about it.
- A reading: `proposed` holds both a documented link not yet confirmed and an inferred dependency, which the paper keeps apart.
- Proposal: a field on a link saying documented or inferred, tried on one invented deal.
- Distributions and exposure to a driver have no kind of link. See [driver](risk-driver.md) and [the ontology in one flat folder](../decisions/ontology-one-flat-folder.md).

## Sources

- Paper, Annex A.2 and A.3.
- `bankability/ontology/link-types.yaml`.
- `aissociate/assess.py`, `aissociate/store.py`, `tests/test_tool.py`.
- `docs/design.md`, section 5.3.
- `skill/aissociate/references/recording.md`.
