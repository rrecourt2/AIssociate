---
title: Material contract
about: CAS_CONTRACT_REVIEW_001
---

# Material contract

## What it is

The lender relies on a contract that the business cannot do without giving the party what the projections count on, for as long as the loan runs. A contract that ends before the loan is repaid, or a model that takes more volume, price or term from it than it gives, shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The contract gives the party that the lender counts on what the projections assume, and it stays in force until the loan is repaid.
- **Pillar:** Links. **Asked of:** contract. **Ideally by:** Due diligence.
- **Checks:** 2 questions, 5 tests, 1 mitigant. With a condition of their own: 7 of 8.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_CONT_001 | question | yes/no |  | Would the party be unable to service the loan if this contract ended or was not performed? |
| OBS_CONT_002 | question | text | OBS_CONT_001 is yes | What does the contract give the party and what does it ask of it: who the parties are, the term, the volume, ... |
| OBS_CONT_005 | test | yes/no | OBS_CONT_001 is yes | Does the contract end, or come up for renewal, before the final repayment date of the loan? |
| OBS_CONT_008 | test | yes/no | OBS_CONT_001 is yes | Do the volume, the price and the term that the financial model takes from this contract match the signed ... |
| OBS_CONT_006 | test | yes/no | OBS_CONT_001 is yes | Can the other side end the contract without a breach by the party, or change the price or the volume without ... |
| OBS_CONT_003 | test | yes/no | OBS_CONT_001 is yes | Can the other side end or change the contract if the ownership of the party changes, or if the lender ... |
| OBS_CONT_007 | test | yes/no | OBS_CONT_001 is yes | Does the contract name a governing law, and a court or arbitral tribunal, whose decision could be enforced ... |
| OBS_CONT_MIT_001 | mitigant | yes/no | OBS_CONT_003 goes against its assumption | Can the lender keep the contract alive when it enforces: are the party's rights under the contract assigned ... |
<!-- build:end -->

## What we know

**How it is tested today.** The claim is asked of each contract in the structure. OBS_CONT_001, due at screening, opens it: would the party fail to service the loan without this contract? A yes leads to CAS_OFFTAKER_CREDIT_001 and CAS_SUPPLIER_LINK_001. Every other check waits for that yes, and a no makes them not relevant. OBS_CONT_002 describes the terms. The tests ask about the term (OBS_CONT_005, which leads to CAS_PROJECTIONS_001), the model against the contract (OBS_CONT_008), the other side's rights to end or reprice (OBS_CONT_006), change of owner and enforcement (OBS_CONT_003), and law and forum (OBS_CONT_007). Only a yes to OBS_CONT_003 opens a mitigant, OBS_CONT_MIT_001.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed. The lender's first way out is at stake. OBS_CONT_001 and OBS_CONT_002 are [discovery](../concepts/discovery.md). OBS_CONT_005 and OBS_CONT_008 are [claim tests](../concepts/claim-test.md) of the two halves of the claim. OBS_CONT_006, OBS_CONT_003 and OBS_CONT_007 are [risk signals](../concepts/risk-signal.md): a right the other side has not used leaves the contract in force. Today each marks the claim challenged. OBS_CONT_MIT_001 is a [mitigant](../concepts/mitigant.md) test.

**What its tests can and cannot establish.** A yes to OBS_CONT_008 shows that the model takes no more than the contract gives, not that the other side will perform (paper, section 4). The claim speaks of each contract the party cannot do without, and only a recorded contract is asked. Full [coverage](../concepts/coverage.md) needs those contracts reconciled to an independent list where one exists (paper, Annex A.1 rule 2). OBS_CONT_006 and OBS_CONT_003 each join two questions in one yes.

**History.** OBS_CONT_005 replaced a check on expiry within twelve months in version 4.0.1, and since 4.2.0 it waits for OBS_CONT_001. In version 3.0.1 OBS_CONT_003 lost its `disproved_by`, because its answer only cast doubt or it asked two things; today it has one again (CHANGES.md, versions 3.0.1, 4.0.1 and 4.2.0).

## Assumptions and open points

- The note of OBS_CONT_005 says it does not hang on OBS_CONT_001, but since 4.2.0 it does, so a no to OBS_CONT_001 closes the review on one answer (FRAMEWORK.md, section 6). Proposal: drop that condition, or correct the note.
- Proposal: treat OBS_CONT_006, OBS_CONT_003 and OBS_CONT_007 as risk signals that open a test.
- To confirm: whether a contract that ends before the loan should challenge the claim where the projections already use market terms after it.

## Sources

- Paper, sections 4, 5 and 6, and Annex A.1.
- FRAMEWORK.md, section 6.
- CHANGES.md, versions 3.0.1, 4.0.1 and 4.2.0.
