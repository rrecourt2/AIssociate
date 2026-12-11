---
title: The accounts
about: CAS_ACCOUNTS_001
---

# The accounts

<!-- build:begin description -->
Every figure in the analysis starts from the accounts, so their quality comes first. That depends on who audits them and how independent that firm is, what the latest opinion says, which companies the accounts cover and how recent they are. The topic also looks for changes of auditor, restatements and profit that never came in as cash, and tests reported revenue against tax returns and bank statements.
<!-- build:end -->

## What an audit opinion says

An audit opinion states that the accounts present the company's position fairly under a named set of accounting standards, within the level of error the auditor judged material. It does not say that the business is sound, that its revenue will recur or that every error was found. Its weight depends on who signs it. A firm that is registered with the body that oversees auditors, audits other companies of similar size and has no tie to the owners adds an independent view. A sole practitioner who also keeps the books, or who is related to the owner, signs what management gives it. In many markets a signed opinion exists for most mid-sized companies and carries little weight for some of them.

The opinion has to be read in the auditor's own pages. A qualified opinion means the auditor disagreed with an item or could not obtain enough evidence for it. An adverse opinion or a disclaimer means the accounts as a whole cannot be relied on. An emphasis of matter leaves the opinion unmodified but points to something the auditor thinks the reader must see, and a paragraph on going concern says there is material uncertainty that the company can meet its obligations. A reservation in an earlier year that has since gone is worth understanding too. An auditor who resigns or is replaced early has often disagreed with management, and the reason is in the resignation letter and the board minutes, not in the successor's clean report.

Two more points decide what the figures mean. Consolidated accounts of a wider group include the profit and cash of companies that owe nothing under the loan, and accounts of one division leave out debts elsewhere. Audited figures more than about eighteen months old mean that a year's audit is late or missing.

## Where reported profit parts from cash

Debt is paid in cash. Revaluations of property, fair-value gains on livestock or crops, unrealised currency gains and costs capitalised instead of expensed all raise profit without bringing any in. Suppose a feed mill reports profit before tax of 40 million, of which 12 million is a revaluation of its warehouse. Thirty per cent of the profit paid nobody, and debt service cover worked out from it overstates what the mill can pay. A restatement that corrects an error, or a change of accounting policy that the company chose, can move profit between years in the same way.

Where the audit carries little weight, records that the company does not control are the better test. Turnover declared in value added or sales tax returns, and receipts on all its bank statements for the same year, should agree with revenue in the accounts within a few per cent, once exports, exempt sales, the tax itself and receipts that are not sales, such as shareholder loans, are allowed for. Management accounts for the audited year should agree with the audit, or the management figures since the year-end cannot be taken at face value. A gap often teaches something about the business rather than proving bad faith: trade invoiced through a related company, or cash sales kept off the books. Once explained, it can lead to accounts drawn up for the whole trading group and a structure that covers it.

## How the framework examines it

The condition has to hold in full, and each of the ten tests can contradict it on its own. Five are always asked: whether three years were audited, which companies the accounts cover, restatements, profit that brought in no cash, and revenue set against tax returns and bank receipts. The others wait for an audit to exist: the auditor's registration and independence, the latest opinion, the age of the figures, and agreement with the management accounts. One question records the audit firm. An auditor that left early is a risk signal, and a test then asks whether it left over the figures. There is no mitigation check. The auditor's independence is a judgment, and the thresholds are indicative.

<!-- build:begin glance -->
- **Condition:** The party's accounts can be relied on: an independent auditor has signed them without reservation, they cover the companies the lender relies on, and the profit they show was earned in cash.
- **Assessment area:** Cash flow and debt. **Asked of:** borrower, repayment_source, guarantor. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_CASHFLOW_BASIS_001 is `historical`. The primary source of repayment rests on past results, and the accounts are the only record of them.
  - OBS_BORROWER_003 is yes. In a group, which companies the accounts cover decides what every figure means.
  - OBS_LIFECYCLE_001 is `distressed`. In distress the auditor's view on going concern and the age of the figures matter most.
