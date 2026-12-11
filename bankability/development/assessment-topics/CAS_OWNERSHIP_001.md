---
title: Shareholders
about: CAS_OWNERSHIP_001
---

# Shareholders

<!-- build:begin description -->
Shareholders who agree on how a business is run, and leave in it what it earns, give it a steady base. The questions are who has a real say, whether they have agreed in writing how decisions are made and deadlocks broken, and whether a dispute, pledged shares or a change of control is in view. What the owners have taken out is compared with the profit made.
<!-- build:end -->

## How shareholders decide

A business with one owner has nobody to fall out with. Once several shareholders have a real say, through a holding of about a tenth or more, a seat on the board or a right of veto, what matters is how they decide together and what happens when they cannot. A shareholders' agreement, or the articles, usually sets out the matters that need everyone's consent, how shares may be sold and to whom, and how a deadlock is broken: by escalation, a casting vote, or a mechanism under which one side buys the other out. A rule on paper shows that the shareholders thought about disagreement. It does not show that the rule works, and a clause whose effect is not plain is a question for counsel.

Rights given to a minority cut both ways. A veto, a board seat, pre-emption, tag-along or protection against dilution keeps the majority from taking value out, which is in the financing's interest. The same veto can block new security or new capital that the loan needs, and the borrowing itself may be one of the decisions that requires the minority's consent. A dispute among the shareholders is not in itself a weakness: many end cleanly. One that is still open, a settlement not yet carried out, or a decision that remains blocked means that today the owners do not agree.

## Control that can change hands

Two things can move control without anyone deciding to sell. A pledge or an option over the shares in favour of someone else allows that person, on enforcement, to become the owner, and the debt behind the pledge is the owner's own, which seldom appears in the company's accounts. A pledge matters where its enforcement could move control or a blocking stake, and where the immediate owner is a holding company the pledge may sit one level up. Circular holdings, where the company or one of its subsidiaries holds shares in its own owners, are the second: they can entrench those in control and make the chain of ownership hard to bring to an end at a person.

Planned changes are easier to see: a sale, a new investor, a listing, a merger, or a handover to the next generation. None of these is bad news in itself, but each brings in shareholders who have not been examined. The usual answer lies in the loan's terms: a right to require repayment on a change of control.

## What the owners take out

Shareholders who leave in the business what it earns give it a cushion for a bad year. The test of that is simple: over several years, did dividends, share buy-backs and loans or advances to shareholders exceed the profit after tax? Profit is better taken in cash terms, without gains on revaluation, and fees paid to shareholders above the market price of a service count as payouts.

Suppose a manufacturer earned profit after tax of 100, 120 and 80 over three years, 300 in all, and paid 150 in dividends. It also lent 90 to its main shareholder and paid a company owned by that shareholder a management fee 40 above any market rate. Payouts come to 280. They do not exceed the profit, but they take 93% of it, and the loan and the fee would not appear in a reading of dividends alone. A limit on distributions in the loan agreement, and a look at contracts with the shareholders' other companies, follow naturally from such a finding.

## How the framework examines it

The condition joins three things that must all hold: settled control, agreement on how the business is run, and payouts within what it earns. Six of the ten checks are tests, and any one can contradict the condition on its own. Whether more than one shareholder has a say is a question that opens the rules for deadlock, the minority's rights and a risk signal on past disputes; a dispute leads to a test of whether every one has ended. The share of profit paid out is asked when payouts did not exceed profit. There is no mitigation check: the remedies lie in the covenants. Whether a deadlock rule works, or a claim is still open, can be counsel's judgment.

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

Who stands at the top of the chain, and whether a circular holding ends at a person, is examined under [Owners and control](CAS_BENEFICIAL_OWNERSHIP_001.md). A minority's veto over the borrowing goes to [Authorisation](CAS_AUTHORIZATION_001.md), and a dispute that reached a court or an arbitrator to [Litigation and disputes](CAS_LITIGATION_001.md). The right to leave on a change of control and limits on payments to the owners are designed under [Covenants](CAS_COVENANT_DESIGN_001.md), and money that leaves through contracts with the shareholders is followed under [Related parties](CAS_RELATED_PARTY_001.md).

