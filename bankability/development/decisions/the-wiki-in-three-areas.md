---
title: The wiki in three areas, a description for every topic, and the specific word
about: decision
status: decided
date: 2026-12-10
---

# The wiki in three areas, a description for every topic, and the specific word

The development wiki is organised for the people who read it, in three areas with a technical reference behind them. Every assessment topic opens with a description in the language of practice, and what is tested stays beneath it. In prose the specific word is used: a condition, an assumption, a target, a hypothesis.

## What was decided

**Decided by the owner** on 10 December 2026. His brief of that day asked for the editorial organisation of the wiki to be reconsidered, and he approved the proposal that answered it the same evening.

1. **Three areas.** Understanding Bankability, Due diligence framework, and Research and development. The landing page gives an orientation, one example and chosen ways into each area. The complete index moves to a page of its own, [Contents](../contents.md), which the build writes and from which the website builds its menu. The reference pages become a technical reference, reached from the explanations that draw on them. No existing page changes its address.
2. **A description for every assessment topic**, as a field of the framework. It says in 40 to 70 words what is examined and why, from the subject's side, and it need not be falsifiable. The condition, the assumption or the target stays beneath it, with its type and its checks, unchanged. `bankability/README.md` gives the rule ("Writing a description").
3. **A page for every assessment area**, written by the build from the framework, and an overview of the whole framework.
4. **Kinds of page, each with its own shape.** A topic's page explains its subject under headings of its own, then shows how the framework examines it, then says what is open, and keeps its development notes apart. The five fixed parts ("What it is", "At a glance", "What we know", "Assumptions and open points", "Sources") no longer apply to every page. They stay on the decisions, and on a reference entry until it is brought to its new shape.
5. **The specific word.** "Condition", "assumption" and "target" for what a topic tests, by its statement type. "Testable statement" is the technical name that covers the three, and the name of the field. "Hypothesis" is used in prose for a tentative explanation that an investigation is testing. It is not yet an object in the record.
6. **Three words on the side of the check**, so that "condition" and "assumption" have one meaning each. A check is "asked when" something holds, and is a "conditional check": its `when` is not called a condition. An answer that goes against what a check expects is an "adverse answer". "Threshold" replaces "reference point" for the level at which an answer counts against a condition or an assumption.
7. **A channel for contributions**, named on the page of an open question only: the repository's issues, with the note that confidential material should not be posted there.

## Why

The wiki read like a published development repository. Its landing page listed every page. 68 of the 72 topic pages opened with "The lender relies on", and 154 pages carried the same five parts. A topic had a testable statement and nothing that said in ordinary language what it investigates and why. The owner's brief names each of these, and asks that a page about currency risk help someone understand currency risk.

The words follow from the same brief. It asks for "condition", "assumption", "hypothesis", "testable statement" or "target", depending on what is actually meant, and for familiar investment language.

## What it supersedes

- [One vocabulary for the framework, the tool and the wiki](one-vocabulary.md), in one point: "the statement" and "the topic" no longer stand as shorthand where the specific word is meant. Everything else on that page holds.
- [A wiki of the development, with a page for every claim](development-wiki.md), in the shape of its pages and in its contents page. The wiki still has a page for every assessment topic, and the work is still built from it.

## What it cost

- The framework: one new field on each of the 72 topics, about 4,900 words of description in all, and nine descriptions of assessment areas rewritten. Framework 6.1.0. No check and no identifier changed for it. Six lines of notes say "threshold" where they said "reference point".
- The build: 143 lines on top of 353, for the parts it now writes and for four new checks of the wiki.
- The tool: no line. One message says "threshold". The guide: one word changed.
- What an AI assistant reads: `status` is unchanged. The description of a topic is not printed by the tool.

## Not done

- The field of a check that holds the answer it expects keeps the name `assumption`. Renaming it would send every deal folder through `upgrade` a second time in a month, for a word that a reader of the wiki does not see.
- The methodology paper keeps its own words, and so does every decision before this one. [Vocabulary](../reference/vocabulary.md) gives today's word for each.
- Financing alternatives and investigations stay [a proposal](financing-alternatives-and-investigations.md). Technical assistance, grants and the preparation of a financing have no page.

## Open points

- To confirm: the descriptions of the 72 topics and of the nine assessment areas. They were written and checked against the checks overnight, and the owner has not yet read them.
- To confirm: whether "review functionality" in the brief meant the website's review mode, which the owner had taken out of the site the same day, or the readable pages and labelled open points, which are kept.
- Superseded on 11 December 2026 in its points 1 and 3: the three areas are now four reading areas and three catalogues, and the pages of the assessment areas are removed. See [The wiki by subject, with four reading areas and no second catalogue](the-wiki-by-subject.md).

## Sources

- The owner's brief of 10 December 2026, and his approval of the proposal that evening.
- `editorial/`, the owner's editorial guide, version 0.6.
- `bankability/CHANGES.md`, 6.1.0.
