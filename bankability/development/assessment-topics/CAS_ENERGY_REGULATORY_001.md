---
title: Power: tariff and regulation
about: CAS_ENERGY_REGULATORY_001
---

# Power: tariff and regulation

<!-- build:begin description -->
Most power projects sell at a price that the state, a regulator or a state buyer has set and can change. The topic asks how the tariff is fixed and for how long, whether changes are proposed or tariffs have been cut before, and whether the project needs a subsidy to cover its debt. It also asks what contract or law would make good a change in tariff or rules.
<!-- build:end -->

## How a power project is paid

The price of electricity is set in one of a few ways. A regulator may fix a tariff and review it at intervals. A feed-in tariff may be granted to every plant of a kind for a fixed term. An auction may award a price that is then written into a long-term power purchase agreement, or the price may simply be negotiated with the buyer. Or the plant sells into a market at the price of the day, wholly or for part of its output. Only the last leaves revenue with nothing to hold it up, which is a question of market price rather than of regulation. In the other cases, except where the price is negotiated with a private buyer, the project's revenue rests on a decision by the state, a regulator or a state-owned buyer, and the question is whether that decision will hold for the life of the loan.

## Where the tariff can move

There are four common ways. The first is a review that the rules already provide for: a regulated tariff reset every few years can come down at the next reset, however mild past resets were. Indexation by a stated formula is not a review in this sense. The second is a change that is proposed or passed and not yet in force, to the tariff, to grid access and dispatch, or to the taxes and incentives for producers. The third is the country's own record: a government or a state buyer that has cut granted tariffs or reopened signed contracts within the last ten years has shown that it will. The fourth is dependence on support. A project that needs a subsidy, a tax incentive or a tariff above what the buyer pays for other power is among the likeliest to be cut when the buyer or the budget is short of money, and its projections run without that support show how exposed it is.

## What makes the project whole

Against these, a project relies on a clause that makes good the loss from a change in law, a stabilisation clause, or an undertaking by the government. Each is a right, not a payment. The useful reading asks who must pay, whether that party has paid under such a clause before, how long the protection runs against the final maturity of the loan, and which of the exposures it actually covers. A clause on a change in law often leaves out a review the tariff rules already provide for, and a support that ends on its own terms.

Take a small hydropower plant with a tariff reset every four years under a published method, financed by a twelve-year loan. Resets fall at the end of years four and eight, before maturity, and a third at maturity itself. Its power purchase agreement compensates for a change in law, but a lower tariff that results from a scheduled reset is not a change in law, so the agreement does not cover it. Unless the method itself protects the plant, by a floor or a guaranteed return, the two resets before maturity are exposures the agreement leaves open.

Where the state that owes the protection is the same state that has cut tariffs before, the protection is only as good as that record. A guarantee or political risk insurance from another party, or an award that can be enforced outside the country, can give a reason to expect it to be honoured now. A project whose own tariff has already been cut without compensation shows the assumption already broken.

## How the framework examines it

This is an assumption about how a power project withstands a change to its tariff or its rules, asked only of projects in power or businesses that sell it. How the price is set is itself a test: selling at market prices, wholly or in part, counts against the assumption because there is no granted tariff to keep. Four risk signals then look for movement: a review before maturity, a change in preparation, the country's record of cuts and dependence on support. Any of them opens the test of whether an agreement or a law makes the project whole, which rests on counsel's reading of the clause. A record of cuts also opens a test of whether the project's own tariff was cut. Dependence on support rests on projections run without it.

<!-- build:begin glance -->
- **Assumption:** The project keeps the tariff it was granted until the loan is repaid, or is made whole if the tariff or the rules change.
- **Assessment area:** Environment. **Asked of:** financed project. **Ideally by:** Concept note.
- **Statement type:** resilience assumption, observed.
- **Applies only when:** OBS_SECTOR_002 is `power`; or OBS_ACTIVITY_001 is `power_for_sale`.
- **Matters more when:**
  - OBS_CASHFLOW_BASIS_001 is `contracted`. Repayment rests on a tariff or a contract that the state granted and can change.
- **Looked at again when a new source arrives:**
  - Regulatory document. A tariff order, a licence or a notice from the regulator bears directly on the assumption.
  - Offtake agreement. A new draft or the signed purchase agreement can change the price and the protection against a change in law.
  - Legal opinion. Counsel's review can find a missing licence or a rule that is about to change.
- **Leads to:**
  - [Interest rate and price risk](CAS_RATE_PRICE_RISK_001.md), when OBS_EREG_002 is `merchant`. The project is exposed to the market price of power.
  - [Interest rate and price risk](CAS_RATE_PRICE_RISK_001.md), when OBS_EREG_002 is `hybrid`. Part of the output is exposed to the market price of power.
  - [Country](CAS_COUNTRY_RISK_001.md), when OBS_EREG_006 is yes. A state that has reopened power contracts before may do so again.
  - [Projections and downside](CAS_PROJECTIONS_001.md), when OBS_EREG_004 is yes. The downside case should show the project without the support.
  - [Support undertaking](CAS_SUPPORT_UNDERTAKING_001.md), when OBS_EREG_007 is yes. A government undertaking is worth what it binds the government to do.
