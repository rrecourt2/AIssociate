---
title: The Bankability Methodology
about: paper
version: 91
date: 2026-12-29
---

> **About this page.** This is the methodology paper, working draft v91 of 29 December 2026, in Markdown and word for word. [Word version](Bankability-Methodology-v91.docx) · [Feedback](paper-feedback.md). Earlier wiki pages that cite the paper without a version refer to [version 76](https://github.com/rrecourt2/AIssociate/blob/9dc1dad5dd292418f0035d2f8b0e611146d8cc7c/bankability/development/methodology.md). Its [Annexes A.1 to A.5](https://github.com/rrecourt2/AIssociate/blob/9dc1dad5dd292418f0035d2f8b0e611146d8cc7c/bankability/development/methodology.md#L269-L406) remain the basis for development except where version 87 or later decisions revise them.

> The ten checks in the [Bankability pilot](https://github.com/rrecourt2/bankability/blob/1637e995bf73b99e3a812919460e8661aab9fa5d/wiki-first/skill/framework/ddq.json) cover margins, customers and liquidity. The guarantee checks discussed in sections 4 and 10 come from the earlier DDQ. [What can we learn from a check?](https://github.com/rrecourt2/bankability/blob/main/wiki-first/development/models-and-checks.md) proposes a way to test whether the same reasoning helps elsewhere.

# The Bankability Methodology

*A bottom-up approach to knowledge development in investment analysis*

Rik Recourt · Working draft v91 · 29 December 2026

## Executive summary

AI can draft a convincing investment memorandum without having investigated the risks that matter. Bankability is a public framework for due diligence with AI. It helps lenders and companies investigate a business, test assumptions and build on what they learn.

A company may have passed on every increase in the cost of its main input and still run out of cash. How long after paying its suppliers does it collect the higher price from its customers?

We can investigate a business or a market long before we have an investment in mind. For a lender, the investigation often starts with a simple question. *What does the bankability of this company depend on?*

The Bankability Due Diligence Questionnaire (DDQ) brings together the questions, tests and evidence requirements we’ve thought of in advance. An AI assistant can suggest others as it learns about the business. What starts as a single question gradually develops into a network of increasingly specific and testable explanations.

The assistant keeps a record of the investigation and maintains a wiki explaining what we have learnt. The Bankability roadmap suggests what to investigate or improve next. A company can share selected pages with several lenders, each making its own assessment.

By connecting investment wikis, a bank could investigate risks across its portfolio, run simulations and identify new investment opportunities.

The final page indicates what has been implemented so far.

*I hope the detail in this paper does not obscure the simplicity of the underlying idea. You share whatever information you have. The AI organises it, tests hypotheses and helps you figure out what is worth investigating next.*

## 1. The knowledge problem in investment analysis

**Investment processes are largely organised around the production of conclusions, rather than the accumulation of knowledge.**

In preparing an investment proposal, we generally learn much more about a business than we end up writing down. Once we’ve satisfied ourselves that a risk is small, there’s usually little point in giving it much space in the proposal. A year later, our reasons for dismissing it may be precisely what a colleague reviewing the investment needs to know.

Suppose we decided that a borrower could readily replace its largest supplier. A year later that supplier closes. What a colleague would like to know now is who else could deliver, how soon and on what terms. The memorandum may say only that supply risk is low.

We lose further detail when we look at a portfolio. A bank can readily establish how much it has lent in US dollars. How much will its clients have to pay their suppliers in dollars over the next three months? Each investment team may know the answer for its own clients.

**Credit memos alone cannot show AI how sound investment analysis is carried out.** Nor can AI reliably reconstruct an investigation from source documents.

Investment officers and specialists gain knowledge through site visits, negotiations and experience. Much of this knowledge is specific to the deal.[1] Some of it is tacit, difficult to put into words.[2] AI can therefore write a convincing analysis without recognising what is unusual about a business.

### Letting knowledge accumulate

**A wiki gives the investigation a memory beyond any single AI conversation.** An AI assistant maintains the investment wiki, which we can read, correct and expand.[3] The investment wiki sits between the source documents and the proposals, assessments and reports prepared over the life of an investment.

As we share documents and notes, the assistant updates the relevant pages and links each finding to its source. A management explanation can be linked to the figures it concerns and checked against other sources. If a new report contradicts something we learnt on a site visit, we can see both accounts.

A colleague can follow the reasoning in the wiki, examine the underlying record and return to the original evidence.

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

If costs rise in February, the company adjusts its prices in April and customers pay two months later, the first extra cash comes in June. A clause we examined to understand the company’s margins has given us four months of additional borrowing to account for.

**What starts as a single question gradually develops into a network of increasingly specific and testable explanations.**

> **Illustration placeholder 2 · From repayment to a particular contract**  
> Trace one line from repayment through cash generation to the price adjustment and its timing. Let the payment dates reappear in the assessment of working capital. The two lines of enquiry meet at the same detail.

## 3. Understanding businesses as complex systems

**One of the difficulties of investment analysis is deciding where to draw the boundaries of an investigation.**

A parent guarantee may appear to provide a second source of repayment. If the parent depends on dividends from the borrower for much of its liquidity, the very circumstances in which we would call on the guarantee may leave the parent short of cash.

Suppose the parent plans to draw on a credit line to honour the guarantee. The facility agreement allows its bank to refuse a drawdown if any group company misses a loan payment. The very payment default that allows us to call the guarantee would give the parent’s bank the right to refuse the drawdown.

A parent may also guarantee the debts of several subsidiaries. If they all depend on the same customer, how many of those guarantees might be called at once?

Systems thinking helps us recognise when we have counted the same source of repayment several times. It can also help us understand how a business withstands a disruption. Several plants may be able to take over each other’s orders if one has to close. The accounts of each plant tell us little about the value of that arrangement.

The idea that a whole can have qualities that none of its individual parts possess is known as *emergence*. It is central to complexity science. Many of the qualities we look for in a business, such as resilience, adaptability and competitive advantage, emerge from the way its various parts interact.[4]

To judge how well the group could withstand the closure of a plant, we may need to examine the specifications of a single production line. The group may have ample spare capacity elsewhere and only one line that meets its largest customer’s requirements.

The availability of credit can itself influence the value of the assets against which we lend. Rising collateral values may in turn encourage further lending.[7]

If we change our view of the parent’s ability to pay, which of the loans we approved on the strength of its guarantee should we review?

**This is the sense in which the approach is bottom-up.** From the terms of a single guarantee we can follow the links in the investment wiki to the loans it covers and establish how much of a portfolio depends on one parent company.

## 4. A common framework for investigation

An investigation can be worthwhile in its own right. It helps to distinguish three closely related aspects of the work.

**Investigation.** We develop and test explanations for what we observe and build on what we learn. Much of the methodology described in this paper can be applied to questions well beyond investment analysis.

**Discovery.** We can anticipate a great many of the questions we might want to ask about a business. Which of them are relevant depends on what we discover about it. The discovery indicators in the DDQ help us make this selection as we go.

**Investment assessment.** Much of what we learn about a company may be equally useful in assessing a loan to the company, a guarantee it provides to a subsidiary or an investment in its shares. The conclusions we reach may differ considerably.

Suppose we are considering a loan to a holding company. The consolidated accounts may show ample cash. If the holding company relies on dividends, we need to know which subsidiaries hold the cash, how much their lenders allow them to distribute and when the money can reach the holding company.

Bankability provides common definitions for the parties, activities and relationships we record and indexes to help us find the relevant checks.

| What to examine | What we need to establish |
| --- | --- |
| Investment and instrument | Objectives, use of funds, terms and sources of repayment, return or recovery. |
| Business activity, project or site | Where value and cash are generated, resources used and risks borne. |
| Legal entities, people and assets | Who owns or controls what, where obligations and assets sit, and who can make decisions. |
| Relationships and contracts | How parties, activities and assets depend on each other and how cash, obligations and risk move between them. |
| External drivers | Which prices, rates, policies, hazards or other conditions affect the investment and which exposures share a common cause. |

We may find ourselves examining the loan agreements of companies that owe us nothing. The holding company may itself have lent the proceeds to a subsidiary. The terms of that loan could determine whether we are repaid on time, even though the loan disappears on consolidation.

A working capital loan may be exposed to an unrelated construction project if both draw on the same cash flow.

Environmental or social risks may arise at a single site. A borrower may repay on time while breaching its obligations to workers or neighbouring communities. These obligations matter in their own right. An environmental specialist and a lender may draw on the same information about a plant and have quite different questions to answer.

A development finance institution may also need to assess additionality. If the project would have gone ahead on the same terms without our involvement, what difference do we expect to make? How would we know?

### Discovery indicators

**The answers to some questions determine which others we ask.** The DDQ groups a number of these questions under discovery indicators. They help us establish who is involved, what the business does, its stage of development and, where financing is proposed, what is being asked of us.

If we establish that the borrower is a holding company, the DDQ calls for the companies it owns to be identified and for checks on their ability to distribute cash. We may need to follow the money in both directions. Has the holding company guaranteed any of its subsidiaries’ debts?

An established company may be asking for working capital. If the projections show that it can only repay us once a new factory is operating, we have a project to investigate as well. What will it cost, when will it be ready and who will pay for an overrun? If the projections include the additional sales, where have we accounted for the cost of building the factory?

A manufacturer that lends to its customers needs some of the same checks as a bank. The first indication that it does so may be a note to the accounts on trade and other receivables.

Rising arrears on these loans would give us reason to look more closely. To test whether delays in collection could leave the company short of cash, we compare the delayed receipts with payments due, allowing for the liquidity available at each date.

The DDQ already asks whether a guarantor can meet its obligations without income from the borrower. If we have reason to doubt this, it calls for a joint assessment of their cash flows.

### What makes a check relevant?

We can ask how a business earns its money long before there is a loan to guarantee.

Some questions are asked of every borrower. Others apply to a particular activity, wherever we encounter it. We may also have reason to devise a new check. An applicable requirement can make a check compulsory even before an exposure is known.

An index of familiar risks can help us decide where to look. The same exposure can appear under several headings without being recorded several times. Neither the index nor the Bankability roadmap determines which checks apply.

Information can be recorded in any order. We may already have the manufacturer’s loan portfolio at our disposal by the time we come to examine the extent of its lending activities.

**Discovery continues throughout the investigation.** If we do not yet know whether a check applies, the question stays open. Excluding a check or considering a risk immaterial requires evidence of its own. It should be possible to establish what we examined, which criteria we applied and what would lead us to reconsider. We may also decide to leave a relevant question open and proceed on an explicit assumption.

If we record that the manufacturer does no lending, we may never examine the loans to its customers. An answer that rules out a whole line of enquiry is itself worth checking.

**The DDQ guides discovery but should never define its limits.**

### What a check helps us establish

**A check tells us what we need to know and what evidence would establish it.** If the answer has already been found elsewhere, there is no need to ask the same question again. Where we are testing an explanation, the check should also say what we expect to find if we are right.

A record of each loan’s amount, currency, maturity and lender can support both liquidity and currency tests. It should reconcile to reported debt. We can reuse this information wherever the definition, period and reporting boundary are appropriate.

An assessment topic describes what is examined and why. It brings together questions and tests relevant to the subject. One topic may give rise to several testable statements.

When assessing an investment, we specify whose objective or obligation is at stake, what it depends on and under which conditions it is expected to hold. A single observation may bear on several statements. We record it once and assess separately what it tells us about each.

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

Bankability draws on the idea that knowledge grows as we try to solve problems.[5] A good explanation of why a company runs short of cash may suggest a way of avoiding the shortfall altogether.

Suppose management says every customer pays the price specified in its contract. One agreed exception would disprove that claim. Looking for a case that would show us to be wrong is a way of putting falsification into practice.

If a company has been able to pass on every increase in input costs for the past ten years, it is tempting to assume that it will be able to do so again. This is an example of induction. Both people and AI can arrive at a perfectly plausible forecast in this way without having understood what enabled the company to raise its prices.

**One of the most useful functions of the DDQ is to prompt us to look for what could show us to be wrong.** A check devised in advance may be particularly valuable when neither the analyst nor the AI assistant sees much reason to question an assumption.

[Charlie Munger](https://stripe.press/poor-charlies-almanack/talk-two) advocated developing a familiarity with the principal ideas of several disciplines. An insight from one field may suggest an explanation we would scarcely have considered from another.

An engineer may tell us that customers need a year to qualify a new supplier. Does the company obtain better terms on renewal from customers who have yet to qualify a second supplier? How do the terms change once a second supplier qualifies?

The time it takes to qualify a supplier may help us explain how long the company can maintain its prices.

### What an explanation leads us to expect

If we attribute stable margins to pricing power and cite the stability of margins as evidence of pricing power, we have learnt very little. What else would we expect to observe?

Take the quarterly adjustment in section 2. On 2 April we calculate from the contract that the price of April deliveries should fall by 4%. We record that expectation before looking at the invoice. In June we can check what the customer paid, allowing for rebates and credit notes.

A good explanation is *hard to vary*.[6] The agreement specifies which index to use and when to read it. If the calculation fails, we cannot simply choose another index that fits the invoices. Why would both parties have agreed to depart from the contract?

### Distinguishing between explanations

Customers may have accepted higher prices because their contracts required them to, or because they had few alternatives. The latter may also explain why they accepted the clause in the first place.

For several quarters the market price and the price under the contract may have risen together. How would we know which one determined what the customer paid?

In April, prices on comparable sales outside the agreement rose by 3%. In June we establish that, after rebates, the customer paid 4% less per unit than in the previous quarter. Had the market price also fallen by 4%, the same payment would have told us much less.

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

We can estimate the direct effect of repricing by recalculating the margin without the adjustments, holding quantities and costs constant.

**The margin fell on both products and held for the company as a whole.**

### What remains unexplained?

Suppose we reconcile the change in gross margin to changes in selling prices, procurement costs and the mix of products sold. The effects can overlap. An increase in the price of a product matters more if the company also sells more of it. We should be able to see how the calculation treats the overlap.

If the cost per unit sold rises in February and the selling price adjusts in April by the same amount, we would expect to earn less per unit in February and March. If we find no such dip, the timing of the purchases or a change in the products sold may be worth investigating.

Would customers have bought the same quantities at the old prices? Even a complete reconciliation leaves us with a further question. Did customers buy more of product B, or did the company lose orders for product A? The same shift in the sales mix could accompany an expansion or a contraction of the business. Prices alone could also change the revenue shares, leaving quantities sold unchanged.

Suppose we attribute the growth in sales of B to a large customer switching from A to B. How much of the increase can we account for in that customer’s orders? If we expect sales to grow at the same rate next year, who else is likely to switch?

### When observations are difficult to reconcile

A customer paying less than the formula implies may indicate that we have misunderstood the contract, missed a subsequent agreement or overlooked a concession made to retain the customer.

An AI assistant can usually suggest a plausible explanation for an exception. A concession made to secure a renewal might be reflected in the correspondence with the customer, the terms of the new agreement or the treatment of other customers renewing around the same time.

If we find no evidence of a concession and have to come up with a different reason for each discrepancy, we may have to give up the idea that the formula explains the prices customers pay.

The most convincing of the explanations we have considered may still be wrong. Which observations have we yet to account for?

### How far does the explanation carry?

Suppose the agreements have another two years to run. The proposed loan has a tenor of five years. What have we learnt about the company’s ability to pass on increases in costs in the remaining three?

If the loan finances a doubling of capacity, how much of the additional output can the company sell on comparable terms?

Why did customers agree to the adjustments in the first place? Have other suppliers had to accept a cap on price increases at renewal?[8]

**Even if we are right about the company’s ability to raise prices, what would it take for the company to miss a payment?**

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

How much would an immediate price adjustment help? Had the price gone up in February, the company would still have had to borrow €20. The customer takes two months to pay.

“The company is able to pass on increases in costs” may be a reasonable assumption in a profitability forecast. It tells us little about the size or tenor of the facility. Will the company repay it from operations, sell assets or depend on refinancing?[9]

### The Bankability roadmap

How far we pursue a question depends on what we might learn and the effort involved. An assumption on which several conclusions depend may warrant particular attention.

The Bankability roadmap draws on the record and the wiki to suggest what to investigate or improve next. Each suggestion should explain what it could establish or change. A conversation with a customer about renewal terms may tell us more about repayment in years three to five than another year of invoices.

We can revise priorities as we go. Unmet conditions and deadlines remain visible.

There is also considerable value in giving experienced people the freedom to follow their intuition. AI reduces the cost of exploring where it leads.

Had the customer paid on delivery throughout, the company would have needed only €20. Negotiating shorter payment terms may be as useful as obtaining a larger facility. The facility itself may encourage the company to offer longer terms.

We can also agree who has the right to intervene if the company runs short of cash.[10]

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

Several tests relying on the same source are not independent confirmations. A figure in three reports may come from the same sales ledger. If we find an error in the ledger, which other findings should we revisit?

**A company may withstand either a rise in input costs or a delay in payment by a customer and run out of cash if both occur in the same quarter.**

### How much have we learnt from a test?

**If we were wrong, how likely is it that our investigation would have shown it?**[11]

Suppose the company invoices at the contractual price and grants a rebate at the end of the year. We could inspect every invoice it issued and miss every rebate.

If the company selected the invoices, we may also have missed customers for whom it made an exception. We can select transactions from the sales ledger ourselves and follow them through to settlement, including any subsequent credit notes.

An AI assistant helping a company raise capital may have read all its correspondence with customers before suggesting why a particular price was agreed. How much do we learn if it then finds a letter consistent with its explanation?

What might we have found in the same correspondence had we been wrong? What would we expect to see in the next round of negotiations?

We can rarely put a figure on the likelihood of discovering an error. We can often say quite precisely which errors would have escaped our attention.

### What matters?

A sharp fall in revenue may be easy to account for. How a company managed to maintain its sales in a rapidly declining market may warrant considerably more investigation.

A loan may account for very little of a company’s debt and still be the only one due next month. A cut-off based on its share of total debt could leave it out of the investigation altogether.

A loan agreement may specify a minimum cash balance. A bank may require a particular stress test on every loan. We record which terms and policies apply and use them consistently.

Where possible, we establish how much would have to change before our assessment would change.

**A check should be as specific as possible about what we are trying to establish and prescribe as little as possible about the significance of what we find.**

### How far should an investigation go?

Every explanation rests on assumptions we can investigate in turn. An assessment of a government guarantee may lead us to examine the government’s finances, its access to capital markets and the institutions on which that access depends.

There is no natural end to this process.

Beyond the checks we are required to make, how far we pursue a question depends on what rests on the answer, the reasons we have to doubt it and what we might learn by investigating it further.

We can often draw on the work of others. A credit rating may help us assess a guarantor’s ability to pay. The analysis behind it may tell us what could impair that ability. Could the same circumstances give rise to a claim under the guarantee?

Where we decide to take a question no further, we record what we have assumed, why we are prepared to rely on it and what would lead us to reconsider.

**We can learn a great deal about an investment without changing our assessment of its risk.**

### Dealing with uncertainty in practice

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

A mitigant has to work in the circumstances that make it necessary. If a new line of credit is intended to cover the collateral call, how much could the company draw on the day the collateral falls due? We repeat the test with that amount. An agreement to put a measure in place leaves open whether it has been implemented and how effective it is.

### Keeping the assessment separate from the decision

Given the same cash flows and assumptions, two lenders can agree at what depreciation a shortfall first arises. They may disagree on how severe a depreciation the borrower should be able to withstand or whether to provide the additional funding.

We may have good reason to consider an event unlikely and know very little about what would happen if it occurred. Where we estimate a probability, we should be able to say which event we mean, over what period and under what conditions, how we arrived at the estimate and what would lead us to revise it.

**Institutions can share definitions and tests without sharing risk appetites, assumptions or policies.** The finding describes what we have established so far. The decision records what we have chosen to do about it and why. Accepting a risk leaves the underlying finding intact.

> **Illustration placeholder 4 · When cash is needed**  
> Plot two exchange rate paths with the same end point. Show an interim collateral call on one path and the cash available on that date. Keep the final hedged payment the same.

## 7. The investment wiki

The amount of knowledge we can accumulate about an investment may increase considerably with AI. The amount of time we have to familiarise ourselves with it is unlikely to increase accordingly.

A colleague taking over the loan in section 5 may want to know why we agreed to increase the working capital facility. Someone who approved the increase may simply want to know whether drawings levelled off in June.

Both should be able to find the original calculation, the assumptions that mattered and what we have learnt since.

A good investment proposal allows us to understand the main considerations behind an investment before deciding which of them to examine more closely. Much the same principle applies to the organisation of the wiki.

**An investigation may start with a single question.** One investment may lead us to investigate several companies. An investigation of a market may itself give rise to several investment opportunities.

The wiki is semi-structured. Discovery indicators help us decide which subjects deserve attention. A single page may suffice. As we learn more about a company, a particular technology or an earlier investment, it may become useful to give it a page of its own.

One colleague may start with the proposed loan, another with the borrower’s main supplier. Both should be able to follow a finding back to the same evidence.

### The history of a business

It is often surprisingly difficult to establish how a company became the business it is today. Much of its history may be spread over successive investment proposals, annual reviews and the recollections of colleagues.

Our own dealings with the company are part of that history. What did we finance, what did we expect and what came of it? If the first production line took four years to reach capacity, why do we expect the second to do so in one?

**An earlier investment may provide us with a particularly good opportunity to test the assumptions underlying the next one.**

It may be years before we take an interest in the circumstances surrounding an earlier acquisition or the departure of a founder.

**We need not decide in advance which details will turn out to matter.**

### Maintaining the investment wiki

Suppose we have examined the contracts of all ten customers we know of. A sales ledger subsequently reveals an eleventh. We may have to reconsider how much of the company’s revenue is covered by price adjustments.

None of the ten contracts need have changed.

A program can follow the dependencies we have recorded. An AI assistant can periodically look for inconsistencies, unsupported explanations and relationships we may have overlooked. If several forecasts rely on the same assumption, a single question on the Bankability roadmap may cover them all.

**Maintaining the wiki gives us a recurring opportunity to discover where we may have been wrong.**

### Explanations at different levels

It may take only a few paragraphs to explain how a company earns its money. Establishing why we expect it to continue doing so may take us into the particulars of an agreement with a single customer.

Why did a customer agree to pay more? We may find that the price increase followed from the terms of the contract. We have yet to explain why the customer agreed to those terms.

Suppose the customer could buy from only one qualified supplier. If that explains the terms, we might expect the customer to negotiate a better price at the first renewal after qualifying a second supplier.

We can follow the argument from the company’s margin to a particular invoice, from the invoice to the contract and from the contract to the customer’s purchasing records, if we can obtain them.

A delay in repricing may also affect the borrower’s funding needs. We can draw on the same analysis in assessing working capital.

Sometimes we first learn of a change in the customer’s bargaining position from the accounts.

A credit note may show that the company made a concession to retain the customer. If we find similar concessions on most contracts coming up for renewal, we may have to reconsider our assessment of the company’s competitive position.

The pattern across renewals belongs in our account of the business. A colleague who knows that one of the concessions was exceptional should be able to find the agreements we compared and judge how much difference it makes.

**How much of next year’s revenue forecast assumes that customers will renew on the old terms?**

**As we form a more general understanding of a business, we should remain able to recover the particulars on which that understanding rests.**

> **Illustration placeholder 5 · Explanations at different levels**  
> Put observations in the boxes. Label the arrows with the proposed reasons. Show how a change in renewal terms affects both the forecast margin and the borrowing requirement. Link each test to the relationship it examines.

### The record and the wiki

The record preserves what was investigated, how and with what result. It retains sources, conflicting accounts, test results and outstanding checks. A figure has a definition, a period and a scope. An observation made on a site visit has an author and a date.

The record shows what we expected and what we found. The wiki explains how this changed our understanding, which alternatives remain and why we gave others up.

### Following the links

The links between companies, people, agreements and events gradually form a knowledge graph. We can follow the ownership of a company, for instance, or trace the supply of a particular input back to its origin.

**We can do much the same with our reasoning.**

Seven suppliers may draw water from the same aquifer. We would like to know which suppliers they are. We would also like to know which assessments of the reliability of supply depend on our having assumed that their risks were independent.

The more we rely on an explanation, the more important it becomes to make these relationships explicit.


### Revisiting earlier findings

**Evidence arrives in unpredictable order.** A result needs revisiting when an input, assumption, explanation, definition or applicable requirement it relies on changes.

An amendment to a pricing agreement may have been signed in September, taken effect in October and reached the lender in February. It changes what we know about the terms that applied in November. The record of what we knew when we approved the loan in December should remain intact.

Changing the date of the adjustment may affect the liquidity forecast while leaving our estimate of the annual margin largely intact.

When we reconsider a forecast, we should be able to see which amendment prompted the review, who reviewed it and why the forecast changed or stayed the same.

If an assistant disputes a reviewed finding, we keep both versions. The reviewed finding stands, visibly disputed, until a person resolves the disagreement. We retain the earlier explanation and the reasons for any revision.

### Working together

Several specialist AI assistants can work on the same investigation within their respective access rights. One might examine the pricing agreements while another traces receipts through the accounts. Either can follow up a question the other left open or challenge a finding without overwriting it.

Where much depends on an explanation, it is good practice to have someone else test it. A colleague or a second assistant can investigate the question before seeing our answer, or suggest ways of challenging it. The wiki preserves both accounts.

Suppose a company attributes its high margins to the difficulty customers face in changing suppliers. This may also help explain why customers renew their contracts or agree to pay in advance.

In investigating working capital, we may therefore learn something about the company’s competitive position. If customers have recently obtained substantially longer payment terms, we may want to find out what alternatives have become available to them.

**The more an explanation accounts for, the more opportunities we may have to discover where it fails.**

### Reviewing the investigation

We should be free to organise the wiki in different ways. Whatever form it takes, a colleague should be able to establish

- what we know and how we came to know it,
- how we explain what we have found,
- what we have done to test those explanations,
- what depends on them,
- where we disagree and what remains to be investigated, and
- how our understanding has changed and why.

## 8. Using the framework throughout an investment

**A lender may be prepared to approve a loan before a permit has been issued and require it to be in force before disbursement.** We can investigate the permit at any time. The approval tells us when we need the answer.

Why allow six months before the first repayment? In drafting the proposal we notice that the forecast counts the first sale as a cash receipt. The customer has 90 days to pay.

### Preparing to raise capital

A company can use the DDQ before approaching a lender. Its roadmap might suggest testing how much of a delay in commissioning it could accommodate if repayments started six months later.

Companies often spend weeks answering much the same questions for different lenders. The DDQ is public. A company and its advisers can prepare the answers once and decide which pages to share with each lender.

Lenders can start their reviews in parallel. Each can see which questions the shared pages leave unanswered, add its own and verify the answers independently. Each roadmap draws only on information its reader is authorised to see.

### From the first conversation to disbursement

A concept note should help us decide whether to proceed with due diligence and on what terms. A single unresolved question may have more bearing on that decision than the answers to most of the DDQ.

A telephone call may suffice to establish a customer’s intentions. Before approval we may need to know what the customer has committed to in writing.

The financial proposal explains how the amount, currency, tenor and repayment schedule relate to the needs of the business and its ability to service the loan. Findings can be linked to proposed terms, covenants and action plans.

Counsel can compare drafts with approvals and signed agreements. Proposed terms, signed obligations and evidence of compliance are recorded separately. We retain the versions of the sources and findings used at approval.

### Monitoring and reporting

**Monitoring gives us an opportunity to test the explanations on which we based the investment.** At approval we can record what we expect to observe, when and under which circumstances.

In the example in section 5, we expect drawings to level off in June. Suppose they fall instead. Where did the money come from?

If the company has simply paid its suppliers a month late, we may have to revise a favourable assessment of its liquidity. The next payment run could tell us considerably more than the balance on the reporting date.

The annual review, the covenant assessment and the environmental and social report can draw on the same investigation. Each has its own purpose and requirements.

**The payment terms we discovered while drafting the proposal belong in the wiki as well.**

## 9. Connecting investment wikis

**Much of what a risk manager might want to know about a portfolio has already been investigated, one investment at a time.**

A bank could link the investigations of successive investments in a wiki for each client or maintain a single wiki covering much of its portfolio.

An offtaker we have investigated in some detail on one investment may be a borrower on another and a guarantor on a third. If we have reason to doubt its ability to pay, we would like to know which other clients depend on it, for what and under which conditions.

An AI assistant could follow the links between the three investments to establish which payments would be at risk if the offtaker failed.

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

A bank can maintain research wikis of its own, drawing on information accumulated over many years of investigating investments. It may be particularly well placed to investigate questions for which little public information is available.

A bank that studies only the guarantees it called will overlook the parents who transferred cash to their subsidiaries before a payment was missed. The individual wikis may tell us when they did so and why.

What we learn from an individual investment may lead us to reconsider an established view of an industry. The reverse is equally interesting. A new explanation may give us reason to revisit investments we made years ago.

### Discovering opportunities

Linking client wikis with sector and country wikis could help an origination team identify investments that would address bottlenecks faced by existing clients. Comparing the roadmaps of companies that have yet to obtain financing may reveal a common obstacle that a development bank could help remove.

**Which investments would become possible if we could remove that obstacle?**

## 10. An open framework

A bank can adapt the DDQ to its credit policy and make some checks compulsory. An analyst can add a question specific to a particular investment.

We should be able to apply different theories and analytical models to the same underlying information, including models that had yet to be developed when we collected it. Where an assessment draws on a bank’s research or a particular model, we can link to the study or the version used.

### A deterministic core

A program can identify which checks a recorded answer calls for, calculate the margin at last year’s sales mix, identify missing sales figures and flag a forecast that relies on an agreement due to expire before the loan is repaid. Why customers agreed to the price increases remains a separate question.

Wherever practicable, these parts of the framework should be deterministic. Given the same recorded information, assessment date, assumptions and versions of the applicable rules, different users and systems should be able to reproduce the same calculations and determine which requirements apply.

Consider a company with €10m in cash, of which €7m is legally blocked. Establishing which restrictions apply, to whom and until when may require considerable investigation. Having established that €3m is available and that €5m is due tomorrow, with no other funds available, we can agree on a shortfall of €2m.

We should be able to establish whether a disagreement concerns the facts, our explanation, the assumptions used, the calculation or the willingness of a lender to accept the risk.

### Working with existing banking systems

Once validated, amounts, currencies and maturities can feed an existing rating model. Signed terms can inform monitoring. The bank determines which records are authoritative and what may be updated. Ratings, approvals and booked exposures remain in its systems. The investment wiki retains the reasoning behind the assessment.

Two companies can have the same name. The reporting group may differ from the legal obligor. A loan and the guarantee covering it may be amended at different times. Stable identifiers, definitions and dates allow us to establish which information was used and to follow it back to its source. We should be able to reorganise the wiki without losing these links or the history of our assessment.

The deterministic core should draw on established definitions and calculation rules where they fit, retaining the versions used. A policy wiki can link requirements to checks and preserve the rules in force at approval.

**The extent to which we can automate an investigation may change considerably over time. The knowledge we accumulate should remain useful throughout.**

### Using the framework with different AI assistants

The DDQ can be used independently of any particular software. The Bankability pilot distributes the questions and checks in a versioned JSON file. A bank could generate an Excel workbook from the same definitions.

A skill tells an AI assistant how to use the framework and maintain the wiki. With ordinary linked text files, a team could use the DDQ without installing software or running code.

To save time and reduce costs, an assistant could use a System 1 model such as [Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev), where approved, to flag pages and checks for attention, leaving the rest open for review.

A rule written in JSON can still be overlooked by an assistant. Where consistent application matters, a bank can use its own software to enforce it.

A program can reject a factual entry without a source and verify a quotation. A quotation can be genuine without the source being correct or complete.

### Learning by doing

**A question that only occurred to us in the course of one investigation may be worth asking on other investments.** If it proves useful elsewhere, we can incorporate it into the DDQ, along with the circumstances in which we would want to ask it. A check developed with the help of a particularly capable model can then be used by a much simpler one.

Much of the knowledge embodied in the DDQ lies in how we go about answering quite ordinary questions. Can the guarantor pay? We can pass on the instruction to leave dividends from the borrower out of the calculation. It helps to pass on the reason as well. The event that gives rise to a claim under the guarantee may also deprive the guarantor of the means to pay it.

A colleague may then think to ask whether the borrower and the guarantor depend on the same customer. Excluding dividends would have done nothing to reveal that dependence.

Which earlier assessments of guarantees would be worth revisiting?

We can give different assistants the same record and see whether they identify the same applicable checks and reproduce the calculations. Given the original documents, what does each discover? Which findings does it revisit after a subsequent disclosure?

The more interesting comparison gives the same assistant the same material and time, with and without Bankability. We can use cases whose outcome the assistant could not have learnt in training and ask colleagues to review the two assessments without knowing which is which.

When we discover an error, it is worth asking whether we might have made the same mistake elsewhere, and whether a simple change to the framework would have helped us discover it sooner.

If we repeatedly miss the same risks, learn no more about the business or take longer to review the work, we have good reason to reconsider the approach.

We can also try organising the same material in different ways. How readily can a colleague or an AI assistant establish why we expected a customer to renew and what we would need to reconsider if it left?

A way of organising knowledge that proves particularly useful in one investigation may be worth trying elsewhere. Some conventions may eventually become part of the framework. Others may remain peculiar to a bank, an industry or an individual analyst.

The plan is to make Bankability open source so that the people and institutions using it can adapt it and have a say in how it develops.

**The structure of the wiki should be able to evolve without losing the knowledge accumulated in it.**

## Annex · Explanations in the record

A sentence in the wiki may suffice. Where a decision rests on an explanation, keep a record of how we tested it.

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
| What we rely on | The forecast assumes that customers will absorb future cost increases. |
| Whose explanation | Management attributes stable margins to price adjustments. The analyst also examines the change in product mix. |
| What we expect | If the change in mix helped sustain the margin, this year’s margin at last year’s mix should be lower than 24%. |
| What we find | At last year’s mix the margin would have been 21%. This calculation leaves open how much repricing contributed. |
| What it rests on | Comparable product accounts and the sales mix in each year. The pricing agreements expire two years into a five-year loan. |

### One test of two explanations

| When | Did the selling price follow the formula or the market? |
| --- | --- |
| 2 April, before seeing the invoices | The formula implies a fall of 4%. If the price follows the market, we expect a rise of 3%. |
| 9 June, after settlement | The customer paid 4% less, net of rebates. Comparable sales outside the agreement were priced 3% higher than last quarter. |
| 9 June, on review | The evidence favours the formula for this sale. What price will the customer accept on renewal? |

We keep the evidence with the test and retain what we knew when we made each prediction. If both explanations implied the same price, an invoice at that price would give us no reason to prefer either.

When an explanation fails, we revisit the conclusions that relied on it. A program can trace the links. The reviewer judges which errors the test might have missed.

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

A bank can link its own risk taxonomy to the checks. The development wiki could also index checks by the ideas behind them. A common cause of failure, for instance, may be worth looking for when assessing a guarantee, a second supplier or a standby facility. Neither index determines which checks apply.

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

## Annex · Organising the work of an AI assistant

“Please update the figures to reflect these credit notes. Does our explanation for the margin still hold? Please amend the credit proposal.”

An assistant could correct the figures and rewrite the proposal without ever reconsidering why the margin held. How would a colleague know whether the assistant had done all three?

### Four purposes

Andrej Karpathy distinguishes adding material to a wiki, asking questions of it and checking its contents.[3] In Bankability we also want to examine how we conducted the investigation and to draft documents for particular readers. A company preparing information for a lender and a bank preparing a credit proposal may draw on much of the same evidence.

| Purpose | Actions |
| --- | --- |
| Update | Extract observations from a source. Reconcile them with what we already know. Revise the findings affected. |
| Explore | Explain what we observe. Test competing explanations. Assess what follows for the question at hand. |
| Review | Verify the work against the evidence. Challenge the reasoning and the choice of tests. Reassess an earlier judgement in the light of what we have learnt. |
| Draft | Structure the argument for the reader. Write it. Edit the draft against the evidence and the terms on which we may share it. |

We aim to make the purposes mutually exclusive and collectively exhaustive (MECE). We distinguish actions by the result we ask for. Reconciling two accounts establishes where they differ. Verifying a reconciliation establishes whether someone else can reproduce it. Together the actions should account for everything we have been asked to do. A single request may involve several purposes. We can return to any action as often as the investigation warrants.

Take the sale in the annex on explanations. Under the pricing formula we expected a 4% fall. If the price followed the market, we expected a 3% rise. Suppose we verify that the invoice shows a 4% fall. Would inspecting every invoice have revealed a year-end rebate? To test what the customer actually paid, we follow the sale through to settlement, including the credit notes.

Suppose another customer paid less than the formula implied. Did the parties change the agreement? Did the company make a concession to secure renewal? If so, we might expect to find similar concessions among other customers approaching renewal. Similar rebates on contracts with several years to run would give us reason to look for another explanation.

### What the assistant needs

We propose to try one skill for each purpose. A skill tells the assistant when to use it, what the user should receive and what to retain for a colleague. A module gives practical guidance on an action, with an example where useful. A function performs a specific operation, such as finding the forecasts that use a particular price.

A short instruction may fit in the skill itself. We would supply a longer example separately, to consult when needed. A question about the invoiced price may take a single lookup. A disagreement about the price may warrant a comparison across customers. How far we pursue it depends in part on what rests on the answer. The DDQ keeps the checks we are required to undertake in view.

The four skills would use the same wiki package. A finding recorded against a DDQ question should be available wherever we rely on it. Revising the finding should show us which answers and assessments to revisit. The record preserves the earlier expectation and the result of the test. The wiki explains why our understanding changed or why we retained it. The roadmap suggests what would be worth investigating next. In our example, we could amend the proposal to distinguish the prices we have checked from those we assume customers will accept at renewal.

A bank could adapt the questions and document templates to its own practice. One option is to maintain definitions in YAML, distribute rules and structured records in JSON and present the wiki in HTML. We should be able to change the presentation without having to reconstruct the investigation.

### What remains to be tried

As models improve, we expect the actions and the reasons for distinguishing them to outlast many of today’s instructions. Whether four separate skills help is an open question. An assistant may learn to carry out several actions with very little guidance. We may still want a colleague to be able to distinguish what it verified from what it tested and what it inferred.

We could give assistants the same case with a short guide, with the same advice in modules available on request and without either. Before revealing the credit notes, ask what each explanation leads them to expect. Afterwards, can another analyst establish which expectation failed, what remains unexplained and whether the revised proposal still relies on the original explanation?

Repeat the comparison with different models and unfamiliar cases. Count missed errors, unnecessary revisions and the time and cost of completing and reviewing the work. A module that assistants select reliably but that makes no discernible difference to the investigation may be worth leaving out.

Further reading · [OpenAI on adapting skills](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra) · [Claude Code on supporting files](https://code.claude.com/docs/en/skills)

## Notes and references

### Knowledge and the investment wiki

[1] F. A. Hayek, *The Use of Knowledge in Society* (1945). On the importance of knowledge of the particular circumstances of time and place.

[2] Michael Polanyi, *The Tacit Dimension* (1966). On the tacit knowledge people draw on in making judgements.

[3] Andrej Karpathy, *LLM Wiki* (2026). The approach to maintaining a wiki with a language model draws on this [original note](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f).

### Explanations and complex systems

[4] Herbert A. Simon, [The Architecture of Complexity](https://faculty.sites.iastate.edu/tesfatsi/archive/tesfatsi/ArchitectureOfComplexity.HSimon1962.pdf) (1962), pp. 468–469 and 477–478. On what we can learn about a system at different levels. Donella H. Meadows, *Thinking in Systems* (2008). On feedback and the choice of boundaries.

[5] Karl Popper, *Conjectures and Refutations* (1963). Problems, conjectures and the correction of errors. See also David Deutsch, *The Beginning of Infinity* (2011), chapter 9, *Optimism*.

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

Definitions are maintained in YAML and published in [JSON](https://github.com/rrecourt2/AIssociate/blob/main/aissociate/framework.json). In v6.1.1, OBS_INPUT_010 can treat a stable margin as evidence of cost pass-through. OBS_INPUT_011 then remains inactive. Sections 4 and 5 propose separating these checks. Section 6 distinguishes contractual and policy limits from judgements about materiality.

The [Bankability pilot](https://github.com/rrecourt2/bankability/tree/1637e995bf73b99e3a812919460e8661aab9fa5d/wiki-first) uses ten checks and a skill to maintain a wiki and a JSON record without Python. Trials have used public information. Separate results for explanations and multiple statements per topic in AIssociate, the optional risk index and portfolio applications remain proposals.

Annexes A.1 to A.5 of [version 76](https://github.com/rrecourt2/AIssociate/blob/9dc1dad5dd292418f0035d2f8b0e611146d8cc7c/bankability/development/methodology.md#L269-L406) remain the design basis except where revised by this paper or later decisions. The development wiki documents these rules and the reasons for changing them.

[Due diligence framework](https://testing.bankability.io/framework) · [Development wiki](https://testing.bankability.io/wiki) · [Feedback on version 77](https://github.com/rrecourt2/AIssociate/blob/main/bankability/development/paper-feedback.md#version-77)
