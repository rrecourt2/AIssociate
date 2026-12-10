---
title: Financing alternatives and investigations
about: decision
status: proposed
date: 2026-12-10
---

# Financing alternatives and investigations

## What it is

A proposal, not built: one investment could hold several financing structures that are under consideration, and an inquiry that runs across parties could have a status of its own. The owner's editorial guide asks for both. Framework 6.0.0 and tool 0.14.0 built neither.

## What we know

**The problem.** An investigation can change the transaction. The company first proposed as the borrower may turn out to be a supplier to a better borrower, and two structures may be looked at side by side. What is known about the business is the same under each of them. What a test shows may not be: a test of debt service on a loan in euros says little about a loan in shillings. The paper has a company "explore alternative structures" before it approaches a lender (paper, section 7).

**Today.**

- A deal folder holds one record, and a role holds for the whole of it. The tool works out once who holds which role, from the relationships that count (`aissociate/assess.py`, `roles`). If two structures were recorded in one folder, a company that borrows under one and only supplies under the other would hold the role of borrower throughout.
- A facility is an entity, and a record can hold several. Nothing groups facilities into a structure, gives a structure a status, or keeps an answer for one structure apart from the answers for another.
- Two structures therefore need two deal folders today, with each source filed and recorded twice.
- An inquiry across parties already has a place: a page under `topics/` in the investment wiki, whose top lines name the entities and the topics it is about (`skill/aissociate/references/pages.md`, "Which pages"). It has no status, and no list shows which inquiries are open.

**Proposed**, from the owner's guide and in our words:

1. A financing alternative is an entry of its own in the record: an ID, a title, the facilities and the relationships that belong to it, and a status. The status is draft, under consideration, preferred, no longer considered or approved. Preferred and approved come from a recorded decision of a person, never from the tool or the AI assistant.
2. A role that rests on a relationship of one alternative holds in that alternative only.
3. An answer whose meaning depends on the structure is recorded for that alternative. Everything else is recorded once and shared.
4. An investigation starts as a page, as it does today, with a status in its top lines and a list that the tool writes. It becomes an entry in the record only when the tool needs it for scope or for next steps.

**Why it was not built with the new names.** Three rules speak against building it without a case. The investment wiki changes only when a trial shows a problem ([The wiki of a deal stays as it is](the-deal-wiki-stays.md)). A definition is added when a check, an investigation or a consistency rule needs it ([The methodology develops the ontology](the-ontology-follows-the-methodology.md)). And a change is one idea, tried on a case (`AGENTS.md`, "The loop"). No example here has two structures: Cedar Foods has one loan. The guide itself calls this part a proposal for a pilot.

**What it would cost.** Not measured. It needs a new format of the record with a step in `upgrade`, roles and statuses worked out by alternative in `aissociate/assess.py`, and new output in `status` and on the pages. The tool is at its working limit of 2,900 lines. The owner said on 10 December 2026 that the limit can go to 3,000, and it may not pass that without his word. The guide for the AI assistant is within two words of its limit of 14,400 (`AGENTS.md`, "Limits").

## Assumptions and open points

- **For the owner:** whether to build it, and whether the guide for the AI assistant may grow for it. The tool may grow to 3,000 lines. Whether that is enough is not measured.
- **A first step that changes no format:** an invented example with two structures under `examples/`, after the guide's scenario of an importer and a trader, to show where today's tool mixes the roles. Then a status on a page under `topics/`.
- Open: whether an alternative is a table of the record or a kind of entity, and how an earlier answer is marked for review when a structure changes.
- A reading of ours: the investment wiki needs no new shelf for this. An alternative can be described on the page of the opportunity until a trial shows that this is not enough.

## Sources

- `editorial/implementation/WIKI-ARCHITECTURE.md`, in the owner's editorial guide of 9 December 2026, version 0.6
- `aissociate/assess.py`, `roles`
- `skill/aissociate/references/pages.md`, "Which pages"
- [One vocabulary for the framework, the tool and the wiki](one-vocabulary.md)
