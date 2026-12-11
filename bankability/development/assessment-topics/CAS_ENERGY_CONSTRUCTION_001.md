---
title: Construction
about: CAS_ENERGY_CONSTRUCTION_001
---

# Construction

<!-- build:begin description -->
New capacity earns nothing until it is built and working, so delay and overrun fall straight on repayment. The topic asks whether signed contracts cover all the works, with handover tied to performance tests and delay damages that would meet the debt service. It compares the budget with an independent estimate to complete, and the expected completion date with the first repayment. Sponsor support is examined under Completion support.
<!-- build:end -->

This topic applies to a project that has not yet been built, and to an established business with a plan for capital spending, such as a new line or a new plant beside the existing one.

## What the construction contract has to do

A project financed by loans is usually built under a single contract for engineering, procurement and construction, often called an EPC or turnkey contract, under which one builder answers for the whole of the works at a fixed price and by a fixed date. Where the works are split between several contracts, for civil works, equipment and installation, each may be sound and the project still carry what falls between them: an interface nobody priced, a connection to the grid or to water left to the owner, a delay in one package that holds up the next. The first question a specialist asks is whether the signed contracts, taken together, cover the whole scope that the feasibility study or the engineer sets out.

Two clauses decide what the contract is worth when things go wrong. Handover should depend on performance tests against stated figures, such as capacity, output or efficiency, with damages or a right to reject the works if they are not met. Without them, the project may have to accept and pay for a plant that underperforms for the life of the loan. And the builder should pay damages for delay, at a daily rate and up to a cap, usually set as a share of the contract price. A delay postpones the revenue but not the interest and the repayments, and those damages are what the project pays them with while it is late.

## Delay, overrun and the first repayment

Take, as an illustration, a single-purpose company building a feed mill under a contract of 50 million, with delay damages of 25,000 a day capped at 10 per cent of the price, and debt service of 1.5 million a quarter from the planned completion date. Six months late, the damages come to about 4.5 million against 3 million of debt service, and the project is whole. Twelve months late, the cap stops the damages at 5 million against 6 million due. A line added to a running business is better placed, since the existing business can pay part of the debt service itself, but rarely all of it.

Cost is the second exposure. The figure that matters is an estimate of the cost to complete made by an independent engineer or cost consultant, not by the sponsor or the builder. An overrun that fits within the contingency still left is a warning; one that exceeds it means the committed money will not finish the project.

Timing ties the two together. Where the first repayment falls due soon after the expected completion, an ordinary delay leaves a repayment due before the project earns. A grace period of some months beyond the date the engineer expects gives that room.

## What can be done about it

Where the contract, the damages, the budget or the timing falls short, the usual answer is an undertaking from a sponsor to pay for overruns or to see the project completed, sometimes backed by a letter of credit or a cash reserve. It moves the risk to the sponsor, so it is worth what its triggers, its cap and the sponsor's means are worth. A longer grace period, a contingency funded at the outset and drawdowns released only against the engineer's certificates of progress are other common terms.

## How the framework examines it

The assumption rests on five tests. Every project is asked for a signed contract covering the whole scope, for room between expected completion and the first repayment, and for its budget against an independent estimate of the cost to complete; a budget nobody independent has compared counts against it. Performance tests at handover and delay damages are asked once a contract is signed, and the damages are set against the debt service of a six-month delay that the existing business could not pay, a modelled figure. An overrun opens a question on the margin left. An undertaking to complete or to pay overruns, the mitigation check, follows four tests. The estimate, and the expected completion date where an engineer gives one, are the engineer's judgments.

<!-- build:begin glance -->
- **Assumption:** The project will be complete and performing as designed before the first repayment falls due, for no more money than is committed.
- **Assessment area:** Business. **Asked of:** financed_project. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, observed.
- **Applies only when:** OBS_LIFECYCLE_001 is `greenfield`; or OBS_CAPEX_PLAN_001 is yes.
- **Matters more when:**
  - OBS_LIFECYCLE_001 is `greenfield`. There is no cash flow at all until the project is complete.
  - OBS_BORROWER_001 is `spv`. A single-purpose company has no other business to carry a delay or an overrun.
- **Looked at again when a new source arrives:**
  - EPC contract. A signed or amended construction contract changes the price, the date and the remedies.
  - Technical feasibility. A progress report from the independent engineer shows cost and schedule at a new date.
- **Leads to:**
  - [Completion support](CAS_COMPLETION_SUPPORT_001.md), when OBS_ECON_008 is yes. The undertaking is worth what its triggers, its cap and its giver are worth.
