---
title: What to investigate next
about: explanation
group: approach
order: 6
---

# What to investigate next

After each piece of work the useful question is what to find out next, and the answer depends on what has just been learned more than on any fixed order ([How investigations develop](how-investigations-develop.md)). The tool lists everything that could come next, and the AI assistant turns the list into a few suggestions that the analyst can accept, change or ignore.

## A short answer from a long list

After three documents on Cedar Foods, a few hundred checks are open, and others wait for an answer that calls for them ([When is a check relevant?](when-is-a-check-relevant.md)). Read one by one, they look like hundreds of gaps. Most are the ordinary work of due diligence, and they come down to a handful of things to do: a request to the company, a search, a question for counsel, a model to run.

On Cedar, one reasonable reading gives four points. The currency test needs a cash flow for Cedar, and the management accounts would supply one while also testing the CFO's account of the margin. The supply contracts with the cooperatives would show whether the price of milk is capped, and they have been asked for. The guarantor has not been named, and the checks on the guarantor wait for that. And nobody yet knows where the milk for the second line would come from in the dry months.

The guide asks the assistant to say this, in a few points with a reason for each, and not to recite the list (`skill/aissociate/SKILL.md`, "Follow the deal, not the framework's order"). The paper calls such advice the roadmap ([paper](../methodology.md), section 5). In the tool it appears as "Next steps".

## What the tool lists

The `status` command prints the candidates in groups: assessment topics with an adverse finding, conflicting evidence, a risk signal or a review required; structure still open, such as a role nobody holds yet; the checks marked as what matters most for this deal, each with the reason someone gave; checks to answer, or to strengthen where the evidence is weaker or older than the stage calls for; agreed actions; documents not in the folder; questions not yet answered; and fields of the institution's own systems that have no value yet.

Each group shows fifteen lines unless the reader asks for all. The checks come in a stated order: those marked as what matters first, then by the stage each is ideally answered by, then by how close they sit to the loan (the deal, the loan and the main parties before customers and suppliers), then by how many other checks wait for the answer (`next_list` in `aissociate/assess.py`). There are no weights and no scores. The order sorts a list. It does not rank risks.

What to suggest from it is the assistant's reading of the deal. The paper asks that good advice groups related work and says what each piece could establish or change ([paper](../methodology.md), section 5). If the analyst knows that the committee will ask about the owners first, or that a site visit is booked for next week, the priorities change in conversation, and nothing has to be reset.

## Stages set targets for the work

A deal passes through nine stages: lead, screening, concept note, due diligence, approval, legal documentation, disbursement, monitoring and exit. Each stage says how strong and how recent the evidence for an answer should ideally be by then: what the company says on a call may be enough at screening, and by approval the strongest kind of source that the check names is expected. An answer below that is shown as limited evidence, and one older than the stage allows as evidence outdated ([What evidence can and cannot establish](what-does-the-evidence-establish.md)). Both remain answers.

Nothing waits for a stage, and no command refuses an answer because the deal is at the wrong one ([paper](../methodology.md), Annex A.4). An institution can give the stages its own names: the invented institution in the repository calls the concept stage "CIP". A check set aside "not now" comes back when the stage changes, or when a check it follows gets a new answer.

## What stays visible whatever comes first

An adverse finding heads the next steps, whatever the analyst chooses to do first, and it says which kind it is: a condition not met, a downside test that failed under its assumptions, an assumption contradicted by what was observed, or a target missed. An agreed action keeps its owner and its date. On Cedar, the company is to propose how it will cover the euro loan by 15 December.

New information can send the work back to earlier answers. Each assessment topic names what should prompt a review: usually a new source of a given kind, sometimes a particular answer to a check. On Cedar, the audited annual report arrived after the currency exposure had been recorded, so currency risk is marked for review: the report's currency note shows the exposure at a new date.

## What the roadmap does not do yet

The paper describes a roadmap grouped by specialist or by source, refreshed as knowledge changes, and able to advise against optional work with its reasons ([paper](../methodology.md), Annex A.4). None of this is built. The tool does not know who can settle a check, whether the company, the lender's own screening, counsel or a technical adviser: where that helps, the assistant writes it as a note on the open check. Agreed actions are listed in the order they were recorded, not by their dates. A roadmap that a company could use to prepare before it approaches a lender ([paper](../methodology.md), section 7) has no counterpart in the tool.

The precise rules are in the technical reference: [roadmap](../reference/roadmap.md), [stage](../reference/stage.md) and [reassessment](../reference/reassessment.md).
