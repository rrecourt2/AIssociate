---
title: The wiki by subject, with four reading areas and no second catalogue
about: decision
status: decided
date: 2026-12-11
---

# The wiki by subject, with four reading areas and no second catalogue

The wiki opens with a short entry point by subject, and its explanations stand in four reading areas. The website's framework explorer is the place to browse assessment areas, topics and checks, so the wiki no longer lists them a second time. A page is edited by an editor who has not seen its drafting, with one writing skill and the owner's own passages as the measure.

## What was decided

**Decided by the owner** on 11 December 2026, in his assignment for the revision of the website and of the wiki's editorial organisation. The assignment went to the wiki and to the website together. How each point was carried out is in the list, and what he has not yet seen is under "Open points".

1. **A curated entry point.** The landing page covers four subjects: how Bankability approaches investigation and knowledge, applying the framework in investment practice, evidence, uncertainty and professional judgment, and research, design decisions and development. Under each it leads to chosen pages in sentences that give a reason to follow the link. It lists nothing in full. The complete index stays a page of its own, which the build writes.
2. **Four reading areas and three catalogues.** The reading areas carry the names of the four subjects: Investigation and knowledge, Applying the framework, Evidence, uncertainty and judgment, and Research and development. The catalogues are the assessment topics, the technical reference and the design decisions. An area has no overview page, and there are no category pages between the landing page and a page of substance. `wiki.json` names each area with its kind.
3. **No second catalogue of the framework.** The explorer on the website is the principal way to browse the framework. The nine pages of the assessment areas and the table of all topics are removed, and [How the framework is organised](../framework.md) explains the organisation without listing the topics. Every assessment topic keeps its page, because that page explains the reasoning behind its checks.
4. **Subjects that a reader recognises.** The title of an explanation is a subject or a question from practice, not a term of the framework. Five pages are new: [The investment lifecycle](../explanations/the-investment-lifecycle.md), [Preparing to raise capital](../explanations/preparing-to-raise-capital.md), [Monitoring an investment](../explanations/monitoring.md), [When can management information be relied upon?](../explanations/relying-on-management-information.md) and [How complete is the evidence?](../explanations/how-complete-is-the-evidence.md). The page on the layers of adjustment is now called [Adapting the framework to an institution](../explanations/adapting-the-framework.md). A reference entry keeps its formal title, because it is the specification and stands apart from the explanation.
5. **One methodology, four applications.** Capital raising, due diligence, monitoring and reporting are presented as applications of one methodology, not as products and not as a fixed sequence. A page says what is built and what is intended, and promises no monitoring or reporting that the tool does not do.
6. **The shape of an explanation.** No two explanations need the same headings. A link stands in the sentence where it helps, and a page has no list of related pages at its end. What the framework and the tool do today, and what is open, come last and apart from the explanation.
7. **Room for figures.** A figure is an image alone in a paragraph, followed by a caption in italics that names its source. No artwork was made, and no page holds a placeholder.
8. **How a page is edited.** One writing skill is the primary one: [Better Writing](https://github.com/forjd/better-writing), in its ordinary pass. Three things are borrowed in our own words: the rules of composition of *The Elements of Style* for cutting, the distinction between preserving an author's voice and conforming to a house style, applied as "preserve" to what the owner wrote, and a last look for the marks of machine writing. `editorial/VOICE.md` holds a few passages that the owner wrote himself, each with its basis, and they outweigh a description of a tone. A substantial public page goes to an editor with a fresh context, who is given the draft, its readers, the facts that must not change, the passages and the skill. The facts are then checked against the repository.
9. **The specific word in the texts of the checks.** Framework 6.1.1 writes "the condition" or "the assumption" where the texts of the checks said "the statement", by the statement type of the topic. The decision of 10 December had set the rule for the pages, and this applies it at the source.

## Why

The owner found the website and the wiki too elaborate, with repetition and a manner of writing that showed its origin. He asked that the wiki "not simply expose the directory structure of the development repository", that it be "worth reading even for someone who is not yet using Bankability", and that the explorer "remain the principal way to browse assessment areas and checks", with the wiki explaining the reasoning behind them. He asked for existing writing skills in place of a growing collection of rules of our own, and for examples of approved writing to carry more weight than a description of the desired voice.

## What it supersedes

- [The wiki in three areas, a description for every topic, and the specific word](the-wiki-in-three-areas.md), in its points 1 and 3: the three areas are now four reading areas and three catalogues, and the page for every assessment area and the overview with the table of topics are removed. Its other points hold: the description of every topic, the shape of a topic's page, the specific word, the three words on the side of the check and the channel for contributions.

## What it cost

- The wiki: eleven pages removed (the nine pages of the assessment areas and the overviews of two areas) and five added. `wiki.json` gives the earlier address of each removed page and the page that takes its place.
- The build: 471 lines, from 496. It no longer writes a page for an assessment area. It prints the roles a topic is asked of in plain words.
- The framework: version 6.1.1. 130 sentences in the texts of 47 topics changed one word. No question, identifier, field or option changed.
- The tool: no line. What an AI assistant reads: unchanged. `status` on the Cedar Foods example stays at 1,456 words.
- The pages that a reader is led through (the landing page, the page on the framework's organisation, the explanations and two research pages): 26 pages and about 25,200 words, with the five new pages among them. Before, with the overviews and the pages of the assessment areas, they were 32 pages and about 30,300 words.

## Not done

- No page of its own for reporting, for environmental and social work, for legal work or for technical assistance. The owner asked for none.
- "Testing assumptions" has no page of its own: [What needs to be true?](../explanations/what-needs-to-be-true.md) covers it.
- The roles in "Asked of" have no title in the ontology. The build shows the identifier with spaces. A title for each role would be an addition to the ontology.
- The texts of the checks speak of "the lender" and "the loan" throughout. Whether they should be worded for other users of the framework is a change to consider one idea at a time.
- The decisions keep the words of their date, so a few of their titles still say "pillar" or "claim" in the complete index.
- The framework writes "percent". British usage would write "per cent". Changing it would alter the wording of three questions.

## Open points

- To confirm: the names of the four reading areas, the five new pages and the new title. The owner asked for the reorganisation and has not yet read the result.
- To confirm: that `editorial/VOICE.md` holds the right passages. Each is his own, taken from the paper or from his assignment.
- To confirm: Better Writing as the one primary skill. The owner named it as the one to evaluate first and left the choice open.
- To confirm: framework 6.1.1. The owner asked that remaining inconsistencies of terminology be resolved at their upstream source. Changing the texts of the checks is our reading of that. The entry for 6.1.0 in `bankability/CHANGES.md` had left the point for him to decide.
- How far the editing went. An editor with a fresh context edited eight pages: the landing page, the page on the framework's organisation, the three pages on the investment lifecycle and the three on evidence. A second reader then checked their statements against the repository, and the corrections were made. Seventeen other pages of the reading areas were brought to the same shape by the AI assistant that had drafted the reorganisation, and not by an editor with a fresh context: the links of their closing lists moved into the text, their closing sections became one, and the headings written as contrasts were reworded. Five research pages, the technical reference and the pages of the assessment topics were not edited again.

## Sources

- The owner's assignment of 11 December 2026.
- `bankability/CHANGES.md`, 6.1.1.
- `bankability/development/wiki.json` and `bankability/build.py`.
- [How this wiki is written](../README.md).
