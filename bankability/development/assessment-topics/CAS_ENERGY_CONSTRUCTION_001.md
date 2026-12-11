---
title: Construction
about: CAS_ENERGY_CONSTRUCTION_001
---

# Construction

<!-- build:begin description -->
New capacity earns nothing until it is built and working, so delay and overrun fall straight on repayment. The topic asks whether signed contracts cover all the works, with handover tied to performance tests and delay damages that would meet the debt service. It compares the budget with an independent estimate to complete, and the expected completion date with the first repayment. Sponsor support is examined under Completion support.
<!-- build:end -->

## How the framework examines it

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

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** The topic is asked of the financed project when OBS_LIFECYCLE_001 is greenfield or OBS_CAPEX_PLAN_001 is yes. OBS_ECON_001 asks for a signed contract, or set of contracts, for the whole scope of the works; the reason names the contracts examined and any works left outside. The builder is examined in [CAS_BUILDER_OPERATOR_001](CAS_BUILDER_OPERATOR_001.md). A yes opens OBS_ECON_003, on performance tests at handover, and OBS_ECON_004, on whether delay damages cover the debt service of a plausible delay. OBS_ECON_005 sets the budget against an independent estimate of the cost to complete; an overrun opens OBS_ECON_009, the margin between the budget left and that estimate. OBS_ECON_007 asks for room between expected completion and the first repayment, and records the months between them. No contract, short damages, an overrun beyond the contingency or a budget nobody independent has compared, or too little room before the first repayment opens OBS_ECON_008, a sponsor's undertaking, which leads to [CAS_COMPLETION_SUPPORT_001](CAS_COMPLETION_SUPPORT_001.md). A new construction contract or a new report of the independent engineer reopens the topic.

**In the paper's terms.** The framework holds a [resilience assumption](../reference/testable-statement.md), observed, with the lender's repayment at stake: that the project will be complete and performing by a future date is a statement about the future, and a failed test shows how the project might fail without ruling it out. Its tests rest on documents: the contracts, the facility agreement and the independent engineer's reports. OBS_ECON_004 is the modelled one: it sets the damages against the debt service of an assumed delay. OBS_ECON_005 and OBS_ECON_007 rest on the engineer's estimates of cost and date. OBS_ECON_001, OBS_ECON_003, OBS_ECON_004, OBS_ECON_005 and OBS_ECON_007 are [tests](../reference/test.md). OBS_ECON_009 is a question that records the margin of OBS_ECON_005. OBS_ECON_008 is a [mitigation check](../reference/mitigation-measure.md), a transfer to a sponsor, examined in CAS_COMPLETION_SUPPORT_001.

An earlier reading took OBS_ECON_001 and OBS_ECON_007 for [risk signals](../reference/risk-signal.md). They stay tests. No test in the framework shows that works outside a signed contract will still be done on time and within the budget: OBS_ECON_005 and OBS_ECON_007 are asked anyway and do not look at those works, so for the lender the missing contract is a finding against the statement. OBS_ECON_007 already is the test of a plausible delay: its guide stands for the delay, and a no shows that the statement fails under it. The earlier reading of OBS_ECON_003 and OBS_ECON_004 as mitigation checks does not hold: they are asked of every signed contract, not after a risk signal or a test has gone wrong, and the statement that the works will perform and finish on time rests on them.

**What its tests can and cannot establish.** No check observes completion or performance: "as designed" rests on the right to performance tests and damages in OBS_ECON_003. A yes there does not need the tested figures to match the design; the engineer's view on that is recorded, not tested. Delay enters through OBS_ECON_007 and OBS_ECON_004, both set against a guide of six months or the engineer's plausible delay. Cost enters through OBS_ECON_005, with its margin in OBS_ECON_009. No check tests that the budget itself is covered by funding that is signed and committed, though the statement says "for no more money than is committed". OBS_ECON_001 is a statement about a set: a yes needs the whole scope set against the signed contracts.

**History.** Since version 4.1.0 a project is checked only once the facility `finances` it. Disbursement against an engineer's certificates is a known gap (CHANGES.md, versions 4.0.1 and 4.1.0). The rebuild gave the topic a statement type and a basis, defined the scope behind OBS_ECON_001, said what not knowing means for three tests, added the cost margin OBS_ECON_009, asked OBS_ECON_004 and OBS_ECON_007 to record their figures, and opened OBS_ECON_008 also on too little room before the first repayment (CHANGES.md, version 5.0.0).

**Open points.**

- Proposal not built: a [reassessment](../reference/reassessment.md) check at each report of the independent engineer. A report of the engineer already reopens the topic (`review_when`), and what reopens a topic is not a check.
- Proposal not built: count OBS_ECON_003 and OBS_ECON_004 as mitigation checks. They answer no risk signal or failed test; they are part of what the statement rests on.
- Proposal not built: let `no_comparison_available` leave OBS_ECON_005 open. Its reason says a budget nobody independent has checked is reported only by the sponsor, which is a finding for the lender; changing the threshold is for the owner.
- No check tests that signed and committed funding covers the whole budget. A new test would be asked of every deal; for the owner.
- Its ID names energy, and CHANGES.md (version 3.0.1) says the power topics apply only to power, yet it opens for any greenfield project or capital spending plan.
- To confirm: whether six months is the right guide in OBS_ECON_004 and OBS_ECON_007.
- To confirm: that OBS_ECON_001 and OBS_ECON_007 stay tests rather than risk signals.
- To confirm: the new margin OBS_ECON_009, and that a sponsor's undertaking (OBS_ECON_008) should also answer too little room before the first repayment.

**Sources.**

- Paper, sections 4, 5 and 6.
- CHANGES.md, versions 3.0.1, 4.0.1 and 4.1.0.

