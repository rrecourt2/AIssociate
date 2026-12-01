---
title: Insurance
about: CAS_COVERAGE_001
---

# Insurance

## What it is

The lender relies on insurance to pay for a loss too large for the party to carry, such as the destruction of its plant or a large claim by others. A loss of that size that no policy in force covers, or that the insurer would not pay, shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** A loss the party could not absorb is insured, and the insurer would pay.
- **Pillar:** Business. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Checks:** 2 questions, 5 tests. With a condition of their own: 5 of 7.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_INS_001 | question | yes/no |  | Does the party hold insurance? |
| OBS_INS_002 | question | choice | OBS_INS_001 is yes | Which kinds of insurance does the party hold? |
| OBS_INS_005 | test | yes/no |  | Do the policy schedules, or a confirmation from the insurer or the broker, show that the party's policies are ... |
| OBS_INS_003 | test | yes/no | OBS_INS_001 is yes | Do the sums insured cover the cost of replacing the party's operating assets as new, and at least twelve ... |
| OBS_INS_004 | test | yes/no | OBS_INS_001 is yes | Do the policies exclude, or leave uninsured, a peril that could stop the party's operations at its sites (for ... |
| OBS_INS_006 | test | yes/no | OBS_INS_001 is yes | Is the insurer that carries the property and business interruption cover rated investment grade for financial ... |
| OBS_INS_007 | test | yes/no | OBS_INS_001 is yes | In the last five years, has an insurer refused a claim by the party, paid less than was claimed after a ... |
<!-- build:end -->

## What we know

**How it is tested today.** The indicator applies to a corporate or a project credit (OBS_SECTOR_001). OBS_INS_001 opens the topic. OBS_INS_005, on policies in force and paid, does not wait for it, so the topic cannot close on one answer (FRAMEWORK.md, section 6): a party with no policy answers it no. A yes to OBS_INS_001 opens OBS_INS_002, on the kinds held, and four tests: sums insured against replacement cost and a year of gross profit (OBS_INS_003), an excluded peril (OBS_INS_004), the insurer's strength (OBS_INS_006) and refused claims or cancelled cover (OBS_INS_007). No mitigant follows a challenge.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed. The lender's repayment is at stake. OBS_INS_001 and OBS_INS_002 are [discovery](../concepts/discovery.md). OBS_INS_005, OBS_INS_004 and OBS_INS_003 are [claim tests](../concepts/claim-test.md): each shows a loss that would fall on the party, though OBS_INS_003 contradicts the claim only where the uninsured part exceeds what the party could absorb. OBS_INS_006 and OBS_INS_007 are [risk signals](../concepts/risk-signal.md): a weaker insurer or an earlier dispute does not show that this insurer would refuse. Today both mark the claim challenged. Insurance is itself a transfer (paper, section 4), so the indicator tests a [mitigant](../concepts/mitigant.md).

**What its tests can and cannot establish.** Full [coverage](../concepts/coverage.md) needs the sites, their hazards and the liabilities, each set against every policy's exclusions and deductibles. No check sizes what the party could absorb, so the claim is read through two fixed proxies: replacement cost and a year of gross profit. Liability cover has no test of its limit.

## Assumptions and open points

- Proposal: a discovery check on the largest loss the party could absorb from its cash and undrawn lines, against which OBS_INS_003 and OBS_INS_004 are read.
- Proposal: treat OBS_INS_006 and OBS_INS_007 as risk signals.
- OBS_OPS_MIT_002 in [CAS_OPERATIONS_001](CAS_OPERATIONS_001.md) asks nearly what OBS_INS_003 asks, for one site and for the time a rebuild takes, and leads here. To confirm whether one answer should serve both.
- Proposal: a [reassessment](../concepts/reassessment.md) check at each renewal date that OBS_INS_005 records.
- To confirm: whether a year of gross profit and investment grade are the guides a lender uses.

## Sources

- Paper, sections 4, 5 and 6.
- FRAMEWORK.md, section 6.