- **Checks:** 5 tests, 1 question, 1 mitigation check. Conditional: 4 of 7.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_ECON_001 | test | yes/no |  | Has the project signed a construction contract, or a set of contracts, that covers all the works needed to ... |
| OBS_ECON_003 | test | yes/no | OBS_ECON_001 is yes | Does the construction contract make handover depend on performance tests against stated figures (such as ... |
| OBS_ECON_004 | test | yes/no | OBS_ECON_001 is yes | Would the damages the builder must pay for delay, up to their cap, cover the interest and repayments that ... |
| OBS_ECON_005 | test | choice |  | How does the construction budget compare with the cost incurred so far and an independent estimate of the ... |
| OBS_ECON_009 | question | number | OBS_ECON_005 is `minor_overrun`; or OBS_ECON_005 is `material_overrun` | By how much does the budget still unspent, with its contingency, exceed the independent estimate of the cost ... |
| OBS_ECON_007 | test | yes/no |  | Is the first repayment of principal due at least six months after the date on which the project is expected ... |
| OBS_ECON_008 | mitigation check | yes/no | OBS_ECON_001 or OBS_ECON_004 or OBS_ECON_005 or OBS_ECON_007 goes against its assumption | Has a sponsor or another party signed an undertaking to pay for cost overruns or to see the project completed? |
<!-- build:end -->

The undertaking itself, its triggers, its cap and the means of its giver, is examined under [Completion support](CAS_COMPLETION_SUPPORT_001.md). The builder and the terms of the contract are examined on the relationship with the builder under [Builder and operator](CAS_BUILDER_OPERATOR_001.md). Whether the design works and how much of the cost is fixed are asked earlier, under [Feasibility](CAS_FEASIBILITY_001.md).

## Limits and open questions

- **Completion is not observed.** "Performing as designed" rests on the right to performance tests and damages. Whether the tested figures match the design that the projections assume is the engineer's view, recorded and not tested.
- **Six months is a guide.** It stands for a plausible delay in both the damages and the room before the first repayment. The engineer's own figure is used where there is one, and an institution sets its own.
- **Committed funding is not tested.** The assumption says "for no more money than is committed", but no check asks whether signed and committed funding covers the whole budget.
- **Drawdowns against certificates.** Disbursement only against the engineer's certificates of progress is common practice and not examined here.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic is asked of the financed project when OBS_LIFECYCLE_001 is greenfield or OBS_CAPEX_PLAN_001 is yes. A yes to OBS_ECON_001 opens OBS_ECON_003 and OBS_ECON_004 and calls for a `builds` relationship; an overrun in OBS_ECON_005 opens OBS_ECON_009. An adverse answer to OBS_ECON_001, OBS_ECON_004, OBS_ECON_005 or OBS_ECON_007 opens OBS_ECON_008, a transfer to a sponsor ([mitigation check](../reference/mitigation-measure.md)); the tests keep their answers. OBS_ECON_004 is the modelled test. OBS_ECON_001 is a statement about a set: a yes needs the whole scope set against the signed contracts. An earlier reading took OBS_ECON_001 and OBS_ECON_007 for [risk signals](../reference/risk-signal.md). They stay [tests](../reference/test.md): no test shows that works outside a signed contract will still be done on time and within budget, since OBS_ECON_005 and OBS_ECON_007 do not look at those works, and OBS_ECON_007 already is the test of a plausible delay. Reading OBS_ECON_003 and OBS_ECON_004 as mitigation checks does not hold either: they are asked of every signed contract, not after an adverse answer, and the assumption rests on them.

**History.** Since version 4.1.0 a project is checked only once the facility `finances` it. Disbursement against an engineer's certificates is a known gap (`bankability/CHANGES.md`, versions 4.0.1 and 4.1.0). Version 5.0.0 gave the topic a statement type and a basis, defined the scope behind OBS_ECON_001, said what not knowing means for three tests, added the cost margin OBS_ECON_009, asked OBS_ECON_004 and OBS_ECON_007 to record their figures, and opened OBS_ECON_008 also on too little room before the first repayment (`bankability/CHANGES.md`, version 5.0.0).

**Open points.**

- Proposal not built: a [reassessment](../reference/reassessment.md) check at each report of the independent engineer. A report of the engineer already reopens the topic (`review_when`), and what reopens a topic is not a check.
- Proposal not built: count OBS_ECON_003 and OBS_ECON_004 as mitigation checks. They answer no risk signal or failed test; they are part of what the assumption rests on.
- Proposal not built: let `no_comparison_available` leave OBS_ECON_005 open. Its reason says a budget nobody independent has checked is reported only by the sponsor, which is a finding for the lender; changing the threshold is for the owner.
- No check tests that signed and committed funding covers the whole budget. A new test would be asked of every deal; for the owner.
- Its ID names energy, and `bankability/CHANGES.md` (version 3.0.1) says the power topics apply only to power, yet it opens for any greenfield project or capital spending plan.
- To confirm: whether six months is the right guide in OBS_ECON_004 and OBS_ECON_007.
- To confirm: that OBS_ECON_001 and OBS_ECON_007 stay tests rather than risk signals.
- To confirm: the new margin OBS_ECON_009, and that a sponsor's undertaking (OBS_ECON_008) should also answer too little room before the first repayment.

**Sources.** Methodology paper, sections 4, 5 and 6. `bankability/CHANGES.md`, versions 3.0.1, 4.0.1, 4.1.0 and 5.0.0.
