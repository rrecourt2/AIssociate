---
title: Construction
about: CAS_ENERGY_CONSTRUCTION_001
---

# Construction

## What it is

The lender relies on the project that the loan pays for being built and working as designed before the first repayment, within the money already committed. A delay that leaves a repayment due before the project earns, a plant that does not perform, or an overrun that the committed money cannot cover shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The project will be complete and performing as designed before the first repayment falls due, for no more money than is committed.
- **Pillar:** Business. **Asked of:** financed_project. **Ideally by:** Due diligence.
- **Applies only when:** OBS_LIFECYCLE_001 is `greenfield`; or OBS_CAPEX_PLAN_001 is yes.
- **Checks:** 5 tests, 1 mitigant. With a condition of their own: 3 of 6.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_ECON_001 | test | yes/no |  | Has the project signed a construction contract, or a set of contracts, that covers all the works needed to ... |
| OBS_ECON_003 | test | yes/no | OBS_ECON_001 is yes | Does the construction contract make handover depend on performance tests against stated figures (such as ... |
| OBS_ECON_004 | test | yes/no | OBS_ECON_001 is yes | Would the damages the builder must pay for delay, up to their cap, cover the interest and repayments that ... |
| OBS_ECON_005 | test | choice |  | How does the construction budget compare with the cost incurred so far and an independent estimate of the ... |
| OBS_ECON_007 | test | yes/no |  | Is the first repayment of principal due at least six months after the date on which the project is expected ... |
| OBS_ECON_008 | mitigant | yes/no | OBS_ECON_001 or OBS_ECON_004 or OBS_ECON_005 goes against its assumption | Has a sponsor or another party signed an undertaking to pay for cost overruns or to see the project completed? |
<!-- build:end -->

## What we know

**How it is tested today.** The indicator is asked of the financed project when OBS_LIFECYCLE_001 is greenfield or OBS_CAPEX_PLAN_001 is yes. OBS_ECON_001 asks for a signed contract for all the works. The builder is examined in [CAS_BUILDER_OPERATOR_001](CAS_BUILDER_OPERATOR_001.md). A yes opens OBS_ECON_003, on performance tests at handover, and OBS_ECON_004, on delay damages. No contract, short damages or an overrun opens OBS_ECON_008, a sponsor's undertaking, which leads to [CAS_COMPLETION_SUPPORT_001](CAS_COMPLETION_SUPPORT_001.md).

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed and modelled. The lender's repayment rests on completion by that date. OBS_ECON_001 is a [risk signal](../concepts/risk-signal.md): a project without one contract can still finish on time. OBS_ECON_003 and OBS_ECON_004 are [mitigant](../concepts/mitigant.md) tests of a transfer to the builder; today a no marks the claim challenged. OBS_ECON_005 is the [claim test](../concepts/claim-test.md): a material overrun means the committed money does not finish the project. Its answer `no_comparison_available` is a gap in evidence, yet also challenges the claim. OBS_ECON_007 is a risk signal: with a thin margin, a project finished on time still meets the claim. Its no also covers a repayment due before expected completion, which contradicts the claim. OBS_ECON_008 tests a transfer to a sponsor.

**What its tests can and cannot establish.** No check observes completion or performance: "as designed" rests on the right to damages in OBS_ECON_003. Delay enters only through OBS_ECON_007 and OBS_ECON_004, and no check compares progress with the schedule.

**History.** Since version 4.1.0 a project is checked only once the facility `finances` it. Disbursement against an engineer's certificates is a known gap (CHANGES.md, versions 4.0.1 and 4.1.0).

## Assumptions and open points

- Proposal: a [reassessment](../concepts/reassessment.md) check on cost and completion date at each report of the independent engineer.
- Proposal: count OBS_ECON_003 and OBS_ECON_004 as mitigant tests that do not challenge the claim.
- Proposal: open OBS_ECON_008 also when OBS_ECON_007 goes against the claim.
- Proposal: let `no_comparison_available` leave OBS_ECON_005 open.
- Its ID names energy, and CHANGES.md (version 3.0.1) says the power indicators apply only to power, yet it opens for any greenfield project or capital spending plan.
- To confirm: whether six months is the right guide in OBS_ECON_004 and OBS_ECON_007.

## Sources

- Paper, sections 4, 5 and 6.
- CHANGES.md, versions 3.0.1, 4.0.1 and 4.1.0.

