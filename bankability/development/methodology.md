---
title: The Bankability Methodology
about: paper
version: 78
date: 2026-12-22
---

> **About this page.** This is the methodology paper, working draft v78 of 22 December 2026, in Markdown and word for word. [Word version](Bankability-Methodology-v78.docx) · [Feedback](paper-feedback.md). Earlier wiki pages that cite the paper without a version refer to [version 76](https://github.com/rrecourt2/AIssociate/blob/9dc1dad5dd292418f0035d2f8b0e611146d8cc7c/bankability/development/methodology.md). Its [Annexes A.1 to A.5](https://github.com/rrecourt2/AIssociate/blob/9dc1dad5dd292418f0035d2f8b0e611146d8cc7c/bankability/development/methodology.md#L269-L406) remain the basis for development except where version 78 or later decisions revise them.

# The Bankability Methodology

*A bottom-up approach to knowledge development in investment analysis*

Rik Recourt · Working draft v78 · 22 December 2026

## Executive summary

AI can draft a convincing investment memorandum without having investigated the risks that matter. Bankability is a public framework for due diligence with AI. It helps lenders and companies investigate a business, test assumptions and build on what they learn.

A good explanation of why a business has performed well should also tell us something about the circumstances under which it might struggle.

The investigation starts with a simple question. *What does the bankability of this company depend on?*

The Bankability Due Diligence Questionnaire (DDQ) brings together the questions, tests and evidence requirements we’ve thought of in advance. An AI assistant can suggest others as it learns about the business. What starts as a single question gradually develops into a network of increasingly specific and testable explanations.

For each investment, the assistant keeps a record of the investigation and a wiki explaining the findings. The Bankability roadmap suggests what to investigate or improve next. A company can share selected pages with several lenders, each making its own assessment.

By connecting investment wikis, a bank could investigate risks across its portfolio, run simulations and identify new investment opportunities.

*I hope the detail in this paper does not obscure the simplicity of the underlying idea. You share whatever information you have. The AI organises it, tests hypotheses and helps you figure out what is worth investigating next.*

## 1. The knowledge problem in investment analysis

**Investment processes are largely organised around the production of conclusions, rather than the accumulation of knowledge.**

In preparing an investment proposal, we generally learn much more about a business than we end up writing down. Once we’ve satisfied ourselves that a risk is small, there’s usually little point in giving it much space in the proposal. A year later, our reasons for dismissing it may be precisely what a colleague reviewing the investment needs to know.

An investment memorandum often leaves out rejected hypotheses, resolved inconsistencies and alternative structures. Knowing that someone looked for a problem and did not find it is different from not knowing whether anyone looked.

We lose further detail when we look at a portfolio. A bank can readily establish how much it has lent in US dollars. How much will its clients have to pay their suppliers in dollars over the next three months? Each investment team may know the answer for its own clients.

**Credit memos alone cannot show AI how sound investment analysis is carried out.** Nor can AI reliably reconstruct an investigation from source documents.

Investment officers and specialists gain knowledge through site visits, negotiations and experience. Much of this knowledge is specific to the deal.[1] Some of it is tacit, difficult to put into words.[2] AI can therefore write a convincing analysis without recognising what is unusual about a business.

### Letting knowledge accumulate

Until recently, keeping a more complete account of an investigation would have been a lot of additional work. With AI, it may actually save us time.

**A wiki gives the investigation a memory beyond any single AI conversation.** For each investment, an AI assistant maintains a set of linked pages that we can read, correct and expand.[3] The investment wiki sits between the source documents and the proposals, assessments and reports prepared over the life of an investment.

As we share documents and notes, the assistant updates the relevant pages and links each finding to its source. A management explanation can be linked to the figures it concerns and checked against other sources. If a new report contradicts something we learnt on a site visit, we can see both accounts.

The analyst can work in a conversation. They might share a document, explain a concern or correct a finding. The wiki gives us a way of checking what the assistant has understood. We can also review the record directly and return to the original evidence.

> **Illustration placeholder 1 · The work behind the memorandum**  
> Place the structured investigation and investment wiki between the sources and the memorandum. Show the AI assistant working with the DDQ and the analyst following a finding back to its source. Retain the reasons for dismissing a second concern in the wiki.

## 2. Developing an understanding of an investment

**Much of investment analysis consists of developing an understanding of how a business works and finding ways to test that understanding.**

Historical financial statements tell us how a business has performed. Whether we can expect that performance to continue depends in part on our understanding of what brought it about.

A business may have maintained stable margins over a long period. We may attribute this to pricing power. If the evidence for pricing power is that the company has been able to maintain its margins, we have learnt very little.

The observation becomes considerably more useful once we understand how the company has been able to maintain its margins, what this ability depends on and under what circumstances it might be lost.

### What does the bankability of this company depend on?

The same company may be able to service a loan over five years and struggle to repay it in three. Its bankability depends in part on the terms we propose. We need to establish how the company could meet its obligations on those terms and under what circumstances it might fail to do so. Whether we are prepared to lend is a separate question.

For a lender, the investigation generally starts with the sources of repayment. Where a loan is to be repaid from operating cash flow, how much cash will be available to the borrower when payments fall due?

This may depend on the company’s ability to pass on increases in input costs. If management attributes this ability to quarterly price adjustments in its sales contracts, we can investigate how the adjustments work.

The contracts specify which costs are reflected in the selling price and when the price changes. We can compare the index used in the contracts with the prices the company actually pays, and the adjustment due under the contracts with the amounts invoiced and collected.

The interval between paying suppliers and collecting the higher selling price may explain much of the increase in the company’s working capital requirement when input costs rise. A provision we came across while investigating margins can have a bearing on the amount and tenor of the loan.

Each of these explanations may warrant further investigation. As we learn more about the business, we often find that several of them depend on the same circumstances.

**What starts as a single question gradually develops into a network of increasingly specific and testable explanations.**

> **Illustration placeholder 2 · From repayment to a particular contract**  
> Trace one line from repayment through cash generation to the price adjustment and its timing. Let the payment dates reappear in the assessment of working capital. The two lines of enquiry meet at the same detail.

## 3. Understanding businesses as complex systems

**One of the difficulties of investment analysis is deciding where to draw the boundaries of an investigation.**

A business can rarely be understood in isolation. Its performance depends on relationships with customers, suppliers, competitors, governments and the natural environment. Even within a business, much of its value lies in the way its people, knowledge and assets come together.

Where we draw the boundary depends on what we are trying to explain. A parent guarantee may appear to provide a second source of repayment. If the parent depends on dividends from the borrower for much of its liquidity, the very circumstances in which we would call on the guarantee may leave the parent short of cash.

We can investigate this by examining the cash flows of the borrower and the parent under the same circumstances, allowing for the timing of their respective obligations and any restrictions on the transfer of funds. The parent may well have other sources of liquidity.

The idea that a whole can have qualities that none of its individual parts possess is known as *emergence*. It is central to complexity science. Many of the qualities we look for in a business, such as resilience, adaptability and competitive advantage, emerge from the way its various parts interact.[4]

Systems thinking encourages us to investigate these interactions. In doing so, we often discover that financial, environmental and social considerations are closely intertwined in ways we could hardly have anticipated.

Much of the knowledge we acquire about a business is traditionally aggregated into reports, indicators and risk ratings. In the process, we lose much of the detail that helps us understand these relationships. AI changes the economics of keeping that detail.

An AI assistant can help us move between different levels of abstraction, connecting individual observations to a wider understanding of the business. The investment wiki allows us to put much of what would otherwise be lost to use.

This is the sense in which the approach is bottom-up. We can start with the terms of a particular agreement and follow their implications for the business as a whole, and eventually for a portfolio of investments.

**What emerges from these relationships is often what makes a business worth investing in.**

## 4. A common framework for investigation

**A common risk framework should follow the investment.** Two companies in the same line of business may earn cash, finance their activities and take on obligations differently. A sector classification can suggest where to look.

Much of what we know about managing these risks comes from practical experience. It is reflected in supply agreements, pricing mechanisms, repayment schedules and other arrangements developed over time.

The Bankability framework includes the DDQ, common definitions of the things we investigate and the relationships between them, and indexes that help us find our way through the material. To understand how risks arise and how they might interact, we start by mapping the investment.

| What to examine | What we need to establish |
| --- | --- |
| Investment and instrument | Objectives, use of funds, terms and sources of repayment, return or recovery. |
| Business activity, project or site | Where value and cash are generated, resources used and risks borne. |
| Legal entities, people and assets | Who owns or controls what, where obligations and assets sit, and who can make decisions. |
| Relationships and contracts | How parties, activities and assets depend on each other and how cash, obligations and risk move between them. |
| External drivers | Which prices, rates, policies, hazards or other conditions affect the investment and which exposures share a common cause. |

**It matters where cash is earned, where assets are held and who is legally responsible.** The accounts of a group may show ample cash but conceal restrictions on moving it between companies or claims by creditors of subsidiaries. Consolidation eliminates internal claims without eliminating their economic consequences.

Risks are rarely confined to the activity being financed. A working capital loan may be exposed to an unrelated construction project if both draw on the same cash flow.

Environmental or social risks may arise at a single site. A borrower may repay on time while breaching its obligations to workers or neighbouring communities. These obligations matter in their own right. An environmental specialist and a lender may draw on the same information about a plant and have quite different questions to answer.

A development finance institution may also need to assess additionality. A project may achieve its development objectives with or without the institution’s involvement. Assessing what the investment adds requires a comparison with plausible alternatives.

### Discovery indicators

**Some of the most useful questions in a due diligence questionnaire help us establish which other questions are relevant.** In Bankability, these are referred to as discovery indicators.

A manufacturer that lends to its customers needs some of the same checks as a bank. Establishing that it does so may lead us to investigate the quality of its loan portfolio, how the loans are funded and the extent to which its sales depend on its ability to continue providing credit.

We may only come across this activity in a note to the accounts on trade and other receivables. A single observation can have implications for several quite different parts of an investigation. It may also bring additional parties, activities and relationships within its scope.

Rising arrears on these loans would give us reason to look more closely. To test whether delays in collection could leave the company short of cash, we compare the delayed receipts with payments due, allowing for the liquidity available at each date.

Much of what we have learnt about these relationships can be incorporated into the DDQ in advance. The DDQ already asks whether a guarantor can meet its obligations without income from the borrower. If we have reason to doubt this, it calls for a joint assessment of their cash flows.

### What makes a check relevant?

Some questions are asked of every borrower. The answers help us discover which other checks apply. We may also discover something in the course of the investigation that calls for a new check. An applicable requirement can make a check compulsory even before an exposure is known.

An index of familiar risks can help us decide where to look. The same exposure can appear under several headings without being recorded several times. Neither the index nor the Bankability roadmap determines which checks apply.

Information can be recorded in any order. We may already have the manufacturer’s loan portfolio at our disposal by the time we come to examine the extent of its lending activities.

**Discovery continues throughout the investment.** If we do not yet know whether a check applies, the question stays open. Excluding a check or considering a risk immaterial requires evidence of its own. It should be possible to establish what we examined, which criteria we applied and what would lead us to reconsider.

An incorrect answer to a discovery question may leave an entire part of a business unexamined. Answers that rule out a large number of checks deserve particular scrutiny.

**The DDQ guides discovery but should never define its limits.**

### What a check helps us establish

**A check tells us what we need to know and what evidence would establish it.** If the answer has already been found elsewhere, there is no need to ask the same question again.

A record of each loan’s amount, currency, maturity and lender can support both liquidity and currency tests. It should reconcile to reported debt. We can reuse this information wherever the definition, period and reporting boundary are appropriate.

An assessment topic describes what is examined and why. It brings together questions and tests relevant to the subject. One topic may give rise to several testable statements.

When assessing an investment, we specify whose objective or obligation is at stake, what it depends on and under which conditions it is expected to hold. We record the result of testing each statement separately.

| What we rely on | What the distinction means in practice |
| --- | --- |
| A necessary condition | Something that must be the case, in fact or in law, at a given date. If approval requires a permit to be in force, an expectation that it will be issued is insufficient. |
| A resilience assumption | An expectation about how the business would cope under specified circumstances. A shortfall in a stress test tells us how the investment might fail under those assumptions. |
| An outcome target | An intended result, with a baseline, a measure and a date. A reduction in electricity use per tonne can be assessed even if total use has risen. |

A missing permit may prevent us from proceeding. A missing machine guard calls for action even if the loan has already been made. A modelled shortfall tells us under which assumptions the investment would run into difficulty.

How we test a proposed solution also depends on what it changes. We can inspect a repair, repeat a cash flow test with an additional liquidity buffer or investigate the ability of a party taking over a risk to meet its obligations under the same circumstances.

### What are we testing?

We may be relying on a company’s ability to pass on increases in costs. We may also have an explanation of how it does so. We can be right about one and wrong about the other. A test of our explanation should have a result of its own.

Suppose customers continued to accept price increases after the adjustment clauses had expired. We would have to reconsider our explanation. We might well take a more favourable view of the company’s competitive position.

**The DDQ embodies what we have learnt about investigating investments. The investment wiki embodies what we have learnt about a particular investment.**

## 5. Developing and testing explanations

Bankability draws on the idea that knowledge develops through our attempts to identify and correct errors.[5] Falsification gives us a practical way of going about this. We look for circumstances in which we could establish that our explanation is wrong.

If a company has been able to pass on every increase in input costs for the past ten years, it is tempting to assume that it will be able to do so again. This is an example of induction. Both people and AI can arrive at a perfectly plausible forecast in this way without having understood what enabled the company to raise its prices.

**One of the most useful functions of the DDQ is to prompt us to look for what could show us to be wrong.** A check devised in advance may be particularly valuable when neither the analyst nor the AI assistant sees much reason to question an assumption.

### What an explanation leads us to expect

As we develop an explanation of how a business works, we can consider what else we would expect to observe if the explanation were correct. If quarterly price adjustments explain the stability of a company’s margins, we should be able to trace their effect through individual sales.

For deliveries covered by an agreement, we can apply the contractual formula to the index readings for the period specified and calculate the new selling price. We can then compare this with what the customer actually paid after rebates and credit notes.

A good explanation is *hard to vary*.[6] The agreement names a particular index, a date and the customers to whom the adjustment applies. If several quite different indices and dates fit the invoices equally well, we may need to find a period in which the indices moved apart.

### Distinguishing between explanations

Margins may also have remained stable because the company sold more of its higher-margin products, bought inputs in advance at favourable prices or was able to raise prices in line with the market price of the finished product. Several of these explanations may hold simultaneously.

Where two explanations fit the available information, we can look for circumstances in which they lead us to expect different results.

For instance, the contractual formula may have called for a price reduction in a quarter in which the market price of the finished product continued to rise. A comparison of prices on sales within and outside the agreement during that quarter could tell us more about how prices are set than several years of data in which the two moved together.

> **Illustration placeholder 3 · Where explanations lead to different expectations**  
> Show two explanations consistent with the same price history. At the quarterly reset, one implies a fall in the invoice price and the other a rise. Leave the actual invoice to be checked.

### How much of the result can we explain?

Establishing that customers paid the price specified in their contracts tells us how the agreements were applied. How much this contributed to the stability of margins depends on the share of sales covered, how closely the index followed actual input costs and how soon prices were adjusted.

If the cost per unit sold rises in February and the selling price adjusts in April by the same amount, we would expect to earn less per unit in February and March. If we find no such dip, the timing of the purchases or a change in the products sold may be worth investigating.

Using the quantities actually sold, we can recalculate the gross margin without the contractual price adjustments. We can do the same for changes in procurement costs and product mix. The effects can overlap. An increase in the price of a product matters more if the company also sells more of it.

### When observations are difficult to reconcile

A customer paying less than the formula implies may indicate that we have misunderstood the contract, missed a subsequent agreement or overlooked a concession made to retain the customer.

An AI assistant can usually suggest a plausible explanation for an exception. A concession made to secure a renewal might be reflected in the correspondence with the customer, the terms of the new agreement or the treatment of other customers renewing around the same time.

If we find no evidence of a concession and have to come up with a different reason for each discrepancy, we may have to give up the idea that the formula explains the prices customers pay.

Unexpectedly good performance deserves similar attention. The way a business has coped with a disruption may reveal an advantage we had little reason to look for.

### How far does the explanation carry?

Suppose the agreements have another two years to run. The proposed loan has a tenor of five years. What have we learnt about the company’s ability to pass on increases in costs in the remaining three?

We would like to know why customers agreed to the adjustments in the first place. What alternatives did they have? What terms have customers with similar alternatives agreed to on renewal?

**An explanation of past performance helps us work out which assumptions about the future are worth testing.** We can now examine whether the loan can be repaid if the largest customers insist on a cap on price increases when their contracts expire.

### When will the company be able to repay?

A company that recovers an increase in input costs euro for euro may earn the same gross profit per unit and see its gross margin as a percentage of sales decline.

Suppose it sells one unit a month for €100. It pays €80 for the inputs when it delivers the unit and collects from its customer two months later. The remaining €20 a month goes towards other expenses. The business has been operating on this basis for some time.

In February the cost rises to €90. The selling price increases to €110 in April. The first invoice at the higher price is paid in June.

| Period | What happens to the company’s cash position? |
| --- | --- |
| February and March | Each month the company pays out €110 and collects €100. It has borrowed an additional €20 by the end of March. |
| April and May | It now invoices €110 but still collects €100. By the end of May the additional borrowing amounts to €40. |
| June onwards | It collects €110 and pays out €110 each month. The additional €40 remains outstanding. |

Of the €40, half went towards the higher cost of the goods sold in February and March. The other half is tied up in the two months of sales still to be collected. The gross margin has recovered from 10% to 18.2%, against 20% in January. We have left interest and taxes out of the calculation.

**We have explained why the company needs another €40. We have yet to explain how it will repay it.**

“The company is able to pass on increases in costs” may be a reasonable assumption in a profitability forecast. It tells us little about the size or tenor of the working capital facility the company needs.

### The Bankability roadmap

How far we pursue a question depends on what we might learn and the effort involved. An assumption on which several conclusions depend may warrant particular attention.

The Bankability roadmap draws on the record and the wiki to suggest what to investigate or improve next. A single conversation with a customer may settle several questions. Each suggestion should explain what it could establish or change.

We can revise priorities as we go. Unmet conditions and deadlines remain visible.

There is also considerable value in giving experienced people the freedom to follow their intuition. AI reduces the cost of exploring where it leads.

If a dependency is too uncertain, we may change the financing structure to rely less on it or agree in advance who can intervene if things go wrong.[7] Adjusting the repayment schedule may be more useful than refining the forecast.

## 6. Evidence, uncertainty and judgement

**Citations alone do not make AI-assisted analysis verifiable.** A figure may be copied correctly from an unreliable source, or a contract may be quoted accurately but misunderstood. A shared record should let reviewers distinguish what the evidence establishes from what the analyst infers.

A CFO’s statement that all sales contracts contain a price adjustment can be recorded accurately while remaining unverified. Even if every contract reviewed contains the clause, we need to establish how complete the review was.

### What a test can establish

Patterns can suggest explanations. Repeated observations, however numerous, cannot establish that the same relationship will hold in every future instance. A valid deduction can still rest on a mistaken assumption.

A statement about all members of a finite set can be verified with full coverage and reliable evidence. To establish whether all contracts in force on a given date contained a particular clause, we might reconcile the contracts to the sales ledger and investigate any sales for which we have yet to find an agreement.

Of twelve machine guards required at a site, ten may be in place, one missing and one yet to be inspected. We already know that the requirement for all guards to be in place has been breached. Our inspection remains incomplete. If the guard is subsequently fitted, we retain the earlier finding and record when the repair was verified. We may still need to investigate why the safety system failed.

| Question | What to keep with the finding |
| --- | --- |
| What did we check? | The subject, scope, date, sources and method. Where possible, reconcile the population to an independent register or total and identify what remains outside the review. |
| What did we find? | The result and the limits of the test. Not finding a problem counts only insofar as the test could have detected it. |
| What did we assume? | For a calculation, retain the inputs, assumptions, method, model version and result. A modelled shortfall is conditional on the assumptions used. |
| How was it assessed? | Whose judgement it was and on what basis. Who reviewed which finding, when and to what extent. An experienced colleague’s judgement can be retained even where there is no documentary evidence. |

Several tests relying on the same source are not independent confirmations. A concern about the reliability of one figure calls for a review of the findings that rely on it.

**Passing individual tests does not establish safety.** A company may withstand a rise in input costs or a delay in payment by a customer and run out of cash if both occur in the same quarter.

### Dealing with uncertainty in practice

We may know little about future commodity prices or the likelihood of a prolonged drought. We can often say considerably more about how either would affect a business.

The way a business operates and is financed can amplify the effects of unexpected developments, cushion them or even allow it to benefit from them.[8]

**Discovery, risk signals and tests serve different purposes.** A currency mismatch gives us a reason to investigate. Even a small foreign currency loan may account for the entire amount due next month. If the exposure remains untested, the signal and the reason for stopping there should remain visible.

| Type of check | Currency mismatch |
| --- | --- |
| Discovery | In which currencies does the company earn, incur costs and borrow? |
| Risk signal | Is any debt payable in a currency other than the one in which the company generates the cash to service it? |
| Test | Can payments be met at the chosen depreciation and over the period under review? What is the lowest cash balance and at what point would a shortfall arise? |
| Mitigation check | Verify the amounts, timing and conditions of the hedge. Include any collateral calls and repeat the test. |
| Reassessment | Have the payment dates, exchange rates, hedges or assumptions changed in a way that warrants revisiting the result? |

A hedge may cover the instalment at maturity but require the company to post collateral several weeks earlier if the local currency initially appreciates. We may find that the company needs financing precisely when the local currency equivalent of its debt is falling.

If a new line of credit is intended to cover the collateral call, we can repeat the test with the funding actually drawable under those circumstances. An agreement to put a measure in place leaves open whether it has been implemented and how effective it is.

### Keeping the assessment separate from the decision

Given the same cash flows and assumptions, two lenders can agree at what depreciation a shortfall first arises. They may disagree on how severe a depreciation the borrower should be able to withstand or whether to provide the additional funding.

**Institutions can share definitions and tests without sharing risk appetites, assumptions or policies.** The finding describes what we have established so far. The decision records what we have chosen to do about it and why. Accepting a risk leaves the underlying finding intact.

> **Illustration placeholder 4 · When cash is needed**  
> Plot two exchange rate paths with the same end point. Show an interim collateral call on one path and the cash available on that date. Keep the final hedged payment the same.

## 7. The investment wiki

**The investment wiki brings together our understanding of how a business works and what the investment depends on.**

The amount of knowledge we can accumulate about an investment may increase considerably with AI. The amount of time we have to familiarise ourselves with it is unlikely to increase accordingly.

A short account of how the business works should give a colleague taking over the investment a fairly good idea of what makes the business unusual, what the investment depends on and where our understanding is weakest.

For someone already familiar with the investment, it may be sufficient to see what we have learnt since the last review, how this affects our earlier assessment and which questions warrant further investigation.

### Explanations at different levels

An explanation of why a company has been able to maintain its competitive position may depend on several more specific explanations. Each can be investigated in its own right. A finding about a single customer may have a bearing on several of them.

Where we rely on an explanation, a reviewer should be able to see what it led us to expect, what we found and which alternative explanations remain.

We can start with our understanding of the business as a whole and work our way down to the individual observations on which it rests. A paragraph on margins may lead us to a comparison of realised selling prices, the terms agreed with individual customers and eventually the relevant clauses and invoices.

The same contract may be relevant to our assessment of working capital. A link between the two pages can explain how a delay in repricing affects the borrower’s funding needs. There is no need to reproduce the analysis.

We can equally start with an observation that is difficult to explain and investigate what it might tell us about the business.

A credit note may be the first indication that the company has had to make a concession to retain a customer. If similar concessions have been made on most contracts coming up for renewal, we may have reason to reconsider our assessment of the company’s competitive position.

**Occasionally, a finding that appears relatively insignificant in isolation calls into question much of what we thought we understood about an investment.**

> **Illustration placeholder 5 · Explanations at different levels**  
> Follow the assessment of the company’s competitive position down to prices realised on individual sales. Trace the discovery of credit notes on renewal back to the assessment it calls into question.

### The record and the wiki

The record preserves what was investigated, how and with what result. It retains sources, conflicting accounts, test results and outstanding checks. A figure has a definition, a period and a scope. An observation made on a site visit has an author and a date.

The wiki explains the findings. The record should show which prices we expected, what customers paid and where the two differed. The wiki explains why we revised our understanding of how prices were set. Whether the company can still pass on higher costs requires a separate test.

**The investment wiki is semi-structured.** The DDQ helps the assistant organise the first few pages. A few sentences may suffice. A contract or an entire sourcing area may warrant a page of its own.

### Revisiting earlier findings

**Evidence arrives in unpredictable order.** A result needs revisiting when an input, assumption, explanation, definition or applicable requirement it relies on changes.

An amendment to a pricing agreement may have been signed in September, taken effect in October and reached the lender in February. It changes what we know about the terms that applied in November. The record of what we knew when we approved the loan in December should remain intact.

Changing the date of the adjustment may affect the liquidity forecast while leaving our estimate of the annual margin largely intact.

An AI assistant can help identify less obvious dependencies, even where an assessment of working capital makes no mention of the pricing agreement.

If an assistant disputes a reviewed finding, we keep both versions. The reviewed finding stands, visibly disputed, until a person resolves the disagreement. We retain the earlier explanation and the reasons for any revision.

### Working together

A financial analyst might discuss a forecast with one AI assistant while counsel reviews a contract with another. Both can contribute to the same investigation within their respective access rights.

Each institution can develop and test its own instructions for drafting a proposal from the wiki. A few lines on the interval between paying suppliers and collecting the higher selling price may explain much of the rationale for the proposed facility.

Preparing a proposal often brings inconsistencies to light. Comparing a draft term sheet with the cash flow forecast may lead us to reconsider the repayment schedule. What we establish in the process should find its way back into the wiki.

**Each new document should draw on what we know and expose what we still need to learn.**

## 8. Using the framework throughout an investment

**Decision points tell us what we need to know at a given time.** The order in which we find it out depends on the investment. We can use the DDQ for a single question or throughout the investment. People interpret findings and make decisions.

### Preparing to raise capital

A company can use the DDQ before approaching a lender. Its roadmap might suggest testing how much of a delay in commissioning it could accommodate if repayments started six months later.

Companies often spend weeks answering much the same questions for different lenders. The DDQ is public. A company and its advisers can prepare the answers once and decide which pages to share with each lender.

Lenders can start their reviews in parallel. Each can see which questions the shared pages leave unanswered, add its own and verify the answers independently. Each roadmap draws only on information its reader is authorised to see.

### From the first conversation to disbursement

A concept note should help us decide whether to proceed with due diligence and on what terms. A single unresolved question may have more bearing on that decision than the answers to most of the DDQ.

The financial proposal explains how the amount, currency, tenor and repayment schedule relate to the needs of the business and its ability to service the loan. Findings can be linked to proposed terms, covenants and action plans.

Counsel can compare drafts with approvals and signed agreements. Proposed terms, signed obligations and evidence of compliance are recorded separately. We retain the versions of the sources and findings used at approval.

### Monitoring and reporting

**Monitoring gives us an opportunity to test the explanations on which we based the investment.** At approval we can record what we expect to observe, when and under which circumstances.

In the example in section 5, we expect drawings to level off in June. Suppose they fall instead. Where did the money come from?

If the company has simply paid its suppliers a month late, we may have to revise a favourable assessment of its liquidity. The next payment run could tell us considerably more than the balance on the reporting date.

An annual review can examine what has changed in our understanding of the business. A covenant assessment applies the definitions in the signed agreement. An environmental and social report follows up on site conditions, incidents and agreed measures. All three can draw on the same investigation.

## 9. Connecting investment wikis

**Much of what a risk manager might want to know about a portfolio has already been investigated, one investment at a time.**

A bank could maintain a wiki for each client, linking the investigations of successive investments. New accounts, meeting transcripts, contracts and monitoring reports could update the same record over time. An incoming analyst could see how the business and its risks have changed, including lessons from earlier investments and restructurings.

An offtaker we have investigated in some detail on one investment may be a borrower on another and a guarantor on a third. If we have reason to doubt its ability to pay, we would like to know which other clients depend on it, for what and under which conditions.

Connected investment wikis form a kind of knowledge graph. An AI assistant can follow these relationships across investments and help us investigate risks nobody thought to classify in advance.

Teams can connect their wikis without centralising records or preparing additional reports. Access restrictions on confidential and privileged material also apply to findings drawn from it. A shared standard does not imply shared access.

### Which clients would be affected?

Suppose a port closes. A bank may well have information on the countries to which its clients export. It is rather less likely to have compiled a list of clients waiting for a spare part to arrive through that port.

The information may be in the notes of a recent site visit. A rice mill has been out of operation for several weeks. The date on which we expect production to resume depends on the arrival of that part.

A coffee exporter that normally ships most of its coffee through the same port may be able to use another route. The number of shipments tells us little about which of the two businesses is more exposed.

We may also discover that several exporters intend to divert their shipments to the same neighbouring port. Can it handle the additional volume?

**A perfectly reasonable assumption for each investment considered in isolation may be quite unreasonable for the portfolio as a whole.**

We need not have anticipated either question when we collected the information. Where a wiki makes no mention of a port, we may need to establish which one the company uses. What we learn in the process finds its way back into the individual wikis.

> **Illustration placeholder 6 · Connecting investment wikis**  
> Use the same portfolio twice. First identify who pays or receives US dollars. Then show the mill waiting for a spare part and several exporters diverting shipments to the same alternative port. Leave the capacity of that port open for investigation.

### Portfolio simulations

All the loans in a portfolio may be in local currency. A stronger dollar can still raise the cost of imports for one borrower and the local currency value of export receipts for another.

A company paying suppliers in dollars and adjusting selling prices quarterly may borrow more each month until it collects the higher prices. The amount drawn by then may remain outstanding for some time.

In assessing the loan, we may have satisfied ourselves that the company can meet its obligations by drawing on a credit line provided by the bank.

**How many other clients would draw on their credit lines at much the same time?**

Using amounts and dates from the underlying records, we can apply the same exchange rate scenario to each business. At what depreciation would combined drawings exceed the liquidity the bank could make available? The answer may depend as much on the timing of the depreciation as on its extent.

The same inputs can feed the bank’s stress tests and Monte Carlo simulations. An estimate of how often the limit is exceeded depends on the probabilities assigned to different paths for the exchange rate. Estimates of credit losses require further assumptions about default and recovery.

We should be able to trace the result back to individual investments. Those we have investigated in detail may be quite unrepresentative of the portfolio as a whole.

### Learning from earlier investments

After a depreciation we can rerun the model using the actual exchange rates. Where did clients draw considerably more or less than we would have expected? What did we overlook?

For loans supported by a parent guarantee, the bank could examine when support was needed, how the parent provided it and whether the source of liquidity had been identified at approval.

A register of guarantees called would give a partial account. A parent may have intervened well before a payment was missed. In other cases the bank may have restructured a loan precisely because it doubted the value of the guarantee.

### Discovering opportunities

Linking client wikis with sector and country wikis could help an origination team identify investments that would address bottlenecks faced by existing clients. Comparing the roadmaps of companies that have yet to obtain financing may reveal a common obstacle that a development bank could help remove.

**Development depends in part on which ideas we choose to finance.** AI may help us consider more of them, understand them better and give more of our attention to the people pursuing them.

## 10. An open framework

**A few simple rules can give rise to remarkably sophisticated investigations.** Bankability is designed to let knowledge accumulate, make assumptions easy to challenge and leave room for the unexpected. Beyond this, the intention is to prescribe as little as possible.

A bank can adapt the DDQ to its credit policy and make some checks compulsory. An analyst can add a question specific to a particular investment.

### A deterministic core

**Much of the work involved in investigating an investment lends itself to explicit rules.** Once we have established the relevant facts, there is often little ambiguity about which additional checks apply, whether information is missing or how a particular calculation should be performed.

Wherever practicable, these parts of the framework should be deterministic. Given the same recorded information, assessment date, assumptions and versions of the applicable rules, different users and systems should be able to reproduce the same results.

Consider a company with €10m in cash, of which €7m is legally blocked. Establishing which restrictions apply, to whom and until when may require considerable investigation. Having established that €3m is available and that €5m is due tomorrow, with no other funds available, we can agree on a shortfall of €2m.

We should be able to establish whether a disagreement concerns the facts, our explanation, the assumptions used, the calculation or the willingness of a lender to accept the risk.

### Working with existing banking systems

Bankability deliberately preserves enough detail to accommodate different approaches to risk. A bank can build on methods it has developed over decades and experiment with entirely new ones.

Once validated, amounts, currencies and maturities can feed an existing rating model. Signed terms can inform monitoring. The bank determines which records are authoritative and what may be updated. Ratings, approvals and booked exposures remain in its systems. The investment wiki retains the reasoning behind the assessment.

A common understanding of what the information means is essential. Two companies can have the same name. The reporting group may differ from the legal obligor. A loan and the guarantee covering it may be amended at different times. Stable identifiers, definitions and dates allow us to establish which information was used and to follow it back to its source.

The deterministic core should draw on established definitions and calculation rules where they fit, retaining the versions used. A policy wiki can link requirements to checks and preserve the rules in force at approval.

**The extent to which we can automate an investigation may change considerably over time. The knowledge we accumulate should remain useful throughout.**

### Using the framework with different AI assistants

The DDQ can be used independently of any particular software. The framework is already distributed with AIssociate as a versioned JSON file. A bank could generate an Excel workbook from the same definitions.

A skill tells an AI assistant how to use the framework and maintain the wiki. With ordinary linked text files, a team could use the DDQ without installing software or running code.

To save time and reduce costs, an assistant could use a System 1 model such as [Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev), where approved, to flag pages and checks for attention, leaving the rest open for review.

A rule written in JSON can still be overlooked by an assistant. Where consistent application matters, a bank can use its own software to enforce it.

A program can reject a factual entry without a source and verify a quotation. A quotation can be genuine without the source being correct or complete.

### Learning by doing

**A question that only occurred to us in the course of one investigation may be worth asking on other investments.** If it proves useful elsewhere, we can incorporate it into the DDQ. A check developed with the help of a particularly capable model can then be used by a much simpler one.

We can give different assistants the same record and see whether they identify the same applicable checks and reproduce the calculations. Given the original documents, what does each discover? Which findings does it revisit after a subsequent disclosure?

The more interesting comparison gives the same assistant the same material and time, with and without Bankability. We can use cases whose outcome the assistant could not have learnt in training and ask colleagues to review the two assessments without knowing which is which.

If we repeatedly miss the same risks, learn no more about the business and take longer to review the work, we have good reason to reconsider the approach.

The plan is to make Bankability open source so that anyone can adapt it to their own methods and requirements. Having worked on GRESB and CRREM, I would eventually like to establish a similar governance structure around Bankability, giving the institutions that use it a say in how it develops.

Very little about Bankability should be fixed. The questions, the structure of the wiki and even the principles behind the framework should be open to improvement.

**Ideally, Bankability should become more useful as people find better ways of using it, and as AI becomes more capable.**

## Annex · Optional references for development

### Risk taxonomies

The DDQ is organised in nine assessment areas. In reviewing the development wiki, we can use the eight risk families below to look for omissions. We may have examined a customer’s ability to pay in some detail. Can the supplier meet its own obligations if the customer pays late?

| Risk family | Questions that guide discovery |
| --- | --- |
| Economic viability | Can the activity continue to create value? |
| Delivery and continuity | What could prevent completion or interrupt operations? |
| Reliance on others | Whose performance matters? What alternatives are available? |
| Funding and liquidity | Can obligations be met when due? Who has access to the cash? |
| Prices and valuation | Which prices, rates, currencies or asset values matter, and to whom? |
| Rights and obligations | Which rights or permissions might lapse or prove difficult to enforce? |
| Conduct and control | Who decides, and whose interests guide them? |
| People and environment | Who or what could be harmed, where and under what circumstances? |

AIssociate, the plugin that maintains the record using a small Python program, could offer a separate index linking these headings or a bank’s own taxonomy to existing checks. The same checks would apply with or without the index.

### Technical reference standards

| Possible reference | Use in the deterministic core |
| --- | --- |
| [LEI](https://www.gleif.org/en/organizational-identity/lei-vlei/the-legal-entity-identifier-lei/) and [AnaCredit](https://www.ecb.europa.eu/stats/ecb_statistics/anacredit/html/index.en.html) | Identify legal entities and distinguish borrowers, instruments and protection. |
| [IFRS Accounting Taxonomy](https://www.ifrs.org/issued-standards/ifrs-taxonomy/) and XBRL | Match a figure to its definition, reporting entity and period. |
| [ISO 4217](https://www.iso.org/iso-4217-currency-codes.html) and [ISO 8601](https://www.iso.org/iso-8601-date-and-time-format.html) | Record currencies and dates consistently across investments. |
| [ACTUS](https://www.actusfrf.org/methodology) | Derive the payments due under a contract for a given interest rate scenario. |
| [W3C PROV](https://www.w3.org/TR/prov-o/) and [SHACL](https://www.w3.org/TR/shacl/) | Trace a result to its inputs and check entries against explicit rules. |

A bank could link the check on machine guards in section 6 to [IFC Performance Standard 2](https://www.ifc.org/en/insights-reports/2012/ifc-performance-standard-2). A complete inspection of the guards would still leave much of the standard unexamined. Each mapping should identify the edition used and any gaps in coverage.

Further reading · [Risk families](https://github.com/rrecourt2/AIssociate/blob/main/bankability/development/reference/risk-families.md) · [Technical reference standards](https://github.com/rrecourt2/AIssociate/blob/main/bankability/development/research/reference-standards.md)

## Notes and references

### Knowledge and the investment wiki

[1] F. A. Hayek, *The Use of Knowledge in Society* (1945). On the importance of knowledge of the particular circumstances of time and place.

[2] Michael Polanyi, *The Tacit Dimension* (1966). On the tacit knowledge people draw on in making judgements.

[3] Andrej Karpathy, *LLM Wiki* (2026). The approach to maintaining a wiki with a language model draws on this [original note](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f).

### Explanations and complex systems

[4] Herbert A. Simon, *The Architecture of Complexity* (1962), and Donella H. Meadows, *Thinking in Systems* (2008). On relationships between parts of a system, feedback and the choice of boundaries.

[5] Karl Popper, *Conjectures and Refutations* (1963). The discussion of falsification draws particularly on the idea that we can learn by seeking out errors in our own explanations.

[6] David Deutsch, *The Beginning of Infinity* (2011), chapter 1, *The Reach of Explanations*. On why it matters that the details of an explanation are difficult to vary while retaining its ability to account for what we observe. The reach of an explanation extends to circumstances we have yet to encounter.

### Financing and uncertainty

[7] Philippe Aghion and Patrick Bolton, *An Incomplete Contracts Approach to Financial Contracting* (1992). On the allocation of control rights when contracts cannot anticipate all future circumstances.

[8] Michael Pettis, *The Volatility Machine* (2001), and Nassim Nicholas Taleb, *Antifragile* (2012). On how financial structures and other arrangements can alter our exposure to uncertainty.

### The working draft

The [Bankability framework](https://github.com/rrecourt2/AIssociate/tree/main/bankability) (v6.1.1) contains 643 checks across 72 assessment topics. [AIssociate](https://github.com/rrecourt2/AIssociate) (v0.14.1) combines a skill and a record tool. The [licence](https://github.com/rrecourt2/AIssociate/blob/main/LICENSE) is under discussion.

Definitions are maintained in YAML and published in [JSON](https://github.com/rrecourt2/AIssociate/blob/main/aissociate/framework.json). The current DDQ has one testable statement per topic. Reassessment is handled through review rules. The specific currency stress test in the DDQ currently requires a mismatch of more than about a tenth of debt. Section 6 suggests why this threshold warrants review.

The trials to date have used public information. Separate results for multiple statements and for tests of explanations, the skills-only approach, the optional risk index and the portfolio applications are proposals.

Annexes A.1 to A.5 of [version 76](https://github.com/rrecourt2/AIssociate/blob/9dc1dad5dd292418f0035d2f8b0e611146d8cc7c/bankability/development/methodology.md#L269-L406) remain the design basis except where revised by this paper or later decisions. The development wiki documents these rules and the reasons for changing them.

[Due diligence framework](https://testing.bankability.io/framework) · [Development wiki](https://testing.bankability.io/wiki) · [Feedback on version 77](https://github.com/rrecourt2/AIssociate/blob/claude/epic-keller-i51nga/bankability/development/paper-feedback.md#version-77)
