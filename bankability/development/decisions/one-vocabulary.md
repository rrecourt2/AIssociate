---
title: One vocabulary for the framework, the tool and the wiki
about: decision
status: decided
date: 2026-12-09
---

# One vocabulary for the framework, the tool and the wiki

## What it is

The framework, the tool, the record, the guide and this wiki use one set of words, which the page [Vocabulary](../reference/vocabulary.md) gives. Since framework 6.0.0, tool 0.14.0 and record format 2, the framework's files and fields, the record's tables, and the tool's commands, states and statuses carry those words.

## What we know

**Decided by the owner** on 9 December 2026, with an editorial guide that fixes the words and asks that the files and the fields follow them.

**Why.** The earlier words grew with the development: claim, indicator, pillar, layer, subject, link, fact, the standard. A lender or an analyst who read a page for the first time had to learn them before the argument could be followed. Some also said more than was meant. An entry in the record was called a fact although a source merely reports it. A topic "stood" or was "challenged", which reads as a judgment although the tool only counts answers. And "claim" already means something else in a legal or an insurance document.

**What changed.**

- The words, which the vocabulary page lists with the earlier word beside each.
- The framework: `bankability/framework.yaml` and `bankability/framework/`, with `assessment-areas.yaml` and `assessment-topics/`, the ontology's `entity-kinds.yaml` and `relationship-types.yaml`, and the fields of a topic and of a check. No check was removed, no identifier changed, and no question changed its meaning.
- The record: format 2, with the tables `recorded_information`, `entities` and `relationships`. `upgrade` brings a deal folder of an earlier version to it and keeps the earlier record beside the new one.
- The tool: the commands `show <deal> assessments`, `information`, `entities` and `relationships`, and the states and statuses it prints.
- This wiki: explanatory pages by reader area under `explanations/`, the pages of the concepts as short reference pages under `reference/`, and the pages of the topics under `assessment-topics/`.

**What it supersedes.** [Names](names.md) kept the word "standard" in the names of files and in the tool's messages, and called the list of checks the Bankability DDQ. Both give way: the files and the messages say "framework", and the list is the Bankability due diligence framework. The rest of that page holds: the product is the AIssociate plugin, and Bankability is the whole of the first part of the repository.

**What holds.** Every other decision stands as it was taken. Each keeps the words of its date and is cited by its own title. Two of them name things that have a new name:

- [The stages and the pillars stay with the DDQ](stages-and-pillars-stay-with-the-ddq.md): the two files are now `bankability/framework/stages.yaml` and `bankability/framework/assessment-areas.yaml`, still with the checks.
- [The wiki of a deal stays as it is](the-deal-wiki-stays.md): it is now called the investment wiki. Its pages, their sections and the parts the tool writes are as they were.

**Not done.** Two vocabularies side by side. The tool reads an earlier name only to bring an earlier deal folder or an institution's file up to date.

## Assumptions and open points

- Superseded in one point on 10 December 2026: the specific word is now used where it is meant. See [The wiki in three areas, a description for every topic, and the specific word](the-wiki-in-three-areas.md).
- **A reading of ours, for the owner to confirm:** on the page of a topic and inside the checks, the sentence is "the statement" and the unit "the topic", also where the statement type would allow "the condition" or "the assumption". Those two words already name parts of a check: the condition under which it is asked, and the answer it assumes. On 10 December 2026 the owner left this to our recommendation, so the two words stand.
- The paper keeps its words until its author writes a new version. [Feedback on the methodology paper](../paper-feedback.md) lists the words that changed.
- The open points of [Names](names.md) on wordings that read as one institution's stay open.
- The identifiers keep `CAS_`, `OBS_` and `F-`. Changing them would break every record and every page that cites one.

## Sources

- The owner's editorial guide of 9 December 2026, version 0.6. It is not in the repository. Since 10 December 2026 it is, in `editorial/`.
- `bankability/CHANGES.md`, 6.0.0
- [Vocabulary](../reference/vocabulary.md)
