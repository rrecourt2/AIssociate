---
title: Power: tariff and regulation
about: CAS_ENERGY_REGULATORY_001
---

# Power: tariff and regulation

## What it is

The lender relies on a power project keeping the price it was granted for its electricity until the loan is repaid, or on being compensated when the tariff or the rules change. A cut in the tariff, or a change in the rules, that leaves the project without compensation shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The project keeps the tariff it was granted until the loan is repaid, or is made whole if the tariff or the rules change.
- **Pillar:** Environment. **Asked of:** financed_project. **Ideally by:** Concept note.
- **Applies only when:** OBS_SECTOR_002 is `power`.
- **Checks:** 6 tests, 1 mitigant. With a condition of their own: 1 of 7.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_EREG_002 | test | choice |  | How is the price for the project's electricity set? |
| OBS_EREG_008 | test | yes/no |  | Is the tariff, or the formula that sets it, fixed until the final maturity of the loan, with no review before ... |
| OBS_EREG_003 | test | yes/no |  | Has a change to the tariff, to grid access or dispatch rules, or to the taxes and incentives for power ... |
| OBS_EREG_006 | test | yes/no |  | In the last ten years, has the government, the regulator or the state power buyer in this country cut a ... |
| OBS_EREG_004 | test | yes/no |  | Does the project need a subsidy, a tax incentive or a tariff higher than the buyer pays for power from other ... |
| OBS_EREG_005 | test | yes/no |  | Has the grid operator or an independent engineer confirmed that the plant meets, or as designed will meet, ... |
| OBS_EREG_007 | mitigant | yes/no | OBS_EREG_003 or OBS_EREG_004 or OBS_EREG_006 or OBS_EREG_008 goes against its assumption | Does a signed agreement or a law protect the project if the tariff or the rules change, through a clause that ... |
<!-- build:end -->

## What we know

**How it is tested today.** OBS_EREG_002 finds how the price is set. A merchant or hybrid answer goes against its assumption and leads to [CAS_RATE_PRICE_RISK_001](CAS_RATE_PRICE_RISK_001.md). Four tests ask whether the tariff can move: a review before maturity (OBS_EREG_008), a pending change (OBS_EREG_003), the country's record of cutting tariffs (OBS_EREG_006), and dependence on support (OBS_EREG_004). Any of them against its assumption asks OBS_EREG_007, on contractual or legal protection. OBS_EREG_002 and OBS_EREG_005, on the grid code, open no mitigant.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed and modelled: OBS_EREG_004 runs the projections without support. OBS_EREG_002 is a [discovery](../concepts/discovery.md) whose merchant or hybrid answer makes it a [risk signal](../concepts/risk-signal.md). OBS_EREG_008, OBS_EREG_003, OBS_EREG_006 and OBS_EREG_004 are risk signals: each leaves the claim true if compensation follows. OBS_EREG_005 is a risk signal outside the claim's wording. OBS_EREG_007 is a [mitigant](../concepts/mitigant.md) test, a transfer. The claim names compensation, so only a change that has already cut revenue, with no one making it good, contradicts it. No check asks that.

**What its tests can and cannot establish.** A clause in OBS_EREG_007 shows a right, not a payment. Its note ties a protection owed by the state to that state's record in OBS_EREG_006. OBS_EREG_003 and OBS_EREG_006 end in a search: finding nothing counts only within what was searched (paper, section 6, "What a test can establish"). The yes or no of OBS_EREG_004 hides the margin left without support.

**History.** The claim was rewritten in version 4.0.1 to say what the lender relies on. OBS_EREG_004 goes against many sound deals by design, so that the mitigant is asked (CHANGES.md, version 4, "For a credit reviewer"). The power checks apply only to power since 3.0.1, and are asked of the financed project since 4.1.0 (CHANGES.md).

## Assumptions and open points

- Proposal: add a [claim test](../concepts/claim-test.md): has a change already cut the project's revenue without compensation?
- Proposal: treat the four tests on a moving tariff as risk signals that ask OBS_EREG_007, without marking the claim challenged.
- A merchant plant has no granted tariff, so the claim does not fit it.
- Proposal: move OBS_EREG_005 next to OBS_EGEN_003 in [CAS_ENERGY_GENERATION_001](CAS_ENERGY_GENERATION_001.md). It tests operation, not the tariff.
- To confirm: whether a tariff reset every few years should count against the claim (OBS_EREG_008).

## Sources

- Paper, section 5 (claim types), section 6 ("What a test can establish").
- CHANGES.md, versions 3.0.1, 4.0.1 and 4.1.0, and "For a credit reviewer".

