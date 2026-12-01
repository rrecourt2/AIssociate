---
title: Tax
about: CAS_TAX_STRUCTURE_001
---

# Tax

## What it is

The lender relies on the party having no tax bill that it has neither paid nor provided for, and on its cash flow not resting on a tax break that may end or be withdrawn before the loan is repaid. A claim by the tax authority that the accounts do not cover, or a tax holiday that ends during the loan, would show it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The party owes no tax it has not provided for, and its cash flow does not depend on a tax position that can be taken away before the loan is repaid.
- **Pillar:** Cash flow and debt. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Checks:** 4 tests, 1 question, 1 mitigant. With a condition of their own: 1 of 6.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_TAX_004 | test | yes/no |  | Has the party filed every tax return that fell due in the last three years: income tax, value added or sales ... |
| OBS_TAX_006 | test | yes/no |  | Does the party owe tax that is past its due date, or is it paying off tax arrears under a plan agreed with ... |
| OBS_TAX_005 | test | yes/no |  | In the last three years, has the tax authority raised an additional assessment against the party, or is a tax ... |
| OBS_TAX_008 | test | yes/no |  | Does the party save more than about a tenth of a year's profit through a tax holiday, an exemption or a ... |
| OBS_TAX_003 | question | yes/no |  | Does tax arise across a border in the party's dealings: tax withheld on interest, dividends or fees, prices ... |
| OBS_TAX_007 | mitigant | yes/no | OBS_TAX_005 goes against its assumption | Is the full amount that the tax authority claims, with penalties and interest, either paid or provided for in ... |
<!-- build:end -->

## What we know

**How it is tested today.** Overdue tax (OBS_TAX_006) is due at screening, unfiled returns (OBS_TAX_004) at concept. OBS_TAX_005 asks about an assessment or open dispute above about a tenth of profit. Once it has gone against the claim, OBS_TAX_007 asks whether the amount claimed is paid or provided for. OBS_TAX_008 asks about a tax break that ends before repayment or whose conditions are not met now, and points to [CAS_PROJECTIONS_001](CAS_PROJECTIONS_001.md). OBS_TAX_003 finds tax across a border and points to [CAS_TERM_SHEET_001](CAS_TERM_SHEET_001.md) and [CAS_RELATED_PARTY_001](CAS_RELATED_PARTY_001.md).

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed, about the lender's repayment. OBS_TAX_003 is [discovery](../concepts/discovery.md). OBS_TAX_004, OBS_TAX_006 and OBS_TAX_005 are [risk signals](../concepts/risk-signal.md): each shows an exposure, and the claim still holds if what is owed is provided for. Today each adverse answer marks the claim challenged. OBS_TAX_007 is held as a [mitigant](../concepts/mitigant.md), but in the paper's terms it is the [claim test](../concepts/claim-test.md) of the first half: a no shows tax owed that is not provided for. OBS_TAX_008 is the claim test of the second half.

**What its tests can and cannot establish.** The first half speaks of every year still open to assessment; OBS_TAX_004 covers three years and three kinds of tax. A favourable answer to OBS_TAX_005 says nothing of an assessment still to come for a year with no return (paper, section 6). OBS_TAX_007 sets the party's own estimate against the authority's notice, not against what a court would decide. OBS_TAX_008 tests conditions not met now, not one missed later in the loan.

**History.** OBS_TAX_004 replaced an earlier check, tax disputes moved here as OBS_TAX_005 and were reworded because the test challenged almost every sound deal, and a question whose answer nothing used was dropped (CHANGES.md, version 4.0.1). OBS_TAX_008 then asked about an amount that matters, and a yes on a small amount became a no (CHANGES.md, version 4.1.0).

## Assumptions and open points

- Proposal: treat OBS_TAX_007 as the claim test of the first half, asked after an adverse answer to OBS_TAX_006 too.
- Proposal: then mark OBS_TAX_004, OBS_TAX_005 and OBS_TAX_006 as signals, with OBS_TAX_007 in `tested_by`.
- To confirm: whether OBS_TAX_005 adds together assessments that are each below a tenth of profit.
- Proposal: a [reassessment](../concepts/reassessment.md) of OBS_TAX_008 at each date on which a regime's conditions are measured.

## Sources

- Paper, section 6.
- CHANGES.md, versions 4.0.1 and 4.1.0.

