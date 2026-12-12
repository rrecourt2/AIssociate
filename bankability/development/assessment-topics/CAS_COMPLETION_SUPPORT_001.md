---
title: Completion support
about: CAS_COMPLETION_SUPPORT_001
---

# Completion support

<!-- build:begin description -->
Until a project is built and proved complete it earns nothing, and someone must pay for delays and overruns. What the support is worth depends on what obliges the sponsor or other giver to pay, whether any cap covers a plausible overrun, whether it outlasts the latest permitted completion date, what proof releases it, and whether the lender can enforce it. The giver's means to pay are a separate question.
<!-- build:end -->

## Why lenders ask for it

The construction period is when a project is most exposed and least able to help itself. Costs are being spent, nothing is earned, and the company formed to own the project usually has no other business to draw on. A builder on a fixed-price contract carries part of the risk, but not all of it: its liability is capped, some costs fall outside its contract, and a delay that is nobody's fault still has to be paid for. Completion support closes that gap. The sponsors, or another party, undertake to fund cost overruns, to cover debt service during a delay, or to repay the loan if the project is never finished, until the project has shown that it works. After that point the lender looks to the project's own cash flow.

## What to read in the undertaking

Most of the value lies in four points. The first is what sets the obligation off. A clear trigger, such as a missed completion date, a shortfall in funding or a failed performance test, can be called without argument. A trigger that depends on the giver's own view, or on an event that has not been defined, leaves the giver to decide whether it must pay. The second is how much it covers. Unlimited support is uncommon. A cap is normal, and the question is whether it covers an overrun that could plausibly happen, best measured against an independent engineer's downside case rather than the budget's own contingency.

The third is when the support ends. This is where most of the negotiation takes place, because sponsors want to be released as early as possible. A release at the start of commercial operation is often proposed and comes too soon: the plant has run, but it has not yet shown over a period that it performs as designed and earns what the model assumes. Lenders usually ask for the support to run until physical and financial completion, often defined by performance tests, a period of operation and a filled debt service reserve. A fixed end date carries its own risk, since it can pass while the project is still late. The fourth is who decides that completion has occurred. A certificate signed by the project, its builder or its sponsor ends the support on the word of the party it protects. An independent engineer's certificate, or the lender's approval, keeps the decision with someone who has no interest in an early release.

Take a solar plant with a construction budget of EUR 80 million, including a contingency of EUR 4 million, and an independent engineer's downside case that puts a plausible overrun at EUR 10 million. A sponsor undertaking capped at EUR 6 million covers more than the contingency and still leaves EUR 4 million unfunded in that case. If it also ends at commercial operation, a plant that starts but fails to reach its expected output in the first year is left with no support at all. Raising the cap to EUR 10 million and moving the release to financial completion, certified by the engineer, would change both answers. The sponsor's willingness to accept those terms is itself information about how confident it is in the budget.

Finally, the lender has to be able to call the support itself: a signed document to which it is a party, or which has been assigned to it, and which counsel confirms as binding. Whether the giver can pay is a separate question.

## How the framework examines it

What is tested is a condition, and all six checks are tests: any one can contradict it on its own. They ask about the triggers, the cap against the engineer's downside overrun, the events that end the support, the proof that releases it, and whether the lender can enforce it. A fixed end date is tested against the loan's latest permitted completion date only where one is recorded. There is no mitigation check. The test on the cap rests partly on a modelled figure, and enforceability on counsel's judgment.

<!-- build:begin glance -->
- **Condition:** The giver of the support is bound to pay or to act until the project is proved complete, for an amount that covers a plausible overrun.
- **Assessment area:** Relationships. **Asked of:** completion support. **Ideally by:** Due diligence.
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

