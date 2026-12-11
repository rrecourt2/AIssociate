---
title: Entity
about: reference
---

# Entity

An entity is one of the things a deal is made of: a company or public body, a person, a loan under review, a contract, an asset, a project or a group. Each has an ID, and checks are asked about it. [Understanding the investment](../explanations/understanding-the-investment.md) explains this with an example.

## Rules

- **In the methodology paper.** The common model names kinds of entity that the framework does not hold: sets, activities, sites, events and risk drivers. A legal obligor is kept apart from a reporting group (paper, Annex A.2). Identity is not a name. Each object has a stable ID with a defined scope. Legal entities are matched by authoritative identifiers or corroborating evidence, an uncertain match stays provisional, and merges and splits keep their history (paper, Annex A.3).
- **Kinds.** There are seven kinds, each with the first letter of its IDs: party `P`, person `N`, facility `L`, contract `C`, asset `A`, project `J`, group `G`.
- **Fields.** An entity has a `kind`, and may have `name`, `short`, `note` and `state`, which is `current` or `ended`.
- **Who is asked.** A person is asked only six assessment topics (`asked_only`), and an asset that is `part_of` another asset is asked nothing (`aissociate/assess.py`, `targets`).
- **Roles.** An entity's roles come from its [relationships](roles-and-relationships.md).
- **No name.** An entity without a name is a seat nobody holds yet, and its checks have the state `awaiting_entity`, shown as "awaiting a named entity".
- **Ended.** An ended entity keeps its recorded information and is asked nothing (`aissociate/store.py`, `live`; `tests/test_tool.py`, `test_who_is_asked`).
- **Shared names.** Where two entities share a name, also where one of them has ended, the tool prints each with its ID (`CHANGES.md`, version 4.5.0; `aissociate/pages.py`, `name_of`).
- **In the guide.** Record a person who owns, controls or guarantees. A kind is changed in place, and the ID keeps its letter (`references/recording.md`, "Entities and relationships").

## Where it is implemented

- `bankability/ontology/entity-kinds.yaml` holds the seven kinds. In the record they are the table `entities`.
- `aissociate/assess.py`: `targets`, who is asked.
- `aissociate/store.py`: `live`, the entities not ended.
- `aissociate/pages.py`: `name_of`, the name printed with the ID.
- Cedar Foods: `P-002` is the guarantor not yet named, and 59 checks await it.

## Open points

- Under "Structure still open", `status` prints the bare name of an entity in the line of a called-for relationship. With two entities of one name, that line does not say which one is meant.
- An entity has no field for an identifier such as a registration number.
- There is no provisional match, and no merge or split that keeps its history.
- IDs are local to the deal folder. Nothing maps them to an institution's IDs.
- Sets, activities, sites, events and risk drivers are not kinds. A site is recorded as an asset. See [Risk driver](risk-driver.md) and [the ontology in one flat folder](../decisions/ontology-one-flat-folder.md).
- Proposal: an optional list of identifiers on an entity, each with its scheme, tried on the parties of one invented deal.

## Sources

- Paper, Annex A.2 and A.3.
- `bankability/ontology/entity-kinds.yaml`.
- `aissociate/store.py`, `aissociate/assess.py`, `aissociate/pages.py`, `tests/test_tool.py`.
- `docs/design.md`, section 5.3.
- `skill/aissociate/references/recording.md`.
- `bankability/CHANGES.md`, version 6.0.0.
