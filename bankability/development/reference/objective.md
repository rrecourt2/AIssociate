---
title: Objective
about: reference
---

# Objective

The objective of a testable statement is the aim or the obligation the statement is about, and whose it is. A lender's repayment is one, and the safety of workers at a site is another.

[Beyond repayment](../explanations/beyond-repayment.md) explains how objectives other than repayment enter an assessment.

## Rules

- **In the methodology paper.** Development, environmental and social objectives matter in their own right, beside repayment, return and recovery (paper, section 3). An exposure matters because it can affect an objective or an obligation. A borrower can repay on time while it breaches safety obligations, and a profitable company can still give a poor equity return when the exit is low or late (paper, section 4). A testable statement names whose objective it concerns (paper, section 5; Annex A.1 rule 1). An index of objectives maps statements to repayment, recovery, equity return and exit, development outcomes, and obligations to people and the environment (paper, Annex A.4). The paper calls a testable statement a claim.
- **Repayment first.** The framework starts from repayment: the primary and the secondary source of repayment (`FRAMEWORK.md`, section 1).
- **The lender's side.** Every testable statement says what the lender depends on, so an adverse finding is always bad news for the lender (`FRAMEWORK.md`, section 6).
- **Not a field.** The objective is not a field.
- **Topics of the `es_impact` area** are written from the lender's side too:
  - CAS_SOCIAL_001 asks whether a strike, protest or sanction could stop operations or discredit the lenders.
  - CAS_ENVIRONMENTAL_001 asks whether harm could close a site, cost more than the party has set aside, or come back on the lender.
  - CAS_IMPACT_001 is about the lender's own aims: additionality, a measurable impact and its climate commitment.
  - CAS_OUTCOME_TARGET_001, the one topic with the statement type `outcome_target`, asks whether each development outcome agreed for the loan reaches its target (CHANGES.md, version 5.0.0).

## Where it is implemented

- Repayment carries assessment topics such as CAS_DEBT_SERVICE_001 and CAS_REPAYMENT_THESIS_001, and recovery CAS_SECURITY_PACKAGE_001 and CAS_SECURITY_ASSET_001. No topic is about equity return or exit, which the paper names.
- `aissociate/framework.json`: the assessment topics of the `es_impact` area.

## Open points

- A reading: the condition of CAS_SOCIAL_001 is that workers are employed lawfully and safely, and its reason is that a strike, protest or sanction could stop operations or discredit the lenders. The paper treats worker safety as mattering whatever its effect on returns (paper, section 6, worked example B).
- `bankability/indexes/` holds the data room and, since version 5.1.0, the memo, and no index of objectives. See [Index and mapping](index-and-mapping.md).
- Proposal: tag the six topics of the `es_impact` area with their objective, and see on Cedar Foods whether the AI assistant reads an adverse finding on them differently.

## Sources

- Paper, sections 3, 4 and 5, and Annexes A.1 and A.4.
- `bankability/FRAMEWORK.md`, sections 1 and 6.
- `aissociate/framework.json`, the assessment topics of the `es_impact` area.
- `bankability/indexes/`.
