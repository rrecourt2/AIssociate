---
title: Power: tariff and regulation
about: CAS_ENERGY_REGULATORY_001
---

# Power: tariff and regulation

## What it is

The lender relies on a power project keeping the price it was granted for its electricity until the loan is repaid, or on being compensated when the tariff or the rules change. A cut in the tariff, or a change in the rules, that leaves the project without compensation shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Testable statement:** The project keeps the tariff it was granted until the loan is repaid, or is made whole if the tariff or the rules change.
- **Assessment area:** Environment. **Asked of:** financed_project. **Ideally by:** Concept note.
- **Statement type:** resilience assumption, observed.
- **Applies only when:** OBS_SECTOR_002 is `power`; or OBS_ACTIVITY_001 is `power_for_sale`.
- **Checks:** 3 tests, 4 risk signals. With a condition of their own: 2 of 7.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_EREG_002 | test | choice |  | How is the price for the project's electricity set? |
| OBS_EREG_008 | risk signal | yes/no |  | Is the tariff, or the formula that sets it, fixed until the final maturity of the loan, with no review before ... |
| OBS_EREG_003 | risk signal | yes/no |  | Has a change to the tariff, to grid access or dispatch rules, or to the taxes and incentives for power ... |
| OBS_EREG_006 | risk signal | yes/no |  | In the last ten years, has the government, the regulator or the state power buyer in this country cut a ... |
| OBS_EREG_009 | test | yes/no | OBS_EREG_006 goes against its assumption | Has the project's own tariff, or the price or terms of its own power contract, already been cut or reopened ... |
| OBS_EREG_004 | risk signal | yes/no |  | Does the project need a subsidy, a tax incentive or a tariff higher than the buyer pays for power from other ... |
| OBS_EREG_007 | test | yes/no | OBS_EREG_003 or OBS_EREG_004 or OBS_EREG_006 or OBS_EREG_008 goes against its assumption | Does a signed agreement or a law protect the project if the tariff or the rules change, through a clause that ... |
<!-- build:end -->

## What we know

**How it is tested today.** The topic opens when OBS_SECTOR_002 is power, or when OBS_ACTIVITY_001 records `power_for_sale`, and is asked of the financed project. OBS_EREG_002 finds how the price is set. A merchant or hybrid answer goes against the statement, since there is no granted tariff for that output, and leads to [CAS_RATE_PRICE_RISK_001](CAS_RATE_PRICE_RISK_001.md). Four checks show that the tariff or the rules can move against the project: a review before maturity (OBS_EREG_008), a change proposed or passed (OBS_EREG_003), the country's record of cutting tariffs (OBS_EREG_006), and dependence on support (OBS_EREG_004). Any of them against its assumption asks OBS_EREG_007: does a signed agreement or a law make good the loss, for each exposure that opened it, and would the payer honour it given the record in OBS_EREG_006? A record of cuts also asks OBS_EREG_009: was the project's own tariff or contract already cut without being made good?

**In the paper's terms.** A [resilience assumption](../reference/testable-statement.md): it says what a change in the tariff or the rules would do to the project, until the loan is repaid. Basis: observed. Its tests read documents: the tariff order, the power contract, the clause and counsel's reading of it. OBS_EREG_004 rests on projections run without the support, so it is modelled, but it is a risk signal. Types:
- OBS_EREG_008, OBS_EREG_003, OBS_EREG_006, OBS_EREG_004: [risk signals](../reference/risk-signal.md). Each shows that the tariff may move; the statement can still hold if the project is made whole. Each names OBS_EREG_007 as its test.
- OBS_EREG_007: [test](../reference/test.md), no longer a mitigation check. The statement names compensation, so whether anything makes good the loss is part of the statement, not something that limits damage after it fails. Whether a clause covers an exposure is counsel's reading.
- OBS_EREG_009: test, opened by OBS_EREG_006 and due at diligence. A cut to the project's own tariff that nobody made good contradicts the statement as observed.
- OBS_EREG_002: test. The page earlier read its merchant answer as a risk signal, but no test in this topic can show that a merchant plant keeps a tariff it does not have; the market price is tested in [CAS_RATE_PRICE_RISK_001](CAS_RATE_PRICE_RISK_001.md).

**What its tests can and cannot establish.** OBS_EREG_007 shows a right to be made whole, not a payment; its note asks who must pay, whether that party has paid before, until when the protection runs, and, where the state has cut tariffs, why the protection would be honoured now. A clause on a change in law often leaves out a review that the tariff rules provide for and a support that ends on its own terms, so a regulated tariff with periodic resets can leave the topic with an adverse finding. OBS_EREG_003 and OBS_EREG_006 end in a search: finding nothing counts only within what was searched (paper, section 6, "What a test can establish"). OBS_EREG_009 compares the tariff and the contract with what was first granted; payments that are late under unchanged terms are a matter of the buyer's credit, not of this topic; the note of OBS_EREG_006 points that part of the country's record to [CAS_OFFTAKER_CREDIT_001](CAS_OFFTAKER_CREDIT_001.md). The yes or no of OBS_EREG_004 hides the cover left without support; the downside case in [CAS_PROJECTIONS_001](CAS_PROJECTIONS_001.md) shows it.

**History.** The statement was rewritten in version 4.0.1 to say what the lender relies on. OBS_EREG_004 went against many sound deals by design, so that the mitigation check was asked (CHANGES.md, version 4, "For a credit reviewer"). The power checks apply only to power since 3.0.1, and are asked of the financed project since 4.1.0 (CHANGES.md). This rebuild gave the topic a statement type and a basis, made the four checks on a moving tariff risk signals that open OBS_EREG_007, made OBS_EREG_007 a test, and added OBS_EREG_009 on a cut already suffered (CHANGES.md, version 5.0.0). For the whole framework, OBS_EREG_005, on the grid code, moved with its ID to [CAS_ENERGY_GENERATION_001](CAS_ENERGY_GENERATION_001.md), beside the grid connection, because it tests whether the plant can deliver, not whether it keeps its tariff; and the topic also opens where OBS_ACTIVITY_001 finds power sold by a business of another sector (CHANGES.md, version 5.0.0).

## Assumptions and open points

- A merchant plant has no granted tariff, so the statement does not fit it. Not changed here: `applies_when` is decided for the whole framework. OBS_EREG_002 keeps the merchant answer against the statement and leads to the price topic.
- To confirm: OBS_EREG_007 as a test. Under it, a regulated tariff reset every few years (OBS_EREG_008) gives the topic an adverse finding unless the agreement or the rules make good a lower tariff. Is that the right reading for regulated utilities, or should a reset under a stated method count as protection?
- To confirm: the four new risk signals (OBS_EREG_008, OBS_EREG_003, OBS_EREG_006, OBS_EREG_004), each settled by OBS_EREG_007; and that, where OBS_EREG_006 is yes, the answer to OBS_EREG_007 must say why a protection owed by that state would be honoured now.
- To confirm: the new test OBS_EREG_009, and that it should open only on a record of cuts in OBS_EREG_006.
- To confirm: OBS_EREG_002 (merchant or hybrid) stays a test, though the page earlier read it as a risk signal: no test in this topic could settle it.

## Sources

- Paper, section 4 (mitigation measures), section 5 (statement types), section 6 ("What a test can establish"), Annex A.1.
- CHANGES.md, versions 3.0.1, 4.0.1, 4.1.0 and 5.0.0, and "For a credit reviewer".

