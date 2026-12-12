---
title: Bank: supervision and governance
about: CAS_FI_GOVERNANCE_001
---

# Bank: supervision and governance

<!-- build:begin description -->
A bank or other lending institution answers to a supervisor, whose concerns often appear before the accounts show trouble. The topic asks about recent fines, restrictions and written orders and whether each is closed, and whether lending to insiders stays within the regulatory limit. It also asks whether risk control reports to the board, apart from those who make loans, and can stop a loan that shareholders or directors want.
<!-- build:end -->

## What the supervisor knows

A bank's prudential supervisor sees what no outside lender can: loan files, inspection findings, the regular reports it receives on capital, liquidity and large exposures. When it is unhappy it usually acts in stages. It may ask for more frequent reporting or inspection, agree or impose a corrective plan with deadlines, fine the institution, restrict what it may do, and in the last resort put its own people in charge. Each step says that the supervisor has seen something it does not accept, and it usually comes before the accounts show the trouble.

Much of this is not public. In many jurisdictions supervisory measures are confidential, and an institution may not be free to disclose them. The last inspection report and the institution's reply are the best evidence where they can be seen. The supervisor's published decisions, the auditor's remarks and the board minutes fill in part of the rest. A finding that the supervisor has since closed is history; one that is open, or being worked off under a plan, is a current concern, and only the supervisor's own letter or a later inspection report shows which it is. Some small institutions, such as certain microfinance and leasing companies, have no prudential supervisor at all. They may still need a licence to lend, but nobody inspects them on anyone else's behalf.

## Who can say no to a loan

Lending is where most of a bank's risk lies, and a lending decision is safest where someone with real authority can refuse it. In practice that means a head of risk who answers to the board or its risk committee, not to the people who make or approve loans, and whose pay, appraisal and position do not depend on them. A charter that says so is not enough. The minutes should show the head of risk reporting to the board, and the credit policy should leave no shareholder, director or chief executive able to approve a loan alone or overturn a refusal. Approval of a large loan by the board as a body is normal; what is meant is one person deciding.

Lending to insiders is where independence is tested hardest. Many banking regulators, in line with the Basel Core Principles, limit loans to shareholders, directors, managers and the companies connected with them. Take a bank with capital of 80 million and a limit on insider lending of a tenth of capital, 8 million. Its related-party note shows 12 million lent to companies of two shareholders, 4 million above the limit. The breach matters in itself, but it also shows that risk control did not stop the people who own the bank. How the bank defines "connected" deserves attention too: a narrow definition keeps the figure low.

## What can be done about it

A supervisory concern can be resolved, and the supervisor's written confirmation that a measure is lifted, or that a plan is on schedule, is the evidence. A plan on schedule is not a closed concern, and its next deadline is worth recording. Insider lending can be reduced to within the limit, but a loan moved to a party outside the definition, or repaid over the reporting date and lent again, is not a reduction, and reducing it does not fix what allowed it. Where governance is weak, a lender to a bank often asks for a change in the reporting line of the head of risk, for an independent director on the risk committee, or for regular copies of the supervisor's letters as a condition of the loan.

## How the framework examines it

The topic is asked only of a bank or other lending institution. Its condition has to hold in full, and any of five tests can contradict it alone: the institution's standing with its supervisor, whether past findings are closed, insider lending against the limit, the reporting line of the head of risk, and whether one person can push a loan through. Two risk signals lead to tests: a fine, restriction or order leads to the test of whether each is closed, and a weak risk committee to the test of the head of risk's line, a judgment made from the chart, the policy and the minutes. Two mitigation checks follow an adverse answer: the supervisor's confirmation, and insider lending back within the limit.

<!-- build:begin glance -->
- **Condition:** The supervisor has no open concern about the institution, and its own risk control is independent of the people who make the loans and of those who own it.
- **Assessment area:** People and governance. **Asked of:** borrower, repayment source. **Ideally by:** Due diligence.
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

An institution outside prudential supervision is asked for its licence to lend under [Licences and regulation](CAS_REGULATORY_001.md). On what terms insiders borrow, and whether the loans can be called back, is asked under [Related parties](CAS_RELATED_PARTY_001.md). Whether the bank's capital would absorb its losses is examined under [Bank: capital](CAS_FI_CAPITAL_001.md), and how it counts its bad loans under [Bank: loan quality](CAS_FI_PORTFOLIO_001.md).