Whether the giver could pay on the day the support is called is examined under [The guarantor's capacity](CAS_GUARANTOR_CAPACITY_001.md). An undertaking that covers only the debt is a guarantee, examined under [The guarantee](CAS_GUARANTEE_001.md). What the builder answers for, and the security behind it, are asked under [Builder and operator](CAS_BUILDER_OPERATOR_001.md), and the construction risk of a power project under [Construction](CAS_ENERGY_CONSTRUCTION_001.md), where completion support is called for.

## Limits and open questions

- **Bound is not able.** None of the tests asks whether the giver can pay. That is examined separately, for the same giver.
- **One downside case.** The cap holds or fails against one case of the independent engineer, or against the budget's contingency where there is none. The measure is indicative, and an institution can set its own.
- **Dates, not progress.** A fixed end date is compared with the latest completion date the loan allows, not with when the project will in fact be complete.
- **Several sponsors.** Where each supports a share, the cap of one undertaking is set against the whole overrun. Whether a share or the sum of all undertakings is the right measure is undecided.
- **Which failure.** A finding that the lender cannot enforce the support does not say whether the document is unsigned, not given to the lender, or not binding.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic is asked of each `completion_support` relationship, which a yes to OBS_ECON_008 calls for, and a yes to OBS_GROUP_002 can call for. All six checks are [tests](../reference/test.md); five are asked of every relationship. "Unclear" goes against the condition for the triggers (OBS_COMPSUPPORT_002), and "unclear" or a release at commercial operation for the end (OBS_COMPSUPPORT_003). A fixed end date, recorded as "other" in OBS_COMPSUPPORT_003, opens OBS_COMPSUPPORT_007. Where any one of several proofs is enough, OBS_COMPSUPPORT_004 records the weakest. OBS_COMPSUPPORT_006 is the one test that rests partly on a model (paper, Annex A.1 rule 3), and records the cap and the overrun. A yes to OBS_COMPSUPPORT_005 leads to CAS_GUARANTOR_CAPACITY_001. An earlier reading took OBS_COMPSUPPORT_002, OBS_COMPSUPPORT_003 and OBS_COMPSUPPORT_004 as [risk signals](../reference/risk-signal.md). They stay tests: a giver who decides for itself whether a trigger has occurred, whose release is unclear, or who is released on the supported party's word alone is not bound until completion is proved, and no further test could show otherwise. A new downside case from the engineer reopens the topic.

**History.** A check of version 3 was dropped in version 4.0.1, because the type of relationship says what it asked. Since 4.1.0 the relationship gives its role, and is asked these checks, only where it points at a facility or a project (`bankability/CHANGES.md`, versions 4.0.1 and 4.1.0). Version 5.0.0 gave the topic its statement type and basis, made a release at commercial operation go against it, recorded alternative proofs as the weakest, added OBS_COMPSUPPORT_007 on a fixed end date, and gave each test a meaning for unknown (`bankability/CHANGES.md`, version 5.0.0).

**Open points.**

- Our reading: where several sponsors each support a share, OBS_COMPSUPPORT_006 sets the cap of one relationship against the whole overrun. Not changed: whether a share or the sum of all relationships is the measure is a decision for the whole framework.
- To confirm: the engineer's downside case as the measure of a plausible overrun.
- To confirm: that OBS_COMPSUPPORT_002, OBS_COMPSUPPORT_003 and OBS_COMPSUPPORT_004, read earlier as risk signals, stay tests.
- To confirm: that a release at the start of commercial operation comes before the project is proved complete on most deals (OBS_COMPSUPPORT_003), and that "the last of several events" is the right way to record a release that needs them all. An earlier answer that chose commercial operation together with an event that had also to occur now goes against the condition, and needs reading again.
- To confirm: OBS_COMPSUPPORT_007, a new test, and its threshold: the completion longstop date in the facility agreement, or the latest completion date in the engineer's downside case where there is none, with a date on or before it a no.
- To confirm: that recording the weakest of alternative proofs in OBS_COMPSUPPORT_004 reads the undertaking as a lawyer would.
- To settle: `flag_when: is not independent_engineer_certificate or lender_approval` on OBS_COMPSUPPORT_004 can be read two ways. The tool reads it as neither of the two, which is what the assumption says. It is the only threshold in the framework written in this form.

**Sources.** Methodology paper, sections 5 and 6, and Annex A.1. `bankability/CHANGES.md`, versions 4.0.1, 4.1.0 and 5.0.0.
