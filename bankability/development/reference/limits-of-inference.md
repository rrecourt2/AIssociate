---
title: Limits of inference
about: reference
---

# Limits of inference

A limit of inference marks a conclusion that the record seems to invite but that its evidence does not support.

[How knowledge accumulates](../explanations/how-knowledge-accumulates.md) explains this with an example.

## Rules

- **In the methodology paper.** Only an inference that a relationship's definition supports is valid. Worked examples and cases test the model for inferences it must not draw before it grows (paper, Annex A.3). The paper calls them prohibited inferences.
- **Each inference, with its guard.**
  - **A shared name is not a shared identity** (paper, Annex A.3). The tool keys entities by ID. Where two entities share a name, also where one of them has ended, it prints each with its ID, as in "Cedar Foods Ltd (P-001)". The note of OBS_SANC_002 checks a name match against birth date, nationality and address.
  - **Missing facilities leave coverage incomplete** (paper, Annex A.3). OBS_DEBT_007 looks for unmentioned borrowings. The guide asks for the whole before a favourable answer.
  - **Group cash is not the borrower's** (paper, Annex A.2, A.3). OBS_GROUP_006, a [risk signal](risk-signal.md), asks what stops cash moving up, and OBS_GROUP_013 tests whether enough comes up. See [Analysis scope](analysis-scope.md).
  - **Owning shares is not control or access to cash** (paper, Annex A.2, A.3). `owns` and `controls` are separate types of relationship.
  - **Sharing a risk driver is not a dependency** (paper, Annex A.3). The framework has no kind of entity for a [risk driver](risk-driver.md). A relationship the AI assistant infers stays `proposed`, and `status` lists it.
  - **A contract is not willingness to pay** (paper, section 4, Annex A.5). CAS_OFFTAKER_CREDIT_001 tests the payment record (OBS_OFFTAKER_004) beside the contract (OBS_OFFTAKER_006).
  - **A mapping is not compliance** (paper, Annex A.4, Annex B). No mapping exists yet, and no guard. See [Index and mapping](index-and-mapping.md).
  - **Passing tests is not safety** (paper, section 6). At best a topic is "supported by available evidence". The tool gives no verdict on the deal.
  - **Familiarity is not evidence** (paper, section 4, Annex A.5). OBS_WAYOUT_002 asks how such businesses usually fail, to say where to look. In the guide, an entry comes from a source.
  - **A search that found nothing says nothing beyond its scope** (paper, section 6, Annex A.3). In the guide, a `nothing_found` entry says what the search missed, and answers a check only where it covered the right record.

## Where it is implemented

- `aissociate/pages.py`: `name_of` (`CHANGES.md`, version 0.11.0 of the tool).
- `aissociate/assess.py`: `next_list` adds a line "is proposed, not confirmed" for each relationship in the state `proposed` that still holds.
- `bankability/ontology/`: entity kinds and relationship types.
- `skill/aissociate/SKILL.md` and its references: the guide.

## Open points

- No public [test case](test-case.md) tests these. See [Regression cases come in two sets](../decisions/regression-cases-in-two-sets.md).
- The tool keeps entities apart by ID and lists proposed relationships. Every other guard is a check or a rule of the guide.
- Proposal: an invented case with two parties of one name and a contracted customer that pays late, and what must not be concluded.

## Sources

- Paper, sections 4 and 6, Annex A.2 to A.5, Annex B
- `bankability/ontology/`: entity kinds and relationship types
- `skill/aissociate/SKILL.md` and its references
- `aissociate/assess.py`, `aissociate/pages.py`
