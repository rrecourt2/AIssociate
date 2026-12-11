---
title: Bank: supervision and governance
about: CAS_FI_GOVERNANCE_001
---

# Bank: supervision and governance

<!-- build:begin description -->
A bank or other lending institution answers to a supervisor, whose concerns often appear before the accounts show trouble. The topic asks about recent fines, restrictions and written orders and whether each is closed, and whether lending to insiders stays within the regulatory limit. It also asks whether risk control reports to the board, apart from those who make loans, and can stop a loan that shareholders or directors want.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Condition:** The supervisor has no open concern about the institution, and its own risk control is independent of the people who make the loans and of those who own it.
- **Assessment area:** People and governance. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Applies only when:** OBS_SECTOR_001 is `financial_institution`.
- **Matters more when:**
  - OBS_BORROWER_003 is yes. A bank that belongs to a group is under pressure to lend to its sister companies.
  - OBS_LIFECYCLE_001 is `distressed`. A supervisor usually acts before the accounts show the trouble.
- **Looked at again when a new source arrives:**
  - Regulatory document. A new letter, inspection report or order from the supervisor changes where the institution stands with it.
  - Audited financial statements. The related-party note and the auditor's remarks show insider lending at a new date.
- **Leads to:**
  - [Licences and regulation](CAS_REGULATORY_001.md), when OBS_FIG_001 is `not_supervised`. An institution outside prudential supervision still needs a licence to lend, and that topic asks whether it holds one.
  - [Related parties](CAS_RELATED_PARTY_001.md), when OBS_FIG_003 is yes. Lending to insiders above the limit takes value out of the institution, and that topic asks on what terms and whether it can be called back.
- **Checks:** 5 tests, 2 risk signals, 2 mitigation checks. Conditional: 4 of 9.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_FIG_001 | test | choice |  | What is the institution's standing with its prudential supervisor today? |
| OBS_FIG_002 | risk signal | yes/no |  | In the last three years, has the supervisor (or, where there is none, the licensing authority) fined the ... |
| OBS_FIG_007 | test | yes/no | OBS_FIG_002 goes against its assumption | Is every fine, restriction and written order of the last three years now closed, as shown by the supervisor's ... |
| OBS_FIG_003 | test | yes/no |  | Do the institution's loans and guarantees to its shareholders, directors and managers, and to parties ... |
| OBS_FIG_004 | risk signal | yes/no |  | Does a risk committee of the board meet at least once a quarter and keep minutes, and does the head of risk ... |
| OBS_FIG_008 | test | yes/no | OBS_FIG_004 goes against its assumption | Does the head of risk report directly to the board or to its risk committee, and not to anyone who makes or ... |
| OBS_FIG_006 | test | yes/no |  | Can a shareholder, a director or the chief executive approve a loan alone, or overturn a refusal by the ... |
| OBS_FIG_MIT_001 | mitigation check | yes/no | OBS_FIG_001 or OBS_FIG_002 or OBS_FIG_007 goes against its assumption | Has the supervisor confirmed in writing that the measure is lifted or the finding closed, or that the ... |
| OBS_FIG_MIT_002 | mitigation check | yes/no | OBS_FIG_003 goes against its assumption | Has the institution brought its loans and guarantees to insiders back within the limit, as shown by its ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** It [applies](../reference/applicability.md) once OBS_SECTOR_001 is `financial_institution`. Three of the five options of OBS_FIG_001 go against the statement; `not_supervised` is not flagged and leads to [CAS_REGULATORY_001](CAS_REGULATORY_001.md). A yes to OBS_FIG_002, a fine, restriction or written order in the last three years, opens OBS_FIG_007, which asks whether each one is now closed on the supervisor's own record. An adverse answer to OBS_FIG_001, OBS_FIG_002 or OBS_FIG_007 opens the mitigation check OBS_FIG_MIT_001, which needs the supervisor's own confirmation that the concern is closed or the plan on schedule. For the second half, a no to OBS_FIG_004 (a risk committee meeting each quarter, the head of risk reporting to it) opens OBS_FIG_008, the line of the head of risk; OBS_FIG_006 asks whether one person can approve a loan alone. A yes to OBS_FIG_003, insider lending above the regulator's limit, opens the mitigation check OBS_FIG_MIT_002, the lending brought back within the limit at a later date, and leads to [CAS_RELATED_PARTY_001](CAS_RELATED_PARTY_001.md).

