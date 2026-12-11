---
title: Material contract
about: CAS_CONTRACT_REVIEW_001
---

# Material contract

<!-- build:begin description -->
Many businesses and most projects live on a few contracts. What such a contract gives and asks, whether it outlasts the loan and whether the model assumes more than it gives come first. The topic asks whether the counterparty can end or change it at will, or when ownership changes or the lender enforces, whether a ruling could reach the counterparty's assets, and whether the lender could step in.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Condition:** The contract gives the party that the lender counts on what the projections assume, and it stays in force until the loan is repaid.
- **Assessment area:** Relationships. **Asked of:** contract. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_CASHFLOW_BASIS_001 is `contracted`. The primary source of repayment rests on what the contract says.
  - OBS_SECTOR_001 is `project`. A project lives on a few contracts and has no other business to fall back on.
- **Looked at again when a new source arrives:**
  - Other material contract. An amendment or a new draft can change the price, the volume, the term or the right to end the contract.
  - Offtake agreement. An amendment or a new draft can change the price, the volume, the term or the right to end the contract.
  - Financial model. A new model may count on more than the contract gives.
- **Leads to:**
  - [Key customer](CAS_OFFTAKER_CREDIT_001.md), when OBS_CONT_001 is yes. Whether the customer under a sales contract can pay, and can be replaced, is asked on the relationship with it.
  - [Key supplier](CAS_SUPPLIER_LINK_001.md), when OBS_CONT_001 is yes. Whether the supplier under a supply contract can deliver, and can be replaced, is asked on the relationship with it.
  - [Projections and downside](CAS_PROJECTIONS_001.md), when OBS_CONT_005 is yes. The years after the contract ends should be projected at market terms, not at contract terms.
- **Checks:** 3 questions, 5 tests, 1 mitigation check. Conditional: 8 of 9.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_CONT_001 | question | yes/no |  | Would the party be unable to service the loan if this contract ended or was not performed? |
| OBS_CONT_002 | question | text | OBS_CONT_001 is yes | What does the contract give the party and what does it ask of it: who the parties are, the term, the volume, ... |
| OBS_CONT_005 | test | yes/no | OBS_CONT_001 is yes | Does the contract end, or come up for renewal, before the final repayment date of the loan? |
| OBS_CONT_009 | question | number | OBS_CONT_005 is answered | How many months lie between the final repayment date of the loan and the end of the contract term? |
| OBS_CONT_008 | test | yes/no | OBS_CONT_001 is yes | Do the volume, the price and the term that the financial model takes from this contract match the signed ... |
| OBS_CONT_006 | test | yes/no | OBS_CONT_001 is yes | Can the other side end the contract without a breach by the party, or change the price or the volume without ... |
| OBS_CONT_003 | test | yes/no | OBS_CONT_001 is yes | Can the other side end or change the contract if the ownership of the party changes, or if the lender ... |
| OBS_CONT_007 | test | yes/no | OBS_CONT_001 is yes | Does the contract name a governing law, and a court or arbitral tribunal, whose decision could be enforced ... |
| OBS_CONT_MIT_001 | mitigation check | yes/no | OBS_CONT_003 goes against its assumption | Can the lender keep the contract alive when it enforces: are the party's rights under the contract assigned ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** It is asked of each `contract` entity. OBS_CONT_001, due at screening, opens it: does repayment depend on this contract? A yes leads to CAS_OFFTAKER_CREDIT_001 and CAS_SUPPLIER_LINK_001. Every other check waits for that yes, and a no makes them not applicable (CHANGES.md, version 4.2.0). OBS_CONT_002 describes the terms. The tests ask about the term (OBS_CONT_005), the model (OBS_CONT_008), the other side's rights (OBS_CONT_006), change of owner and enforcement (OBS_CONT_003), and law and forum (OBS_CONT_007). Once OBS_CONT_005 is answered, OBS_CONT_009 records the tail in months between the final repayment and the end of the contract. Only a yes to OBS_CONT_003 opens a mitigation check, OBS_CONT_MIT_001. Every test says what not knowing its answer means, and OBS_CONT_006, OBS_CONT_003 and OBS_CONT_007 say that their answer is a judgment for counsel.

