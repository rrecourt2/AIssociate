---
title: Changes that need a cause
about: CAS_CHANGES_001
---

# Changes that need a cause

<!-- build:begin description -->
Large movements in a company's figures usually have an ordinary explanation, such as a new contract or an acquisition. The topic takes each sharp move of recent years in revenue, margins, receivables and stock, debt or equity, and any year in which profit rose while operating cash fell, and looks for a document that bears out its cause. A change that only management can explain deserves a closer look.
<!-- build:end -->

## Reading the figures for movement

A set of accounts read one year at a time shows a position. Read across three years, it shows what happened to the business, and the large movements are where the story is. Most have a plain cause: a new customer, a price increase, an acquisition, a plant that came into service. The point is not that a movement is suspicious, but that its cause has to be known before the figures can be used to judge what the business will earn next. A revenue line that grew by a third because of one order that will not recur says something quite different from one that grew because the company entered a new market.

Six measures carry most of the information. Revenue that rises or falls by about a fifth in a year points to customers, contracts or prices. A gross or operating margin that moves by several percentage points means that prices, input costs or the mix of products changed, or that costs were moved from one year to another. Receivables or stock that grow faster than sales, counted in days of sales, can mean customers who are not paying, sales recorded before they were made, or goods that will not sell at their book value. Debt that rises by more than the company spent on fixed assets, acquisitions and working capital means that borrowed money went somewhere else: into losses, to the owners or to related parties. A year in which profit rose while cash from operations fell is a year in which profit was not paid for. And equity that moves by more than the year's profit or loss has been changed by a revaluation, a dividend, capital paid in or taken out, a restatement or a merger, each of which changes what the leverage figures mean.

## What counts as a cause

Management can almost always explain a movement, and the explanation is often right. It is still an explanation, not evidence. A cause is established when a document the company did not prepare for the purpose bears it out: a contract, a sales ledger, an ageing list of receivables, a stock count, a loan agreement, a bank statement, a shareholder resolution or a note to the audited accounts. The search often teaches more than the movement itself. A jump in receivables traced to new ninety-day terms for one large customer leads straight to a question about that customer's credit, and may lead to a facility sized for the working capital the business really needs.

The Cedar Foods example shows the distinction. Revenue rose from KES 3,720 million in 2024 to KES 4,060 million in 2025, about nine per cent, well within the guide for revenue. The gross margin fell in 2025, and the chief financial officer put this down to an 18 per cent rise in raw milk prices during the drought. The explanation is plausible: according to the chief financial officer, the supply contracts with the cooperatives fix volumes and leave the price open, so a dry year feeds straight into costs. But it was given on one call, the size of the fall has not been read from any account, and no document yet bears out its cause. Until the management accounts and the supply contracts are read, the question on margin stays open.

## How the framework examines it

The condition is that every large change of the last three years has a known cause that a document supports, and one unsupported change is enough to contradict it. All six checks are therefore tests, one for each measure above, and each can go against the condition on its own. They are asked of every corporate or project credit, with no question, risk signal or mitigation check beside them. A test answered no needs the figures of each year read on one basis, and management's explanation alone never counts as support. The sizes that mark a change as large, a fifth or three percentage points, are indicative.

<!-- build:begin glance -->
- **Condition:** Every large change in the party's figures over the last three years has a cause that is known and that a document supports.
- **Assessment area:** Cash flow and debt. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Matters more when:**
  - OBS_CASHFLOW_BASIS_001 is `historical`. The primary source of repayment rests on past figures, so a move in them that nobody can explain undermines it.
  - OBS_LIFECYCLE_001 is `expanding`. A growing business changes fast, and growth can hide sales that are not collected.
  - OBS_LIFECYCLE_001 is `distressed`. In distress the figures move most, and the causes are the ones the lender needs to know.
- **Looked at again when a new source arrives:**
  - Audited financial statements. A new year of accounts brings new changes to explain.
  - Management accounts. Interim figures can show a change before the audit does.
- **Leads to:**
  - [Revenue and customers](CAS_REVENUE_001.md), when OBS_CHG_001 is yes. The cause of a move in revenue usually lies with customers, contracts or prices.
  - [Profitability](CAS_COST_001.md), when OBS_CHG_002 is yes. Whether the margin holds over good years and bad is tested there.
  - [Inputs and suppliers](CAS_INPUT_CONC_001.md), when OBS_CHG_002 is yes. The cause of a move in margin often lies with the price of inputs.
  - [Working capital](CAS_WORKING_CAP_001.md), when OBS_CHG_003 or OBS_CHG_005 is yes. Whether the receivables can be collected and the stock sold is tested there. Profit without cash can be tied up in receivables and stock.
  - [Existing debt](CAS_DEBT_001.md), when OBS_CHG_004 is yes. What the party owes, and to whom, is set out there.
  - [Related parties](CAS_RELATED_PARTY_001.md), when OBS_CHG_004 or OBS_CHG_006 is yes. Borrowed money that left the business often went to related parties. Capital taken out goes to the owners, who are related parties.
  - [The accounts](CAS_ACCOUNTS_001.md), when OBS_CHG_005 or OBS_CHG_006 is yes. Profit without cash can come from revaluations or from costs moved to the balance sheet. A revaluation or a restatement bears on how far the accounts can be relied on.
