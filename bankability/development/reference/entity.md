---
title: Subject
about: concept
---

# Subject

## What it is

A subject is one of the things a deal is made of: a company or public body, a person, a loan under review, a contract, an asset, a project or a group. Each has an ID, and checks are asked about it.

## What we know

**In the paper.** The common model names kinds of subject that the list does not hold: sets, activities, sites, events and drivers. A legal obligor is kept apart from a reporting group (paper, Annex A.2). Identity is not a name. Each object has a stable ID with a defined scope. Legal entities are matched by authoritative identifiers or corroborating evidence, an uncertain match stays provisional, and merges and splits keep their history (paper, Annex A.3).

**In the list and the tool today.** `bankability/ontology/subject-kinds.yaml` holds seven kinds, each with the first letter of its IDs: party `P`, person `N`, facility `L`, contract `C`, asset `A`, project `J`, group `G`. A subject has a `kind`, and may have `name`, `short`, `note` and `state`, which is `current` or `ended`.

A person is asked only six indicators (`asked_only`), and an asset that is `part_of` another asset is asked nothing (`aissociate/assess.py`, `targets`). A subject's roles come from its [links](roles-and-relationships.md). A subject without a name is a seat nobody holds yet, and its checks wait. In Cedar Foods, `P-002` is the guarantor not yet named, and 55 checks wait for it. An ended subject keeps its facts and is asked nothing (`tests/test_tool.py`, `test_who_is_asked`). Where two subjects that have not ended share a name, the tool prints each with its ID (`CHANGES.md`, 4.5.0).

**In the guide.** Record a person who owns, controls or guarantees. A kind is changed in place, and the ID keeps its letter (`references/recording.md`).

## Assumptions and open points

- Under "Structure still open", `status` prints the bare name of a subject. With two subjects of one name, that line does not say which one is meant.
- A subject has no field for an identifier such as a registration number.
- There is no provisional match, and no merge or split that keeps its history.
- IDs are local to the deal folder. Nothing maps them to an institution's IDs.
- Sets, activities, sites, events and drivers are not kinds. A site is recorded as an asset. See [driver](risk-driver.md) and [the ontology in one flat folder](../decisions/ontology-one-flat-folder.md).
- Proposal: an optional list of identifiers on a subject, each with its scheme, tried on the parties of one invented deal.

## Sources

- Paper, Annex A.2 and A.3.
- `bankability/ontology/subject-kinds.yaml`.
- `aissociate/store.py`, `aissociate/assess.py`, `aissociate/pages.py`, `tests/test_tool.py`.
- `docs/design.md`, section 5.3.
- `skill/aissociate/references/recording.md`.
