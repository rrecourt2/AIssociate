---
title: Inferences that must not be drawn
about: concept
---

# Inferences that must not be drawn

## What it is

An inference that must not be drawn is a conclusion that the record seems to invite but that its evidence does not support.

## What we know

**In the paper.** Only an inference that a relationship's definition supports is valid. Worked examples and cases test the model for inferences it must not draw before it grows (paper, Annex A.3).

**In the list and the tool today.** Each inference, with its guard:

- A shared name is not a shared identity (paper, Annex A.3). The tool keys subjects by ID. Where two subjects that have not ended share a name, it prints each with its ID, as in "Cedar Foods Ltd (P-001)" (`name_of` in `aissociate/pages.py`; CHANGES.md, tool 0.11.0). The note of OBS_SANC_002 checks a name match against birth date, nationality and address.
- Missing facilities leave coverage incomplete (paper, Annex A.3). OBS_DEBT_007 looks for unmentioned borrowings. The guide asks for the whole before a favourable answer.
- Group cash is not the borrower's (paper, Annex A.2, A.3). OBS_GROUP_006, a [risk signal](risk-signal.md), asks what stops cash moving up, and OBS_GROUP_013 tests whether enough comes up. See [Perimeter](analysis-scope.md).
- Owning shares is not control or access to cash (paper, Annex A.2, A.3). `owns` and `controls` are separate kinds of link.
- Sharing a driver is not reliance (paper, Annex A.3). The list has no kind of subject for a [driver](risk-driver.md). A link the AI assistant infers stays `proposed`, and `status` lists it.
- A contract is not willingness to pay (paper, section 4, Annex A.5). CAS_OFFTAKER_CREDIT_001 tests the payment record (OBS_OFFTAKER_004) beside the contract (OBS_OFFTAKER_006).
- A mapping is not compliance (paper, Annex A.4, Annex B). No mapping exists yet, and no guard. See [Index and mapping](index-and-mapping.md).
- Passing tests is not safety (paper, section 6). At best a claim "stands". The tool gives no verdict on the deal.
- Familiarity is not evidence (paper, section 4, Annex A.5). OBS_WAYOUT_002 asks how such businesses usually fail, to say where to look. In the guide, a fact comes from a source.
- A search that found nothing says nothing beyond its scope (paper, section 6, Annex A.3). In the guide, a `nothing_found` fact says what the search missed, and answers a check only where it covered the right record.

## Assumptions and open points

- No public [regression case](test-case.md) tests these. See [regression cases come in two sets](../decisions/regression-cases-in-two-sets.md).
- The tool keeps subjects apart by ID and lists proposed links. Every other guard is a check or a rule of the guide.
- Proposal: an invented case with two parties of one name and a contracted customer that pays late, and what must not be concluded.

## Sources

- Paper, sections 4 and 6, Annex A.2 to A.5, Annex B
- `bankability/ontology/`: link and subject kinds
- `skill/aissociate/SKILL.md` and its references
- `aissociate/assess.py`, `aissociate/pages.py`
