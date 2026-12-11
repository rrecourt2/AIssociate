---
title: Internal controls
about: CAS_INTERNAL_CONTROLS_001
---

# Internal controls

<!-- build:begin description -->
Fraud and error are most likely where one person can both make a payment and record it. What protects a business is written rules on who may commit it, approve payments and post to the books, duties that are split, and two people to release a large payment. The topic also asks who tests the controls, and looks at past frauds and at open weaknesses the auditors reported.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Condition:** No one person can move the party's money or change its books unseen.
- **Assessment area:** People and governance. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_VALUE_CHAIN_001 is `trader`. A trader moves large sums on thin margins: one unseen payment can cost a year's profit.
  - OBS_LIFECYCLE_001 is `expanding`. A business that grows fast outgrows controls that rested on the owner seeing everything.
- **Looked at again when a new source arrives:**
  - Audit management letter. A new letter from the auditor shows which weaknesses are open now.
- **Looked at again when another check is answered:**
  - OBS_IC_004 is yes. A failure shows that a control did not work as described.
- **Checks:** 6 tests, 1 risk signal, 1 mitigation check. Conditional: 2 of 8.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_IC_001 | test | yes/no |  | Does the party have written rules that say who may commit it, who may approve a payment and who may post to ... |
| OBS_IC_002 | test | yes/no |  | Are ordering, approving, paying and recording done by different people, so that nobody can both make a ... |
| OBS_IC_006 | test | yes/no |  | Does every payment above a set amount need two people to release it at the bank, with no exception for the ... |
| OBS_IC_003 | test | yes/no |  | Does someone who does not report to the head of finance check at least once a year that the controls work: an ... |
| OBS_IC_004 | test | yes/no |  | In the last three years, has the party had a fraud, an unauthorised payment, or an unexplained loss of cash ... |
| OBS_IC_005 | risk signal | yes/no |  | Does the auditor's latest management letter, or the latest internal audit report, list weaknesses in the ... |
| OBS_IC_008 | test | yes/no | OBS_IC_005 goes against its assumption | Does any of the open weaknesses let one person make, approve or record a payment, or change an entry in the ... |
| OBS_IC_007 | mitigation check | yes/no | OBS_IC_004 goes against its assumption | Has the cause of the failure been found and the control changed, and has the auditor or a later internal ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** Four tests, asked of every party, look at the design: written rules with limits (OBS_IC_001), separate people for ordering, approving, paying and recording (OBS_IC_002), two people to release a large payment at the bank (OBS_IC_006), and a yearly check by someone outside finance (OBS_IC_003). Two look at the record. OBS_IC_004, a test, asks for a fraud, an unauthorised payment or an unexplained loss in three years, with the search to make. OBS_IC_005, a risk signal, asks for open weaknesses in the latest management letter or internal audit report; a yes opens OBS_IC_008, which asks whether any of them lets one person act alone and unseen. A yes to OBS_IC_004 opens the mitigation check OBS_IC_007, after which the control that failed is tested again on a new date. That yes, and a new management letter, mark the topic for review.

**In the paper's terms.** The framework holds a [necessary condition](../reference/testable-statement.md), observed: a state of the party's controls today, settled by documents, the bank's mandates and the auditor's letters. The lender's repayment is at stake. OBS_IC_001, OBS_IC_002, OBS_IC_006, OBS_IC_003, OBS_IC_004 and OBS_IC_008 are [tests](../reference/test.md). OBS_IC_005 is a [risk signal](../reference/risk-signal.md): most letters list open points that do not touch the statement, and OBS_IC_008 judges from the same letter whether this one does. This page once read OBS_IC_001, OBS_IC_003, OBS_IC_004 and OBS_IC_006 as risk signals too. They stay tests. For unwritten rules (OBS_IC_001), no independent check (OBS_IC_003) and a sole signatory (OBS_IC_006), the only test that could show the gap harmless is OBS_IC_002 (or OBS_IC_006), asked of every party anyway, so no test opens on them. A fraud in the window (OBS_IC_004) shows the controls did fail to stop money or stock leaving unseen; as with the missing guard of the paper's Example B, the finding stays and the remedy is the mitigation check. OBS_IC_007 is a [mitigation check](../reference/mitigation-measure.md), a remedy (paper, Annex A.1, rule 7).

**What its tests can and cannot establish.** "No one person" speaks of everyone who can sign, pay or post. A yes to OBS_IC_002 needs the whole finance function examined, the owner included, and a yes to OBS_IC_006 the bank's list of signatories for every account, online access included; each reason names what was examined ([test coverage](../reference/test-coverage.md); paper, Annex A.1, rule 2). No check asks who can post or change an entry in a closed period, so the "books" half is tested by OBS_IC_001 and OBS_IC_002 and, where the auditor found a gap, by OBS_IC_008. A no to OBS_IC_004 counts only as far as the auditor's letters, the minutes and the lender's adverse media screen could have found a loss (paper, section 6). Without them, the party's no is [reported only](../reference/reported-only.md). A yes is believed (FRAMEWORK.md, section 8). OBS_IC_008 is a judgment by the lender's analyst on the auditor's description; where the letter is too thin to judge, the open point counts against the statement.

**History.** The topic was given its statement type and basis; OBS_IC_005 became a risk signal opening the new test OBS_IC_008; the tests said what not knowing means, and which accounts, people or records the reason must name; and the mitigation check said what follows once it holds (CHANGES.md, version 5.0.0).

**Open points.**

- In a small finance team, the owner's or an outside accountant's monthly check is folded into the answer to OBS_IC_002 (its note), not recorded as a mitigation check.
- Proposal: a test of whether anyone can post or change entries in closed periods without review. Not built as its own check: it would be asked of every party, and no answer calls for it; OBS_IC_008 counts such a gap where the auditor has found one.
- To confirm: OBS_IC_008 as a test, and OBS_IC_005 as the risk signal that opens it.
- To confirm: OBS_IC_001, OBS_IC_003, OBS_IC_004 and OBS_IC_006 as tests rather than risk signals.
- To confirm: the three-year window of OBS_IC_004.

**Sources.**

- Paper, sections 5 and 6, Annex A.1 (rules 2 and 7).
- FRAMEWORK.md, section 8 (an admission, reported only).

