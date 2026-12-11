---
title: Material contract
about: CAS_CONTRACT_REVIEW_001
---

# Material contract

<!-- build:begin description -->
Many businesses and most projects live on a few contracts. What such a contract gives and asks, whether it outlasts the loan and whether the model assumes more than it gives come first. The topic asks whether the counterparty can end or change it at will, or when ownership changes or the lender enforces, whether a ruling could reach the counterparty's assets, and whether the lender could step in.
<!-- build:end -->

## Reading the contract against the model

A contract matters to a loan when the business could not service its debt without it: a sales contract that brings in most of the revenue, or a supply, lease, concession or licence that the business cannot run without. For such a contract the first task is plain comparison. Does the financial model take from it the volume, the price, the indexation, the start date and the ramp-up that the contract actually gives, or something more generous? And does the contract last as long as the loan? An option to extend helps only if the business, not the other side, can exercise it. The gap between the final repayment and the end of the contract, the tail, matters even when it is positive: a contract that ends a few months after the loan leaves no room to reschedule if repayment falls behind.

Take a grain terminal that handles a trader's exports under a ten-year throughput contract signed two years ago, and asks for a seven-year loan. The contract ends a year after the final repayment, so the tail is twelve months. The model assumes 1.2 million tonnes a year. The contract guarantees a minimum of 900,000 tonnes and pays for the rest only as used. Neither point is fatal, and both change the case: the base case should rest on the minimum, with the rest as upside, and the term or the repayment profile may need to leave more room before the contract ends.

## Rights that let the other side walk away

A contract can look long and still hold only as long as the other side wishes. The clauses to find are a right to end for convenience or on notice, price reviews and benchmarking, most-favoured-customer terms, flexibility on volume, and wide definitions of force majeure or change in law. They often sit in schedules, amendments and side letters rather than in the main text, so a clean reading needs the whole document.

A second group of clauses bites at the worst moment. Many contracts let the other side end or renegotiate if the ownership of the business changes, and a ban on assignment without consent has the same effect when a lender sells the business on enforcement. The contract may then end exactly when the lender needs it. The usual answer is a direct agreement with the other side, giving the lender notice of any default, time to cure it and the right to step in or bring in a new operator. An assignment of the contract as security, on its own, passes the business's rights with the other side's right to end still attached.

Last comes enforceability. A contract governed by a sound law, with disputes going to a court or tribunal whose decision can be enforced where the other side has its assets, is worth what it says. Against a state body, a waiver of immunity is part of that. Whether a clause has the effect it seems to have, and whether a decision could be enforced, are questions for counsel.

What a reading of the contract cannot show is whether the other side will perform. A customer's ability to pay, or a supplier's to deliver, is a question about that party.

## How the framework examines it

The condition is that the contract gives what the projections assume and stays in force until the loan is repaid. A first question, whether the business could service the loan without this contract, opens everything else, so 8 of the 9 checks are conditional. Five tests can each contradict the condition on their own: the term against the loan, the model against the contract, the other side's rights to end or change it, its rights on a change of ownership or enforcement, and the law and forum. Three of them rest on counsel's judgment. A question records the tail in months. One mitigation check, on keeping the contract alive on enforcement, follows only the test on change of ownership.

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

Whether the customer under a sales contract can pay, and can be replaced, is asked under [Key customer](CAS_OFFTAKER_CREDIT_001.md), and whether a supplier can deliver under [Key supplier](CAS_SUPPLIER_LINK_001.md). A contract that ends before the loan sends the years after it to [Projections and downside](CAS_PROJECTIONS_001.md), to be projected at market terms. A change of ownership that the lender does not lead is left to the limits on a change of control under [Covenants](CAS_COVENANT_DESIGN_001.md).

## Limits and open questions

- **The tests read what the contract says**, not whether the other side will perform.
- **A full reading is needed for a favourable answer.** That the other side cannot end or change the contract counts only where the whole contract, signed or in its latest draft, with its schedules, amendments and side letters, was read.
- **Only contracts that are recorded are examined.** Finding every contract the business cannot do without needs a reconciliation to an independent list where one exists.
- **The tail has no threshold.** Whether a tail of less than about a year or two should count against the condition is undecided, as is whether a contract that ends before the loan should count against it where the projections already use market terms after it.
- **What it costs to leave** is asked for a customer, under the key customer. For a supply, lease, concession or licence contract it is asked nowhere.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** It is asked of each `contract` entity. OBS_CONT_001, due at screening, opens it and leads to CAS_OFFTAKER_CREDIT_001 and CAS_SUPPLIER_LINK_001; a no makes every other check not applicable (CHANGES.md, version 4.2.0). OBS_CONT_009 records the margin of OBS_CONT_005 (paper, Annex A.1, rule 6). An earlier reading of this page took OBS_CONT_006, OBS_CONT_003 and OBS_CONT_007 for [risk signals](../reference/risk-signal.md). They stay [tests](../reference/test.md): each finds a right that the party lacks (to hold the other side to the term, to keep the contract through enforcement, to enforce a decision), and no test that a lender can answer would show that exposure harmless. OBS_CONT_006 and OBS_CONT_003 each join two questions in one yes. OBS_CONT_MIT_001 is a [mitigation check](../reference/mitigation-measure.md) of OBS_CONT_003 and a remedy for the lender's enforcement only: an assignment alone leaves the other side's right to end in place, and a change of ownership the lender does not lead is left to OBS_COV_010. What it costs a customer to leave is OBS_OFFTAKER_005. [Test coverage](../reference/test-coverage.md) of the contracts the party cannot do without rests on the reconciliation of Annex A.1, rule 2.

**History.** OBS_CONT_005 replaced a check on expiry within twelve months in version 4.0.1, and since 4.2.0 it waits for OBS_CONT_001 (CHANGES.md, versions 4.0.1 and 4.2.0). Version 5.0.0 gave the topic its statement type and basis, corrected the note of OBS_CONT_005, added OBS_CONT_009 for the tail, gave the tests their meaning of unknown and the reading by counsel, and said in OBS_CONT_MIT_001 what keeps the contract alive on enforcement (CHANGES.md, version 5.0.0).

**Open points.**

- OBS_CONT_006, OBS_CONT_003 and OBS_CONT_007 were proposed as risk signals. Not built: no test of this topic that a lender can answer would settle what they show, so they stay tests.
- OBS_CONT_006 and OBS_CONT_003 each ask two things. Not split: a split changes what earlier answers mean, and both halves go against the same condition.
- To confirm: that a right of the other side to end the contract or change its price or volume at will (OBS_CONT_006), a right to end it on a change of ownership or enforcement (OBS_CONT_003), or a forum whose decision cannot be enforced (OBS_CONT_007) should each contradict the condition rather than only signal an exposure.
- To confirm: whether a contract that ends before the loan should give the topic an adverse finding where the projections already use market terms after it.
- To confirm: the tail in OBS_CONT_009 has no threshold. Whether a tail of less than about a year or two should go against the condition is for someone who does credit work.
- To confirm: the question of OBS_CONT_MIT_001 lets an assignment of the party's rights answer yes, while its note says that an assignment alone leaves the other side's right to end the contract in place, and that only a direct agreement, or a consent that waives that right, keeps the contract in force. Whether an assignment alone should count is for someone who does legal work.

**Sources.** Methodology paper, sections 4, 5 and 6, and Annex A.1. FRAMEWORK.md, section 6. CHANGES.md, versions 4.0.1, 4.2.0, 4.5.0 and 5.0.0.
