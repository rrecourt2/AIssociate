---
title: Changes that need a cause
about: CAS_CHANGES_001
---

# Changes that need a cause

<!-- build:begin description -->
Large movements in a company's figures usually have an ordinary explanation, such as a new contract or an acquisition. The topic takes each sharp move of recent years in revenue, margins, receivables and stock, debt or equity, and any year in which profit rose while operating cash fell, and looks for a document that bears out its cause. A change that only management can explain deserves a closer look.
<!-- build:end -->

## How the framework examines it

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

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** The topic applies once OBS_SECTOR_001 says the credit is corporate or a project. It has six yes/no tests and nothing else. Each looks at one part of the figures across three years, from revenue (OBS_CHG_001) to equity (OBS_CHG_006). A yes, a large move with no supported cause, goes against the statement and points to where the cause is examined, such as [CAS_WORKING_CAP_001](CAS_WORKING_CAP_001.md) for receivables and stock (OBS_CHG_003) or [CAS_RELATED_PARTY_001](CAS_RELATED_PARTY_001.md) for borrowing that did not go into assets (OBS_CHG_004). Each note says that management's explanation alone is not support, and each but that of OBS_CHG_002 names the documents that do support a cause. A no needs the figures of each of the three years, or of the years there are if fewer, and its reason names the years and the accounts read. OBS_CHG_003 compares days of sales at each year end with the year end before, and the last with the one at the start of the three years. FRAMEWORK.md calls an unexplained change a discovery whose cause points at a topic (section 7).

**In the paper's terms.** The framework holds the statement as `statement_type: necessary_condition`, `basis: observed`: a state of fact about a finite set, the large changes in six measures over three years, settled by reading the accounts (paper, section 5; section 6, "What a test can establish"). The lender's reliance on the past figures for its repayment analysis is at stake. All six checks are [tests](../reference/test.md): one unsupported change contradicts "every". None is a [risk signal](../reference/risk-signal.md) here, because a yes leaves the statement false as worded. For the topics they lead to, the same answers are reasons to look closer: an unexplained jump in receivables says where to test collection, not that collection fails.

**What its tests can and cannot establish.** A supported cause shows that the change is understood, not that it is harmless. OBS_CHG_001 and OBS_CHG_002 see only a move above their guide in one year, a fifth or three points, so a slow drift below it each year passes. Full coverage needs each measure worked out on one basis for every year; a year whose figures are missing leaves the statement untested for it, as each `if_unknown` says. A no merges no large change with a change whose cause is supported; the reason tells them apart.

**History.** The rebuild gave the topic its statement type and basis; every test said what not knowing means and what a no needs, including for a party with fewer than three full years; OBS_CHG_002 to OBS_CHG_006 gained a question for the client; OBS_CHG_004 and OBS_CHG_005 said what supports a cause; OBS_CHG_003 now compares each year end with the one before as well as the last with the one at the start; and the assumption of OBS_CHG_004 now states what its question tests, a rise in debt beyond investment with no supported cause, rather than that the assets are still there (CHANGES.md, version 5.0.0).

**Open points.**

- Not built: recording a yes here as a risk signal for the topic it leads to. A yes contradicts this topic as worded, so each test stays a test here; whether the topics it leads to should read the same answer as a risk signal is for those topics.
- Not built: a test of slow drift below the guide in OBS_CHG_001 and OBS_CHG_002. Nothing in the deal would call for it, so it would be asked of every deal; the limit stays written above.
- Checked for the whole framework and left as it is: OBS_CHG_002 and OBS_COST_001 or OBS_COST_006 of [CAS_COST_001](CAS_COST_001.md) are not one question asked twice. OBS_CHG_002 asks whether a move of the margin in one year has a cause a document supports; OBS_COST_001 and OBS_COST_006 record the margin of the latest year and of the worst of five. They share figures, not an answer, and OBS_CHG_002 already leads to CAS_COST_001.
- To confirm: the guides of a fifth, three points, and a fifth of the margin for a trader on thin margins.
- To confirm: that OBS_CHG_003 should flag both a rise of about a fifth in one year and one built up across the three years, as its note now reads.
- To confirm: the documents named as support for a cause in OBS_CHG_004 and OBS_CHG_005.
- To confirm: the assumption of OBS_CHG_004, which now states what its question tests, a rise in debt by no more than the party invested, rather than that the assets are still there.

**Sources.**

- Paper, section 5 (statement types), section 6 ("What a test can establish").
- FRAMEWORK.md, section 7 (an unexplained change is a discovery).

