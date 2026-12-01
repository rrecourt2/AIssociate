---
title: Bank: capital
about: CAS_FI_CAPITAL_001
---

# Bank: capital

## What it is

The lender relies on a lending institution having enough capital to take the losses its loans are likely to bring without falling below what its regulator requires. Thin headroom above that minimum, a hole left by bad loans that are not provided for, or a plan whose growth uses up the capital would show it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The institution's capital can absorb the losses its loan book is likely to bring and still stay above the regulatory minimum.
- **Pillar:** Cash flow and debt. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Applies only when:** OBS_SECTOR_001 is `financial_institution`.
- **Checks:** 2 questions, 4 tests, 1 mitigant. With a condition of their own: 1 of 7.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_FIC_001 | question | number |  | What is the institution's total capital adequacy ratio (regulatory capital as a percentage of risk-weighted ... |
| OBS_FIC_002 | test | number |  | By how many percentage points does the total capital adequacy ratio exceed the minimum the regulator requires ... |
| OBS_FIC_006 | test | yes/no |  | If the non-performing loans that are not covered by provisions were written off against capital today, would ... |
| OBS_FIC_003 | test | choice |  | Set against its profit and its capital headroom, how much has the institution paid out to its shareholders ... |
| OBS_FIC_005 | test | yes/no |  | Does the institution's business plan keep its capital adequacy ratio above the regulatory minimum in every ... |
| OBS_FIC_004 | question | yes/no |  | Does part of the institution's regulatory capital consist of subordinated debt (tier 2 capital)? |
| OBS_FIC_MIT_001 | mitigant | yes/no | OBS_FIC_002 or OBS_FIC_006 or OBS_FIC_005 goes against its assumption | Have the shareholders bound themselves in writing to pay in new capital of a stated amount by a stated date ... |
<!-- build:end -->

## What we know

**How it is tested today.** The indicator applies when OBS_SECTOR_001 is `financial_institution`. OBS_FIC_001 opens it at screening. An adverse answer to OBS_FIC_002 (headroom under two points), OBS_FIC_006 (the ratio after the bad loans not provided for are written off) or OBS_FIC_005 (the business plan) opens the mitigant OBS_FIC_MIT_001, on shareholders bound in writing to add capital. OBS_FIC_003, on payouts, can also go against the claim, and opens no mitigant. A no to OBS_FIC_006 points to [CAS_FI_PORTFOLIO_001](CAS_FI_PORTFOLIO_001.md).

**In the paper's terms.** Our reading: a [robustness claim](../concepts/claim.md), observed and modelled, about the lender's repayment and the institution's obligation to its regulator. OBS_FIC_001 and OBS_FIC_004 are [discovery](../concepts/discovery.md). OBS_FIC_006 and OBS_FIC_005 are [claim tests](../concepts/claim-test.md). OBS_FIC_002 and OBS_FIC_003 are [risk signals](../concepts/risk-signal.md): thin headroom is measured against a fixed guide, not against the losses this book is likely to bring, and a generous payout says where to look. The claim can still be true after either. Only a negative answer to OBS_FIC_002, below the minimum, contradicts it. Today both mark the claim challenged. OBS_FIC_MIT_001 tests a [mitigant](../concepts/mitigant.md), a buffer: new capital, after which the test is run again (paper, Annex A.1).

**What its tests can and cannot establish.** No check states the losses the book is likely to bring. OBS_FIC_006 takes today's uncovered bad loans, not losses still to come in performing loans, and its yes or no hides the second count with restructured loans that its note asks for. A modelled breach shows fragility, not an actual breach (paper, section 6). A yes to OBS_FIC_MIT_001 shows a binding promise, not that the shareholders can pay: [CAS_GROUP_LINK_001](CAS_GROUP_LINK_001.md) asks that.

**History.** The two-point guide of OBS_FIC_002 was listed for a credit reviewer to confirm, and the quality of capital was named as a gap (CHANGES.md, version 4.0.1).

## Assumptions and open points

- Proposal: mark OBS_FIC_002 and OBS_FIC_003 as signals, with OBS_FIC_006 in `tested_by`.
- Proposal: record OBS_FIC_006 as the headroom left after the write-off, with and without restructured loans (paper, section 5).
- Our reading: OBS_FIC_005 already counts capital committed in writing, so after it has gone against the claim, a yes to OBS_FIC_MIT_001 needs a commitment beyond that. Its question does not say so.
- The quality of capital is still not tested. OBS_FIC_001 asks for the tier 1 ratio only in its note.

## Sources

- Paper, sections 5 and 6, and Annex A.1.
- CHANGES.md, version 4.0.1.