- **Looked at again when a new source arrives:**
  - Audited financial statements. A new year's accounts bring a new audit opinion and can restate the earlier figures.
  - Management accounts. Newer management accounts can part from the last audited figures.
- **Leads to:**
  - [Liquidity](CAS_LIQUIDITY_001.md), when OBS_ACC_003 is yes. Where the reservation is about going concern, the auditor doubts that the party can pay what falls due.
  - [Owner and group](CAS_GROUP_LINK_001.md), when OBS_ACC_004 is `party_and_subsidiaries`. Cash earned in subsidiaries has to come up to the party before it can pay the lender.
  - [Owner and group](CAS_GROUP_LINK_001.md), when OBS_ACC_004 is `wider_group`. The lender has to know what the party can claim from the rest of the group, and what the group can take from it.
  - [Internal controls](CAS_INTERNAL_CONTROLS_001.md), when OBS_ACC_007 is yes. An error large enough to restate points at the controls over the books.
  - [Cash flow against debt service](CAS_DEBT_SERVICE_001.md), when OBS_ACC_008 is yes. The cover has to be worked out from cash, with these items taken out.
- **Checks:** 10 tests, 1 question, 1 risk signal. Conditional: 7 of 12.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_ACC_001 | test | yes/no |  | Has an external auditor audited the party's annual accounts for each of the last three financial years, or ... |
| OBS_ACC_002 | question | text | OBS_ACC_001 is yes | Which firm audits the party's accounts, and since which financial year? |
| OBS_ACC_010 | test | yes/no | OBS_ACC_001 is yes | Is the auditor registered with the body that oversees auditors in its country, does it audit other companies ... |
| OBS_ACC_003 | test | yes/no | OBS_ACC_001 is yes | Does the auditor's report on the latest accounts carry a qualified or adverse opinion, a disclaimer, an ... |
| OBS_ACC_004 | test | choice |  | Which companies do the accounts used for the analysis cover, set against the party the lender relies on? |
| OBS_ACC_005 | test | number | OBS_ACC_001 is yes | How many months have passed since the year-end of the latest audited accounts? |
| OBS_ACC_006 | risk signal | yes/no | OBS_ACC_001 is yes | In the last three years, has the party's auditor resigned, declined to stand again, or been replaced for a ... |
| OBS_ACC_013 | test | yes/no | OBS_ACC_006 goes against its assumption | Did the auditor who left early do so after a disagreement with management about the accounts, the scope of ... |
| OBS_ACC_007 | test | yes/no |  | In the last three years, has the party restated earlier figures to correct an error, or changed an accounting ... |
| OBS_ACC_008 | test | yes/no |  | In any of the last three years, did items that brought in no cash make up more than about a quarter of profit ... |
| OBS_ACC_009 | test | yes/no | OBS_ACC_001 is yes | Do the party's management accounts for the latest audited year agree with the audited accounts for that year, ... |
| OBS_ACC_011 | test | yes/no |  | Does the revenue in the accounts agree, within a few percent, with the turnover declared in the party's value ... |
<!-- build:end -->

