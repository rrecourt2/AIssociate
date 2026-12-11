---
title: Support between projects
about: CAS_PORTFOLIO_SUPPORT_001
---

# Support between projects

<!-- build:begin description -->
A sponsor with several projects may commit the cash of one to cover a shortfall in another. Its value depends on whether a signed agreement obliges the supporting project to pay whenever the other falls short, without a further board decision and ahead of payments to the owners, whether its own lenders could block it, how long the obligation lasts, and whether one event could weaken both at once.
<!-- build:end -->

## How support between projects works

Sponsors that own several projects, each financed on its own, sometimes offer a lender of one the cash of another. The forms vary. Surplus cash from an operating project can be swept to a newer one, a debt service reserve can be shared, one project can promise to cover the other's debt service, or each can give security over its assets for the other's loan. The arrangement is attractive to both sides: the sponsor raises more debt or better terms without putting in equity, and the lender gains a second source of cash. Its worth depends on whether the cash would in fact move when it is needed.

A cross-default is sometimes presented as support of this kind. It is not one. It lets a default on one loan count as a default on the other, which gives the lender a right to act but moves no cash, and it can bring down the healthy project along with the weak one.

## What stops the cash from moving

The first obstacle is the document. A group policy, a term sheet or a habit of moving cash between projects is an intention. The support needs a signed agreement that binds the supporting project, with triggers that are defined and that cover every shortfall in debt service, whatever its cause. Support owed only on a construction delay or a cost overrun leaves the operating years uncovered, and support owed only once the supported loan has been accelerated comes too late to cure a missed payment. Once triggered, it must be owed without a further decision of the supporting project's board or owners.

The second is the supporting project's own order of payments. Support paid before distributions has a prior claim on that project's cash. Support paid after distributions is paid from whatever the owners chose to leave. The third is the supporting project's own lenders. Its loan documents usually restrict payments to affiliates and stop distributions when its own cover ratio falls, and those terms can keep the cash where it is, whatever the support agreement says. The fourth is time: support that ends at completion, at commercial operation or once a reserve is filled leaves the rest of the loan, often its longer part, without it.

The last obstacle is the one most easily missed. Two projects of the same sponsor are often alike: the same technology, the same region, the same buyer or the same tariff scheme. Suppose a sponsor owns two wind farms in one region, and the operating farm sweeps its surplus to the newer one. In an ordinary year the older farm has EUR 5 million left after its own costs, debt service and reserves, and in the newer farm's downside case, a poor wind year, that farm falls EUR 3 million short of its debt service. But a poor wind year in that region is a poor wind year for both. If the older farm's surplus then falls to EUR 1.5 million, the support covers half the shortfall in the very year it is called. The answer is not to reject the arrangement but to test it under the shock the two projects share, and to size reserves or the support's terms from that case.

## How the framework examines it

What is tested is a condition. Nine of the eleven checks are tests, and any one can contradict it on its own. Six read every agreement: that it is signed and binding, its triggers, payment without a further decision, its place in the order of payments, the consent of the supporting project's lenders, and what ends it. Two further tests are asked only when a trigger other than a shortfall in debt service is recorded, or an end other than repayment. A shared customer, resource or tariff is a risk signal that opens a modelled test of the supporting project's cash under that shock. One question records the form. There is no mitigation check.

<!-- build:begin glance -->
- **Condition:** When the supported project falls short, cash from the supporting project must reach it, ahead of any payment to the owners.
- **Assessment area:** Relationships. **Asked of:** portfolio_support. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_CASHFLOW_BASIS_001 is `projected`. A project whose cash flow is only projected is the more likely to need the support.
  - OBS_INVESTOR_ROLE_002 is yes. Other financing is in place, and the supporting project's own lenders have the first claim on its cash.
- **Looked at again when a new source arrives:**
  - Facility agreement. A signed or amended facility agreement can change the order of payments and the triggers.
  - Intercreditor agreement. An agreement between lenders decides whether cash may leave the supporting project.
- **Leads to:**
  - [Cash flow against debt service](CAS_DEBT_SERVICE_001.md), when OBS_PORTSUPPORT_004 is given. There is cash to pass on only if the supporting project has some left after its own debt service.
  - [Other lenders](CAS_OTHER_LENDERS_001.md), when OBS_PORTSUPPORT_007 is no. The supporting project's lenders decide whether cash may leave it.
