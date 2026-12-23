---
title: Technical reference
about: overview
---

# Technical reference

Precise definitions for those who work on the framework and the tool. Each entry takes one term and gives its meaning, the rules that hold for it, where it is implemented and what is still open. The entries are short and formal on purpose. The reasoning behind them is in the explanations that [the landing page](index.md) introduces, and an entry links to the explanation that draws on it.

The [vocabulary](reference/vocabulary.md) is the place to start. It gives each word with its meaning, its name in the files and the earlier word it replaced. That makes it the key to the methodology paper and to the design decisions, which keep the words of their date.

<!-- build:begin entries -->
- [Vocabulary](reference/vocabulary.md): The words that the framework, the tool, the guide and this wiki use, each with its meaning, its name in the files and the earlier word it replaced.
- [Analysis levels](reference/analysis-levels.md): Every assessment topic belongs to one of four analysis levels that are kept apart: the deal, each party on its own, the relationships, and the facility.
- [Analysis scope](reference/analysis-scope.md): The analysis scope is the set of entities, relationships, period and assumptions to which a finding or a check applies.
- [Applicability](reference/applicability.md): Applicability says whether a check is relevant to an entity of the deal, excluded, or still unresolved, and why.
- [Assessment and decision](reference/assessment-and-decision.md): The assessment says what the evidence shows about a testable statement, and the decision says what people do about it.
- [Assessment area](reference/assessment-area.md): An assessment area is one of the nine groups into which the framework sorts its assessment topics, in the order of a credit analysis.
- [Assessment status](reference/assessment-status.md): An assessment status says where an assessment topic stands for one entity, on the answers recorded so far.
- [Check](reference/check.md): A check says what needs to be known to examine a testable statement, and what evidence would establish it.
- [Context budget](reference/context-budget.md): The context budget is how much an AI assistant has to read to work on a deal.
- [Customising the framework](reference/customising-the-framework.md): The framework is customised at three levels: the base framework for everyone, the institution's adjustments for all its deals, and the deal's adjustments for one deal.
- [Data room](reference/data-room.md): The data room is an index of the documents that a deal usually needs, by folder, sub-folder and slot.
- [Dependencies between checks](reference/dependencies-between-checks.md): A dependency between checks says how one check bears on another: whether it decides that the other applies, strengthens its evidence, sets its priority, or makes it wait.
- [Discovery](reference/discovery.md): A discovery check finds out what is in the deal and which checks apply to it.
- [Entity](reference/entity.md): An entity is one of the things a deal is made of: a company or public body, a person, a loan under review, a contract, an asset, a project or a group.
- [Evidence quality](reference/evidence-quality.md): How strong and how recent the evidence behind an answer is, measured against the target for the stage of the investment.
- [Falsification](reference/falsification.md): Falsification is testing a condition, assumption or target about this business by looking for the evidence that would show it to be false, instead of inferring the truth from the category the business belongs to.
- [Human review](reference/human-review.md): Human review is the record of who checked an answer, when and on what scope, kept apart from who wrote it.
- [Index and mapping](reference/index-and-mapping.md): An index is a way into the record from where a reader starts, and not another assessment.
- [Information and inference](reference/information-and-inference.md): The record keeps what a source says apart from what someone concludes from it.
- [Initial screening](reference/initial-screening.md): Initial screening is the set of checks that carry no condition and are asked of every deal.
- [Limits of inference](reference/limits-of-inference.md): A limit of inference marks a conclusion that the record seems to invite but that its evidence does not support.
- [Materiality](reference/materiality.md): Materiality says whether a risk matters for this deal: material, immaterial or uncertain.
- [Measurement](reference/measurement.md): A measurement is a value with its entity, definition, unit, date or period and reporting boundary.
- [Mitigation measure](reference/mitigation-measure.md): A mitigation measure is an action or arrangement that limits the damage if a risk comes true.
- [Objective](reference/objective.md): The objective of a testable statement is the aim or the obligation the statement is about, and whose it is.
- [Reassessment](reference/reassessment.md): Reassessment is looking at a result again because something it depends on has changed.
- [Record and wiki](reference/record-and-wiki.md): The record holds what is known about a client and its loans, and the investment wiki explains what is understood and cites the record.
- [Reported only](reference/reported-only.md): Reported only is the mark on a favourable answer to a test that rests only on what a party says of itself, or only on evidence the check lists as stated.
- [Requirement](reference/requirement.md): A requirement is a law, a policy or a standard that the lender must meet, and it is the second reason for a check to apply.
- [Risk driver](reference/risk-driver.md): A risk driver is a price, a rate, a policy, a hazard or another external condition that several exposures share.
- [Risk families](reference/risk-families.md): The risk families are the eight broad headings under which the paper guides the search for risks.
- [Risk signal](reference/risk-signal.md): A risk signal is an observation that gives a reason to look more closely at a testable statement, such as an exposure, a concentration or a mismatch.
- [Roadmap](reference/roadmap.md): The Bankability roadmap is advice on what to investigate or improve next on a deal, drawn from the record and the investment wiki.
- [Roles and relationships](reference/roles-and-relationships.md): A relationship records how two entities of a deal relate, and a role is the end of a relationship.
- [Source](reference/source.md): A source is a document, a call, an email or a note that recorded information comes from.
- [Sources of repayment](reference/sources-of-repayment.md): The sources of repayment are what repayment of the loan depends on: a primary and a secondary source of repayment, each pointing at something in the structure of the deal.
- [Stage](reference/stage.md): A stage is a point in the life of a deal, from the first lead to exit, that sets an evidence target.
- [Test](reference/test.md): A test is a check whose answer can show a testable statement to be false, or evaluate it under explicit assumptions.
- [Test case](reference/test-case.md): A test case is a deal with what the tool must report on it and what must not be inferred from it.
- [Test coverage](reference/test-coverage.md): Test coverage says how much of a set a test has examined.
- [Testable statement](reference/testable-statement.md): A testable statement defines a condition, assumption or target that evidence or a specified model can challenge.
- [Types of check](reference/types-of-check.md): The type of a check is the part it plays in testing a testable statement.
<!-- build:end -->

## Elsewhere

- The [complete index](contents.md) lists every page of the wiki, with the identifier of each assessment topic.
- [How the system is built](explanations/system-design.md) says what each part of the framework and the tool is, and where it is specified.
- `bankability/README.md` in the repository gives the fields of the framework's files, and `bankability/FRAMEWORK.md` the rules by which the tool assesses a topic.
