---
title: Environment
about: CAS_ENVIRONMENTAL_001
---

# Environment

## What it is

The lender relies on the party's environmental record and duties never turning into a closed site, an unfunded clean-up or a liability that reaches the lender. A breach of a permit, or a clean-up whose cost is not covered, shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** No environmental harm done by the party's operations, now or in the past, could close a site, cost more than the party has set aside, or come back on the lender.
- **Pillar:** Environmental, social and impact. **Asked of:** borrower, repayment_source, financed_project. **Ideally by:** Due diligence.
- **Checks:** 6 tests, 1 question, 2 mitigants. With a condition of their own: 2 of 9.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_ENV_001 | test | yes/no |  | Has every environmental impact assessment that the law or the lender's risk category requires, for the ... |
| OBS_ENV_003 | test | yes/no |  | Does the party hold, in force, every environmental permit that its sites need (for example for emissions to ... |
| OBS_ENV_006 | test | yes/no |  | In the last three years, has the party had a spill, a release or another environmental incident that had to ... |
| OBS_ENV_002 | test | yes/no |  | Is soil or groundwater known or suspected to be contaminated at any site that the party owns, leases or used ... |
| OBS_ENV_007 | test | yes/no |  | Has the party named a person who answers to senior management for environmental and social matters, and does ... |
| OBS_ENV_005 | test | yes/no |  | Has the exposure of the party's main sites to flood, drought, heat, storm and rising sea level over the life ... |
| OBS_ENV_004 | question | yes/no |  | Does the party measure its greenhouse gas emissions every year, at least those from its own operations and ... |
| OBS_ENV_008 | mitigant | yes/no | OBS_ENV_001 or OBS_ENV_003 or OBS_ENV_006 or OBS_ENV_002 or OBS_ENV_007 goes against its assumption | Has the party agreed with the lender a written action plan that deals with every environmental gap found, ... |
| OBS_ENV_009 | mitigant | yes/no | OBS_ENV_002 goes against its assumption | Has a specialist who is independent of the party estimated the cost of the clean-up or restoration, and is ... |
<!-- build:end -->

## What we know

**How it is tested today.** Six tests are asked at once: the impact assessment (OBS_ENV_001), permits and their limits (OBS_ENV_003), incidents and sanctions (OBS_ENV_006), contamination (OBS_ENV_002), the management system (OBS_ENV_007) and climate hazards (OBS_ENV_005). An adverse answer to any but OBS_ENV_005 asks OBS_ENV_008, an action plan agreed with the lender. Contamination also asks OBS_ENV_009, on its cost. A financed project is not asked OBS_ENV_004, OBS_ENV_006 or OBS_ENV_007.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed, for repayment and the lender's standing. OBS_ENV_004 is [discovery](../concepts/discovery.md). OBS_ENV_003 is the [claim test](../concepts/claim-test.md). The other five tests are [risk signals](../concepts/risk-signal.md): each adverse answer leaves the claim possibly true, yet today marks it challenged. OBS_ENV_008 tests a remedy and OBS_ENV_009 a buffer or a transfer ([mitigant](../concepts/mitigant.md)). OBS_ENV_009 is also the nearest the list comes to testing "cost more than the party has set aside".

**What its tests can and cannot establish.** The claim speaks of every site the party owns, leases or used, and every permit each needs. A yes to OBS_ENV_003 verifies that only against a full list of both ([coverage](../concepts/coverage.md); paper, Annex A.1, rule 2). A no to OBS_ENV_002 for an untested industrial site, or to OBS_ENV_006 without a recorded search, shows little (paper, section 6, "What a test can establish"). No check sets a cost against the money set aside.

**History.** Version 3 asked OBS_ENV_002, OBS_ENV_004 and OBS_ENV_005 only when an impact assessment existed (CHANGES.md, version 3.0.1). OBS_ENV_006 took over a dropped check on authorities, for its own authority (CHANGES.md, version 4.0.1). After the first trial three checks left the financed project, and OBS_ENV_004 asks for the loan's expected emissions (CHANGES.md, version 4.1.1).

## Assumptions and open points

- The claim weighs harm only by its cost to the party and the lender, not in its own right as the paper does (paper, section 3).
- Proposal: let only OBS_ENV_003 and an uncovered clean-up mark the claim challenged. The five risk signals call for the action plan.
- Proposal: a claim test of the clean-up estimate against what covers it, with the margin.
- A high hazard found under OBS_ENV_005 marks nothing. The check points to [CAS_COVERAGE_001](CAS_COVERAGE_001.md) for the insurance.
- A practitioner should confirm whether an order to stop work, joined with incidents in OBS_ENV_006, needs a test of its own.

## Sources

- Paper, sections 3, 5 and 6 ("What a test can establish"); Annex A.1, rule 2.
- CHANGES.md, versions 3.0.1, 4.0.1 and 4.1.1.

