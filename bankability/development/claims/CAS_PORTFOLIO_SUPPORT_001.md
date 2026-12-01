---
title: Support between projects
about: CAS_PORTFOLIO_SUPPORT_001
---

# Support between projects

## What it is

The lender to one project relies on cash from a second project to cover a shortfall, paid before the owners take any. Support that is only intended, that waits for a board's decision, that the second project's lenders can block, or that comes after distributions shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** When the supported project falls short, cash from the supporting project must reach it, ahead of any payment to the owners.
- **Pillar:** Links. **Asked of:** portfolio_support. **Ideally by:** Due diligence.
- **Checks:** 7 tests, 1 question. With a condition of their own: 0 of 8.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_PORTSUPPORT_001 | test | yes/no |  | Is the support set out in a signed agreement that binds the supporting project? |
| OBS_PORTSUPPORT_002 | question | choice |  | What form does the support take? |
| OBS_PORTSUPPORT_005 | test | choice |  | Which events oblige the supporting project to pay? |
| OBS_PORTSUPPORT_003 | test | yes/no |  | Once a trigger event has occurred, must the supporting project pay without a further decision by its board or ... |
| OBS_PORTSUPPORT_004 | test | choice |  | Where does the support come in the supporting project's order of payments (its cash waterfall)? |
| OBS_PORTSUPPORT_007 | test | yes/no |  | Can the supporting project pay the support without the consent of its own lenders (no bar on payments to ... |
| OBS_PORTSUPPORT_006 | test | choice |  | Which events end the support? |
| OBS_PORTSUPPORT_008 | test | yes/no |  | Do the supporting project and the supported project depend on the same customer, the same resource or the ... |
<!-- build:end -->

## What we know

**How it is tested today.** It is asked of each `portfolio_support` link, which a yes to OBS_SUPPORT_TOPOLOGY_001 calls for. None of its eight checks has a condition. OBS_PORTSUPPORT_001 asks whether a signed agreement binds the supporting project, and OBS_PORTSUPPORT_002 records the form. OBS_PORTSUPPORT_005 and OBS_PORTSUPPORT_003 ask what triggers payment and whether payment then needs no further decision. OBS_PORTSUPPORT_004 places the support in the supporting project's order of payments and leads to CAS_DEBT_SERVICE_001. A no to OBS_PORTSUPPORT_007, on whether that project's own lenders can stop payment, leads to CAS_OTHER_LENDERS_001. No [mitigant](../concepts/mitigant.md) follows.

**In the paper's terms.** Our reading: a necessary condition, observed. Repayment to the supported project's lender is at stake. OBS_PORTSUPPORT_002 is [discovery](../concepts/discovery.md). OBS_PORTSUPPORT_001, OBS_PORTSUPPORT_003 and OBS_PORTSUPPORT_007 are [claim tests](../concepts/claim-test.md): each adverse answer shows that the cash need not arrive. OBS_PORTSUPPORT_004 is a claim test when the answer is after_distributions, and a risk signal when it is unclear. OBS_PORTSUPPORT_005, OBS_PORTSUPPORT_006 and OBS_PORTSUPPORT_008 are [risk signals](../concepts/risk-signal.md): an unclear trigger or end, or a shared customer or tariff, leaves the claim able to hold. Today each marks it challenged.

**What its tests can and cannot establish.** The tests read documents. None asks whether the supporting project would have the cash when the supported one falls short. OBS_PORTSUPPORT_008 names a shared [driver](../concepts/driver.md). Where a supporter shares the shock of the party it supports, the paper's guarantee example calls for a joint cash-flow test (paper, Annex A.5). OBS_PORTSUPPORT_005 goes against the claim only on unclear: triggers limited to construction delay and cost overrun leave a shortfall in operation uncovered, and pass. OBS_PORTSUPPORT_006 passes a release at completion, though its note says that leaves the rest of the loan unsupported. A cross-default moves no cash (OBS_PORTSUPPORT_002, its why), and no answer there goes against the claim.

## Assumptions and open points

- Proposal: OBS_PORTSUPPORT_006 goes against the claim when the support ends before the supported loan is repaid.
- Proposal: a test whether the triggers in OBS_PORTSUPPORT_005 include a shortfall in the supported project's debt service.
- Proposal: a modelled claim test of the supporting project's cash after its own debt service, under the shock that causes the shortfall.
- To confirm whether support capped below the likely shortfall meets the claim. No check asks the amount.
- To confirm whether support that is only a cross-default should go against the claim.

## Sources

- Paper, sections 5 and 6, and Annex A.5.