- **Checks:** 6 tests. Conditional: 0 of 6.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_CHG_001 | test | yes/no |  | Did the party's revenue rise or fall by about a fifth or more in any of the last three years, without a cause ... |
| OBS_CHG_002 | test | yes/no |  | Did the party's gross or operating margin move by about three percentage points or more in any of the last ... |
| OBS_CHG_003 | test | yes/no |  | Did the party's receivables or stock, counted in days of sales, grow by about a fifth or more in any of the ... |
| OBS_CHG_004 | test | yes/no |  | Did the party's debt rise in any of the last three years by more than it spent in that year on fixed assets, ... |
| OBS_CHG_005 | test | yes/no |  | Did the party's cash from operations fall while its reported profit rose in any of the last three years, ... |
| OBS_CHG_006 | test | yes/no |  | Did the party's equity change in any of the last three years by an amount that the year's profit or loss does ... |
<!-- build:end -->

Each unexplained change is a reason to look further in the topic where its cause lies. A move in revenue goes to [Revenue and customers](CAS_REVENUE_001.md), a move in margin to [Profitability](CAS_COST_001.md), and receivables or stock that outgrow sales to [Working capital](CAS_WORKING_CAP_001.md). Borrowing that did not go into assets, and capital taken out, go to [Related parties](CAS_RELATED_PARTY_001.md). Profit without cash, a revaluation or a restatement bears on how far [The accounts](CAS_ACCOUNTS_001.md) can be relied on.

## Limits and open questions

- **Understood is not harmless.** A supported cause shows that a change is known, not that it does no harm. A lost licence, well documented, is still a lost licence.
- **Slow drift passes.** Revenue and margin are compared year on year against a guide, a fifth or three points, so a steady decline that stays below it each year is not caught here.
- **The sizes are indicative.** A fifth for revenue and for days of receivables or stock, three percentage points of margin, and a fifth of the margin itself for a trader on thin margins. An institution sets its own.
- **A missing year** leaves the condition untested for that year. An answer of no covers both "no large change" and "a change with a supported cause", and the recorded reason tells them apart.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic applies once OBS_SECTOR_001 says the credit is corporate or a project. Its six tests run from revenue (OBS_CHG_001) to equity (OBS_CHG_006), and a yes, a large move with no supported cause, goes against the condition and leads to the topic where the cause is examined. None is a [risk signal](../reference/risk-signal.md) here, because a yes leaves the condition false as worded; for the topics they lead to, the same answers are reasons to look closer, not findings. Each note says that management's explanation alone is not support, and each but that of OBS_CHG_002 names the documents that are. A no needs the figures of each of the three years, or of the years there are, and its reason names them. OBS_CHG_003 compares days of sales at each year end with the one before, and the last with the one at the start of the three years. The condition is a necessary condition, observed: a state of fact about a finite set, settled by reading the accounts (paper, sections 5 and 6). FRAMEWORK.md calls an unexplained change a discovery whose cause points at a topic (section 7).

**History.** Version 5.0.0 gave the topic its statement type and basis; every test said what not knowing means and what a no needs, including for a party with fewer than three full years; OBS_CHG_002 to OBS_CHG_006 gained a question for the client; OBS_CHG_004 and OBS_CHG_005 said what supports a cause; OBS_CHG_003 compared each year end with the one before as well as the last with the first; and the assumption of OBS_CHG_004 came to state what its question tests, a rise in debt beyond investment with no supported cause (`bankability/CHANGES.md`, version 5.0.0).

**Open points.**

- Not built: recording a yes here as a risk signal for the topic it leads to. A yes contradicts this topic as worded, so each test stays a test here; whether the topics it leads to should read the same answer as a risk signal is for those topics.
- Not built: a test of slow drift below the guide in OBS_CHG_001 and OBS_CHG_002. Nothing in the deal would call for it, so it would be asked of every deal; the limit stays written above.
- Checked for the whole framework and left as it is: OBS_CHG_002 and OBS_COST_001 or OBS_COST_006 of [CAS_COST_001](CAS_COST_001.md) are not one question asked twice. OBS_CHG_002 asks whether a move of the margin in one year has a cause a document supports; OBS_COST_001 and OBS_COST_006 record the margin of the latest year and of the worst of five. They share figures, not an answer, and OBS_CHG_002 already leads to CAS_COST_001.
- To confirm: the guides of a fifth, three points, and a fifth of the margin for a trader on thin margins.
- To confirm: that OBS_CHG_003 should flag both a rise of about a fifth in one year and one built up across the three years, as its note now reads.
- To confirm: the documents named as support for a cause in OBS_CHG_004 and OBS_CHG_005.
- To confirm: the assumption of OBS_CHG_004, which now states what its question tests, a rise in debt by no more than the party invested, rather than that the assets are still there.

**Sources.** Methodology paper, section 5 (statement types) and section 6 ("What a test can establish"). FRAMEWORK.md, section 7 (an unexplained change is a discovery). `bankability/CHANGES.md`, version 5.0.0.
