---
title: Key customer
about: CAS_OFFTAKER_CREDIT_001
---

# Key customer

<!-- build:begin description -->
A large customer can anchor a business for as long as it keeps buying and paying. The topic weighs how much revenue depends on it, its credit standing and payment record, and any pressure it has put on prices or terms. It asks how quickly the volume could be sold elsewhere and what stands behind the customer's payments. The contract itself is read under Material contract.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Assumption:** The customer will keep buying and paying until the loan is repaid, or the seller can sell the same volume to others.
- **Assessment area:** Relationships. **Asked of:** sells_to. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, observed.
- **Matters more when:**
  - OBS_CASHFLOW_BASIS_001 is `contracted`. The primary source of repayment rests on what this customer has signed.
  - OBS_SECTOR_001 is `project`. A project usually sells to one customer or to a few.
- **Looked at again when a new source arrives:**
  - Offtake agreement. A new draft or an amendment can change the price, the volume, the term or the right to end the contract.
  - Credit rating report. A change in the customer's rating changes what its promise to pay is worth.
- **Leads to:**
  - [Material contract](CAS_CONTRACT_REVIEW_001.md), when OBS_OFFTAKER_006 is yes. The contract is reviewed as an entity of its own.
- **Checks:** 3 questions, 3 risk signals, 2 tests, 1 mitigation check. Conditional: 7 of 9.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_OFFTAKER_001 | question | yes/no |  | Does this customer bring in about a tenth or more of the seller's revenue, now or in the projections, or do ... |
| OBS_OFFTAKER_002 | question | number |  | What share of the seller's revenue comes from this customer? |
| OBS_OFFTAKER_006 | question | yes/no | OBS_OFFTAKER_001 is yes | Does the customer buy under a signed contract that fixes a volume or a price for more than a year ahead? |
| OBS_OFFTAKER_009 | risk signal | choice | OBS_OFFTAKER_001 is yes | What is the customer's credit standing? |
| OBS_OFFTAKER_004 | test | yes/no | OBS_OFFTAKER_001 is yes | Over the last twelve months, has the customer paid the seller within the agreed payment term or, where it has ... |
| OBS_OFFTAKER_007 | test | yes/no | OBS_OFFTAKER_006 is no; or OBS_OFFTAKER_009 or OBS_OFFTAKER_004 or OBS_OFFTAKER_010 or OBS_OFFTAKER_005 goes against its assumption | If this customer stopped buying, could the seller sell the same volume to other buyers within about six ... |
| OBS_OFFTAKER_010 | risk signal | yes/no | OBS_OFFTAKER_001 is yes | In the last three years, has the customer cut the price it pays, lengthened its payment term, charged the ... |
| OBS_OFFTAKER_005 | risk signal | yes/no | OBS_OFFTAKER_006 is yes | If the customer ends the contract early, takes less than the agreed volume or pays late, does the contract ... |
| OBS_OFFTAKER_MIT_001 | mitigation check | yes/no | OBS_OFFTAKER_009 or OBS_OFFTAKER_004 goes against its assumption | Are the customer's payments backed by something other than its own promise: a letter of credit or a bank ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** The topic is asked of each `sells_to` relationship, and matters more for contracted cash flow or a project. OBS_OFFTAKER_001 opens it: about a tenth of revenue, or a contract the projections rest on. OBS_OFFTAKER_002 records the share and does not wait. A yes to OBS_OFFTAKER_001 opens OBS_OFFTAKER_006, OBS_OFFTAKER_009, OBS_OFFTAKER_004 and OBS_OFFTAKER_010. A yes to OBS_OFFTAKER_006, a contract of more than a year, calls for a contract, leads to [the contract review](CAS_CONTRACT_REVIEW_001.md) and opens OBS_OFFTAKER_005 on what the customer pays if it walks away. OBS_OFFTAKER_007, whether the volume could be sold to others, opens when no such contract holds the customer, or when OBS_OFFTAKER_009, OBS_OFFTAKER_004, OBS_OFFTAKER_010 or OBS_OFFTAKER_005 goes the wrong way. OBS_OFFTAKER_MIT_001 follows a weak standing (OBS_OFFTAKER_009) or late payment (OBS_OFFTAKER_004) only.

