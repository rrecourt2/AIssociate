---
title: Operations
about: CAS_OPERATIONS_001
---

# Operations

## What it is

The lender relies on the party producing and delivering the volume, at the quality, that its projections assume. Plant, equipment and staff that cannot reach the highest projected volume show it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The party can keep producing and delivering at the volume and quality its projections assume.
- **Pillar:** Business. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Checks:** 1 question, 6 tests, 2 mitigants. With a condition of their own: 2 of 9.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_OPS_001 | question | number |  | What share of its production or delivery capacity did the party use over the last full financial year? |
| OBS_OPS_002 | test | yes/no |  | Can the party's existing plant, equipment and staff produce the highest yearly volume in the projections, ... |
| OBS_OPS_003 | test | yes/no |  | Would the loss of one site, one production line or one machine stop more than half of the party's output for ... |
| OBS_OPS_004 | test | yes/no |  | In the last 24 months, did a failure of power, water or transport (grid outages, a water shortage, a closed ... |
| OBS_OPS_005 | test | yes/no |  | In any of the last three financial years, did the party's output or deliveries fall short of its own budget ... |
| OBS_OPS_006 | test | yes/no |  | In the last three years, because of quality or safety, was a product of the party recalled, a whole batch or ... |
| OBS_OPS_007 | test | yes/no |  | Does the party's production depend on a plant that someone else owns or runs, or on a brand, a technology or ... |
| OBS_OPS_MIT_001 | mitigant | yes/no | OBS_OPS_004 goes against its assumption | Does the party have a second site or line, or a back-up (stand-by power, a second water source, another route ... |
| OBS_OPS_MIT_002 | mitigant | yes/no | OBS_OPS_003 goes against its assumption | Do property and business interruption policies in force cover the cost of rebuilding the site or line as new ... |
<!-- build:end -->

## What we know

**How it is tested today.** No test waits for another. OBS_OPS_001 records the share of capacity in use. OBS_OPS_002 sets the highest projected volume against what the party can produce, counting new capacity only where the plan pays for it. A no leads to [CAS_PROJECTIONS_001](CAS_PROJECTIONS_001.md). The other five tests read the setup and the record: one site or machine that carries most of the output (OBS_OPS_003), failures of power, water or transport (OBS_OPS_004), output short of budget (OBS_OPS_005), recalls and rejections (OBS_OPS_006), and production on someone else's plant, technology or brand (OBS_OPS_007). A yes to OBS_OPS_003 calls for the asset and leads to [CAS_ASSET_CONDITION_001](CAS_ASSET_CONDITION_001.md) and [CAS_COVERAGE_001](CAS_COVERAGE_001.md). Two mitigants follow: a back-up after OBS_OPS_004 (OBS_OPS_MIT_001) and insurance after OBS_OPS_003 (OBS_OPS_MIT_002).

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed. The lender's repayment is at stake. OBS_OPS_001 is [discovery](../concepts/discovery.md). OBS_OPS_002 is the [claim test](../concepts/claim-test.md): a no means the projected volume cannot be produced as planned. OBS_OPS_003 to OBS_OPS_007 are [risk signals](../concepts/risk-signal.md): after each adverse answer the party may still produce what its projections assume. Today each marks it challenged. OBS_OPS_MIT_001 is a [mitigant](../concepts/mitigant.md) test of a buffer, and OBS_OPS_MIT_002 of a transfer.

**What its tests can and cannot establish.** A yes to OBS_OPS_002 shows capacity, not that it will be used, and its yes/no hides the headroom. Quality enters only through OBS_OPS_006, a search over three years: finding no recall counts only within what was searched (paper, section 6). OBS_OPS_005 measures against the party's own budget, so a cautious budget passes. OBS_OPS_003 speaks of a set, every site, line and machine, and full coverage needs a list of assets set against output. Insurance pays money, and its note says it does not keep the customers.

**History.** The reviews of version 4.0.1 added OBS_OPS_MIT_002. OBS_OPS_003 goes against the claim in many sound deals by design, so that the mitigant is asked (CHANGES.md, version 4.0.1).

## Assumptions and open points

- OBS_OPS_MIT_001 speaks of the main site failing, yet only OBS_OPS_004 opens it. Proposal: let a yes to OBS_OPS_003 open it too.
- Where a utility is the critical input, OBS_OPS_004 and OBS_INPUT_005 can record the same event, as its note says. Two tests on one event are not two findings.
- The claim is asked of the borrower and the repayment source, not of the financed project, whose operation belongs to the claim of [CAS_FEASIBILITY_001](CAS_FEASIBILITY_001.md).
- To confirm: "half" and "a month" in OBS_OPS_003 and OBS_OPS_MIT_001 as guides.

## Sources

- Paper, section 5 (claim types), section 6 ("What a test can establish").
- CHANGES.md, version 4.0.1.

