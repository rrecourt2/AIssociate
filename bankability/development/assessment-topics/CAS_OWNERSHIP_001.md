---
title: Shareholders
about: CAS_OWNERSHIP_001
---

# Shareholders

<!-- build:begin description -->
Shareholders who agree on how a business is run, and leave in it what it earns, give it a steady base. The questions are who has a real say, whether they have agreed in writing how decisions are made and deadlocks broken, and whether a dispute, pledged shares or a change of control is in view. What the owners have taken out is compared with the profit made.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Condition:** The party's shareholders are settled and agree on how it is run, and they take out no more than it earns.
- **Assessment area:** People and governance. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_INVESTOR_ROLE_001 is `common_equity`. As a shareholder the lender sits among the others and lives by what they have agreed.
  - OBS_LIFECYCLE_001 is `distressed`. Shareholders of a business in distress fall out, and some take out what they still can.
- **Looked at again when a new source arrives:**
  - Shareholder agreement. A new or amended agreement changes who decides what.
  - Audited financial statements. New accounts show what was paid out to shareholders in the year.
  - Shareholder register. A new register can show a transfer of control that no plan announced.
- **Looked at again when another check is answered:**
  - OBS_OWN_009 is yes. A change of ownership brings shareholders who are not yet examined.
- **Leads to:**
  - [Owners and control](CAS_BENEFICIAL_OWNERSHIP_001.md), when OBS_OWN_005 is yes. A chain of owners that runs in a circle does not end at a person.
  - [Authorisation](CAS_AUTHORIZATION_001.md), when OBS_OWN_004 is yes. The borrowing or the security may need the consent of a minority shareholder.
  - [Litigation and disputes](CAS_LITIGATION_001.md), when OBS_OWN_007 is yes. A dispute that reached a court or an arbitrator is a case with an amount at stake.
  - [Source of the owners' funds](CAS_SOURCE_OF_FUNDS_001.md), when OBS_OWN_008 is yes. A pledge over the shares often means that the owner borrowed to pay for them.
  - [Covenants](CAS_COVENANT_DESIGN_001.md), when OBS_OWN_009 is yes. The terms have to give the lender the right to leave when control changes.
  - [Related parties](CAS_RELATED_PARTY_001.md), when OBS_OWN_010 is yes. Money also leaves through contracts with the shareholders and their other companies.
- **Checks:** 3 questions, 6 tests, 1 risk signal. Conditional: 5 of 10.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_OWN_006 | question | yes/no |  | Does more than one shareholder have a say in how the party is run: a holding of about a tenth or more, a seat ... |
| OBS_OWN_005 | test | yes/no |  | Are there circular or cross holdings: does the party, or a company it controls, hold shares in any of its own ... |
| OBS_OWN_003 | test | yes/no | OBS_OWN_006 is yes | Have the shareholders agreed in writing how they decide together, how shares may change hands and how a ... |
| OBS_OWN_004 | question | yes/no | OBS_OWN_006 is yes | Do the shareholders' agreement or the articles give minority shareholders rights of their own: a veto on ... |
| OBS_OWN_007 | risk signal | yes/no | OBS_OWN_006 is yes | Is there now, or has there been in the last five years, a dispute among the party's shareholders, or between ... |
| OBS_OWN_011 | test | yes/no | OBS_OWN_007 goes against its assumption | Has every dispute found under OBS_OWN_007 ended, with no claim between the parties still open, nothing left ... |
| OBS_OWN_008 | test | yes/no |  | Are any of the party's shares pledged, charged or under an option in favour of someone other than the lender? |
| OBS_OWN_009 | test | yes/no |  | Is a sale of shares, the entry of a new investor, a listing, a merger or a handover between generations ... |
| OBS_OWN_010 | test | yes/no |  | Over the last three financial years taken together, did dividends, share buy-backs and loans or advances to ... |
| OBS_OWN_012 | question | number | OBS_OWN_010 is no | Over the same three financial years, what share of the party's profit after tax did dividends, share ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** A yes to OBS_OWN_006 (more than one shareholder with a say) opens OBS_OWN_003 (written rules for deadlock), OBS_OWN_004 (minority rights) and OBS_OWN_007 (a dispute in the last five years). A yes to OBS_OWN_007 opens OBS_OWN_011, which asks whether each dispute has ended. Asked whatever the answer are OBS_OWN_005 (circular holdings), OBS_OWN_008 (a pledge or option over the shares), OBS_OWN_009 (a planned change of control) and OBS_OWN_010 (payouts against profit over three years). A no to OBS_OWN_010 opens OBS_OWN_012, the share of profit paid out. The topic has no mitigation check. A yes to OBS_OWN_009 leads to [CAS_COVENANT_DESIGN_001](CAS_COVENANT_DESIGN_001.md), where OBS_COV_010 asks for a right to demand repayment on a change of control and OBS_COV_007 for limits on payments to the owners. A new shareholder register reopens the topic, since a transfer of control can happen without a plan being announced.

**In the paper's terms.** A [necessary condition](../reference/testable-statement.md), observed, with repayment as the objective. OBS_OWN_006 and OBS_OWN_004 are [discovery](../reference/discovery.md); OBS_OWN_012 records the margin that a no to OBS_OWN_010 hides. OBS_OWN_007 is a [risk signal](../reference/risk-signal.md): a dispute that is over leaves the statement true, and OBS_OWN_011 tests whether every dispute it found has ended. OBS_OWN_005, OBS_OWN_003, OBS_OWN_008, OBS_OWN_009, OBS_OWN_010 and OBS_OWN_011 are [tests](../reference/test.md). An earlier reading took OBS_OWN_005, OBS_OWN_003 and OBS_OWN_008 for risk signals. They stay tests: no test in this topic could show that a circular holding, missing rules for deadlock or a pledge that could move control leaves the shareholders settled, and the debt behind a pledge is the owner's, which the lender seldom sees.

**What its tests can and cannot establish.** The set is the shareholders with a say: about a tenth or more, a board seat or a veto. A no to OBS_OWN_009 covers only the plans that exist or are known, not an unplanned sale (paper, section 6); a new register reopens the topic. A yes to OBS_OWN_011 needs every dispute found under OBS_OWN_007 examined. OBS_OWN_010 sums three years, which hides the year in which the money left; OBS_OWN_012 shows how close the total came. A yes to OBS_OWN_003 shows that a deadlock rule is written, not that it works.

**History.** One check of version 3 moved to OBS_BO_002, and another was dropped as repeating a neighbour (CHANGES.md, version 4.0.1). Since a trial in which a listed parent fell out of view, the notes of OBS_OWN_008 and OBS_OWN_009 say to look up the chain where an owner is not itself asked (CHANGES.md, version 4.1.1). OBS_OWN_007 waits for OBS_OWN_006 since version 4.2.0 (CHANGES.md, version 4.2.0). The rebuild gave the topic its statement type, made OBS_OWN_007 a risk signal settled by the new test OBS_OWN_011, added the margin OBS_OWN_012, gave each test an if_unknown and added a new register as a reason for review (CHANGES.md, version 5.0.0).

**Open points.**

- OBS_OWN_007 also asks about a dispute between a shareholder and the party, which can arise with one shareholder, yet waits for a yes to OBS_OWN_006. Not changed: asking it of every deal would raise the number of checks asked of every deal.
- Proposal not built: show OBS_COV_010 and OBS_COV_007 as the mitigation checks of OBS_OWN_009 and OBS_OWN_010. A mitigation check here would ask those checks a second time; the link to CAS_COVENANT_DESIGN_001 stays.
- The statement joins three statements (settled control, agreement, payouts), and an adverse finding says which one failed only through the ID of the test. Whether to split it is for the whole framework.
- OBS_OWN_005 (circular holdings) bears more on whether the chain of owners ends at a person, the topic of [CAS_BENEFICIAL_OWNERSHIP_001](CAS_BENEFICIAL_OWNERSHIP_001.md), than on whether the shareholders are settled.
- To confirm by someone who does credit work: about a tenth in OBS_OWN_006; a pledge counting only where it could move control or a blocking stake (OBS_OWN_008); profit taken in cash terms in OBS_OWN_010; the new test OBS_OWN_011, and OBS_OWN_007 as a risk signal, so that a dispute shows against the statement only while it is still open; the margin OBS_OWN_012; that OBS_OWN_005, OBS_OWN_003 and OBS_OWN_008 stay tests.

**Sources.**

- Paper, sections 5 and 6, and Annex A.1, rules 5 and 6.
- CHANGES.md, versions 4.0.1, 4.1.1, 4.2.0 and 5.0.0.
