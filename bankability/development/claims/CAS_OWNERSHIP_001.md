---
title: Shareholders
about: CAS_OWNERSHIP_001
---

# Shareholders

## What it is

The lender relies on the party's shareholders staying in control for the life of the loan, deciding together, and leaving in the business what it earns. A planned sale of control, a dispute or payouts above profit would show it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The party's shareholders are settled and agree on how it is run, and they take out no more than it earns.
- **Pillar:** People and governance. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Checks:** 2 questions, 6 tests. With a condition of their own: 3 of 8.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_OWN_006 | question | yes/no |  | Does more than one shareholder have a say in how the party is run: a holding of about a tenth or more, a seat ... |
| OBS_OWN_005 | test | yes/no |  | Are there circular or cross holdings: does the party, or a company it controls, hold shares in any of its own ... |
| OBS_OWN_003 | test | yes/no | OBS_OWN_006 is yes | Have the shareholders agreed in writing how they decide together, how shares may change hands and how a ... |
| OBS_OWN_004 | question | yes/no | OBS_OWN_006 is yes | Do the shareholders' agreement or the articles give minority shareholders rights of their own: a veto on ... |
| OBS_OWN_007 | test | yes/no | OBS_OWN_006 is yes | Is there now, or has there been in the last five years, a dispute among the party's shareholders, or between ... |
| OBS_OWN_008 | test | yes/no |  | Are any of the party's shares pledged, charged or under an option in favour of someone other than the lender? |
| OBS_OWN_009 | test | yes/no |  | Is a sale of shares, the entry of a new investor, a listing, a merger or a handover between generations ... |
| OBS_OWN_010 | test | yes/no |  | Over the last three financial years taken together, did dividends, share buy-backs and loans or advances to ... |
<!-- build:end -->

## What we know

**How it is tested today.** A yes to OBS_OWN_006 (more than one shareholder with a say) opens OBS_OWN_003 (written rules for deadlock), OBS_OWN_004 (minority rights) and OBS_OWN_007 (a dispute). Asked whatever the answer are OBS_OWN_005 (circular holdings), OBS_OWN_008 (a pledge or option over the shares), OBS_OWN_009 (a planned change of control) and OBS_OWN_010 (payouts against profit). The claim has no mitigant. A yes to OBS_OWN_009 leads to [CAS_COVENANT_DESIGN_001](CAS_COVENANT_DESIGN_001.md), where OBS_COV_010 asks for a right to demand repayment on a change of control and OBS_COV_007 for limits on payments to the owners.

**In the paper's terms.** Our reading: a necessary condition, observed, with repayment as the objective. OBS_OWN_006 and OBS_OWN_004 are [discovery](../concepts/discovery.md). OBS_OWN_009 and OBS_OWN_010 are [claim tests](../concepts/claim-test.md). OBS_OWN_007 is a claim test for a dispute now, and a [risk signal](../concepts/risk-signal.md) for one that is over. OBS_OWN_005, OBS_OWN_003 and OBS_OWN_008 are risk signals: the shareholders can be settled and agree after each. Today their adverse answers mark the claim challenged.

**What its tests can and cannot establish.** The set is the shareholders with a say: about a tenth or more, a board seat or a veto. A no to OBS_OWN_009 covers only the plans that exist or are known, not an unplanned sale (paper, section 6). OBS_OWN_010 sums three years, which hides the year in which the money left. A yes to OBS_OWN_003 shows that a deadlock rule is written, not that it works.

**History.** One check of version 3 moved to OBS_BO_002, and another was dropped as repeating a neighbour (CHANGES.md, version 4.0.1). Since a trial in which a listed parent fell out of view, the notes of OBS_OWN_008 and OBS_OWN_009 say to look up the chain where an owner is not itself asked (CHANGES.md, version 4.1.1). OBS_OWN_007 waits for OBS_OWN_006 since version 4.2.0 (CHANGES.md, version 4.2.0).

## Assumptions and open points

- OBS_OWN_007 also asks about a dispute between a shareholder and the party, which can arise with one shareholder, yet waits for a yes to OBS_OWN_006.
- Proposal: show OBS_COV_010 and OBS_COV_007 as the mitigants of OBS_OWN_009 and OBS_OWN_010.
- The claim joins three statements, and a challenge says which one failed only through the ID of the test.
- To confirm by someone who does credit work: about a tenth in OBS_OWN_006, a pledge counting only where it could move control or a blocking stake (OBS_OWN_008), and profit taken in cash terms in OBS_OWN_010.

## Sources

- Paper, sections 5 and 6.
- CHANGES.md, versions 4.0.1, 4.1.1 and 4.2.0.
