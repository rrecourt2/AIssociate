---
title: Adapting the framework to an institution
about: explanation
group: practice
order: 7
---

# Adapting the framework to an institution

Two lenders can agree on how to test whether a borrower survives a fall in its currency and still disagree on how deep a fall to assume, or on what they would do with the answer. The due diligence framework is written so that institutions can share definitions and tests without sharing their risk appetite or their policies ([paper](../methodology.md), section 5).

## What is common and what is an institution's own

Many checks carry a threshold, and say where it comes from. The currency tests assume a fall as deep as the worst twelve months of the last ten years, and the framework calls that a guide that an institution can replace with its own. The check on hedging treats half or less of the coming year's exposure hedged as a gap, and says that an institution can set its own point. The test, its evidence and its reason are shared. The severity is a matter of policy.

The same separation holds for requirements. A lender's mandate, its exclusion list or its sanctions policy is the institution's. What the framework offers is the check that a requirement can call for, and a way for the institution to make that check compulsory on its deals.

## Groupings are ways in, not a taxonomy

The framework sorts its assessment topics into nine assessment areas, in roughly the order of a credit analysis: the opportunity, environment, business, people and governance, cash flow and debt, liquidity and financial risks, environmental, social and impact, relationships, and the facility. It is a useful grouping, and not a claim about how risks divide in nature. Currency risk sits under liquidity and financial risks; it could as well be read under cash flow. Most areas do one thing beyond grouping: they say whether their topics are asked once of the business whose cash repays the loan, or of each company on its own.

The paper's eight risk families, from economic viability to people and environment, serve a different purpose. They guide a search for risks and are deliberately not data in the framework: nothing is activated by belonging to a family, so the list of families cannot become the boundary of the investigation ([paper](../methodology.md), section 4).

Indexes give other ways into the same topics. The data room says where a client's document belongs, by folder and slot, and the tool uses it to list documents that would help and are not yet in the folder. The memo index places each topic in one part of a credit memo, from the transaction to the decision, so that a deal can be read in the order a committee reads. An institution can give the outline of its own memo instead. An index decides nothing: which checks apply is for the framework, and where a topic stands is for its tests.

## Adjustments

An institution does not edit the framework's files. It keeps its adjustments in a file of its own, which is copied into each deal folder when the deal starts. A deal can have adjustments of its own as well. The tool applies them in order on every run: the base framework, then the institution's adjustments, then the deal's.

An adjustment can add a check or a whole assessment topic, change any field of a check or a topic, set a check aside for now or for this deal, bring it back, or note on an open check what is missing for one company. An institution can also lock a check, and a deal then cannot change it or set it aside. In a deal, every adjustment needs a reason. The guide asks the AI assistant to give a check that a deal adds an identifier that starts with `DEAL_`, so that it is not confused with a check of the framework.

The repository holds an invented example of each. The institution names two stages its own way, calling the concept stage "CIP" and the approval stage "FP", locks the sanctions screening, and lists the fields of its client system that the deal should fill. Cedar Foods' own adjustments defer the topic on insurance until the term sheet is agreed, note that the figure for 2023 revenue is to be asked of the CFO, and add a check of the deal's own: do the supply contracts cap the price of raw milk?

The guide tells the assistant to adjust only when the analyst says so, with the analyst's reason, and to say when an adjustment made for one deal looks like something the institution would want on every deal (`skill/aissociate/references/framework.md`, "Adjusting").

When a newer version of the framework arrives, `upgrade` puts it into the deal folder, applies the adjustments again, and names any adjustment that no longer applies.

## Stages are the institution's to name

The stages of a deal, from lead to exit, carry evidence targets: how strong and how recent evidence should ideally be by each. They are targets, not gates, and an institution can rename them to match its own process without changing what they mean. [What to investigate next](what-to-investigate-next.md) describes how they are used.

## What is not built

Adjustments exist for an institution and for a deal, not for one financing alternative within a deal: comparing two structures, each with its own set-asides, is not possible today. The institution's adjustments carry no version of their own, they can be given only when a deal folder is created, and moving a deal's adjustment up to the institution is done by hand.

There is no mapping to an outside framework, such as an environmental and social standard or an institution's rating template. The paper asks that such a mapping carry its own version, be tied to a specific edition of what it maps, and link to tests rather than only to questions. It also warns that a mapping does not establish compliance ([paper](../methodology.md), Annex A.4).

## Read on

- [When is a check relevant?](when-is-a-check-relevant.md) explains how a locked or added check takes effect.
- [How the wikis relate](how-the-wikis-relate.md) explains which adjustments stay private to an institution.
- Reference: [customising the framework](../reference/customising-the-framework.md), [assessment area](../reference/assessment-area.md), [index and mapping](../reference/index-and-mapping.md), [risk families](../reference/risk-families.md), [data room](../reference/data-room.md).