- **Checks:** 3 tests, 4 risk signals. Conditional: 2 of 7.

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

Output sold at market prices is examined under [Interest rate and price risk](CAS_RATE_PRICE_RISK_001.md). A state that has reopened power contracts before is weighed under [Country](CAS_COUNTRY_RISK_001.md), and the downside case without support belongs to [Projections and downside](CAS_PROJECTIONS_001.md). A government undertaking is worth what it binds the government to do, which [Support undertaking](CAS_SUPPORT_UNDERTAKING_001.md) tests. A state buyer that pays late under unchanged terms is a matter of its credit as a customer, under [Key customer](CAS_OFFTAKER_CREDIT_001.md).

## Limits and open questions

- **A right to be made whole.** The test of protection shows a right, not that it will be paid. Who must pay, and whether a state with a record of cuts would honour it, are stated in the answer and judged, not proven.
- **Periodic resets.** A regulated tariff reset every few years gives an adverse finding unless the agreement or the rules make good a lower tariff. Whether a reset under a stated method should itself count as protection, for regulated utilities in particular, is undecided.
- **Only what a search can find.** No change in preparation and no record of cuts count only within what was searched, where and when.
- **A merchant plant.** A plant that sells at market prices has no granted tariff, so the assumption does not fit it. It is still asked, and the selling arrangement counts against it, leading to the topic on price risk.
- **The cover without support.** The yes or no on dependence on support hides how much cover is left without it. The downside case shows that figure.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic opens when OBS_SECTOR_002 is `power`, or when OBS_ACTIVITY_001 records `power_for_sale`, and is asked of the financed project. Its basis is observed: its tests read the tariff order, the power contract, the clause and counsel's reading; OBS_EREG_004 rests on projections run without the support, but it is a risk signal. OBS_EREG_008, OBS_EREG_003, OBS_EREG_006 and OBS_EREG_004 are [risk signals](../reference/risk-signal.md), each naming OBS_EREG_007 as its test. OBS_EREG_007 is a [test](../reference/test.md), no longer a mitigation check: the assumption names compensation, so whether anything makes good the loss is part of it, not something that limits damage after it fails. A yes needs each exposure that opened it covered, and where OBS_EREG_006 is yes, a reason the protection would be honoured now. OBS_EREG_009, opened by OBS_EREG_006 and due at diligence, compares the tariff and contract with what was first granted; late payment under unchanged terms goes to [CAS_OFFTAKER_CREDIT_001](CAS_OFFTAKER_CREDIT_001.md). OBS_EREG_002 is a test: the page earlier read its merchant answer as a risk signal, but no test in this topic can show that a merchant plant keeps a tariff it does not have; the market price is tested in [CAS_RATE_PRICE_RISK_001](CAS_RATE_PRICE_RISK_001.md).

**History.** The assumption was rewritten in version 4.0.1 to say what the lender relies on. OBS_EREG_004 went against many sound deals by design, so that the mitigation check was asked (version 4, "For a credit reviewer"). The power checks apply only to power since 3.0.1, and are asked of the financed project since 4.1.0. Version 5.0.0 gave the topic a statement type and a basis, made the four checks on a moving tariff risk signals that open OBS_EREG_007, made OBS_EREG_007 a test, and added OBS_EREG_009 on a cut already suffered. In the same version OBS_EREG_005, on the grid code, moved with its ID to [CAS_ENERGY_GENERATION_001](CAS_ENERGY_GENERATION_001.md), beside the grid connection, because it tests whether the plant can deliver, not whether it keeps its tariff; and the topic also opens where OBS_ACTIVITY_001 finds power sold by a business of another sector (`bankability/CHANGES.md`, versions 3.0.1, 4.0.1, 4.1.0 and 5.0.0).

**Open points.**

- A merchant plant has no granted tariff, so the assumption does not fit it. Not changed here: `applies_when` is decided for the whole framework. OBS_EREG_002 keeps the merchant answer against the assumption and leads to the price topic.
- To confirm: OBS_EREG_007 as a test. Under it, a regulated tariff reset every few years (OBS_EREG_008) gives the topic an adverse finding unless the agreement or the rules make good a lower tariff. Is that the right reading for regulated utilities, or should a reset under a stated method count as protection?
- To confirm: the four new risk signals (OBS_EREG_008, OBS_EREG_003, OBS_EREG_006, OBS_EREG_004), each settled by OBS_EREG_007; and that, where OBS_EREG_006 is yes, the answer to OBS_EREG_007 must say why a protection owed by that state would be honoured now.
- To confirm: the new test OBS_EREG_009, and that it should open only on a record of cuts in OBS_EREG_006.
- To confirm: OBS_EREG_002 (merchant or hybrid) stays a test, though the page earlier read it as a risk signal: no test in this topic could settle it.

**Sources.** Methodology paper, section 4 (mitigation measures), section 5 (statement types), section 6 ("What a test can establish") and Annex A.1. `bankability/CHANGES.md`, versions 3.0.1, 4.0.1, 4.1.0 and 5.0.0, and "For a credit reviewer".
