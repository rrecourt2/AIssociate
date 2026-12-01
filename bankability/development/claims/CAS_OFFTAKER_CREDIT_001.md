---
title: Key customer
about: CAS_OFFTAKER_CREDIT_001
---

# Key customer

## What it is

The lender relies on a large customer buying and paying until the loan is repaid, or on the seller finding other buyers if it stops. A weak or late-paying customer whose volume could not be placed elsewhere soon shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The customer will keep buying and paying until the loan is repaid, or the seller can sell the same volume to others.
- **Pillar:** Links. **Asked of:** sells_to. **Ideally by:** Due diligence.
- **Checks:** 3 questions, 5 tests, 1 mitigant. With a condition of their own: 7 of 9.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_OFFTAKER_001 | question | yes/no |  | Does this customer bring in about a tenth or more of the seller's revenue, now or in the projections, or do ... |
| OBS_OFFTAKER_002 | question | number |  | What share of the seller's revenue comes from this customer? |
| OBS_OFFTAKER_006 | question | yes/no | OBS_OFFTAKER_001 is yes | Does the customer buy under a signed contract that fixes a volume or a price for more than a year ahead? |
| OBS_OFFTAKER_009 | test | choice | OBS_OFFTAKER_001 is yes | What is the customer's credit standing? |
| OBS_OFFTAKER_004 | test | yes/no | OBS_OFFTAKER_001 is yes | Over the last twelve months, has the customer paid the seller within the agreed payment term or, where it has ... |
| OBS_OFFTAKER_007 | test | yes/no | OBS_OFFTAKER_001 is yes | If this customer stopped buying, could the seller sell the same volume to other buyers within about six ... |
| OBS_OFFTAKER_010 | test | yes/no | OBS_OFFTAKER_001 is yes | In the last three years, has the customer cut the price it pays, lengthened its payment term, charged the ... |
| OBS_OFFTAKER_005 | test | yes/no | OBS_OFFTAKER_006 is yes | If the customer ends the contract early, takes less than the agreed volume or pays late, does the contract ... |
| OBS_OFFTAKER_MIT_001 | mitigant | yes/no | OBS_OFFTAKER_009 or OBS_OFFTAKER_004 goes against its assumption | Are the customer's payments backed by something other than its own promise: a letter of credit or a bank ... |
<!-- build:end -->

## What we know

**How it is tested today.** The claim is asked of each `sells_to` link, and matters more for contracted cash flow or a project. OBS_OFFTAKER_001 opens it: about a tenth of revenue, or a contract the projections rest on. Every other check but OBS_OFFTAKER_002 waits for its yes. A yes to OBS_OFFTAKER_006, a contract of more than a year, calls for a contract, leads to [the contract review](../claims/CAS_CONTRACT_REVIEW_001.md) and opens OBS_OFFTAKER_005 on what the customer pays if it walks away. Four tests go to the customer: standing (OBS_OFFTAKER_009), payment (OBS_OFFTAKER_004), replacement (OBS_OFFTAKER_007) and imposed terms (OBS_OFFTAKER_010). OBS_OFFTAKER_MIT_001 follows a weak standing or late payment only.

**In the paper's terms.** Our reading: a [robustness claim](../concepts/claim.md), observed and modelled: the seller still repays the lender after losing this customer. OBS_OFFTAKER_001, OBS_OFFTAKER_002 and OBS_OFFTAKER_006 are [discovery](../concepts/discovery.md). The claim has two halves joined by "or" and fails only when both do. OBS_OFFTAKER_009, OBS_OFFTAKER_004 and OBS_OFFTAKER_010 speak to the first half, and are [risk signals](../concepts/risk-signal.md). OBS_OFFTAKER_007 is the [claim test](../concepts/claim-test.md) once the first half is in doubt. OBS_OFFTAKER_005 and OBS_OFFTAKER_MIT_001 are [mitigant](../concepts/mitigant.md) tests. Today any adverse test marks the claim challenged, even where the volume can be replaced.

**What its tests can and cannot establish.** A yes to OBS_OFFTAKER_007 is a judgement on a market months ahead, hiding price and time. Whether debt service survives the gap is tested for the largest customer only, by OBS_REV_008 on [revenue](../claims/CAS_REVENUE_001.md). Twelve months of payment say little about the years to maturity. No check asks whether the customer would be hit by the seller's own shock (paper, section 4).

**History.** OBS_OFFTAKER_009 replaced a check that passed a single-B customer because its standing was known, and OBS_OFFTAKER_010 was added for a large customer that squeezes the seller without a contract (CHANGES.md, version 4.0.1). OBS_OFFTAKER_004 waits for OBS_OFFTAKER_001 since a trial found it open without its opening question (CHANGES.md, version 4.2.0).

## Assumptions and open points

- Proposal: mark the claim challenged only when OBS_OFFTAKER_007 goes against it.
- The note of OBS_OFFTAKER_004 says it does not hang on OBS_OFFTAKER_001, but its condition waits for a yes there. One is out of date.
- "unknown" in OBS_OFFTAKER_009 goes against the claim, where the paper leaves what is not known open (paper, section 6).
- Proposal: a risk signal on whether the customer and the seller depend on the same driver.

## Sources

- Paper, sections 4, 5 and 6.
- CHANGES.md, versions 4.0.1 and 4.2.0.

