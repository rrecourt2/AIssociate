---
title: Support between projects
about: CAS_PORTFOLIO_SUPPORT_001
---

# Support between projects

## What it is

The lender to one project relies on cash from a second project to cover a shortfall, paid before the owners take any. Support that is only intended, that waits for a board's decision, that the second project's lenders can block, or that comes after distributions shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Testable statement:** When the supported project falls short, cash from the supporting project must reach it, ahead of any payment to the owners.
- **Assessment area:** Relationships. **Asked of:** portfolio_support. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Checks:** 9 tests, 1 question, 1 risk signal. With a condition of their own: 3 of 11.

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

## What we know

**How it is tested today.** It is asked of each `portfolio_support` relationship, which a yes to OBS_SUPPORT_TOPOLOGY_001 calls for. Eight of its eleven checks have no condition. OBS_PORTSUPPORT_001 asks whether a signed agreement binds the supporting project, and OBS_PORTSUPPORT_002 records the form. OBS_PORTSUPPORT_005 and OBS_PORTSUPPORT_003 ask what triggers payment and whether payment then needs no further decision. Any trigger but a shortfall in debt service alone opens OBS_PORTSUPPORT_010: whether the support is payable whenever the supported project's cash falls short of its debt service, whatever the cause. OBS_PORTSUPPORT_004 places the support in the supporting project's order of payments and leads to CAS_DEBT_SERVICE_001. A no to OBS_PORTSUPPORT_007, on whether that project's own lenders can stop payment, leads to CAS_OTHER_LENDERS_001. OBS_PORTSUPPORT_006 records what ends the support, and any end but repayment of the loan alone opens OBS_PORTSUPPORT_011: whether the support lasts until the supported loan is repaid. A yes to OBS_PORTSUPPORT_008, a shared customer, resource or tariff, opens OBS_PORTSUPPORT_009: whether the supporting project would still have the cash under the shock they share. No [mitigation check](../reference/mitigation-measure.md) follows.

**In the paper's terms.** A necessary condition, observed: the support is owed, on a shortfall, ahead of the supporting project's owners, and nobody can stop it. Repayment to the supported project's lender is at stake. OBS_PORTSUPPORT_002 is [discovery](../reference/discovery.md). OBS_PORTSUPPORT_001, OBS_PORTSUPPORT_005, OBS_PORTSUPPORT_010, OBS_PORTSUPPORT_003, OBS_PORTSUPPORT_004, OBS_PORTSUPPORT_007, OBS_PORTSUPPORT_006 and OBS_PORTSUPPORT_011 are [tests](../reference/test.md) that read the agreements. OBS_PORTSUPPORT_009 is a test of the other basis, modelled (paper, Annex A.5). OBS_PORTSUPPORT_008 is a [risk signal](../reference/risk-signal.md): a shared [risk driver](../reference/risk-driver.md) leaves the statement able to hold, and OBS_PORTSUPPORT_009 tests it. The page read OBS_PORTSUPPORT_005 and OBS_PORTSUPPORT_006 as risk signals; they stay tests, because a trigger or an end that the agreement leaves unclear lets the supporting project decide whether it owes the support, and no further test changes what the agreement says. OBS_PORTSUPPORT_004 has one job: an unclear place in the order of payments, like after_distributions, does not put the support ahead of the owners.

**What its tests can and cannot establish.** All but OBS_PORTSUPPORT_009 read documents, and whether a trigger or an end is clear is often counsel's reading. Whether the supporting project has cash to pass on is tested only under a shock the two projects share (OBS_PORTSUPPORT_009); in other cases it is left to CAS_DEBT_SERVICE_001, through OBS_PORTSUPPORT_004. No check asks the amount of the support against the likely shortfall; OBS_PORTSUPPORT_009 counts any cap within its case. A cross-default moves no cash (OBS_PORTSUPPORT_002, its why), and no answer there goes against the statement.

**History.** The statement became a necessary condition, observed; OBS_PORTSUPPORT_008 became a risk signal that opens the new joint cash test OBS_PORTSUPPORT_009, and the new OBS_PORTSUPPORT_010 and OBS_PORTSUPPORT_011 test that the support covers a shortfall in operation and lasts until the loan is repaid (CHANGES.md, version 5.0.0).

## Assumptions and open points

- Not built: OBS_PORTSUPPORT_006 going against the statement on a release before repayment. Its reference point stays; OBS_PORTSUPPORT_011 asks it instead, so earlier answers keep their meaning.
- To confirm: OBS_PORTSUPPORT_010, and its reading that support owed only on a construction delay or a cost overrun is a no, and that support owed on a missed payment is a yes only where it falls due within the supported loan's grace period.
- To confirm: OBS_PORTSUPPORT_011, and its reading that a release needing the supported lender's consent counts as yes.
- To confirm: OBS_PORTSUPPORT_008 as a risk signal, and that a lender can answer OBS_PORTSUPPORT_009 from the supporting project's model, with the supported project's own downside case, deepened until that project falls short, as the shock, a guide that an institution can replace.
- To confirm whether support capped below the likely shortfall meets the statement. No check asks the amount.
- To confirm whether support that is only a cross-default should go against the statement.

## Sources

- Paper, sections 4, 5 and 6, and Annex A.5.
- CHANGES.md, version 5.0.0.
