---
title: Key customer
about: CAS_OFFTAKER_CREDIT_001
---

# Key customer

<!-- build:begin description -->
A large customer can anchor a business for as long as it keeps buying and paying. The topic weighs how much revenue depends on it, its credit standing and payment record, and any pressure it has put on prices or terms. It asks how quickly the volume could be sold elsewhere and what stands behind the customer's payments. The contract itself is read under Material contract.
<!-- build:end -->

## What holds a customer, and what replaces it

A customer that takes a large share of sales is held to the business by one of two things: a contract or its own interest. A long contract that fixes a volume or a price, and makes the customer pay if it leaves early, takes less or pays late, holds it for the term. A customer that buys order by order stays only as long as the product, the price and the service suit it. Either way, the question beneath is what happens to the debt service if the customer goes. Where the volume can be sold to other buyers within a season and at much the same price, losing it is a setback. Where there is only one possible buyer, a single power utility or the only processor within reach, it is the end of the revenue.

A contract is worth what the customer can pay. A credit rating in the single-B range or below means the agency itself sees a real chance of default within the life of a typical loan, and contracted revenue from such a buyer is little more certain than revenue without a contract. A state utility or state buyer may be much weaker than its state unless the state guarantees its payments. A good rating, for its part, does not show that the customer pays on time: that is read in the seller's ageing list of receivables and its bank statements.

## How a large customer uses its weight

Without a long contract, a dominant customer has other ways to take value from its supplier: cutting the price, lengthening its payment term, charging rebates and listing fees that were not agreed, or dropping a product. None of it shows in a contract, and each move is small enough to accept on its own. Set side by side over three years, agreed prices and terms against what the customer actually paid and when, they show who sets the terms of the relationship. A supplier that could sell elsewhere at about the same price is far less exposed to such pressure than one that could not.

The Cedar Foods example shows both sides of the question. Bluegate Supermarkets took 31% of the dairy's revenue in 2025 and Lakeside Distributors 14%. Lakeside buys under a one-year contract, and three other distributors serve the same region, which suggests its volume could be placed with another. Bluegate is a different matter. The CFO reports that it pays within 45 days, but the receipts have not been examined, and nothing yet shows whether a contract holds it, what its standing is, or whether it has squeezed prices or terms. If no long contract holds it, nearly a third of revenue rests on whether other buyers could absorb its volume. Asking that early often teaches a good deal about the business: how far its brand reaches beyond one retailer, and whether the second line's extra output has a buyer at all.

Where a customer's standing or payment record is weak, the usual protections move the risk of non-payment rather than remove it. A letter of credit, a bank guarantee or credit insurance moves it to a bank or an insurer, whose own standing then matters. An assignment of receivables or a collection account controlled by the lender sends the money to the right place but does not make a customer pay that cannot. None of them keeps the customer buying.

## How the framework examines it

The assumption has two halves joined by "or": the customer keeps buying and paying until the loan is repaid, or the seller can sell the same volume to others. It fails only when both do. A first question, whether the customer brings about a tenth of revenue or carries the projections, opens most of the rest, so 7 of the 9 checks are conditional. Three risk signals (a weak or unknown standing, pressure on prices and terms, a contract that costs nothing to leave), the test of late payment, and the absence of a long contract each open the test of the second half, which is a judgment on the market. One mitigation check follows a weak standing or late payment.

<!-- build:begin glance -->
- **Assumption:** The customer will keep buying and paying until the loan is repaid, or the seller can sell the same volume to others.
- **Assessment area:** Relationships. **Asked of:** sells to. **Ideally by:** Due diligence.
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

A contract of more than a year is read in full under [Material contract](CAS_CONTRACT_REVIEW_001.md), including whether it runs until the loan is repaid and whether the lender can step into the seller's rights. Whether debt service survives the loss of a customer, and how concentrated revenue is as a whole, are tested under [Revenue and customers](CAS_REVENUE_001.md). Where a letter of credit or receivables are part of the security, they are weighed under [Security package](CAS_SECURITY_PACKAGE_001.md).

## Limits and open questions