Where the auditor doubts that the party can continue, [Liquidity](CAS_LIQUIDITY_001.md) asks whether it can pay what falls due. Accounts that include subsidiaries or a wider group lead to [Owner and group](CAS_GROUP_LINK_001.md), which asks how cash moves between the party and the rest of the group. A restatement points at [Internal controls](CAS_INTERNAL_CONTROLS_001.md). Profit that brought in no cash is taken out when [Cash flow against debt service](CAS_DEBT_SERVICE_001.md) works out the cover. A guarantor who is a natural person is examined under [The guarantor's capacity](CAS_GUARANTOR_CAPACITY_001.md).

## Limits and open questions

- **Audited figures confirm one another.** Most checks take the audited statements as their best evidence, so a favourable answer is not independent confirmation. Beyond the audited statements, the evidence comes mainly from the comparison with tax returns and bank statements, for one year, the documents on an auditor's departure and the regulator's register of auditors.
- **Thresholds are indicative.** Eighteen months for the age of the figures, a quarter of profit before tax for items that brought in no cash, and a few percent for agreement with the tax returns and management accounts are guides. An institution sets its own.
- **Two readings are undecided.** Whether an emphasis of matter alone is a reservation, and whether an auditor's lack of experience with companies of the party's size should alone count against the condition.
- **Management accounts and the age of the audit** are tested, although the condition does not name them in its own words.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** OBS_ACC_001, due at screening, opens the topic: a no goes against the condition, and the checks that wait for a yes fall away. OBS_ACC_006 is the one risk signal: an early departure over fees or a merger of firms leaves the condition possibly true, and OBS_ACC_013 settles whether the auditor left over the figures. A no to OBS_ACC_013 needs a document; the party's own account is not enough. OBS_ACC_010 stays a test because independence is one of the condition's three parts, and nothing a lender can answer would show that an audit by an unregistered or unfit firm can be relied on. OBS_ACC_005, OBS_ACC_007, OBS_ACC_009 and OBS_ACC_011 stay tests because no further test would show the accounts sound once a year's audit is missing, earlier figures were wrong, management figures part from the audit, or revenue is not borne out. OBS_ACC_008 records the largest share of profit that brought in no cash in its reason, not as a number of its own. Full coverage of OBS_ACC_004 needs the note on consolidation set against the [repayment scope](../reference/analysis-scope.md) (FRAMEWORK.md, sections 3 and 5). The topic is a [necessary condition](../reference/testable-statement.md), observed (paper, sections 5 and 6); OBS_ACC_002 is [discovery](../reference/discovery.md).

**History.** OBS_ACC_010 and OBS_ACC_011 were added because the financial core was thin (`bankability/CHANGES.md`, version 4.0.1). A guarantor who is a natural person is a person and is not asked this topic (version 4.1.0). The consolidated accounts of a party that is a group count as "party alone" in OBS_ACC_004 (version 4.3.1). Version 5.0.0 gave the topic its statement type and basis, made OBS_ACC_006 a risk signal with the new test OBS_ACC_013, gave every test an answer for not knowing, and took the instruction for a guarantor who is a natural person out of OBS_ACC_001.

**Open points.**

- Proposal not built: let the other risk signals the page read (OBS_ACC_005, OBS_ACC_007, OBS_ACC_009, OBS_ACC_011) leave the topic without an adverse finding. None has a further test that a lender can answer and that would show the condition holds.
- OBS_ACC_009 and OBS_ACC_005 test the management accounts and the age of the audit, which the condition does not name in its own words.
- Proposal not built: split OBS_ACC_010, so that independence is a test and registration and experience are risk signals. Its three parts cannot be parted without changing what it asks, and nothing a lender can answer would settle a no on registration or experience.
- To confirm: OBS_ACC_006, now a risk signal; and OBS_ACC_013, the new test of why an auditor left early, that a party's own account of the departure is not enough for a no, and that a disagreement later settled is a yes.
- To confirm: whether a no to OBS_ACC_010 on experience with companies of the party's size alone should go against the condition.
- To confirm: whether an emphasis of matter alone, asked in OBS_ACC_003, is a reservation in the sense of the condition.
- To confirm: the guides of eighteen months in OBS_ACC_005 and a quarter of profit in OBS_ACC_008.

**Sources.** Methodology paper, section 5 (statement types) and section 6 ("What a test can establish"). FRAMEWORK.md, sections 3 and 5 (the repayment scope). `bankability/CHANGES.md`, versions 4.0.1, 4.1.0, 4.3.1 and 5.0.0.