**In the paper's terms.** A [necessary condition](../reference/testable-statement.md), observed: every test rests on reading the contract, the model or a legal opinion (paper, section 5). The lender's primary source of repayment is at stake. OBS_CONT_001 and OBS_CONT_002 are [discovery](../reference/discovery.md), and OBS_CONT_009 records the margin of OBS_CONT_005 (paper, Annex A.1, rule 6). OBS_CONT_005, OBS_CONT_008, OBS_CONT_006, OBS_CONT_003 and OBS_CONT_007 are [tests](../reference/test.md). An earlier reading of this page took OBS_CONT_006, OBS_CONT_003 and OBS_CONT_007 for [risk signals](../reference/risk-signal.md). They stay tests: each finds a right that the party lacks (to hold the other side to the term, to keep the contract through enforcement, to enforce a decision), and no test that a lender can answer would show that exposure harmless. OBS_CONT_MIT_001 is a [mitigation check](../reference/mitigation-measure.md) of OBS_CONT_003, a remedy for the lender's enforcement only: an assignment alone leaves the other side's right to end in place, and a change of ownership the lender does not lead is left to OBS_COV_010.

**What its tests can and cannot establish.** The tests read what the contract says, not whether the other side will perform: a yes to OBS_CONT_008 shows that the model takes no more than the contract gives, and the other side's ability to pay or deliver is asked on the relationship to it (paper, section 4). A no to OBS_CONT_006 or OBS_CONT_003 counts only where the whole contract, signed or in its latest draft, with its schedules, amendments and side letters, was read. Only a recorded contract is asked, so [test coverage](../reference/test-coverage.md) of the contracts the party cannot do without needs a reconciliation to an independent list where one exists (paper, Annex A.1 rule 2). OBS_CONT_006 and OBS_CONT_003 each join two questions in one yes. What it costs a customer to leave is asked on the relationship (OBS_OFFTAKER_005); for a supply, lease, concession or licence contract it is asked nowhere.

**History.** OBS_CONT_005 replaced a check on expiry within twelve months in version 4.0.1, and since 4.2.0 it waits for OBS_CONT_001 (CHANGES.md, versions 4.0.1 and 4.2.0). The rebuild gave the topic its statement type and basis, corrected the note of OBS_CONT_005, added OBS_CONT_009 for the tail, gave the tests their meaning of unknown and the reading by counsel, and said in OBS_CONT_MIT_001 what keeps the contract alive on enforcement (CHANGES.md, version 5.0.0).

**Open points.**

- OBS_CONT_006, OBS_CONT_003 and OBS_CONT_007 were proposed as risk signals. Not built: no test of this topic that a lender can answer would settle what they show, so they stay tests.
- OBS_CONT_006 and OBS_CONT_003 each ask two things. Not split: a split changes what earlier answers mean, and both halves go against the same assumption.
- To confirm: that a right of the other side to end the contract or change its price or volume at will (OBS_CONT_006), a right to end it on a change of ownership or enforcement (OBS_CONT_003), or a forum whose decision cannot be enforced (OBS_CONT_007) should each contradict the statement rather than only risk signal an exposure.
- To confirm: whether a contract that ends before the loan should give the topic an adverse finding where the projections already use market terms after it.
- To confirm: the tail in OBS_CONT_009 has no threshold. Whether a tail of less than about a year or two should go against the statement is for someone who does credit work.

**Sources.**

- Paper, sections 4, 5 and 6, and Annex A.1.
- FRAMEWORK.md, section 6.
- CHANGES.md, versions 4.0.1, 4.2.0, 4.5.0 and 5.0.0.