**In the paper's terms.** A [necessary condition](../reference/testable-statement.md), observed. The lender's repayment by the institution is at stake. Its [discovery](../reference/discovery.md) is OBS_SECTOR_001. OBS_FIG_001, OBS_FIG_007, OBS_FIG_003, OBS_FIG_008 and OBS_FIG_006 are [tests](../reference/test.md). OBS_FIG_002 is a [risk signal](../reference/risk-signal.md), tested by OBS_FIG_007: a finding closed within the three years leaves "no open concern" true. OBS_FIG_004 is a risk signal, tested by OBS_FIG_008: a committee that met too rarely or kept poor minutes leaves the statement possibly true, and only a head of risk who answers to the people who make the loans contradicts it. OBS_FIG_003 stays a test, though an earlier reading took it for a risk signal: lending to insiders beyond the regulator's limit is a breach of the rules that independent risk control would have stopped, and no test in this topic could show that the exposure leaves the statement intact. OBS_FIG_MIT_001 and OBS_FIG_MIT_002 test [mitigation checks](../reference/mitigation-measure.md), both remedies: once one holds, the failed test is answered again on a new date and the earlier answer is kept (paper, Annex A.1, rule 7).

**What its tests can and cannot establish.** A measure may be unpublished, and the institution not free to say so: a search that found nothing counts only within its scope (paper, Annex A.3). Without a supervisor the first half holds by default. OBS_FIG_007 covers only the findings named in answer to OBS_FIG_002, and a yes needs each one examined. Whether the line of the head of risk is independent is a judgment made from the chart, the policy and the minutes; a line that the minutes of the last year do not show in use counts against the statement. OBS_FIG_006 is tested against practice: full coverage needs every loan of the period approved against the risk function. A yes to OBS_FIG_MIT_002 removes the breach, not what allowed it.

**History.** By version 4.0.1 one check of the series was dropped: OBS_ACC_001 and OBS_ACC_003 in [CAS_ACCOUNTS_001](CAS_ACCOUNTS_001.md) ask it in a better place (CHANGES.md, version 4.0.1). The rebuild gave the topic its statement type and basis, made OBS_FIG_002 and OBS_FIG_004 risk signals tested by the new OBS_FIG_007 and OBS_FIG_008, and added the mitigation check OBS_FIG_MIT_002 for insider lending (CHANGES.md, version 5.0.0).

**Open points.**

- Not built as proposed: letting OBS_FIG_002 open OBS_FIG_MIT_001 in place of a test. A mitigation check cannot settle a risk signal, so the new test OBS_FIG_007 does, and OBS_FIG_MIT_001 still follows when a finding is open.
- Not built as proposed: splitting OBS_FIG_004. Its meaning is kept for earlier answers; OBS_FIG_008 asks the line of the head of risk beside it.
- To confirm: OBS_FIG_007, the new test, and that a finding under a plan with deadlines counts as open.
- To confirm: OBS_FIG_008, the new test, and that a line to a chief executive who approves loans goes against the statement.
- To confirm: OBS_FIG_002 and OBS_FIG_004 made risk signals, so a closed finding or a committee that met too rarely no longer gives the topic an adverse finding by itself.
- To confirm: OBS_FIG_003 kept as a test rather than a risk signal.
- To confirm: OBS_FIG_MIT_002, the new mitigation check for insider lending.
- To confirm: whether [CAS_REGULATORY_001](CAS_REGULATORY_001.md) is enough without a supervisor, the guide of a tenth of capital (a yes against the guide is not a breach of law), and the three-year window of OBS_FIG_002.

**Sources.**

- Paper, sections 5 and 6, Annex A.1 (rules 5 and 7), Annex A.3.
- CHANGES.md, versions 4.0.1 and 5.0.0.