**In the paper's terms.** A [resilience assumption](../reference/testable-statement.md) about the customer and the market for its volume until the loan is repaid, observed: its tests rest on records of payment and on a judgment of the market, not on a model. The lender's repayment is at stake. The statement has two halves joined by "or" and fails only when both do. OBS_OFFTAKER_001, OBS_OFFTAKER_002 and OBS_OFFTAKER_006 are [discovery](../reference/discovery.md). OBS_OFFTAKER_009 (a weak or unknown standing), OBS_OFFTAKER_010 (the customer using its weight) and OBS_OFFTAKER_005 (a contract that costs the customer nothing to leave) are [risk signals](../reference/risk-signal.md): each shows doubt on the first half and leaves the statement standing. Each opens OBS_OFFTAKER_007, the [test](../reference/test.md) of the second half, which is asked once the first half is in doubt, so a no then leaves the lender with neither. OBS_OFFTAKER_004 stays a test because the example deal and the tests rest on its type; late payment does not by itself make the statement false, so by the paper it would be a risk signal like OBS_OFFTAKER_009. The page read OBS_OFFTAKER_007 as a risk signal; it stays a test, because the first half is a forecast that no further test can confirm. OBS_OFFTAKER_005 was read as a mitigation check; a termination payment from a customer that cannot pay limits nothing (paper, section 4), and asked whenever there is a contract its no is an exposure. OBS_OFFTAKER_MIT_001 is the [mitigation check](../reference/mitigation-measure.md): a letter of credit, a guarantee or credit insurance is a transfer to a bank or an insurer.

**What its tests can and cannot establish.** A yes to OBS_OFFTAKER_007 makes the statement hold through its second half, on a judgment of a market months ahead. It is not asked of a customer that is strong, pays on time and is held by a contract that makes it pay to leave. Whether debt service survives the gap is tested under [revenue](CAS_REVENUE_001.md); invoices the customer leaves unpaid are not counted here. Twelve months of payment say little about the years to maturity. Whether the contract runs until the loan is repaid is asked in the contract review, and a contract that ends first does not open OBS_OFFTAKER_007. Nor does a termination payment too small to cover the debt: OBS_OFFTAKER_005 asks only whether there is one. Whether the customer would be hit by the seller's own shock is not tested: OBS_OFFTAKER_007 asks only whether other buyers would take the volume under a shock to the whole market (paper, section 4).

**History.** OBS_OFFTAKER_009 replaced a check that passed a single-B customer, and OBS_OFFTAKER_010 is new (CHANGES.md, version 4.0.1). OBS_OFFTAKER_004 has waited for OBS_OFFTAKER_001 since version 4.2.0 (CHANGES.md). The statement became a resilience assumption, observed; OBS_OFFTAKER_009, OBS_OFFTAKER_010 and OBS_OFFTAKER_005 became risk signals that open OBS_OFFTAKER_007, which is no longer asked of every key customer (CHANGES.md, version 5.0.0).

**Open points.**

- Not built: a risk signal on whether the customer and the seller depend on the same risk driver. Whether the customer could still pay under the seller's shock needs the customer's own cash flow under it, which a lender seldom has, and whether such an exposure is a risk signal or a joint test is an open question for the paper. OBS_OFFTAKER_007 now asks whether other buyers would take the volume under a shock to the whole market.
- Not built: OBS_OFFTAKER_004 as a risk signal. Its type is fixed by the example deal and the tests; the owner decides.
- No check tests the bank or insurer behind a letter of credit or credit insurance that OBS_OFFTAKER_MIT_001 finds.
- To confirm: that a weak, single-B or unknown standing (OBS_OFFTAKER_009), a customer using its weight (OBS_OFFTAKER_010) and a contract without a termination or take-or-pay payment (OBS_OFFTAKER_005) should be risk signals, so that the topic has an adverse finding only once OBS_OFFTAKER_007 also fails. Version 4.0.1 made a single-B customer go against the statement; an unknown standing now opens OBS_OFFTAKER_007 instead.
- To confirm: that OBS_OFFTAKER_007 need not be asked of a strong, punctual customer held by a contract that makes it pay to leave, even where the contract ends before the loan is repaid or the payment would not cover the debt.
- To confirm: the guides in OBS_OFFTAKER_007, six months and a tenth of the price.

**Sources.**

- Paper, sections 4, 5 and 6.
- CHANGES.md, versions 4.0.1, 4.2.0 and 5.0.0.

