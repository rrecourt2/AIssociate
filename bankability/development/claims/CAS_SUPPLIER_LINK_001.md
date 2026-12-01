---
title: Key supplier
about: CAS_SUPPLIER_LINK_001
---

# Key supplier

## What it is

The buyer's production, and so its cash for repayment, relies on a supplier that keeps delivering, or on another source that takes over before production stops. A supplier that falters while the buyer has no replacement, no binding contract and no stock to bridge the gap shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The supplier will keep delivering until the loan is repaid, or the buyer can replace it before its own production stops.
- **Pillar:** Links. **Asked of:** supplies_to. **Ideally by:** Due diligence.
- **Checks:** 1 question, 4 tests, 1 mitigant. With a condition of their own: 2 of 6.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_SUPPLIER_001 | question | number |  | What share of the buyer's need for this input does the supplier deliver? |
| OBS_SUPPLIER_002 | test | yes/no |  | If this supplier stopped delivering, could the buyer get the same input in the volume it needs from other ... |
| OBS_SUPPLIER_003 | test | yes/no |  | In the last 24 months, has the supplier shown a sign that it may not keep delivering: a missed or short ... |
| OBS_SUPPLIER_004 | test | yes/no | OBS_SUPPLIER_002 goes against its assumption | Does a signed contract oblige the supplier to deliver the volume the buyer needs, at a fixed price or under a ... |
| OBS_SUPPLIER_005 | test | yes/no |  | Has the buyer paid the supplier in advance for more than about one month of deliveries (advances, deposits or ... |
| OBS_SUPPLIER_MIT_001 | mitigant | choice | OBS_SUPPLIER_002 or OBS_SUPPLIER_003 goes against its assumption | What would keep the buyer supplied if this supplier stopped: stock of the input that lasts until a new ... |
<!-- build:end -->

## What we know

**How it is tested today.** It is asked of each `supplies_to` link, which a yes to OBS_INPUT_001 calls for. OBS_SUPPLIER_001 measures the supplier's share. Two tests with no condition carry the route: OBS_SUPPLIER_002, whether the buyer could replace the supplier within about three months at about a tenth more cost, and OBS_SUPPLIER_003, signs of distress at the supplier. A no to OBS_SUPPLIER_002 opens OBS_SUPPLIER_004, a contract that binds the supplier until final repayment; a yes there leads to CAS_CONTRACT_REVIEW_001. An adverse answer to either opens the [mitigant](../concepts/mitigant.md) OBS_SUPPLIER_MIT_001. OBS_SUPPLIER_005, unsecured advances to the supplier, stands apart.

**In the paper's terms.** Our reading: a robustness claim, observed: production goes on if the supplier stops. Repayment by the buyer is at stake. OBS_SUPPLIER_001 is [discovery](../concepts/discovery.md). The claim is an either-or, so no single test contradicts it. OBS_SUPPLIER_002, OBS_SUPPLIER_003 and OBS_SUPPLIER_004 are [risk signals](../concepts/risk-signal.md): the supplier may still deliver. Today each marks the claim challenged. OBS_SUPPLIER_005 signals a loss outside the claim: advances lost while production goes on. OBS_SUPPLIER_MIT_001 tests a buffer. With an adverse OBS_SUPPLIER_002, its answer neither is the nearest the list comes to a [claim test](../concepts/claim-test.md) of the second branch.

**What its tests can and cannot establish.** The second branch sets two times against each other: how long the buyer can produce without the supplier, and how long a replacement takes to qualify and deliver. No test compares them. A contract under OBS_SUPPLIER_004 gives a right to delivery, not the means to deliver, as the paper says of a right to payment (paper, section 4). Suppliers are taken one at a time, so two that rely on the same scarce input are not tested together (paper, section 4).

**History.** OBS_SUPPLIER_004 replaced a version 3 check on a remaining tenor below five years, which meant nothing without the loan. The new check asks about the loan's final repayment date (CHANGES.md, version 4.0.1).

## Assumptions and open points

- Proposal: a modelled claim test: days of production from stock and other sources, against the time to qualify a replacement and receive its first deliveries.
- Proposal: OBS_SUPPLIER_002 and OBS_SUPPLIER_003 open OBS_SUPPLIER_004 and OBS_SUPPLIER_MIT_001, and the claim is challenged only when those fail too.
- To confirm whether OBS_SUPPLIER_005 belongs here or with the buyer's working capital.
- To confirm: the guides of three months and a tenth (OBS_SUPPLIER_002) and one month (OBS_SUPPLIER_005).

## Sources

- Paper, sections 4, 5 and 6.
- CHANGES.md, version 4.0.1.
