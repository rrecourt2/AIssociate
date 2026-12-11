# The Bankability wiki

An investment team learns a great deal about a business before it decides whether to invest. It reads the accounts, questions management, visits the site, consults specialists and tests the explanations it is given. Much of that work is then condensed into an investment memorandum, whose job is to support a decision. What was examined and set aside, which explanations did not hold and which alternatives were considered are much harder for anyone else to reconstruct. A credit reviewer cannot easily see which explanations were tested, a colleague who joins the transaction asks the same questions again, and a finding that pointed the other way can drop out of sight.

Bankability is a method for keeping that knowledge as due diligence proceeds, designed for banks and investment institutions. A due diligence framework sets out what an investment depends on and how each dependency can be tested; an institution's own required assessments and thresholds are part of it. A record keeps each piece of information with its source, so that what has been established, what rests on the company's word alone and what is still open stay apart.

In practice the investment team shares the documents it receives and its notes of calls. An AI assistant, guided by the framework, reads them and proposes what to record, each entry with its source. The tool keeps the record and shows which questions are still open, and the assistant keeps a set of pages on which a colleague or a reviewer can read where the investigation stands. A question that the framework did not anticipate can be added and followed when it arises. The decision stays with the people who are accountable for it. AIssociate, the tool in the same public repository as this wiki, is an early implementation.

This wiki explains the method, sets out the framework and shows how both are being developed. It is public and names no real company or transaction: the examples are invented, and what trials on real cases have taught is written in general form. The pages kept on an actual investment are a different thing. They belong to the institution and stay with it, as [How the wikis relate](explanations/how-the-wikis-relate.md) sets out.

## An example: a euro loan for a business that earns shillings

Cedar Foods, an invented dairy processor used throughout this wiki, sells all its milk and yoghurt in Kenya. It asks for a seven-year loan of EUR 12 million towards a second production line that costs EUR 14 million. Its revenue and all its existing debt are in shillings, so the loan would bring an exposure that the business does not have today.

The mismatch is not a finding against the loan. It tells the team what to find out: whether cash flow would still cover debt service after a fall in the shilling as deep as its worst twelve months of the last ten years, how far Cedar could recover the cost in its prices, and whether any hedge would last as long as the loan. It also raises a question about the financing itself. The line is bought once; the loan would be repaid over seven years from sales in shillings. If the supplier is to be paid in euros, that is a reason to draw the loan in euros, but what the debt should match is the currency that the line will earn. That is worth settling before the terms are.

[Currency risk](assessment-topics/CAS_FX_001.md) follows this example through the framework.

## Understanding Bankability

The reasoning behind the method: what it keeps that a memorandum does not, how an investigation is tested, how far its findings reach and where judgment begins.

- [What an investment memorandum leaves out](explanations/the-problem.md). What a memorandum is for, what it cannot carry, and why that matters more once an AI assistant does part of the reading.
- [How Bankability works](explanations/how-bankability-works.md). One ordinary piece of work on Cedar Foods, from three short documents to what the analyst sees.
- [What needs to be true?](explanations/what-needs-to-be-true.md) A loan rests on conditions that must hold, such as a valid licence or a guarantee that can be claimed, and on assumptions about how the business withstands stress, such as a weaker currency or the loss of a customer. The two are tested differently, and they fail differently.
- [How investigations develop](explanations/how-investigations-develop.md). When a CFO puts a fall in margin down to a drought, the explanation itself becomes something to test, and it may bear on a different topic altogether. How a structured framework and an open inquiry work together.
- [What evidence can and cannot establish](explanations/what-does-the-evidence-establish.md). Why an accurately recorded statement may still be unverified, and when finding nothing means something.
- [What is not yet known](explanations/what-is-not-yet-known.md). "No adverse findings so far" is a different statement from "sound". How open questions, untested assumptions and the limits of a search stay visible.
- [Adapting the framework](explanations/adapting-the-framework.md). Two lenders can agree on how to test a risk and still disagree on how severe a case to assume. Where an institution's own policy enters.
- [Objectives beyond repayment](explanations/beyond-repayment.md). A borrower can repay on time and still breach what it owes to its workers or its neighbours. One project as an investment officer, an environmental and social specialist and a lawyer each see it: the same facts, and separate conclusions.
- [From findings to decisions](explanations/from-findings-to-decisions.md). What an assessment says, what it leaves to judgment, and why accepting a risk does not change what the evidence shows.

[Everything in this area](understanding.md), in reading order.

## The due diligence framework

The framework covers an investment in nine assessment areas, from the financing request to the terms of the facility. Each assessment topic says what is being investigated and why, states what is tested (a condition that must hold, or an assumption about how the business withstands stress) and lists the questions and tests that establish it. Most checks are conditional: they are asked only when the kind of investment or an earlier answer calls for them. The currency stress test, for instance, is asked once more than about a tenth of the debt is owed in a currency that the business does not earn. An institution adds its own requirements and sets its own thresholds.

- **The nine assessment areas:** [The opportunity](framework/deal.md) (the request, the parties and the sources of repayment), [Environment](framework/environment.md) (country, sector and regulation), [Business](framework/business.md), [People and governance](framework/governance.md), [Cash flow and debt](framework/cash_flow.md), [Liquidity and financial risks](framework/liquidity.md), [Environmental, social and impact](framework/es_impact.md), [Relationships](framework/relationships.md) (guarantors, the group, key customers and suppliers, other lenders) and [The facility](framework/facility.md).
- **Topics to start with:** [Currency risk](assessment-topics/CAS_FX_001.md), [Revenue and customers](assessment-topics/CAS_REVENUE_001.md), [Cash flow against debt service](assessment-topics/CAS_DEBT_SERVICE_001.md), [The guarantee](assessment-topics/CAS_GUARANTEE_001.md), [Labour and community](assessment-topics/CAS_SOCIAL_001.md).
- **How it works:** [When is a check relevant?](explanations/when-is-a-check-relevant.md) and [Addressing risks](explanations/addressing-risks.md).

[The framework in full](framework.md): every assessment topic by assessment area, with what it tests, the stage by which it is ideally answered and the number of its checks.

## Research and development

The method is being worked out in the open. It is applied to investigations, compared with the methodology paper and changed where it did not hold. The reasons for each design decision are kept, and so are the questions that remain unresolved.

- [The methodology paper](methodology.md): the full argument for the method. It keeps the terms of its own version, and the [vocabulary](reference/vocabulary.md) gives today's word for each.
- [Worked examples](research/worked-examples.md). Cedar Foods with its documents, its record and the pages kept on it, and the examples of the methodology paper.
- [What four trials show side by side](research/four-trials-side-by-side.md). What applying the framework to four companies showed, with their names withheld.
- [When is a risk too small to pursue?](research/when-is-a-risk-too-small-to-pursue.md) An open question, and one on which experience from credit practice would help.
- [Design decisions](decisions.md), each with its date and its reasons: for example, [why a currency mismatch leads to a stress test](decisions/a-risk-signal-names-its-test.md) rather than an adverse finding.

[All research, decisions and open questions](research-and-development.md).

## Detailed navigation

- [Complete index](contents.md): every page of the wiki, one line each.
- [Technical reference](reference.md): each term defined, with the fields, files and rules behind it. The [vocabulary](reference/vocabulary.md) is the place to start.
- [The repository on GitHub](https://github.com/rrecourt2/AIssociate): the framework, the tool and the source of these pages.
