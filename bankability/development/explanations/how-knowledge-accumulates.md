---
title: How knowledge accumulates
about: explanation
group: approach
order: 7
---

# How knowledge accumulates

An investigation produces two kinds of knowledge that need different handling: exact, sourced information that later work will rely on, and an understanding of the business that is written, argued and revised. Bankability keeps the first in a record and the second in a wiki, and ties each statement in the wiki to the record.

## Why the two are kept apart

A figure such as Cedar's borrowings of KES 1,300m at 31 December 2025 has to be exact, has to say where it came from, and has to survive every later draft unchanged. A sentence on Cedar's wiki page, "The contracts with the cooperatives fix how much Cedar takes and leave the price open, so a dry year reaches its costs at once", is different. It joins several facts, it is an interpretation, and it may need rewriting when the contracts arrive.

The paper asks for both: a record that lets a reviewer tell what the evidence establishes from what the analyst inferred, and linked pages that give the investigation a memory beyond any one conversation ([paper](../methodology.md), sections 1 and 2). It adds that the wiki needs less structure than the record ([paper](../methodology.md), Annex A.5). The record can be strict because it holds only what can be checked, and the wiki can hold a hypothesis the record cannot yet support, as long as it says so.

## The record

The record holds the sources, the information taken from them, the companies, people, assets and contracts involved with their relationships, the decisions taken and the questions asked. Every entry has an identifier that does not change: the CFO's account of the margin is F-012 for as long as the deal exists.

Each piece of recorded information names its source and its origin, and may carry a quotation, a value with its unit, and a date. Only the tool writes the record. It refuses an entry that names no source, checks a quotation against the text of its source, and refuses a malformed set of changes whole.

Nothing is deleted. When new information replaces old, the old entry stays, marked as outdated, with a pointer to what replaced it. An entry can be marked as disputed, a source as replaced, a relationship as ended.

Every change adds an entry to a log: who made it, as the caller states it, when, what was added and the earlier value of anything changed. Each log entry carries a fingerprint of the record after the change and the fingerprint of the entry before it, so a change made outside the tool shows when the record is next checked. That reveals tampering and does not prevent it: someone who edits the file and recomputes the fingerprints leaves no trace, and the version history of the storage where the folder lives is the control for that (`docs/audit.md`).

Assessment statuses, open checks and next steps are not stored: the tool works them out from the record on every run.

## The wiki

The investment wiki is a set of linked pages, written by the AI assistant and corrected by the analyst, one for each subject a reader would look up. It is private to the investment, unlike the wiki that holds this page ([How the wikis relate](how-the-wikis-relate.md)). Each page says what the thing is, what is known about it with a citation for each statement, and, separately, the assumptions and open points. On Cedar's page on the second line, the first of them reads: "The additional capacity can be supplied with milk, and its output sold. No evidence yet."

The tool writes some parts of each page: a short summary near the top, the key values under each label, and the sources at the foot. It also writes the contents page, the page of checks, the timeline and a view of the whole wiki for a browser.

The `check` command reads the pages against the record. It reports a citation that leads nowhere, a page with text and no citation, a figure that no cited entry holds, and a citation of an outdated or disputed entry that the sentence does not mark. In the record it reports a quotation that is not in the text of its source. It does not judge whether a sentence says what its sources say. That remains a reader's job.

## What the record does not establish

A record invites conclusions that its evidence does not support, and the paper names several ([paper](../methodology.md), sections 4 and 6 and Annexes A.2 and A.3). A shared name is not a shared identity. Owning shares is not control or access to cash. Group cash is not the borrower's cash. A contract is not proof that the counterparty will pay. Passing the tests defined so far is not safety.

The program guards few of these. It keys every party by its identifier, prints the identifier where two names coincide, and lists the relationships the assistant has only inferred as proposed. The rest are guarded by checks of the framework and rules of the guide, which depend on careful reading.

## Keeping what the assistant reads small

An AI assistant starts each conversation with only what it is given, so what it has to read is kept to what the deal needs now. It never reads the framework whole: the tool shows what applies, and one check or topic in full on request. The guide is a short main file with references read when needed, and the tests hold limits on the words the assistant has to read.

Two economies are ruled out. Context is not saved by hiding what speaks against the deal: an adverse finding and a disputed entry stay in the summary. And it is not saved by thinning the wiki, whose detail is what the next reader, person or assistant, builds on ([saving the AI assistant's context](../decisions/saving-context.md)).

## What the tool does not yet do

Nothing marks a reviewed answer, and the revision of the record on which approval was given is not marked either: the paper asks that findings and source versions used at approval be preserved ([paper](../methodology.md), section 7). The tool keeps no earlier text of a wiki page. That recorded information never comes from a wiki page or a draft is a rule of the guide, which the tool does not enforce.

The precise rules are in the technical reference: [record and wiki](../reference/record-and-wiki.md), [limits of inference](../reference/limits-of-inference.md), [source](../reference/source.md) and [context budget](../reference/context-budget.md). [How the system is built](system-design.md) describes the files and the tests behind them.