## Limits and open questions

- **Measures that are not published.** A search that found nothing counts only within its scope, and an institution under a measure may not be free to say so. Without a prudential supervisor, the standing check is not flagged; the check on fines, restrictions and orders is asked of the licensing authority instead, and the licence is examined under Licences and regulation.
- **The closing of findings.** Only the findings named in answer to the question on fines, restrictions and orders are examined, each of them, and a finding under a plan with deadlines counts as open.
- **Independence in practice.** A reporting line on paper that the minutes of the last year do not show in use counts against the condition. Whether one person can push a loan through is tested against practice, which in full would need every loan of the period checked against the risk function's opinion.
- **Thresholds.** Where no regulatory limit applies, a tenth of capital is taken as an indicative limit on insider lending, and exceeding it is not a breach of law. Three years is an indicative window for supervisory findings.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic [applies](../reference/applicability.md) once OBS_SECTOR_001 is `financial_institution`, which is its [discovery](../reference/discovery.md). Three of the five options of OBS_FIG_001 go against the condition; `not_supervised` is not flagged and leads to CAS_REGULATORY_001. OBS_FIG_002 is a [risk signal](../reference/risk-signal.md) tested by OBS_FIG_007, because a finding closed within the three years leaves "no open concern" true. OBS_FIG_004 is a risk signal tested by OBS_FIG_008, because a committee that met too rarely or kept poor minutes leaves the condition possibly true, and only a head of risk who answers to the people who make the loans contradicts it. OBS_FIG_003 stays a [test](../reference/test.md), though an earlier reading took it for a risk signal: lending to insiders beyond the limit is a breach that independent risk control would have stopped, and no test here could show the condition intact. OBS_FIG_MIT_001 and OBS_FIG_MIT_002 are remedies ([mitigation checks](../reference/mitigation-measure.md)): once one holds, the failed test is answered again on a new date and the earlier answer is kept (paper, Annex A.1, rule 7). A yes to OBS_FIG_MIT_002 removes the breach, not what allowed it.

**History.** By version 4.0.1 one check of the series was dropped: OBS_ACC_001 and OBS_ACC_003 in [CAS_ACCOUNTS_001](CAS_ACCOUNTS_001.md) ask it in a better place. Version 5.0.0 gave the topic its statement type and basis, made OBS_FIG_002 and OBS_FIG_004 risk signals tested by the new OBS_FIG_007 and OBS_FIG_008, and added the mitigation check OBS_FIG_MIT_002 for insider lending (`bankability/CHANGES.md`, versions 4.0.1 and 5.0.0).

**Open points.**

- Not built as proposed: letting OBS_FIG_002 open OBS_FIG_MIT_001 in place of a test. A mitigation check cannot settle a risk signal, so the new test OBS_FIG_007 does, and OBS_FIG_MIT_001 still follows when a finding is open.
- Not built as proposed: splitting OBS_FIG_004. Its meaning is kept for earlier answers; OBS_FIG_008 asks the line of the head of risk beside it.
- To confirm: OBS_FIG_007, the new test, and that a finding under a plan with deadlines counts as open.
- To confirm: OBS_FIG_008, the new test, and that a line to a chief executive who approves loans goes against the condition.
- To confirm: OBS_FIG_002 and OBS_FIG_004 made risk signals, so a closed finding or a committee that met too rarely no longer gives the topic an adverse finding by itself.
- To confirm: OBS_FIG_003 kept as a test rather than a risk signal.
- To confirm: OBS_FIG_MIT_002, the new mitigation check for insider lending.
- To confirm: whether [CAS_REGULATORY_001](CAS_REGULATORY_001.md) is enough without a supervisor, the guide of a tenth of capital (a yes against the guide is not a breach of law), and the three-year window of OBS_FIG_002.

**Sources.** Methodology paper, sections 5 and 6, Annex A.1 (rules 5 and 7), and Annex A.3. `bankability/CHANGES.md`, versions 4.0.1 and 5.0.0.
