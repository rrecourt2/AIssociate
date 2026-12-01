---
title: Revenue and customers
about: CAS_REVENUE_001
---

# Revenue and customers

## What it is

The lender relies on no one customer, contract or product carrying so much of the party's business that losing it, or not being paid by it, would stop debt service. A party that cannot service its debt for a year without its largest customer shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** No single customer, contract or product, if lost or left unpaid, would stop the party from servicing its debt.
- **Pillar:** Business. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Checks:** 4 questions, 5 tests, 1 mitigant. With a condition of their own: 7 of 10.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_REV_001 | question | yes/no |  | Does the party earn revenue from sales today? |
| OBS_BUYER_CONC_001 | question | yes/no |  | Does any single customer bring in about a tenth or more of the party's revenue, or would it under contracts ... |
| OBS_REV_008 | test | yes/no |  | If the largest customer stopped buying and its volume were not replaced for twelve months, would the party's ... |
| OBS_REV_003 | test | yes/no | OBS_REV_001 is yes | Do the three largest customers together bring in more than half of the party's revenue? |
| OBS_REV_007 | test | yes/no | OBS_REV_001 is yes | Does one product, or one market (a country or a kind of customer), bring in more than half of the party's ... |
| OBS_REV_004 | test | number | OBS_REV_001 is yes | By what percentage a year did the party's revenue change, on average, over the last three full financial ... |
| OBS_REV_005 | question | yes/no | OBS_REV_001 is yes | Is revenue in the party's strongest quarter of the year regularly at least one and a half times revenue in ... |
| OBS_REC_GOV_001 | test | number | OBS_REV_001 is yes | What share of the party's receivables is owed by government bodies (unpaid sales to the state, subsidies, tax ... |
| OBS_PREPAY_001 | question | number | OBS_REV_001 is yes | What share of a year's revenue has the party collected from customers before delivery (advances received, ... |
| OBS_REC_SECURITY_001 | mitigant | number | OBS_REV_008 or OBS_REV_003 goes against its assumption | What share of the party's trade receivables is backed by a letter of credit, a bank guarantee, credit ... |
<!-- build:end -->

## What we know

**How it is tested today.** OBS_REV_001 asks whether the party sells today. A no leads to [CAS_FEASIBILITY_001](CAS_FEASIBILITY_001.md). Most checks wait for a yes. Asked either way, OBS_BUYER_CONC_001 finds a customer of about a tenth and calls for a `sells_to` link and leads to [CAS_OFFTAKER_CREDIT_001](CAS_OFFTAKER_CREDIT_001.md). OBS_REV_008 is asked either way too: it takes out the largest customer for twelve months and asks whether cash flow still covers debt service in the first full repayment year. A no to OBS_REV_008 or a yes to OBS_REV_003 opens one mitigant, OBS_REC_SECURITY_001, on backed receivables.

**In the paper's terms.** Our reading: a [robustness claim](../concepts/claim.md), modelled, as in the paper's Example A. The shock is the loss of one customer, contract or product, or its failure to pay. The lender's repayment is at stake. OBS_REV_001, OBS_BUYER_CONC_001, OBS_REV_005 and OBS_PREPAY_001 are [discovery](../concepts/discovery.md). OBS_REV_008 is the [claim test](../concepts/claim-test.md). OBS_REV_003, OBS_REV_007, OBS_REV_004 and OBS_REC_GOV_001 are [risk signals](../concepts/risk-signal.md): concentration, a falling trend and slow state debtors leave the claim open. Today each marks it challenged. OBS_REC_SECURITY_001 is a [mitigant](../concepts/mitigant.md) test, a transfer.

**What its tests can and cannot establish.** The claim speaks of a set: every customer, contract and product. OBS_REV_008 tests one member, the largest, which need not be the worst case. Example A tests each customer, largest exposures first. Nothing tests the loss of a product or a contract. The claim names a customer left unpaid, yet OBS_REV_008 does not count invoices already owed. Its yes/no hides the lowest cash balance. OBS_REC_SECURITY_001 protects what is owed, not lost sales.

**History.** OBS_BUYER_CONC_001 was a test that challenged almost every sound deal, and became a question. OBS_REV_008 tests instead whether the party could lose its largest customer for a year (CHANGES.md, version 4.0.1). An answer to OBS_REV_008 against the claim on today's debt is recorded at once (CHANGES.md, version 4.1.0).

## Assumptions and open points

- Proposal: run OBS_REV_008 for each customer of about a tenth or more, as in Example A.
- Proposal: count the customer's unpaid invoices as lost in OBS_REV_008, as in Example A.
- Proposal: a mitigant test for lost volume, such as funding drawable when needed (paper, Example A).
- By its note, a party that sells all its output to one buyer fails OBS_REV_008, however sound the buyer.
- To confirm: twelve months without replacement as the shock, a severity the paper leaves to the institution (paper, Annex A.1).

## Sources

- Paper, section 5 (claim types), section 6 ("What a test can establish", Example A), Annex A.1 (rule 3).
- CHANGES.md, versions 4.0.1 and 4.1.0.

