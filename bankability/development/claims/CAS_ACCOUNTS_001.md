---
title: The accounts
about: CAS_ACCOUNTS_001
---

# The accounts

## What it is

The lender relies on the party's accounts as the record of its past results: audited by an independent firm without reservation, drawn up for the companies whose cash repays the loan, and showing profit that came in as cash. Accounts with no audit, a qualified opinion, the wrong set of companies, or profit made of write-ups would show it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The party's accounts can be relied on: an independent auditor has signed them without reservation, they cover the companies the lender relies on, and the profit they show was earned in cash.
- **Pillar:** Cash flow and debt. **Asked of:** borrower, repayment_source, guarantor. **Ideally by:** Due diligence.
- **Checks:** 10 tests, 1 question. With a condition of their own: 6 of 11.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_ACC_001 | test | yes/no |  | Has an external auditor audited the party's annual accounts for each of the last three financial years, or ... |
| OBS_ACC_002 | question | text | OBS_ACC_001 is yes | Which firm audits the party's accounts, and since which financial year? |
| OBS_ACC_010 | test | yes/no | OBS_ACC_001 is yes | Is the auditor registered with the body that oversees auditors in its country, does it audit other companies ... |
| OBS_ACC_003 | test | yes/no | OBS_ACC_001 is yes | Does the auditor's report on the latest accounts carry a qualified or adverse opinion, a disclaimer, an ... |
| OBS_ACC_004 | test | choice |  | Which companies do the accounts used for the analysis cover, set against the party the lender relies on? |
| OBS_ACC_005 | test | number | OBS_ACC_001 is yes | How many months have passed since the year-end of the latest audited accounts? |
| OBS_ACC_006 | test | yes/no | OBS_ACC_001 is yes | In the last three years, has the party's auditor resigned, declined to stand again, or been replaced for a ... |
| OBS_ACC_007 | test | yes/no |  | In the last three years, has the party restated earlier figures to correct an error, or changed an accounting ... |
| OBS_ACC_008 | test | yes/no |  | In any of the last three years, did items that brought in no cash make up more than about a quarter of profit ... |
| OBS_ACC_009 | test | yes/no | OBS_ACC_001 is yes | Do the party's management accounts for the latest audited year agree with the audited accounts for that year, ... |
| OBS_ACC_011 | test | yes/no |  | Does the revenue in the accounts agree, within a few percent, with the turnover declared in the party's value ... |
<!-- build:end -->

## What we know

**How it is tested today.** OBS_ACC_001, due at screening, asks whether three years were audited. A no goes against the claim, and the six checks that wait for a yes fall away. Four tests are asked in any case: OBS_ACC_004, OBS_ACC_007, OBS_ACC_008 and OBS_ACC_011. There is no mitigant. A going-concern doubt leads to [CAS_LIQUIDITY_001](CAS_LIQUIDITY_001.md), profit without cash to [CAS_DEBT_SERVICE_001](CAS_DEBT_SERVICE_001.md). The pillar is asked of the [perimeter](../concepts/perimeter.md) (FRAMEWORK.md, sections 3 and 5).

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed. The lender's repayment analysis is at stake. OBS_ACC_002 is [discovery](../concepts/discovery.md). OBS_ACC_001, OBS_ACC_003, OBS_ACC_004 and OBS_ACC_008 are [claim tests](../concepts/claim-test.md) of a part of the wording. The other six tests are [risk signals](../concepts/risk-signal.md): old accounts, a departed auditor or a missing tax return leave the current accounts possibly sound, and a no to OBS_ACC_010 for registration or experience alone leaves "independent" true. Today an adverse answer to any of the six marks the claim challenged.

**What its tests can and cannot establish.** Ten of the eleven checks list audited statements as their best evidence, so their favourable answers are not independent confirmations (paper, section 6). Only OBS_ACC_011 sets the figures against records the party does not control, for one year. Full coverage of OBS_ACC_004 needs the note on consolidation set against the companies of the perimeter. OBS_ACC_008 does not record the share of profit that brought in no cash.

**History.** OBS_ACC_010 and OBS_ACC_011 were added because the financial core was thin (CHANGES.md, version 4.0.1). The consolidated accounts of a party that is a group count as "party alone" in OBS_ACC_004 (CHANGES.md, version 4.3.1).

## Assumptions and open points

- The note of OBS_ACC_001 still says to answer no for a guarantor who is a natural person. Since 4.1.0 a person is not asked this indicator.
- Proposal: let the six risk signals leave the claim unchallenged.
- Proposal: split OBS_ACC_010, so that independence, which the claim names, is a test, and registration and experience are signals.
- To confirm: whether an emphasis of matter alone, asked in OBS_ACC_003, is a reservation in the sense of the claim.
- To confirm: the guides of eighteen months in OBS_ACC_005 and a quarter of profit in OBS_ACC_008.

## Sources

- Paper, section 5 (claim types), section 6 ("What a test can establish").
- FRAMEWORK.md, sections 3 and 5 (the perimeter).
- CHANGES.md, versions 4.0.1, 4.1.0 and 4.3.1.

