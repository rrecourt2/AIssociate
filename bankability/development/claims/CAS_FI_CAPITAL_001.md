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

**How it is tested today.** The indicator belongs to a bank's own cash-flow pillar (FRAMEWORK.md, section 5) and applies when OBS_SECTOR_001 is `financial_institution`. OBS_FIC_001 opens it at screening. Three tests can show the minimum breached: headroom below two points (OBS_FIC_002), uncovered bad loans written off (OBS_FIC_006) and the business plan (OBS_FIC_005). Each opens the mitigant OBS_FIC_MIT_001, on shareholders bound in writing to add capital. OBS_FIC_003, on payouts, can also go against the claim, but opens no mitigant. A no to OBS_FIC_006 points to [CAS_FI_PORTFOLIO_001](CAS_FI_PORTFOLIO_001.md).

**In the paper's terms.** Our reading: a [robustness claim](../concepts/claim.md), observed and modelled, about the lender's repayment and the institution's obligation to its regulator. OBS_FIC_001 and OBS_FIC_004 are [discovery](../concepts/discovery.md). OBS_FIC_002, OBS_FIC_006 and OBS_FIC_005 are [claim tests](../concepts/claim-test.md). In OBS_FIC_002 the shock is a fixed two points of risk-weighted assets. OBS_FIC_003 is a [risk signal](../concepts/risk-signal.md): a generous payout says where to look, and the capital can still suffice. Today its adverse answer marks the claim challenged. OBS_FIC_MIT_001 tests a [mitigant](../concepts/mitigant.md), a remedy.

**What its tests can and cannot establish.** No check states the losses the book is likely to bring. OBS_FIC_006 takes only today's uncovered bad loans, not losses still to come in performing loans. Its one yes or no hides whether restructured loans were added, as its note asks. A modelled breach shows fragility, not that the regulator will act (paper, section 6). A yes to OBS_FIC_MIT_001 shows a binding promise, not that the shareholders can pay: [CAS_GROUP_LINK_001](CAS_GROUP_LINK_001.md) asks that.

**History.** The two-point reference point of OBS_FIC_002 was listed for a credit reviewer to confirm, and the quality of capital was named as a gap that no check asks (CHANGES.md, version 4.0.1).

## Assumptions and open points

- Proposal: read OBS_FIC_003 as a risk signal, so that an aggressive payout no longer marks the claim challenged by itself.
- Proposal: record OBS_FIC_006 as the headroom left after the write-off, with and without restructured loans (paper, section 5).
- OBS_FIC_005 already counts capital committed in writing. After it has gone against the claim, a yes to OBS_FIC_MIT_001 needs a commitment beyond that, and its question does not say so.
- The quality of capital is still not tested. OBS_FIC_001 asks for the tier 1 ratio only in its note.
- To confirm: whether two points of risk-weighted assets is a sound guide for headroom.

## Sources

- Paper, sections 5 and 6.
- FRAMEWORK.md, section 5.
- CHANGES.md, version 4.0.1.

