---
title: The Bankability Methodology
about: paper
version: 80
date: 2026-12-23
---

> **About this page.** This is the methodology paper, working draft v80 of 23 December 2026, in Markdown and word for word. [Word version](Bankability-Methodology-v80.docx) · [Feedback](paper-feedback.md). Earlier wiki pages that cite the paper without a version refer to [version 76](https://github.com/rrecourt2/AIssociate/blob/9dc1dad5dd292418f0035d2f8b0e611146d8cc7c/bankability/development/methodology.md). Its [Annexes A.1 to A.5](https://github.com/rrecourt2/AIssociate/blob/9dc1dad5dd292418f0035d2f8b0e611146d8cc7c/bankability/development/methodology.md#L269-L406) remain the basis for development except where version 80 or later decisions revise them.

# The Bankability Methodology

*A bottom-up approach to knowledge development in investment analysis*

Rik Recourt · Working draft v80 · 23 December 2026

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

Suppose a company reports a gross margin of 24% for the second year running, although the price of its main input has risen by 18%. Management attributes this to quarterly price adjustments in its sales contracts.

**Is it so?** Have we calculated the margin on the same basis in both years? Has the company changed the way it allocates overheads to cost of sales?

**Is that why?** How much lower would the margin have been without the price adjustments? What else changed during the year?

**Will it hold?** If the contracts expire before the loan is repaid, on what terms are customers likely to renew?

We may be quite sure of the answer to the first question and know very little about the other two.

### What does the bankability of this company depend on?

The same company may be able to service a loan over five years and struggle to repay it in three. Its bankability depends in part on the terms we propose. We need to establish how the company could meet its obligations on those terms and under what circumstances it might fail to do so. Whether we are prepared to lend is a separate question.

For a lender, the investigation generally starts with the sources of repayment. Where a loan is to be repaid from operating cash flow, how much cash will be available to the borrower when payments fall due?

If repayment depends on the company’s ability to pass on increases in input costs, we can investigate how the adjustments work.

The contracts specify which costs are reflected in the selling price and when the price changes. We can compare the index used in the contracts with the prices the company actually pays, and the adjustment due under the contracts with the amounts invoiced and collected.

The interval between paying suppliers and collecting the higher selling price may explain much of the increase in the company’s working capital requirement when input costs rise. A provision we came across while investigating margins can have a bearing on the amount and tenor of the loan.

**What starts as a single question gradually develops into a network of increasingly specific and testable explanations.**

> **Illustration placeholder 2 · From repayment to a particular contract**  
> Trace one line from repayment through cash generation to the price adjustment and its timing. Let the payment dates reappear in the assessment of working capital. The two lines of enquiry meet at the same detail.

## 3. Understanding businesses as complex systems

**One of the difficulties of investment analysis is deciding where to draw the boundaries of an investigation.**

A parent guarantee may appear to provide a second source of repayment. If the parent depends on dividends from the borrower for much of its liquidity, the very circumstances in which we would call on the guarantee may leave the parent short of cash.

We can investigate this by examining the cash flows of the borrower and the parent under the same circumstances, allowing for the timing of their respective obligations and any restrictions on the transfer of funds. The parent may well have other sources of liquidity.

A parent may also guarantee the debts of several subsidiaries. If they all depend on the same customer, how many of those guarantees might be called at once?

Systems thinking helps us recognise when we have counted the same source of repayment several times. It can also help us understand how a business withstands a disruption. Several plants may be able to take over each other’s orders if one has to close. The accounts of each plant tell us little about the value of that arrangement.

The idea that a whole can have qualities that none of its individual parts possess is known as *emergence*. It is central to complexity science. Many of the qualities we look for in a business, such as resilience, adaptability and competitive advantage, emerge from the way its various parts interact.[4]

The availability of credit can itself influence the value of the assets against which we lend. Rising collateral values may in turn encourage further lending.[7]

Much of the knowledge we acquire about a business is traditionally aggregated into reports, indicators and risk ratings. In the process, we lose much of the detail that helps us understand these relationships. AI changes the economics of keeping that detail.

This is the sense in which the approach is bottom-up. From the terms of a single guarantee we can follow the links in the investment wiki to the loans it covers and establish how much of a portfolio depends on one parent company.

**What emerges from these relationships is often what makes a business worth investing in.**

## 4. A common framework for investigation

**Can the holding company make its next repayment?**

The consolidated accounts may show ample cash. If the holding company relies on dividends, we need to know which subsidiaries hold the cash, how much their lenders allow them to distribute and when the money can reach the holding company.

The DDQ asks where the money to service the loan will come from. In this case, answering that question takes us into the loan agreements of companies that may have no obligation to us.

Bankability provides common definitions for the parties, activities and relationships we record and indexes to help us find the relevant checks.

| What to examine | What we need to establish |
| --- | --- |
| Investment and instrument | Objectives, use of funds, terms and sources of repayment, return or recovery. |
| Business activity, project or site | Where value and cash are generated, resources used and risks borne. |
| Legal entities, people and assets | Who owns or controls what, where obligations and assets sit, and who can make decisions. |
| Relationships and contracts | How parties, activities and assets depend on each other and how cash, obligations and risk move between them. |
| External drivers | Which prices, rates, policies, hazards or other conditions affect the investment and which exposures share a common cause. |

The holding company may itself have lent the proceeds to a subsidiary. The terms of that loan could determine whether we are repaid on time, even though the loan disappears on consolidation.

A working capital loan may be exposed to an unrelated construction project if both draw on the same cash flow.

Environmental or social risks may arise at a single site. A borrower may repay on time while breaching its obligations to workers or neighbouring communities. These obligations matter in their own right. An environmental specialist and a lender may draw on the same information about a plant and have quite different questions to answer.

A development finance institution may also need to assess additionality. If the project would have gone ahead on the same terms without our involvement, what difference do we expect to make? How would we know?

### Discovery indicators

**Some of the most useful questions in a due diligence questionnaire help us establish which other questions are relevant.** In Bankability, these are referred to as discovery indicators.

A manufacturer that lends to its customers needs some of the same checks as a bank. Establishing that it does so may lead us to investigate the quality of its loan portfolio, how the loans are funded and the extent to which its sales depend on its ability to continue providing credit.

The first indication that the manufacturer finances its customers may be a note to the accounts on trade and other receivables.

Rising arrears on these loans would give us reason to look more closely. To test whether delays in collection could leave the company short of cash, we compare the delayed receipts with payments due, allowing for the liquidity available at each date.

The DDQ already asks whether a guarantor can meet its obligations without income from the borrower. If we have reason to doubt this, it calls for a joint assessment of their cash flows.

### What makes a check relevant?

Some questions are asked of every borrower. The answers help us discover which other checks apply. We may also discover something in the course of the investigation that calls for a new check. An applicable requirement can make a check compulsory even before an exposure is known.

An index of familiar risks can help us decide where to look. The same exposure can appear under several headings without being recorded several times. Neither the index nor the Bankability roadmap determines which checks apply.

Information can be recorded in any order. We may already have the manufacturer’s loan portfolio at our disposal by the time we come to examine the extent of its lending activities.

**Discovery continues throughout the investment.** If we do not yet know whether a check applies, the question stays open. Excluding a check or considering a risk immaterial requires evidence of its own. It should be possible to establish what we examined, which criteria we applied and what would lead us to reconsider.

An incorrect answer to a discovery question may leave an entire part of a business unexamined. Answers that rule out a large number of checks deserve particular scrutiny.

**The DDQ guides discovery but should never define its limits.**

### What a check helps us establish

**A check tells us what we need to know and what evidence would establish it.** If the answer has already been found elsewhere, there is no need to ask the same question again. Where we are testing an explanation, the check should also say what we expect to find if we are right.

A record of each loan’s amount, currency, maturity and lender can support both liquidity and currency tests. It should reconcile to reported debt. We can reuse this information wherever the definition, period and reporting boundary are appropriate.

An assessment topic describes what is examined and why. It brings together questions and tests relevant to the subject. One topic may give rise to several testable statements.

When assessing an investment, we specify whose objective or obligation is at stake, what it depends on and under which conditions it is expected to hold. We record the result of testing each statement separately.

| What we rely on | What the distinction means in practice |
| --- | --- |
| A necessary condition | Something that must be the case, in fact or in law, at a given date. If approval requires a permit to be in force, an expectation that it will be issued is insufficient. |
| A resilience assumption | An expectation about how the business would cope under specified circumstances. A shortfall in a stress test tells us how the investment might fail under those assumptions. |
| An outcome target | An intended result, with a baseline, a measure and a date. A reduction in electricity use per tonne can be assessed even if total use has risen. |

A missing machine guard calls for action even if the loan has already been made.

How we test a proposed solution also depends on what it changes. We can inspect a repair, repeat a cash flow test with an additional liquidity buffer or investigate the ability of a party taking over a risk to meet its obligations under the same circumstances.

### What are we testing?

A check on historical margins can establish whether they fell. If margins held, the question of how much of the increase in costs the company passed on remains open. A test of the proposed explanation should have a result of its own.

Where repayment depends on the company’s ability to raise prices, we have reason to test what happens if it cannot. A favourable result on the historical check should never, by itself, make the stress test inapplicable.

**The DDQ embodies what we have learnt about investigating investments. The investment wiki embodies what we have learnt about a particular investment.**

## 5. Developing and testing explanations

Bankability draws on the idea that knowledge develops through our attempts to identify and correct errors.[5] Falsification gives us a practical way of going about this. We look for circumstances in which we could establish that our explanation is wrong.

If a company has been able to pass on every increase in input costs for the past ten years, it is tempting to assume that it will be able to do so again. This is an example of induction. Both people and AI can arrive at a perfectly plausible forecast in this way without having understood what enabled the company to raise its prices.

**One of the most useful functions of the DDQ is to prompt us to look for what could show us to be wrong.** A check devised in advance may be particularly valuable when neither the analyst nor the AI assistant sees much reason to question an assumption.

### What an explanation leads us to expect

If we attribute stable margins to pricing power and cite the stability of margins as evidence of pricing power, we have learnt very little. What else would we expect to observe?

For deliveries covered by an agreement, we can calculate the new selling price from the contractual formula and the relevant index readings. Where possible, we record the price we expect before looking at the invoice. We can then compare it with what the customer actually paid after rebates and credit notes.

A good explanation is *hard to vary*.[6] The agreement names a particular index, a date and the customers to whom the adjustment applies. If several quite different indices and dates fit the invoices equally well, we may need to find a period in which the indices moved apart.

### Distinguishing between explanations

Customers may have accepted higher prices because their contracts required them to, or because they had few alternatives. The latter may also explain why they accepted the clause in the first place.

Where two explanations fit the available information, we can look for circumstances in which they lead us to expect different results.

For instance, the contractual formula may have called for a price reduction in a quarter in which the market price of the finished product continued to rise. A comparison of prices on sales within and outside the agreement during that quarter could tell us more about how prices are set than several years of data in which the two moved together.

> **Illustration placeholder 3 · Where explanations lead to different expectations**  
> Show two explanations consistent with the same price history. At the quarterly reset, one implies a fall in the invoice price and the other a rise. Leave the actual invoice to be checked.

### What kept the gross margin at 24%?

Suppose we establish that customers paid the prices specified in their contracts. We have explained how those prices were set. Have we also explained why the company’s gross margin held?

It helps to consider what each explanation would lead us to expect from the same sales records.

| What we examine | Contractual adjustments | Pricing power beyond the contract | A shift in sales towards higher-margin products |
| --- | --- | --- | --- |
| Prices on the adjustment date | Move as the formula specifies, even if the market moves the other way. | No particular date follows from pricing power alone. | No particular change in price is required. |
| Prices on renewal without the clause | The old clause no longer explains the price. | Customers may still accept increases that they could refuse. | The mix of sales tells us little about renewal terms. |
| Gross margin at last year’s sales mix | Any benefit from the clause remains on covered sales. | Any benefit from higher prices negotiated outside the clause also remains. | The margin would have been lower had the mix remained unchanged. |

### How much does each explain?

Suppose the company sells two products. We calculate each product’s share of revenue and its gross margin on the same basis in both years.

| Product | Share of revenue last year | Share of revenue this year | Gross margin last year | Gross margin this year |
| --- | --- | --- | --- | --- |
| A | 80% | 65% | 20% | 17% |
| B | 20% | 35% | 40% | 37% |
| Company | 100% | 100% | 24% | 24% |

At last year’s revenue shares, this year’s gross margin would have been 21% (80% × 17% + 20% × 37%). The shift towards product B accounts for the remaining three percentage points.

The price adjustments may have prevented a much larger fall. To find out, we can recalculate the margin on the quantities sold at the prices that would have applied without the adjustments.

**The margin fell on both products and held for the company as a whole.**

### What remains unexplained?

Suppose we reconcile the change in gross margin to changes in selling prices, procurement costs and the mix of products sold. The effects can overlap. An increase in the price of a product matters more if the company also sells more of it. We should be able to see how the calculation treats the overlap.

If the cost per unit sold rises in February and the selling price adjusts in April by the same amount, we would expect to earn less per unit in February and March. If we find no such dip, the timing of the purchases or a change in the products sold may be worth investigating.

Even a complete reconciliation leaves us with a question. Did customers buy more of product B, or did the company lose orders for product A? The same shift in the sales mix could accompany an expansion or a contraction of the business. Prices alone could also change the revenue shares, leaving quantities sold unchanged.

### When observations are difficult to reconcile

A customer paying less than the formula implies may indicate that we have misunderstood the contract, missed a subsequent agreement or overlooked a concession made to retain the customer.

An AI assistant can usually suggest a plausible explanation for an exception. A concession made to secure a renewal might be reflected in the correspondence with the customer, the terms of the new agreement or the treatment of other customers renewing around the same time.

If we find no evidence of a concession and have to come up with a different reason for each discrepancy, we may have to give up the idea that the formula explains the prices customers pay.

The most convincing of the explanations we have considered may still be wrong. Which observations have we yet to account for?

### How far does the explanation carry?

Suppose the agreements have another two years to run. The proposed loan has a tenor of five years. What have we learnt about the company’s ability to pass on increases in costs in the remaining three?

If the loan finances a doubling of capacity, how much of the additional output can the company sell on comparable terms?

Why did customers agree to the adjustments in the first place? What terms have other suppliers been able to agree in similar circumstances?[8]

**Could the company still repay the loan if its largest customers insisted on a cap on price increases at renewal?**

### When will the company be able to repay?

A company that recovers an increase in input costs euro for euro may earn the same gross profit per unit and see its gross margin as a percentage of sales decline.

Suppose a company sells one unit a month for €100. It pays €80 for the inputs when it delivers the unit and collects from its customer two months later. The remaining €20 a month goes towards other expenses. The business has been operating on this basis for some time.

In February the cost rises to €90. The selling price increases to €110 in April. The first invoice at the higher price is paid in June.

| Period | What happens to the company’s cash position? |
| --- | --- |
| February and March | Each month the company pays out €110 and collects €100. It has borrowed an additional €20 by the end of March. |
| April and May | It now invoices €110 but still collects €100. By the end of May the additional borrowing amounts to €40. |
| June onwards | It collects €110 and pays out €110 each month. The additional €40 remains outstanding. |

Of the €40, half went towards the higher cost of the goods sold in February and March. The other half is tied up in the two months of sales still to be collected. The gross margin has recovered from 10% to 18.2%, against 20% in January. We have left interest and taxes out of the calculation.

**We have explained why the company needs another €40. We have yet to explain how it will repay it.**

“The company is able to pass on increases in costs” may be a reasonable assumption in a profitability forecast. It tells us little about the size or tenor of the facility. Will the company repay it from operations, sell assets or depend on refinancing?[9]

### The Bankability roadmap

How far we pursue a question depends on what we might learn and the effort involved. An assumption on which several conclusions depend may warrant particular attention.

The Bankability roadmap draws on the record and the wiki to suggest what to investigate or improve next. Each suggestion should explain what it could establish or change. A conversation with a customer about renewal terms may tell us more about repayment in years three to five than another year of invoices.

We can revise priorities as we go. Unmet conditions and deadlines remain visible.

There is also considerable value in giving experienced people the freedom to follow their intuition. AI reduces the cost of exploring where it leads.

If a dependency is too uncertain, we may change the financing structure to rely less on it or agree in advance who can intervene if things go wrong.[10] Adjusting the repayment schedule may be more useful than refining the forecast.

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

**A company may withstand a rise in input costs or a delay in payment by a customer and run out of cash if both occur in the same quarter.**

### How much have we learnt from a test?

**If we were wrong, how likely is it that our investigation would have shown it?**[11]

Every invoice we examine may agree with the contractual formula. We may have learnt a great deal about how the company invoices its customers and very little about the prices they ultimately pay.

If the company selected the invoices, we may have missed the customers for whom it made an exception. We could select transactions from the sales ledger ourselves and follow them through to settlement, including any year-end rebates and credit notes.

An AI assistant helping a company raise capital may have read all its correspondence with customers before suggesting why a particular price was agreed. How much do we learn if it then finds a letter consistent with its explanation?

What might we have found in the same correspondence had we been wrong? What would we expect to see in the next round of negotiations?

We can rarely put a figure on the likelihood of discovering an error. We can often say quite precisely which errors would have escaped our attention.

### What matters?

A sharp fall in revenue may be easy to account for. How a company managed to maintain its sales in a rapidly declining market may warrant considerably more investigation.

A loan may account for very little of a company’s debt and still be the only one due next month. A cut-off based on its share of total debt could leave it out of the investigation altogether.

A loan agreement may specify a minimum cash balance. A bank may require a particular stress test on every loan. We record which terms and policies apply and use them consistently.

Beyond these requirements, how far we pursue a question depends on what rests on the answer. Where possible, we can establish how much would have to change before our assessment would change. Where we take a question no further, we retain the reasons for doing so.

**A check should be as specific as possible about what we are trying to establish and prescribe as little as possible about the significance of what we find.**

### Dealing with uncertainty in practice

We may know little about future commodity prices or the likelihood of a prolonged drought. We can often say considerably more about how either would affect a business.

A depreciation may raise the cost of servicing a dollar loan and increase the local currency value of export receipts. Which comes first?[12]

**Discovery, risk signals and tests serve different purposes.** A currency mismatch gives us a reason to investigate. If the exposure remains untested, the signal and the reason for stopping there should remain visible.

| Type of check | Currency mismatch |
| --- | --- |
| Discovery | In which currencies does the company earn, incur costs and borrow? |
| Risk signal | Is any debt payable in a currency other than the one in which the company generates the cash to service it? |
| Test | Can payments be met at the chosen depreciation and over the period under review? At what exchange rate would cash first fall short, and when? |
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

The amount of knowledge we can accumulate about an investment may increase considerably with AI. The amount of time we have to familiarise ourselves with it is unlikely to increase accordingly.

A short account of how the business works should give a colleague taking over the investment a fairly good idea of what makes the business unusual, what the investment depends on and where our understanding is weakest.

For someone already familiar with the investment, it may be sufficient to see what we have learnt since the last review, how this affects our earlier assessment and which questions warrant further investigation.

### Explanations at different levels

Several explanations may account for the same result. They may compete with one another, work together or explain one another. In the wiki we can follow each link and see what led us to make it.

A company may be able to raise prices because customers have few alternatives. We can establish how many alternatives customers have and how much more they paid. To test the link between them, we might examine what happened to renewal terms when a second supplier entered the market.

A paragraph on margins may lead us to a comparison of realised selling prices, the terms agreed with individual customers and eventually the relevant clauses and invoices.

The same contract may be relevant to our assessment of working capital. A link between the two pages can explain how a delay in repricing affects the borrower’s funding needs. There is no need to reproduce the analysis.

We can also work in the other direction.

A credit note may be the first indication that the company has had to make a concession to retain a customer. If similar concessions have been made on most contracts coming up for renewal, we may have reason to reconsider our assessment of the company’s competitive position.

**How much of next year’s revenue forecast assumes that customers will renew on the old terms?**

> **Illustration placeholder 5 · Explanations at different levels**  
> Put observations in the boxes. Label the arrows with the proposed reasons. Show how a change in renewal terms affects both the forecast margin and the borrowing requirement. Link each test to the relationship it examines.

### The record and the wiki

The record preserves what was investigated, how and with what result. It retains sources, conflicting accounts, test results and outstanding checks. A figure has a definition, a period and a scope. An observation made on a site visit has an author and a date.

The record shows what we expected to find, what we found and the sources we used. The wiki explains how this changed our understanding, which alternatives remain and why we gave others up.

**The investment wiki is semi-structured.** The DDQ helps the assistant organise the first few pages. A few sentences may suffice. A contract or an entire sourcing area may warrant a page of its own.

### Revisiting earlier findings

**Evidence arrives in unpredictable order.** A result needs revisiting when an input, assumption, explanation, definition or applicable requirement it relies on changes.

An amendment to a pricing agreement may have been signed in September, taken effect in October and reached the lender in February. It changes what we know about the terms that applied in November. The record of what we knew when we approved the loan in December should remain intact.

Changing the date of the adjustment may affect the liquidity forecast while leaving our estimate of the annual margin largely intact.

An AI assistant can help identify less obvious dependencies, even where an assessment of working capital makes no mention of the pricing agreement.

If an assistant disputes a reviewed finding, we keep both versions. The reviewed finding stands, visibly disputed, until a person resolves the disagreement. We retain the earlier explanation and the reasons for any revision.

### Working together

Several specialist AI assistants can work on the same investigation within their respective access rights. One might examine the pricing agreements while another traces receipts through the accounts.

Where much depends on an explanation, it is good practice to have someone else test it. A colleague or a second assistant can investigate the question before seeing our answer, or suggest ways of challenging it. The wiki preserves both accounts.

Preparing a proposal often brings inconsistencies to light. Comparing a draft term sheet with the cash flow forecast may lead us to reconsider the repayment schedule.

**Each new document should draw on what we know and expose what we still need to learn.**

## 8. Using the framework throughout an investment

**A lender may be prepared to approve a loan before a permit has been issued and require it to be in force before disbursement.** We can investigate the permit at any time. The approval tells us when we need the answer.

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

An AI assistant could follow the links between the three wikis to establish which payments would be at risk if the offtaker failed.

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

A company paying suppliers in dollars and adjusting selling prices quarterly may need to draw on a credit line until it collects the higher prices. The amount drawn by then may remain outstanding for some time.

**How many other clients would draw on their credit lines at much the same time?**

Using amounts and dates from the underlying records, we can apply the same exchange rate scenario to each business. At what depreciation would combined drawings exceed the liquidity the bank could make available? The answer may depend as much on the timing of the depreciation as on its extent.

The same inputs can feed the bank’s stress tests and Monte Carlo simulations. An estimate of how often the limit is exceeded depends on the probabilities assigned to different paths for the exchange rate. Estimates of credit losses require further assumptions about default and recovery.

We should be able to trace the result back to individual investments. Those we have investigated in detail may be quite unrepresentative of the portfolio as a whole.

### Learning from earlier investments

After a depreciation we can rerun the model using the actual exchange rates. Where did clients draw considerably more or less than we would have expected? What did we overlook?

If similar investments took longer than expected to reach full production, what delayed them? Which of those circumstances apply here?

An AI assistant can suggest comparisons from its own knowledge and follow them up in other investment wikis or published accounts. Where we rely on a comparison, we should be able to trace it to its sources and explain why it is relevant.

A register of guarantees called would tell us little about the parents who intervened before a payment was missed. The individual wikis may tell us when they did so and why.

### Discovering opportunities

Linking client wikis with sector and country wikis could help an origination team identify investments that would address bottlenecks faced by existing clients. Comparing the roadmaps of companies that have yet to obtain financing may reveal a common obstacle that a development bank could help remove.

**Which investments would become possible if we could remove that obstacle?**

## 10. An open framework

**A few simple rules can give rise to remarkably sophisticated investigations.** Bankability is designed to let knowledge accumulate, make assumptions easy to challenge and leave room for the unexpected. Beyond this, the intention is to prescribe as little as possible.

A bank can adapt the DDQ to its credit policy and make some checks compulsory. An analyst can add a question specific to a particular investment.

### A deterministic core

A program can calculate the margin at last year’s sales mix, identify missing sales figures and flag a forecast that relies on an agreement due to expire before the loan is repaid. Why customers agreed to the price increases remains a separate question.

Wherever practicable, these parts of the framework should be deterministic. Given the same recorded information, assessment date, assumptions and versions of the applicable rules, different users and systems should be able to reproduce the same results.

Consider a company with €10m in cash, of which €7m is legally blocked. Establishing which restrictions apply, to whom and until when may require considerable investigation. Having established that €3m is available and that €5m is due tomorrow, with no other funds available, we can agree on a shortfall of €2m.

We should be able to establish whether a disagreement concerns the facts, our explanation, the assumptions used, the calculation or the willingness of a lender to accept the risk.

### Working with existing banking systems

Once validated, amounts, currencies and maturities can feed an existing rating model. Signed terms can inform monitoring. The bank determines which records are authoritative and what may be updated. Ratings, approvals and booked exposures remain in its systems. The investment wiki retains the reasoning behind the assessment.

Two companies can have the same name. The reporting group may differ from the legal obligor. A loan and the guarantee covering it may be amended at different times. Stable identifiers, definitions and dates allow us to establish which information was used and to follow it back to its source.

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

The DDQ could retain explanations we have encountered before and the tests that helped us distinguish between them. The next analyst may recognise a change in product mix much sooner. We should still ask what the familiar explanations fail to account for.

We can give different assistants the same record and see whether they identify the same applicable checks and reproduce the calculations. Given the original documents, what does each discover? Which findings does it revisit after a subsequent disclosure?

The more interesting comparison gives the same assistant the same material and time, with and without Bankability. We can use cases whose outcome the assistant could not have learnt in training and ask colleagues to review the two assessments without knowing which is which.

If we repeatedly miss the same risks, learn no more about the business or take longer to review the work, we have good reason to reconsider the approach.

The plan is to make Bankability open source so that anyone can adapt it to their own methods and requirements. Having worked on GRESB and CRREM, I would eventually like to establish a similar governance structure around Bankability, giving the institutions that use it a say in how it develops.

Very little about Bankability should be fixed. The questions, the structure of the wiki and even the principles behind the framework should be open to improvement.

**Ideally, Bankability should become more useful as people find better ways of using it, and as AI becomes more capable.**

## Annex · Explanations in the record

Most explanations need no more than a sentence on a wiki page. Where we rely on one to reach a conclusion, it helps to keep a separate record of how we tested it.

### Six questions

1. What are we trying to explain?

2. What depends on the answer?

3. What might explain it, and how much of it?

4. What would we expect to observe if each explanation were right, and where do those expectations differ?

5. If we were wrong, how likely is it that our investigation would have shown it?

6. What does each explanation rest on, and how far does it carry?

The second question helps us decide how far to pursue the others. The last often leads us to the next thing to explain. Why did customers agree to bear the cost of higher input prices?

We can establish that a required machine guard is missing without knowing why. Finding out why it is missing may help us prevent a recurrence.

### What we keep

| In the record | An example from section 5 |
| --- | --- |
| What we rely on | The forecast assumes that customers will absorb future increases in costs. |
| Whose explanation | Management attributes stable margins to price adjustments. The analyst also examines the change in product mix. |
| What we expect | If the change in mix helped sustain the margin, this year’s margin at last year’s mix should be lower than 24%. |
| What we find | At last year’s mix the margin would have been 21%. This calculation leaves open how much repricing contributed. |
| What it rests on | Comparable product accounts and the sales mix in each year. The pricing agreements expire two years into a five-year loan. |

We keep each test result with its sources and retain earlier expectations when we revise them. A date tells us when we recorded an expectation. We also need to know what we had already seen.

When an explanation fails, we revisit the findings and forecasts that relied on it. A program can identify the links recorded so far. The reviewer judges which alternatives the test could distinguish and which errors it might have missed.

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

[7] George Soros, [Fallibility, Reflexivity, and the Human Uncertainty Principle](https://www.georgesoros.com/2014/01/13/fallibility-reflexivity-and-the-human-uncertainty-principle-2/) (2014). On the interaction between the availability of credit and collateral values.

[8] Bent Flyvbjerg, [From Nobel Prize to Project Management: Getting Risks Right](https://arxiv.org/abs/1302.3642) (2006). On the outside view of Daniel Kahneman and Amos Tversky and the use of comparable projects in forecasting.

### Financing and uncertainty

[9] Hyman P. Minsky, [The Financial Instability Hypothesis](https://www.levyinstitute.org/pubs/wp74.pdf) (1992). On the extent to which borrowers depend on refinancing.

[10] Philippe Aghion and Patrick Bolton, *An Incomplete Contracts Approach to Financial Contracting* (1992). On the allocation of control rights when contracts cannot anticipate all future circumstances.

[11] Deborah G. Mayo, [Novel Evidence and Severe Tests](https://www.cambridge.org/core/journals/philosophy-of-science/article/abs/novel-evidence-and-severe-tests/6CDD5F008B3F8269C754792DEAB9F4D2) (1991). Popper advocated severe tests. Mayo examines what makes a test severe and why the novelty of the evidence alone cannot tell us.

[12] Michael Pettis, *The Volatility Machine* (2001), and Nassim Nicholas Taleb, *Antifragile* (2012). On how financial structures and other arrangements can alter our exposure to uncertainty.

### The working draft

The [Bankability framework](https://github.com/rrecourt2/AIssociate/tree/main/bankability) (v6.1.1) contains 643 checks across 72 assessment topics. [AIssociate](https://github.com/rrecourt2/AIssociate) (v0.14.1) combines a skill and a record tool. The [licence](https://github.com/rrecourt2/AIssociate/blob/main/LICENSE) is under discussion.

Definitions are maintained in YAML and published in [JSON](https://github.com/rrecourt2/AIssociate/blob/main/aissociate/framework.json). In v6.1.1, OBS_INPUT_010 can treat a stable margin as evidence of cost pass-through. OBS_INPUT_011 then remains inactive. Sections 4 and 5 propose separating these checks. Section 6 proposes removing arbitrary cut-offs.

Trials have used public information. Separate results for explanations and multiple statements per topic, the skills-only approach, the optional risk index and portfolio applications remain proposals.

Annexes A.1 to A.5 of [version 76](https://github.com/rrecourt2/AIssociate/blob/9dc1dad5dd292418f0035d2f8b0e611146d8cc7c/bankability/development/methodology.md#L269-L406) remain the design basis except where revised by this paper or later decisions. The development wiki documents these rules and the reasons for changing them.

[Due diligence framework](https://testing.bankability.io/framework) · [Development wiki](https://testing.bankability.io/wiki) · [Feedback on version 77](https://github.com/rrecourt2/AIssociate/blob/main/bankability/development/paper-feedback.md#version-77)
