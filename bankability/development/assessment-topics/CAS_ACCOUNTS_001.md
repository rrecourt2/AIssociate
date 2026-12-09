---
title: The accounts
about: CAS_ACCOUNTS_001
---

# The accounts

## What it is

The lender relies on the party's accounts as the record of its past results: audited by an independent firm without reservation, drawn up for the companies whose cash repays the loan, and showing profit that came in as cash. Accounts with no audit, a qualified opinion, the wrong set of companies, or profit made of write-ups would show it wrong.

## At a glance

<!-- build:begin glance -->
- **Testable statement:** The party's accounts can be relied on: an independent auditor has signed them without reservation, they cover the companies the lender relies on, and the profit they show was earned in cash.
- **Assessment area:** Cash flow and debt. **Asked of:** borrower, repayment_source, guarantor. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Checks:** 10 tests, 1 question, 1 risk signal. With a condition of their own: 7 of 12.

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

## What we know

**How it is tested today.** OBS_ACC_001, due at screening, asks whether three years were audited. A no goes against the statement, and the checks that wait for a yes fall away. Four tests are asked in any case: OBS_ACC_004, OBS_ACC_007, OBS_ACC_008 and OBS_ACC_011. One risk signal opens a test of its own: an auditor that left early (OBS_ACC_006) is tested in OBS_ACC_013 for whether it left over the figures. There is no mitigation check. A going-concern doubt leads to [CAS_LIQUIDITY_001](CAS_LIQUIDITY_001.md), profit without cash to [CAS_DEBT_SERVICE_001](CAS_DEBT_SERVICE_001.md). The assessment area is asked of the [repayment scope](../reference/analysis-scope.md) (FRAMEWORK.md, sections 3 and 5). A guarantor who is a natural person is a person and is not asked this topic (CHANGES.md, version 4.1.0).

**In the paper's terms.** A [necessary condition](../reference/testable-statement.md), observed: every test rests on documents and registers (paper, section 5). The lender's repayment analysis is at stake. OBS_ACC_002 is [discovery](../reference/discovery.md). OBS_ACC_006 is a [risk signal](../reference/risk-signal.md): an auditor that left early, over fees or a merger of firms, leaves the statement possibly true, and OBS_ACC_013 settles whether it left over the figures. The other ten are [tests](../reference/test.md). OBS_ACC_010 stays one: independence, which the statement names, is one of its three parts, and no test that a lender can answer would show that an audit by an unregistered or unfit firm can be relied on. OBS_ACC_005 stays one because accounts more than eighteen months old mean that a whole year's audit is late or missing. OBS_ACC_007, OBS_ACC_009 and OBS_ACC_011 stay tests because no further test that a lender can answer would show the accounts sound once earlier figures were wrong, management figures part from the audit, or revenue is not borne out by tax returns and bank receipts.

**What its tests can and cannot establish.** Most checks list audited statements as their best evidence, so their favourable answers are not independent confirmations (paper, section 6). OBS_ACC_011 sets the figures against records the party does not control, for one year, and OBS_ACC_013 rests on minutes and letters beside the accounts. OBS_ACC_013 needs a document for a no: the party's own account of the departure is not enough. Full coverage of OBS_ACC_004 needs the note on consolidation set against the companies in the repayment scope. OBS_ACC_008 records the largest share of profit that brought in no cash in its reason, not as a number of its own.

**History.** OBS_ACC_010 and OBS_ACC_011 were added because the financial core was thin (CHANGES.md, version 4.0.1). The consolidated accounts of a party that is a group count as "party alone" in OBS_ACC_004 (CHANGES.md, version 4.3.1). The rebuild gave the topic its statement type and basis, made OBS_ACC_006 a risk signal with a new test OBS_ACC_013, gave every test an answer for not knowing, and took out of OBS_ACC_001 the instruction for a guarantor who is a natural person (CHANGES.md, version 5.0.0).

## Assumptions and open points

- Proposal not built: let the other risk signals the page read (OBS_ACC_005, OBS_ACC_007, OBS_ACC_009, OBS_ACC_011) leave the topic without an adverse finding. None has a further test that a lender can answer and that would show the statement holds.
- OBS_ACC_009 and OBS_ACC_005 test the management accounts and the age of the audit, which the statement does not name in its own words.
- Proposal not built: split OBS_ACC_010, so that independence is a test and registration and experience are risk signals. Its three parts cannot be parted without changing what it asks, and nothing a lender can answer would settle a no on registration or experience.
- To confirm: OBS_ACC_006, now a risk signal; and OBS_ACC_013, the new test of why an auditor left early, that a party's own account of the departure is not enough for a no, and that a disagreement later settled is a yes.
- To confirm: whether a no to OBS_ACC_010 on experience with companies of the party's size alone should go against the statement.
- To confirm: whether an emphasis of matter alone, asked in OBS_ACC_003, is a reservation in the sense of the statement.
- To confirm: the guides of eighteen months in OBS_ACC_005 and a quarter of profit in OBS_ACC_008.

## Sources

- Paper, section 5 (statement types), section 6 ("What a test can establish").
- FRAMEWORK.md, sections 3 and 5 (the repayment scope).
- CHANGES.md, versions 4.0.1, 4.1.0, 4.3.1 and 5.0.0.

