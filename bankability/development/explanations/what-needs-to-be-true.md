---
title: What needs to be true?
about: explanation
group: approach
order: 3
---

# What needs to be true?

A loan depends on several things being true at once, and they are not the same kind of statement. Some are conditions that can be observed, some are assumptions about what would happen under stress, and some are targets to be reached by a date. Each kind is tested differently, and when one turns out false the consequence differs too.

## Three statements about one loan

Take Cedar Foods. For the loan to work, Cedar must exist in law, be in good standing and have the power to sign the loan agreement. That is a condition: if it fails, the loan cannot be made as proposed, and an extract from the company registry or a legal opinion settles it.

Cedar's largest customer, Bluegate, bought 31% of its revenue in 2025. The lender needs Cedar's cash flow to cover its debt service even if Bluegate's orders fell away or went unpaid. That is an assumption about resilience. It does not say that Bluegate will leave. It says what must still hold if it does, and it is tested in a model: take away the customer's orders for twelve months and see whether the cash flow still covers the debt service.

A development lender may also agree a result with the borrower, such as an outcome measured against a baseline by a stated date. That is a target. It is settled only when the date comes and the measure is taken on the same basis as the baseline.

## One testable statement for each assessment topic

The due diligence framework is built from assessment topics, and each topic states one condition, assumption or target in a sentence that evidence or a defined model can challenge: its testable statement. Legal standing, revenue and customers, and development outcomes are three such topics, one of each type. The paper calls the three types a necessary condition, a robustness claim and an outcome target ([paper](../methodology.md), section 5). The framework calls the second a resilience assumption.

Each topic also says on what basis it is tested: observed, from records, inspections and documents, or modelled, under stated assumptions. The paper's worked examples show one of each type ([paper](../methodology.md), worked examples):

- A, customer dependence: a resilience assumption tested in a model. With the largest customer gone for twelve months and its unpaid invoices lost, the model shows a peak cash shortfall of EUR 1.5m.
- B, worker safety: a necessary condition observed at a site. Of twelve required guards, ten are in place, one is missing and one has not been inspected.
- D, resource efficiency: an outcome target. Electricity per tonne fell by 15% against a target of 20%.

## Why the consequences differ

The three examples all end in an adverse finding, and they mean different things.

A condition not met means the objective cannot be met as specified unless the condition changes. The missing guard is a fact, and it stays a fact even though one guard was never inspected.

A downside test that fails shows how the loan could fail under particular assumptions. The shortfall of EUR 1.5m in example A is not a default. It is a measure of fragility, and it tells the lender what would have to change: in the paper, a funding commitment of EUR 1m reduces it to EUR 0.5m.

A resilience assumption can also be contradicted by what has already happened. On Cedar, the topic on profitability assumes that the margin has held through good years and bad. The CFO said on a call that the gross margin fell in 2025. An admission is accepted as it stands, so the assumption is contradicted on the information available, whatever the reason turns out to be.

A target missed is a measured shortfall after the event, which may matter to the lender's mandate without bearing on repayment.

The tool keeps these apart. Where a test goes against the condition, the assumption or the target, it reports an adverse finding and names the kind: condition not met, downside test failed under its stated assumptions, assumption contradicted, or target not met. [From findings to decisions](from-findings-to-decisions.md) explains what an adverse finding does and does not decide.

## Looking for what would show it wrong

A testable statement is useful only if some answer could contradict it. Every test in the framework names that answer, and the build refuses a test that no answer could go against (`bankability/README.md`, "Build it"). The working habit is to look first for what would show it wrong ([paper](../methodology.md), section 6). For Cedar's currency risk, that means asking what fall of the shilling Cedar could not survive, not collecting reasons to think it would be fine. [How investigations develop](how-investigations-develop.md) follows that topic from a first question to a test.

The habit has an asymmetry: one missing guard contradicts a condition about every guard, while ten guards found in place do not confirm it as long as one is uninspected. [How complete is the evidence?](how-complete-is-the-evidence.md) takes this further.

## In the framework and the tool

Every assessment topic in the framework has a testable statement, a statement type and a basis, and the tool shows which kind of adverse finding a failed test means. The objective at stake is the lender's repayment or recovery unless the statement says otherwise.

Some points are open. No field holds the period a statement is about. The stage by which a topic is ideally answered is a target for the work, not the time the statement concerns, and the period is in the wording of the checks: the currency test takes the worst twelve months of the last ten years. Some topics join several testable statements in one sentence: the topic on impact and additionality holds three. The basis is set on the topic, although many topics mix observed and modelled tests. And whether every condition not met should stop a deal, or whether materiality still applies to it, is a question put back to the paper ([feedback on the paper](../paper-feedback.md)).

The precise rules are in the technical reference: [testable statement](../reference/testable-statement.md), [test](../reference/test.md), [falsification](../reference/falsification.md) and [objective](../reference/objective.md).
