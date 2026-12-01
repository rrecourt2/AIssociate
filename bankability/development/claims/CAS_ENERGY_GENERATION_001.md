---
title: Power: generation and sale
about: CAS_ENERGY_GENERATION_001
---

# Power: generation and sale

## What it is

The lender relies on a power plant getting the energy the projections sell onto the grid, and on a buyer that must take that energy or pay for it. A plant that cannot connect, a grid that holds back more output than the projections allow, or output that no buyer is bound to take shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The plant can deliver to the grid the energy the projections count on, and a buyer is bound to take it or pay for it.
- **Pillar:** Business. **Asked of:** financed_project. **Ideally by:** Concept note.
- **Applies only when:** OBS_SECTOR_002 is `power`.
- **Checks:** 2 questions, 5 tests. With a condition of their own: 2 of 7.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_EGEN_001 | question | number |  | What is the plant's installed or planned generating capacity? |
| OBS_EGEN_002 | question | number |  | What capacity factor do the projections assume (the energy sold in a year as a share of what the plant would ... |
| OBS_EGEN_004 | test | yes/no |  | Has the project signed a power purchase agreement, or another contract of sale, for its output? |
| OBS_EGEN_007 | test | choice | OBS_EGEN_004 is yes | Under the purchase agreement, who bears the loss when the grid cannot take the plant's output (curtailment or ... |
| OBS_EGEN_003 | test | yes/no |  | Is the plant connected to the grid, or does it hold a signed connection agreement for its full capacity with ... |
| OBS_EGEN_005 | test | yes/no |  | Does a grid study, or the grid operator's record for this area, show that more of the plant's output is ... |
| OBS_EGEN_008 | test | yes/no | OBS_LIFECYCLE_001 is `established`; or OBS_LIFECYCLE_001 is `expanding`; or OBS_LIFECYCLE_001 is `distressed` | Has the energy the plant delivered in each of the last three full years reached the yearly figure the ... |
<!-- build:end -->

## What we know

**How it is tested today.** The indicator opens when OBS_SECTOR_002 is power, and is asked of the financed project. OBS_EGEN_001 and OBS_EGEN_002 give capacity and capacity factor. OBS_EGEN_004 asks for a signed purchase agreement. A yes leads to [CAS_OFFTAKER_CREDIT_001](CAS_OFFTAKER_CREDIT_001.md) and [CAS_CONTRACT_REVIEW_001](CAS_CONTRACT_REVIEW_001.md), and opens OBS_EGEN_007, on who bears curtailment. A no leads to [CAS_RATE_PRICE_RISK_001](CAS_RATE_PRICE_RISK_001.md). Delivery is tested by the grid connection (OBS_EGEN_003), curtailment beyond what the projections allow (OBS_EGEN_005) and, for a plant that already runs, three years of output (OBS_EGEN_008). No mitigant follows a challenge.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md) in two parts, delivery and a bound buyer, observed except for the forecast in OBS_EGEN_005. OBS_EGEN_001 and OBS_EGEN_002 are [discovery](../concepts/discovery.md). OBS_EGEN_004 and OBS_EGEN_005 are [claim tests](../concepts/claim-test.md): no signed agreement contradicts the bound buyer, and more curtailment contradicts the energy counted on. OBS_EGEN_007, OBS_EGEN_003 and OBS_EGEN_008 are [risk signals](../concepts/risk-signal.md): curtailment costs only as far as it happens, a connection can still be signed in time, and a past shortfall can have a one-off cause. Today each marks the claim challenged.

**What its tests can and cannot establish.** A yes to OBS_EGEN_004 holds for an agreement that covers part of the output, and the rest is sold at market prices (OBS_EREG_002). Nothing here sets OBS_EGEN_002 against the independent yield study, which [CAS_ENERGY_RESOURCE_001](CAS_ENERGY_RESOURCE_001.md) examines. A no to OBS_EGEN_005 needs a grid study or the operator's record, and counts only as far as they could have shown curtailment (paper, section 6, "What a test can establish").

**History.** Since version 3.0.1 the power checks apply only to power, and OBS_EGEN_005 is asked whether or not the plant is connected. Version 4 asks a check of version 3 as OBS_FEAS_002. Since version 4.1.0 a project is checked only once the facility `finances` it (CHANGES.md, versions 3.0.1, 4.0.1 and 4.1.0).

## Assumptions and open points

- Proposal: record the share of output that OBS_EGEN_004 covers as a number with a reference point.
- Proposal: a reference point on OBS_EGEN_002 against the independent P50 yield.
- Proposal: treat OBS_EGEN_007, OBS_EGEN_003 and OBS_EGEN_008 as risk signals.
- To confirm: whether `shared` curtailment in OBS_EGEN_007 should count against the claim when its allowance is small.

## Sources

- Paper, sections 5 and 6.
- CHANGES.md, versions 3.0.1, 4.0.1 and 4.1.0.

