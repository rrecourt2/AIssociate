---
title: How the framework is organised
about: overview
group: practice
order: 4
---

# How the framework is organised

The due diligence framework sets out what a lender or an investor examines before committing money and follows afterwards, and how each point can be tested. It is organised in assessment areas, in the order of a credit analysis: from the financing request to the terms of the facility.

<!-- build:begin framework -->
Version 6.1.1 holds 72 assessment topics in nine assessment areas, with 643 checks. 444 of the checks are conditional: each is asked only when the kind of investment or an earlier answer calls for it.

- **The opportunity**, five topics. What is asked for and what the money will pay for, who and what repayment depends on, what kind of business this is and at what stage, and how the loan is to be repaid. These topics frame the deal before the areas that follow examine its parts.
- **Environment**, four topics. The country, market and rules a business works under. These topics ask whether money can leave the country and claims be enforced there, whether the market pays a price that covers costs and debt, and whether licences, concessions and tariffs last as long as the loan. Price falls are modelled under Projections and downside.
- **Business**, ten topics. How the business earns its money and what it needs to keep earning it: customers, inputs and suppliers, plant and operating assets, and insurance against a large loss. For a project, it also covers feasibility and construction. Farming, food processing and power generation have topics of their own.
- **People and governance**, eleven topics. Who owns and controls the business, where the owners' money comes from, and how it is governed and run. These topics follow the chain of ownership to the people at the top, then look at the shareholders and their funds, at integrity, sanctions, political ties and disputes, and at the board, internal controls and management.
- **Cash flow and debt**, ten topics. What the business has earned, whether its accounts can be trusted, and whether its cash flow carries all its debt over the life of the loan. For a bank, the questions turn to capital, earnings and loan quality. The next twelve months, and particular shocks, are examined under Liquidity and financial risks.
- **Liquidity and financial risks**, six topics. Whether the business can pay what falls due in the coming year, and what a move in exchange rates, interest rates or commodity prices would do to it. These topics look at the next twelve months and at particular shocks. Whether cash flow carries the debt over the life of the loan is examined under Cash flow and debt.
- **Environmental, social and impact**, six topics. How a business affects the environment, its workers, its neighbours and the people in its supply chain, and what that could cost it and its lenders. For a development lender, the area also asks what the loan makes possible that would not otherwise happen, and whether the outcomes agreed for it are reached.
- **Relationships**, twelve topics. The parties a business depends on beyond its own operations: owners and related companies, large customers and suppliers, the firms that build and run a project, other lenders, and those who guarantee or support the debt. The terms and security of the loan itself are examined under The facility.
- **The facility**, eight topics. The loan itself: its terms and price, the covenants that warn and protect, the security behind it, and the legal standing and approvals of those who sign. Each point left open at approval is followed up to its date. Whether cash flow carries the debt is examined under Cash flow and debt.
<!-- build:end -->

The first area and the last concern the transaction itself: what is asked for, and the terms on which it is given. The seven areas in between examine the parties, and one of the seven, Relationships, examines the ties among them. An area also settles of whom its questions are asked. The business and its money are examined once, for the party or group whose cash repays the loan, while ownership, integrity and governance are examined for each company on its own. [Understanding the investment](explanations/understanding-the-investment.md) explains why the two can differ.

## Topics and their checks

Within an area, an assessment topic is one subject of inquiry, such as currency risk, the guarantee, or labour and community. It has a description of what is examined and why, and it states what is tested: a condition that must hold, an assumption about how the business withstands stress, or a target to be reached by a date. [What needs to be true?](explanations/what-needs-to-be-true.md) explains the three and why they fail differently.

Each topic has its checks. Questions establish the facts. A risk signal is a check whose answer points to an exposure and calls for a test. A test is a check whose answer can go against the condition, the assumption or the target, which a risk signal by itself does not. Mitigation checks examine whatever is meant to reduce a risk, because a hedge, a guarantee or a reserve has terms of its own that decide what it is worth ([Addressing risks](explanations/addressing-risks.md)).

Because most checks are conditional, a trading company is not asked about a power purchase agreement, and a business whose debt, inputs and purchase commitments are all in the currency it earns is not put through a currency stress test. [When is a check relevant?](explanations/when-is-a-check-relevant.md) gives the rule.

Each topic names the stage by which it is ideally answered, from screening to monitoring, among nine stages that run from the first lead to exit. The stages are targets for the work and not a sequence: an answer can be recorded at any time. Each stage also sets how strong and how recent the evidence should ideally be, and [What evidence can and cannot establish](explanations/what-does-the-evidence-establish.md) explains how an answer that falls short is shown.

## A starting point for an institution

The framework is a common starting point and not a house policy. An institution adds its own required assessments, names its own stages and sets its own thresholds, and the thresholds in the framework are indicative ([Adapting the framework to an institution](explanations/adapting-the-framework.md)). An investigation is also free to go beyond the framework: a question that it did not anticipate can be added for one deal and followed ([How investigations develop](explanations/how-investigations-develop.md)).

## Where to find it

On the Bankability website, the framework explorer shows every assessment area, topic and check, with filters and search. Every assessment topic also has a page in this wiki, and the [complete index](contents.md#assessment-topics) lists them by assessment area. A topic's page opens with its description, explains the subject and then shows how the framework examines it: what is tested, when the topic matters more, which answers lead to another topic, and every check with the answer it takes and when it is asked.

The framework itself is kept as YAML files under `bankability/framework/` in the repository, and `bankability/README.md` says how a topic and its checks are written. The technical reference defines the terms used here: [types of check](reference/types-of-check.md), [testable statement](reference/testable-statement.md), [stage](reference/stage.md) and [customising the framework](reference/customising-the-framework.md).
