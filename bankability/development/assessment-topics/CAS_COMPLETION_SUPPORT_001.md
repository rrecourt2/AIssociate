---
title: Completion support
about: CAS_COMPLETION_SUPPORT_001
---

# Completion support

<!-- build:begin description -->
Until a project is built and proved complete it earns nothing, and someone must pay for delays and overruns. What the support is worth depends on what obliges the sponsor or other giver to pay, whether any cap covers a plausible overrun, whether it outlasts the latest permitted completion date, what proof releases it, and whether the lender can enforce it. The giver's means to pay are a separate question.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Condition:** The giver of the support is bound to pay or to act until the project is proved complete, for an amount that covers a plausible overrun.
- **Assessment area:** Relationships. **Asked of:** completion_support. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_LIFECYCLE_001 is `greenfield`. Until the project is complete there is no cash flow, so the support is what stands behind the loan.
  - OBS_BORROWER_001 is `spv`. A single-purpose borrower cannot pay for an overrun or a delay out of its own means.
- **Looked at again when a new source arrives:**
  - Guarantee agreement. A new draft or the signed undertaking can change its triggers, its cap and its release.
  - JV agreement. A sponsor support agreement can change what the giver owes and when.
  - Technical feasibility. A new downside case from the independent engineer can change the overrun the cap must cover.
- **Leads to:**
  - [The guarantor's capacity](CAS_GUARANTOR_CAPACITY_001.md), when OBS_COMPSUPPORT_005 is yes. The support is worth what its giver can pay on the day it is called.
- **Checks:** 6 tests. Conditional: 1 of 6.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_COMPSUPPORT_002 | test | choice |  | Which events oblige the giver of the support to pay or to act? |
| OBS_COMPSUPPORT_006 | test | yes/no |  | Is the support unlimited in amount, or capped at no less than the cost overrun in the independent engineer's ... |
| OBS_COMPSUPPORT_003 | test | choice |  | Which events end the support? |
| OBS_COMPSUPPORT_007 | test | yes/no | OBS_COMPSUPPORT_003 is `other` | Does every fixed end date of the support fall after the latest date by which the loan requires the project to ... |
| OBS_COMPSUPPORT_004 | test | choice |  | What proof does the undertaking require before the support is released? |
| OBS_COMPSUPPORT_005 | test | yes/no |  | Could the lender itself enforce the undertaking against its giver (it is signed, the lender is a party to it ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** It is asked of each `completion_support` relationship, which a yes to OBS_ECON_008 calls for, and a yes to OBS_GROUP_002 can call for. All six checks are tests; five are asked of every relationship and none is a mitigation check. "Unclear" goes against the statement for the triggers (OBS_COMPSUPPORT_002), and "unclear" or a release at the start of commercial operation for the end (OBS_COMPSUPPORT_003). A fixed end date, recorded as "other" in OBS_COMPSUPPORT_003, opens OBS_COMPSUPPORT_007, which asks whether every such date falls after the date by which the loan requires completion. A release that needs neither an independent engineer's certificate nor the lender's approval goes against the statement in OBS_COMPSUPPORT_004; where any one of several proofs is enough, the weakest is recorded. OBS_COMPSUPPORT_006 sets the cap against the engineer's downside case and records both figures. A yes to OBS_COMPSUPPORT_005 leads to CAS_GUARANTOR_CAPACITY_001. A new downside case from the engineer reopens the topic.

**In the paper's terms.** A [necessary condition](../reference/testable-statement.md), observed: the terms of a signed undertaking settle it. The lender's repayment before completion is at stake. All six checks are [tests](../reference/test.md). OBS_COMPSUPPORT_006 compares the cap with a modelled figure, the engineer's downside overrun, and is the one test that rests partly on a model. The page read OBS_COMPSUPPORT_002, OBS_COMPSUPPORT_003 and OBS_COMPSUPPORT_004 as [risk signals](../reference/risk-signal.md); they stay tests, because a giver who decides for itself whether a trigger has occurred, whose release is unclear, or who is released on the supported party's word alone is not bound until completion is proved, and no further test could show otherwise.

**What its tests can and cannot establish.** None asks whether the giver can pay: CAS_GUARANTOR_CAPACITY_001 does. OBS_COMPSUPPORT_006 holds against one downside case, or the budget's contingency where there is none, a severity the institution can set for itself (paper, Annex A.1 rule 3). OBS_COMPSUPPORT_007 compares a fixed end date with the loan's completion longstop, not with when the project will in fact be complete. A no to OBS_COMPSUPPORT_005 hides which of its three conditions failed.

**History.** A check of version 3 was dropped in version 4.0.1, because the type of relationship says what it asked. Since 4.1.0 the relationship gives its role, and is asked these checks, only where it points at a facility or a project (CHANGES.md, versions 4.0.1 and 4.1.0). The rebuild gave the topic its statement type and basis, made a release at commercial operation go against it, recorded alternative proofs as the weakest, added OBS_COMPSUPPORT_007 on a fixed end date, and gave each test a meaning for unknown (CHANGES.md, version 5.0.0).

**Open points.**

- Our reading: where several sponsors each support a share, OBS_COMPSUPPORT_006 sets the cap of one relationship against the whole overrun. Not changed: whether a share or the sum of all relationships is the measure is a decision for the whole framework.
- To confirm: the engineer's downside case as the measure of a plausible overrun.
- To confirm: that OBS_COMPSUPPORT_002, OBS_COMPSUPPORT_003 and OBS_COMPSUPPORT_004, read earlier as risk signals, stay tests.
- To confirm: that a release at the start of commercial operation comes before the project is proved complete on most deals (OBS_COMPSUPPORT_003), and that "the last of several events" is the right way to record a release that needs them all. An earlier answer that chose commercial operation together with an event that had also to occur now goes against the statement, and needs reading again.
- To confirm: OBS_COMPSUPPORT_007, a new test, and its threshold: the completion longstop date in the facility agreement, or the latest completion date in the engineer's downside case where there is none, with a date on or before it a no.
- To confirm: that recording the weakest of alternative proofs in OBS_COMPSUPPORT_004 reads the undertaking as a lawyer would.

**Sources.**

- Paper, sections 5 and 6, and Annex A.1.
- CHANGES.md, versions 4.0.1, 4.1.0 and 5.0.0.
