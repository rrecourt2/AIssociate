---
title: Open questions
about: explanation
group: development
order: 2
---

# Open questions

Several questions of method are unresolved, and some of them have held back parts of the design that the paper describes. Each is set out below with what is undecided, what has been tried, and where the detail is. The smaller proposals on the reference and topic pages are grouped on [What the pages propose](../research/proposals-by-theme.md), and [the feedback on the paper](../paper-feedback.md) records where the methodology was unclear or hard to apply.

## How much of a population a test has seen

A statement about every member of a set, such as every required safety guard or every year of operating profit, can be contradicted by one case and confirmed only when the whole set has been examined on reliable evidence ([paper](../methodology.md), section 6). The record has no place for that: an answer does not say how much of the set it covers. A design that let an answer carry "tested 11 of 12" has been drawn up and is not built, because a favourable answer on part of a set would then count as an answer, and a topic could look settled on what nobody had seen. Whether to wait is the owner's decision to take. Today the test stays open and the figures go into the record. Undecided: whether coverage belongs to an answer, a check or a topic, who defines the set, and what complete means where no register exists, as with related parties ([coverage is not built yet](../decisions/coverage-is-not-built-yet.md)).

## Human review of an answer

The paper asks that a reviewed answer keep its reviewer, date and scope, and that a later change proposed by an AI assistant not replace it silently. A design in which a change to a reviewed entry kept both versions and marked the check as conflicting until a person settled it was attacked and failed on four practical points; a reviewer also noted that it would make a check wait for a sign-off, which the paper rules out. Three questions come first: what is reviewed (an entry in the record, one answer to a check, or a topic's result), which version answers the check while the two disagree, and whether a change to a reviewed answer is refused or flagged ([human review waits for three answers](../decisions/human-review-waits-for-three-answers.md)).

## Materiality

Nothing records that a risk was judged immaterial, and a threshold on a risk signal, such as a tenth of debt in a foreign currency, keeps its test from being asked below it, although the paper lets size guide priority and not exclusion. Whether materiality applies to a necessary condition at all is also undecided. The question has a page of its own, with the alternatives and what each would cost: [When is a risk too small to pursue?](../research/when-is-a-risk-too-small-to-pursue.md) The rules as they stand are under [Materiality](../reference/materiality.md).

## Where the period of a statement is kept

A statement concerns a date or a period: a margin over five years, a fall of the currency in its worst twelve months, a target by a date. No field holds it. The stage by which a topic is ideally answered is a target for the work, and the period lives in the wording of the checks ([testable statement](../reference/testable-statement.md)).

## Whether an analyst's own observation counts like a report

What an analyst saw on a site visit, or wrote in a note, counts as stated evidence where a check lists it so, which makes a favourable answer resting on it reported only. An observation by a trained person is not the same as a company's account of itself, and it is not a document either. How it should count is open ([reported only](../reference/reported-only.md)).

## Risk drivers shared by several exposures

On Cedar Foods the drought raised the price of milk and the dry season cuts the volume delivered: two exposures to one driver, recorded as two entries that nothing connects. The paper treats a driver as something in its own right, so that exposures to the same shock can be tested together. A kind of entity for a driver and a relationship for exposure to it are proposed, to be tried on Cedar first. Where the shock and its severity are recorded, given that the institution sets severity, is undecided ([risk driver](../reference/risk-driver.md)).

## Hypotheses and investigations in the record

An explanation from management, the hypothesis it suggests and the evidence that would settle it are held today in the prose of the wiki, as open points. The record holds the statement, the checks and the questions, but not the thread between them. Whether the record needs hypotheses and investigations as objects of their own, and how little structure would be enough, has not been tried.

## Financing alternatives

A deal has one loan under review. Comparing it with a loan in another currency, a different borrower or a different security package, each with its own checks, set-asides and legal opinions, is not possible today. A legal opinion on one borrower should not carry over to another, and the record would need to keep that apart. A model of financing structures under consideration, and of an inquiry that runs across parties, is proposed and not built ([Financing alternatives and investigations](../decisions/financing-alternatives-and-investigations.md)).

## The licence

The licence of the framework and the tool is under discussion. The MIT licence is proposed. The paper gives the aim: to make Bankability open source, so that anyone can adapt it to their own methods and requirements ([paper](../methodology.md), version 78, section 10).

## Where experience would help

The questions above are of method, and several turn on how practitioners already work. Three would gain most from it: how a credit or risk team decides that an unmet condition is not material, what an E&S or audit team treats as complete coverage where no register exists, and what a credit team would want a review of an answer to mean. A worked example from practice, with its names removed, would be more useful than a general view. It can be raised as an issue in [the repository](https://github.com/rrecourt2/AIssociate/issues). Confidential material should not be posted there: [How the wikis relate](how-the-wikis-relate.md) says what is public and what stays private.
