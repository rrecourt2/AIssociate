---
title: Objective
about: concept
---

# Objective

## What it is

The objective of a claim is the aim or the obligation the claim is about, and whose it is. A lender's repayment is one, and the safety of workers at a site is another.

## What we know

**In the paper.** Development, environmental and social objectives matter in their own right, beside repayment, return and recovery (paper, section 3). An exposure matters because it can affect an objective or an obligation. A borrower can repay on time while it breaches safety obligations, and a profitable company can still give a poor equity return when the exit is low or late (paper, section 4). A claim names whose objective it concerns (paper, section 5; Annex A.1 rule 1). An index of objectives maps claims to repayment, recovery, equity return and exit, development outcomes, and obligations to people and the environment (paper, Annex A.4).

**In the list and the tool today.** The list starts from repayment: the first way out and the second (`FRAMEWORK.md`, section 1). Every claim says what the lender relies on, so a disproved claim is always bad news for the lender (`FRAMEWORK.md`, section 6). The objective is not a field. Repayment carries claims such as CAS_DEBT_SERVICE_001 and CAS_REPAYMENT_THESIS_001, and recovery CAS_SECURITY_PACKAGE_001 and CAS_SECURITY_ASSET_001. No claim is about equity return or exit, which the paper names. The claims of the `es_impact` pillar are written from the lender's side too. CAS_SOCIAL_001 asks whether a strike, protest or sanction could stop operations or discredit the lenders. CAS_ENVIRONMENTAL_001 asks whether harm could close a site, cost more than the party has set aside, or come back on the lender. CAS_IMPACT_001 is about the lender's own aims: additionality, a measurable impact and its climate commitment. CAS_OUTCOME_TARGET_001, the one claim of type `outcome`, asks whether each development outcome agreed for the loan reaches its target (CHANGES.md, version 5.0.0).

## Assumptions and open points

- A reading: CAS_SOCIAL_001 says that workers are employed lawfully and safely, and gives as the reason that a strike, protest or sanction could stop operations or discredit the lenders. The paper treats worker safety as mattering whatever its effect on returns (paper, section 6, worked example B).
- `bankability/indexes/` holds the data room and, since standard 5.1.0, the memo, and no index of objectives. See [Index and mapping](index-and-mapping.md).
- Proposal: tag the six `es_impact` claims with their objective, and see on Cedar Foods whether the AI assistant reads a challenge on them differently.

## Sources

- Paper, sections 3, 4 and 5, and Annexes A.1 and A.4.
- `bankability/FRAMEWORK.md`, sections 1 and 6.
- `aissociate/standard.json`, the claims of the `es_impact` pillar.
- `bankability/indexes/`.
