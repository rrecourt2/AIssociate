---
title: How Bankability works
about: explanation
group: approach
order: 2
---

# How Bankability works

An analyst shares what they have: a financing request, an extract from the annual report, the notes of a call. An AI assistant reads the material, records what it says and where, tests what can be tested, writes up what is understood and suggests what would be useful to find out next. The analyst reviews, corrects and decides. Nobody fills in a form.

This page follows one invented example, Cedar Foods. It is in the repository under `examples/cedar-foods`, and the commands in the repository's `README.md` reproduce everything described here.

## An ordinary piece of work

Cedar Foods processes milk in Nakuru, Kenya, and asks for a loan of EUR 12m to add a second UHT line. Three short documents are available: the financing request, two notes from the audited accounts for 2025, and the analyst's notes of a call with the CFO.

From these the assistant records nineteen pieces of information, each with its source. Some are figures from the accounts: revenue of KES 4,060m, all of it in Kenyan shillings, and borrowings of KES 1,300m, all from Kenyan banks. Others are statements by the CFO: that the gross margin fell in 2025 because raw milk prices rose 18% during the drought, and that the largest customer pays within 45 days. Both kinds are recorded accurately, and the record keeps them apart. A figure in audited accounts and a remark on a call are not the same kind of evidence.

Three things then stand out. No single document says any of them.

**Cedar earns shillings and would owe euros.** All revenue and all existing debt are in shillings, and the request is for a loan in euros. This is a risk signal: a reason to test whether Cedar could still service its debt after a fall of the shilling. It does not establish that Cedar could not. The exposure is recorded, and the analyst has agreed with Cedar that it will propose how to cover the loan before the concept note is written.

**The margin has not held.** By the CFO's own account the gross margin fell in 2025. An admission is accepted as it stands, so the assumption that the margin holds through good years and bad is contradicted on the information available. The drought is recorded as the CFO's explanation, not as the cause. Management accounts for 2025 and 2026 would test it, and the supply contracts would show whether the price of milk is capped. The contracts have been asked for.

**The new line needs milk.** In the dry months the plant receives about a third less milk. A second line doubles what the plant can process, not what the farmers deliver. The point came from reading the call notes with the investment in mind, and it is written on the page about the project as an open point, with its source. The framework asks the same thing in general terms: whether the volume that the projections count on has been delivered before, or is under contract. That check is open, because Cedar has sent no projections yet.

## What is kept

Two things are kept, for different purposes.

The **record** holds the sources, the information taken from them, the companies, people, assets and contracts involved and how they relate, the decisions taken and the questions asked. A small program checks every change. It refuses an entry that names no source, it compares a quotation with the text of the source, and it logs each change so that an alteration made outside the program shows. The program makes no network calls.

The **investment wiki** is a set of linked pages that explain what is understood: how Cedar earns its money, whom it depends on, what is particular about it, what is assumed and what is not known. Each statement cites the record. A page can hold a hypothesis that the record cannot yet support, as long as it says so.

[How knowledge accumulates](how-knowledge-accumulates.md) explains why the two are separate.

## Where the framework comes in

The assistant does not start from a blank page. The due diligence framework is a library of assessment topics, such as currency risk, profitability or the guarantee. Each topic states something that needs to be true for the investment to work, with the questions and tests that bear on it and the evidence that would settle each. The topic on currency risk states that a fall in the currency the company earns would not stop it from servicing its debt.

Most checks are conditional. The checks on hedging were not put in front of anyone until the currency exposure had been recorded. After three documents on Cedar, about two dozen checks are answered and a few hundred are open. The rest wait for an earlier answer, wait for the guarantor to be identified, or do not apply.

The framework guides the work and does not set its limits. When the CFO put the fall in margin down to the price of milk, the analyst added a check that the framework does not hold: do the supply contracts cap the price of raw milk? An institution can add checks of its own and set others aside, and an analyst can do the same for one investment, with a reason. [Adapting the framework to an institution](adapting-the-framework.md) describes how.

## What the analyst sees

At any point the analyst can ask where things stand. The answer shows the structure of the investment as far as it is known, including what is still open: the guarantor has not been identified. It shows the assessment topics with an adverse finding, conflicting evidence or a risk signal. It lists the checks worth answering next, by stage, by closeness to the loan and by how many other checks wait for the answer. And it lists the documents that would help.

The same record can be shown by the parts of a credit memorandum. A concept note is then a matter of writing up what is known and showing what is not. [What to investigate next](what-to-investigate-next.md) describes how the suggestions are made.

## What it does not do

It does not decide. The assessment says what the evidence shows about each condition, assumption and target. Whether the investment is acceptable is for the people responsible. A favourable result means that the tests defined so far found nothing adverse on the evidence available. It does not mean that every risk has been found.

It does not verify a source. The program can confirm that a quotation is in a document. It cannot confirm that the document is right.

And it has been tried on few investments. What those trials showed, including where the framework raised concerns about sound businesses, is recorded under [research](../research/four-trials-side-by-side.md).

## Read on

- [What needs to be true?](what-needs-to-be-true.md) explains the conditions, assumptions and targets that the framework tests.
- [What evidence can and cannot establish](what-does-the-evidence-establish.md) explains how a report differs from a finding.
- [How the wikis relate](how-the-wikis-relate.md) explains which knowledge is public and which stays with an institution.
- Reference: [vocabulary](../reference/vocabulary.md).