## Limits and open questions

- **Plans, not events.** A clean answer on a change of control covers only the plans that exist or are known. An unplanned sale or the enforcement of a pledge is not foreseen, and a new shareholder register reopens the topic.
- **Three years together.** The comparison of payouts with profit sums three years, which hides the year in which the money left. The share of profit paid out shows how close the total came; no threshold is set for it, and the institution judges it.
- **A rule on paper.** Written rules for deadlock show that the rules exist, not that they would break a real deadlock.
- **Indicative thresholds.** About a tenth for a shareholder with a say, and a pledge that counts only where it could move control or a blocking stake, are guides that an institution can set differently.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** A yes to OBS_OWN_006 opens OBS_OWN_003, OBS_OWN_004 and OBS_OWN_007; a yes to OBS_OWN_007 opens OBS_OWN_011, and a no to OBS_OWN_010 opens OBS_OWN_012, the margin a no hides. OBS_OWN_006 and OBS_OWN_004 are [discovery](../reference/discovery.md). OBS_OWN_007 is a [risk signal](../reference/risk-signal.md) because a dispute that is over leaves the condition true. An earlier reading took OBS_OWN_005, OBS_OWN_003 and OBS_OWN_008 for risk signals. They stay tests: no test in this topic could show that a circular holding, missing rules for deadlock or a pledge that could move control leaves the shareholders settled, and the debt behind a pledge is the owner's, which the lender seldom sees. A yes to OBS_OWN_009 leads to [CAS_COVENANT_DESIGN_001](CAS_COVENANT_DESIGN_001.md), where OBS_COV_010 asks for a right to demand repayment on a change of control and OBS_COV_007 for limits on payments to the owners. A yes to OBS_OWN_011 needs every dispute found under OBS_OWN_007 examined (paper, section 6).

**History.** One check of version 3 moved to OBS_BO_002, and another was dropped as repeating a neighbour (`bankability/CHANGES.md`, version 4.0.1). Since a trial in which a listed parent fell out of view, the notes of OBS_OWN_008 and OBS_OWN_009 say to look up the chain where an owner is not itself asked (version 4.1.1). OBS_OWN_007 waits for OBS_OWN_006 since version 4.2.0. The rebuild gave the topic its statement type, made OBS_OWN_007 a risk signal settled by the new test OBS_OWN_011, added the margin OBS_OWN_012, gave each test what not knowing means and added a new register as a reason for review (version 5.0.0).

**Open points.**

- OBS_OWN_007 also asks about a dispute between a shareholder and the party, which can arise with one shareholder, yet waits for a yes to OBS_OWN_006. Not changed: asking it of every deal would raise the number of checks asked of every deal.
- Proposal not built: show OBS_COV_010 and OBS_COV_007 as the mitigation checks of OBS_OWN_009 and OBS_OWN_010. A mitigation check here would ask those checks a second time; the link to CAS_COVENANT_DESIGN_001 stays.
- The condition joins three statements (settled control, agreement, payouts), and an adverse finding says which one failed only through the identifier of the test. Whether to split it is for the whole framework.
- OBS_OWN_005 (circular holdings) bears more on whether the chain of owners ends at a person, the topic of [CAS_BENEFICIAL_OWNERSHIP_001](CAS_BENEFICIAL_OWNERSHIP_001.md), than on whether the shareholders are settled.
- To confirm by someone who does credit work: about a tenth in OBS_OWN_006; a pledge counting only where it could move control or a blocking stake (OBS_OWN_008); profit taken in cash terms in OBS_OWN_010; the new test OBS_OWN_011, and OBS_OWN_007 as a risk signal, so that a dispute counts against the condition only while it is still open; the margin OBS_OWN_012; that OBS_OWN_005, OBS_OWN_003 and OBS_OWN_008 stay tests.

**Sources.** Methodology paper, sections 5 and 6, and Annex A.1, rules 5 and 6. `bankability/CHANGES.md`, versions 4.0.1, 4.1.1, 4.2.0 and 5.0.0.