- **Checks:** 9 tests, 1 question, 1 risk signal. Conditional: 3 of 11.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_PORTSUPPORT_001 | test | yes/no |  | Is the support set out in a signed agreement that binds the supporting project? |
| OBS_PORTSUPPORT_002 | question | choice |  | What form does the support take? |
| OBS_PORTSUPPORT_005 | test | choice |  | Which events oblige the supporting project to pay? |
| OBS_PORTSUPPORT_010 | test | yes/no | OBS_PORTSUPPORT_005 is `dscr_breach`; or OBS_PORTSUPPORT_005 is `construction_delay`; or OBS_PORTSUPPORT_005 is `cost_overrun`; or OBS_PORTSUPPORT_005 is `distribution_lockup`; or OBS_PORTSUPPORT_005 is `event_of_default`; or OBS_PORTSUPPORT_005 is `other` | Is the supporting project obliged to pay whenever the supported project's cash falls short of its debt ... |
| OBS_PORTSUPPORT_003 | test | yes/no |  | Once a trigger event has occurred, must the supporting project pay without a further decision by its board or ... |
| OBS_PORTSUPPORT_004 | test | choice |  | Where does the support come in the supporting project's order of payments (its cash waterfall)? |
| OBS_PORTSUPPORT_007 | test | yes/no |  | Can the supporting project pay the support without the consent of its own lenders (no bar on payments to ... |
| OBS_PORTSUPPORT_006 | test | choice |  | Which events end the support? |
| OBS_PORTSUPPORT_011 | test | yes/no | OBS_PORTSUPPORT_006 is `project_completion`; or OBS_PORTSUPPORT_006 is `financial_completion`; or OBS_PORTSUPPORT_006 is `commercial_operation_date`; or OBS_PORTSUPPORT_006 is `dsra_funded`; or OBS_PORTSUPPORT_006 is `lender_approval`; or OBS_PORTSUPPORT_006 is `other` | Does the obligation to pay the support last until the supported loan is repaid in full? |
| OBS_PORTSUPPORT_008 | risk signal | yes/no |  | Do the supporting project and the supported project depend on the same customer, the same resource or the ... |
| OBS_PORTSUPPORT_009 | test | yes/no | OBS_PORTSUPPORT_008 goes against its assumption | If the event that would leave the supported project short of cash for its debt service struck the supporting ... |
<!-- build:end -->

Whether the supporting project has cash left after its own debt service is examined under [Cash flow against debt service](CAS_DEBT_SERVICE_001.md). Whether its own lenders allow the cash to leave is taken up under [Other lenders](CAS_OTHER_LENDERS_001.md). Support given by a sponsor rather than by another project is examined under [Completion support](CAS_COMPLETION_SUPPORT_001.md) or [Support undertaking](CAS_SUPPORT_UNDERTAKING_001.md).

## Limits and open questions

- **Documents, not cash.** All the tests but one read agreements, and whether a trigger or an end is clear is often counsel's reading. Whether the supporting project has cash to pass on is tested here only under a shock the two projects share.
- **The amount.** No check sets the amount of the support against the likely shortfall. Whether a cap below it meets the condition is undecided.
- **A cross-default** is recorded as a form of support, but no answer about it counts against the condition. Whether it should is undecided.
- **The shared shock** is taken from the supported project's own downside case, deepened until that project falls short. It is indicative, and an institution can set its own. Where no such case has been run, the answer stays open.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic is asked of each `portfolio_support` relationship, which a yes to OBS_SUPPORT_TOPOLOGY_001 calls for. OBS_PORTSUPPORT_002 is [discovery](../reference/discovery.md). Any trigger in OBS_PORTSUPPORT_005 but a shortfall in debt service opens OBS_PORTSUPPORT_010, and any end in OBS_PORTSUPPORT_006 but repayment of the loan opens OBS_PORTSUPPORT_011. OBS_PORTSUPPORT_004 leads to CAS_DEBT_SERVICE_001, and a no to OBS_PORTSUPPORT_007 to CAS_OTHER_LENDERS_001. OBS_PORTSUPPORT_008 is a [risk signal](../reference/risk-signal.md): a shared [risk driver](../reference/risk-driver.md) leaves the condition able to hold, and opens OBS_PORTSUPPORT_009, a test on the modelled basis (paper, Annex A.5). An earlier reading took OBS_PORTSUPPORT_005 and OBS_PORTSUPPORT_006 as risk signals. They stay [tests](../reference/test.md): a trigger or an end that the agreement leaves unclear lets the supporting project decide whether it owes the support, and no further test changes what the agreement says. In OBS_PORTSUPPORT_004, an unclear place in the order of payments, like after_distributions, does not put the support ahead of the owners. A cross-default moves no cash (OBS_PORTSUPPORT_002, its why). OBS_PORTSUPPORT_009 counts any cap within its case.

**History.** Version 5.0.0 made the condition a necessary condition, observed, made OBS_PORTSUPPORT_008 a risk signal that opens the new joint cash test OBS_PORTSUPPORT_009, and added OBS_PORTSUPPORT_010 and OBS_PORTSUPPORT_011, which test that the support covers a shortfall in operation and lasts until the loan is repaid (`bankability/CHANGES.md`, version 5.0.0).

**Open points.**

- Not built: OBS_PORTSUPPORT_006 going against the condition on a release before repayment. Its threshold stays; OBS_PORTSUPPORT_011 asks it instead, so earlier answers keep their meaning.
- To confirm: OBS_PORTSUPPORT_010, and its reading that support owed only on a construction delay or a cost overrun is a no, and that support owed on a missed payment is a yes only where it falls due within the supported loan's grace period.
- To confirm: OBS_PORTSUPPORT_011, and its reading that a release needing the supported lender's consent counts as yes.
- To confirm: OBS_PORTSUPPORT_008 as a risk signal, and that a lender can answer OBS_PORTSUPPORT_009 from the supporting project's model, with the supported project's own downside case, deepened until that project falls short, as the shock, a guide that an institution can replace.
- To confirm whether support capped below the likely shortfall meets the condition. No check asks the amount.
- To confirm whether support that is only a cross-default should go against the condition.

**Sources.** Methodology paper, sections 4, 5 and 6, and Annex A.5. `bankability/CHANGES.md`, version 5.0.0.
