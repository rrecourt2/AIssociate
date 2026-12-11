---
title: When is a check relevant?
about: explanation
group: practice
order: 5
---

# When is a check relevant?

A check applies to an investment for one of two reasons: something discovered about the business calls for it, or an applicable requirement does ([paper](../methodology.md), section 3). Until one of those is known, the check waits; once it is known not to apply, it says why.

## Discovered, not assumed

A manufacturer that lends to its customers needs some of the same checks as a bank: the quality of the loans, how they are funded, how concentrated they are. Nothing in the word "manufacturer" says so. It is found by looking at what the business does. A sector suggests where to look, not what will be found.

The framework builds this in through questions asked early. One asks what kind of credit the deal is. Another asks which activity earns most of the profit. A third asks whether the business, besides what it is described as, finances its customers or suppliers, sells power, or buys farm produce at a scale that matters for repayment (`OBS_ACTIVITY_001`). Each answer opens the checks that belong to it, whatever the sector.

On Cedar Foods, the answers are a corporate credit, a business in agribusiness, and one that buys farm produce. So the checks on agribusiness are asked: what share of its milk comes from farmers it does not control, and how far its intake fell in its worst season. Whether its cash flow would carry a season as bad as that is a test, and it waits until one of the earlier answers gives a reason to run it. The checks written for banks are not asked, because Cedar is not one.

## Not knowing is different from knowing that it does not apply

Most checks carry a condition. A test of what a fall in the currency would do is asked only once a currency mismatch has been found. While the earlier answer is missing, the check is shown as awaiting an earlier answer. A check asked of a guarantor that nobody has named yet is shown as awaiting a named entity. Once every condition is answered and none holds, the check is not applicable.

The difference matters. A check that is awaiting an answer is still open in substance: the paper says it stays open until applicability is known, and that excluding a check needs evidence of its own ([paper](../methodology.md), section 3). In the tool, "not applicable" rests on a recorded answer, which has a source. Setting a check aside, whether deferred for now or excluded for this deal, needs a stated reason, and the reason is kept with the adjustment.

## Conditional does not mean blocked

Evidence arrives in no particular order. If the supply contracts arrive before anyone has asked about suppliers, what they show can be recorded at once, and an answer to a check that is still awaiting its condition counts. No check waits merely for another check, for a stage or for a sign-off ([paper](../methodology.md), Annex A.4). The base framework has no instruction that makes one check wait for another, although an institution's or a deal's adjustments can still add one ([no check waits merely for another check](../decisions/no-check-waits-for-another.md)).

What a check does declare is its logical dependency: the answers that make it relevant. A condition names a check and an answer, and goes by the latest-dated answer to that check. If a later answer shows that a check no longer applies, an answer already recorded to it is kept, and the tool names it, so that an adverse answer cannot drop out of sight.

## Who a check is asked of

A check is asked of something in particular: the deal as a whole, whoever holds a role such as borrower or guarantor, every entity of a kind such as a facility, or every relationship of a kind such as a guarantee. The topic on a key customer is asked of each relationship in which the borrower sells to a customer that matters. [Understanding the investment](understanding-the-investment.md) explains how the roles arise.

## Initial screening and requirements

Some checks carry no condition and are asked of every deal, of whoever their topic names. They are the initial screening: the opening questions about the request and the business, the sanctions screening of every party involved, the questions about owners and control. The framework keeps them few by design. Most checks are conditional, so that an AI assistant is not asked to read checks that nothing has called for ([most checks are conditional](../decisions/most-checks-are-conditional.md)). A proposed limit holds the unconditional checks at 220 or fewer, so that the framework grows by conditional checks ([a limit on unconditional checks](../decisions/limit-on-unconditional-checks.md)).

The second reason, a requirement, has a thinner footing today. No field in the framework names a requirement. An institution can add a check that its policy requires and lock it, and then a deal cannot change it, set it aside or settle it by a decision. The invented institution in the repository locks the sanctions screening in this way. The reason given for the lock is all that names the requirement behind it.

## What is open

A condition cannot say "and" or "not": several conditions on one check mean any of them. A mandate that calls for an independent environmental and social assessment on every deal cannot open the framework's check on it, which is asked only when the screening finds a reason. Whether a requirement should become a record of its own, with its source and edition, is undecided.

## Read on

- [Adapting the framework to an institution](adapting-the-framework.md) describes the adjustments that add, lock or set aside a check.
- [How investigations develop](how-investigations-develop.md) shows conditions at work on one topic.
- Reference: [check](../reference/check.md), [applicability](../reference/applicability.md), [requirement](../reference/requirement.md), [dependencies between checks](../reference/dependencies-between-checks.md), [initial screening](../reference/initial-screening.md).