- **The second half rests on a judgment.** Whether other buyers would take the volume is a view of a market months ahead, recorded with who made it. Six months and a tenth off the price are indicative.
- **A strong, punctual customer under contract is not asked about replacement**, even where the contract ends before the loan is repaid or what it pays on leaving would not cover the debt. Whether that should stand is undecided.
- **A shared shock is only partly covered.** The framework asks whether other buyers would take the volume under a shock to the whole market. It does not ask whether the customer itself would be hit by the shock that hits the seller, which needs the customer's own cash flow under it.
- **Twelve months of payment** say little about the years to maturity, and invoices the customer leaves unpaid are not counted under this topic.
- **The bank or insurer behind a letter of credit or credit insurance** is not examined by any check.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** OBS_OFFTAKER_002 records the share without waiting for OBS_OFFTAKER_001. A yes to OBS_OFFTAKER_006 calls for a contract entity and opens OBS_OFFTAKER_005. OBS_OFFTAKER_007 is the [test](../reference/test.md) of the second half, asked once the first is in doubt, so a no then leaves the lender with neither. OBS_OFFTAKER_009, OBS_OFFTAKER_010 and OBS_OFFTAKER_005 are [risk signals](../reference/risk-signal.md) that each leave the assumption standing. OBS_OFFTAKER_004 stays a test because the example deal and the tests rest on its type; by the paper it would be a risk signal like OBS_OFFTAKER_009. The page read OBS_OFFTAKER_007 as a risk signal; it stays a test, because the first half is a forecast that no further test can confirm. OBS_OFFTAKER_005 was read as a mitigation check, but a termination payment from a customer that cannot pay limits nothing (paper, section 4), and asked of every contract its no is an exposure. OBS_OFFTAKER_MIT_001 is a transfer to a bank or an insurer ([mitigation check](../reference/mitigation-measure.md)). A contract that ends before maturity does not open OBS_OFFTAKER_007, and OBS_OFFTAKER_005 asks only whether a payment exists, not whether it covers the debt.

**History.** OBS_OFFTAKER_009 replaced a check that passed a single-B customer, and OBS_OFFTAKER_010 is new (CHANGES.md, version 4.0.1). OBS_OFFTAKER_004 has waited for OBS_OFFTAKER_001 since version 4.2.0 (CHANGES.md). Version 5.0.0 made the topic a resilience assumption, observed; OBS_OFFTAKER_009, OBS_OFFTAKER_010 and OBS_OFFTAKER_005 became risk signals that open OBS_OFFTAKER_007, which is no longer asked of every key customer (CHANGES.md, version 5.0.0).

**Open points.**

- Not built: a risk signal on whether the customer and the seller depend on the same risk driver. Whether the customer could still pay under the seller's shock needs the customer's own cash flow under it, which a lender seldom has, and whether such an exposure is a risk signal or a joint test is an open question for the paper. OBS_OFFTAKER_007 now asks whether other buyers would take the volume under a shock to the whole market.
- Not built: OBS_OFFTAKER_004 as a risk signal. Its type is fixed by the example deal and the tests; the owner decides.
- No check tests the bank or insurer behind a letter of credit or credit insurance that OBS_OFFTAKER_MIT_001 finds.
- To confirm: that a weak, single-B or unknown standing (OBS_OFFTAKER_009), a customer using its weight (OBS_OFFTAKER_010) and a contract without a termination or take-or-pay payment (OBS_OFFTAKER_005) should be risk signals, so that the topic has an adverse finding only once OBS_OFFTAKER_007 also fails. Version 4.0.1 made a single-B customer go against the assumption; an unknown standing now opens OBS_OFFTAKER_007 instead.
- To confirm: that OBS_OFFTAKER_007 need not be asked of a strong, punctual customer held by a contract that makes it pay to leave, even where the contract ends before the loan is repaid or the payment would not cover the debt.
- To confirm: the guides in OBS_OFFTAKER_007, six months and a tenth of the price.

**Sources.** Methodology paper, sections 4, 5 and 6. CHANGES.md, versions 4.0.1, 4.2.0 and 5.0.0.
