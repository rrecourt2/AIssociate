---
title: Internal controls
about: CAS_INTERNAL_CONTROLS_001
---

# Internal controls

<!-- build:begin description -->
Fraud and error are most likely where one person can both make a payment and record it. What protects a business is written rules on who may commit it, approve payments and post to the books, duties that are split, and two people to release a large payment. The topic also asks who tests the controls, and looks at past frauds and at open weaknesses the auditors reported.
<!-- build:end -->

## How money leaves a business unseen

Many frauds against a company are simple. A payment is made to a supplier who does not exist, or to a real supplier whose bank details were changed on the strength of an email. An invoice is paid twice. Stock is written off as damaged and sold. What these have in common is that one person could do something and also make the record look right, or that nobody compared what was paid with what was ordered and received.

Controls are the arrangements that make that hard. The basic ones are few: written rules on who may commit the business, approve a payment and post to the books, with limits by amount; ordering, approving, paying and recording split between different people; two people needed to release a large payment at the bank; and someone outside the finance function who checks, at least once a year, that all this works in practice. Most cost little against the sums they protect. They matter most where large sums move on thin margins, and in a business that has grown faster than its finance team, where the controls were once the owner seeing everything.

Take a fertiliser importer with revenue of 60 million and a net margin of 3%, so 1.8 million of profit a year. Its finance manager can change supplier bank details and release payments up to 1 million alone. A single payment of 0.9 million to a false account would cost half a year's profit, and nothing in the system would stop it.

## What the documents show and what they do not

Written rules say how things should be done. The bank's list of signatories says what the bank will accept, and it is often different: an owner who signs alone without limit, an online banking login shared by two clerks, an account opened years ago and forgotten. A credible answer to "can one person pay alone?" covers every account and every person who can sign, pay or post, the owner included.

The auditor's management letter is the best outside view. Most letters list some open points, and many do not touch the controls over money. The question is whether any open point lets one person make, approve or record a payment, or change an entry, without someone else seeing it. A point that comes back in two letters running is open, whatever management's reply says.

A business's own statement that it has had no fraud in three years is worth only as much as the search behind it. The auditor's letters, the board minutes and a search of the press make that statement worth something. A business that discloses a past fraud, on the other hand, is believed, and what matters then is whether the cause was found and the control changed. That the person involved has left does not close the gap.

## What can be done about it

Weak controls are among the easier problems to fix, and an investigation that finds them often leads to a practical improvement rather than a refusal. A lender can make dual signatures at the bank, a written delegation of authority or an internal audit a condition of disbursement, ask for the next management letter as a covenant, or fund a review by an outside firm. In a small company a monthly review of the bank statements by the owner or an outside accountant can do much of what a larger finance team does by splitting duties.

## How the framework examines it

The condition has to hold in full, and any of its six tests can contradict it on its own. Four look at the design and are asked of every business: written rules with limits, separated duties, two people to release a large payment, and an independent check. A fifth asks for a fraud or unexplained loss in three years. Open weaknesses in the auditor's latest letter are a risk signal, which leads to the sixth test: whether any of them lets one person act alone and unseen, a judgment by the analyst on the auditor's description. The mitigation check, on whether the cause of a failure was found and fixed, is asked only after a fraud or loss.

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

The written rules on who may commit the business are the same document in which [the board](CAS_BOARD_001.md) reserves borrowing, large investments and dealings with the owners to itself. An error large enough to restate [the accounts](CAS_ACCOUNTS_001.md) points back to this topic, and so does trading without limits that someone else checks, found under [Interest rate and price risk](CAS_RATE_PRICE_RISK_001.md).

## Limits and open questions

- **Everyone who can pay.** A yes on separated duties or two signatures needs the whole finance function, the owner included, and the bank's list for every account, online access included. A partial look does not support it.
- **Closed periods.** No check asks who can post or change an entry after the books for a period are closed. Such a gap counts only where the auditor has reported it.
- **A clean record.** A business's no to past fraud counts only as far as the auditor's letters, the minutes and a media search could have found one. Without them it is reported only. Three years is an indicative window.
- **The small finance team.** Where duties cannot be split, a monthly check by the owner or an outside accountant is taken into the answer on separated duties, not recorded as a mitigation.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** OBS_IC_001, OBS_IC_002, OBS_IC_006 and OBS_IC_003 test the design, and OBS_IC_004 the record. OBS_IC_005 is a [risk signal](../reference/risk-signal.md), because most letters list points that do not touch the condition; OBS_IC_008 judges from the same letter whether one does, and where the letter is too thin to judge the open point counts against the condition. The page once read OBS_IC_001, OBS_IC_003, OBS_IC_004 and OBS_IC_006 as risk signals. They stay [tests](../reference/test.md): for unwritten rules, no independent check and a sole signatory, the only test that could show the gap harmless is OBS_IC_002 (or OBS_IC_006), asked of every party anyway, so no test opens on them. A fraud in the window shows the controls failed; as with the missing guard of the paper's Example B, the finding stays and the remedy is the [mitigation check](../reference/mitigation-measure.md) OBS_IC_007 (paper, Annex A.1, rule 7), after which the control that failed is tested again on a new date. Coverage follows [test coverage](../reference/test-coverage.md) (Annex A.1, rule 2); a no to OBS_IC_004 without letters or minutes is [reported only](../reference/reported-only.md), and a yes is believed (FRAMEWORK.md, section 8).

**History.** Version 5.0.0 gave the topic its statement type and basis, made OBS_IC_005 a risk signal opening the new test OBS_IC_008, said for each test what not knowing means and which accounts, people or records the reason must name, and said what follows once the mitigation check holds (`bankability/CHANGES.md`, version 5.0.0).

**Open points.**

- In a small finance team, the owner's or an outside accountant's monthly check is folded into the answer to OBS_IC_002 (its note), not recorded as a mitigation check.
- Proposal: a test of whether anyone can post or change entries in closed periods without review. Not built as its own check: it would be asked of every party, and no answer calls for it; OBS_IC_008 counts such a gap where the auditor has found one.
- To confirm: OBS_IC_008 as a test, and OBS_IC_005 as the risk signal that opens it.
- To confirm: OBS_IC_001, OBS_IC_003, OBS_IC_004 and OBS_IC_006 as tests rather than risk signals.
- To confirm: the three-year window of OBS_IC_004.

**Sources.** Methodology paper, sections 5 and 6, and Annex A.1 (rules 2 and 7). FRAMEWORK.md, section 8 (an admission, reported only). `bankability/CHANGES.md`, version 5.0.0.
