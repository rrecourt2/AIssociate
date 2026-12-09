---
title: Tax
about: CAS_TAX_STRUCTURE_001
---

# Tax

## What it is

The lender relies on the party having no tax bill that it has neither paid nor provided for, and on its cash flow not resting on a tax break that may end or be withdrawn before the loan is repaid. A claim by the tax authority that the accounts do not cover, or a tax holiday that ends during the loan, would show it wrong.

## At a glance

<!-- build:begin glance -->
- **Testable statement:** The party owes no tax it has not provided for, and its cash flow does not depend on a tax position that can be taken away before the loan is repaid.
- **Assessment area:** Cash flow and debt. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Checks:** 4 tests, 1 risk signal, 1 question. With a condition of their own: 1 of 6.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_TAX_004 | test | yes/no |  | Has the party filed every tax return that fell due in the last three years: income tax, value added or sales ... |
| OBS_TAX_006 | test | yes/no |  | Does the party owe tax that is past its due date, or is it paying off tax arrears under a plan agreed with ... |
| OBS_TAX_005 | risk signal | yes/no |  | In the last three years, has the tax authority raised an additional assessment against the party, or is a tax ... |
| OBS_TAX_008 | test | yes/no |  | Does the party save more than about a tenth of a year's profit through a tax holiday, an exemption or a ... |
| OBS_TAX_003 | question | yes/no |  | Does tax arise across a border in the party's dealings: tax withheld on interest, dividends or fees, prices ... |
| OBS_TAX_007 | test | yes/no | OBS_TAX_005 goes against its assumption | Is the full amount that the tax authority claims, with penalties and interest, either paid or provided for in ... |
<!-- build:end -->

## What we know

**How it is tested today.** Overdue tax (OBS_TAX_006) is due at screening, unfiled returns (OBS_TAX_004) at concept. OBS_TAX_005 asks about an assessment or open dispute above about a tenth of profit. A yes there does not go against the statement: it opens OBS_TAX_007, which asks whether everything the tax authority claims is paid or provided for in full. OBS_TAX_008 asks about a tax break that ends before repayment or whose conditions are not met now, and points to [CAS_PROJECTIONS_001](CAS_PROJECTIONS_001.md). OBS_TAX_003 finds tax across a border and points to [CAS_TERM_SHEET_001](CAS_TERM_SHEET_001.md) and [CAS_RELATED_PARTY_001](CAS_RELATED_PARTY_001.md). A new tax return [reopens](../reference/reassessment.md) the topic, since it shows whether a tax break was still claimed.

**In the paper's terms.** A [necessary condition](../reference/testable-statement.md), observed, about the lender's repayment. OBS_TAX_003 is [discovery](../reference/discovery.md). OBS_TAX_005 is a [risk signal](../reference/risk-signal.md): an assessment that is paid or provided for leaves the statement true, and OBS_TAX_007, now the [test](../reference/test.md) it opens, settles that from the accounts and the authority's notice. OBS_TAX_004, OBS_TAX_006 and OBS_TAX_008 are tests. OBS_TAX_004 stays one because a missing return is a breach of tax law and the tax for that year cannot be measured until the return is filed and assessed, so no test could show it provided for. OBS_TAX_006 stays one because overdue tax is a breach of tax law that the authority can collect ahead of the lender, and OBS_TAX_007 looks at the latest audited accounts, which may predate the arrears. OBS_TAX_008 is the test of the second half.

**What its tests can and cannot establish.** The first half speaks of every year still open to assessment; OBS_TAX_004 covers three years and three kinds of tax. A favourable answer to OBS_TAX_005 says nothing of an assessment still to come for a year with no return (paper, section 6). OBS_TAX_007 turns on each claim above the guide and counts only what is paid or provided for in full: a contested claim that is only disclosed is a no, whatever counsel thinks of the outcome, and the provision is set against the authority's notice, not against what a court would decide. OBS_TAX_008 tests conditions not met now, not one missed later in the loan; the new trigger on tax returns brings the check back at each return, though a return shows only whether the break was claimed, not that its conditions were met. Whether the party still pays its debt once a tax break ends is not tested here.

**History.** OBS_TAX_004 replaced an earlier check, tax disputes moved here as OBS_TAX_005 and were reworded because the test gave an adverse finding on almost every sound deal, and a question whose answer nothing used was dropped (CHANGES.md, version 4.0.1). OBS_TAX_008 then asked about an amount that matters, and a yes on a small amount became a no (CHANGES.md, version 4.1.0). The rebuild gave the topic its statement type and basis, made OBS_TAX_005 a risk signal and OBS_TAX_007 the test it opens, and added a trigger on new tax returns (CHANGES.md, version 5.0.0).

## Assumptions and open points

- Not built: asking OBS_TAX_007 after OBS_TAX_006 too. OBS_TAX_006 stays a test, and OBS_TAX_007 reads the latest audited accounts, which may not show current arrears.
- Not built: marking OBS_TAX_004 and OBS_TAX_006 as risk signals. Each is a breach of tax law, and for OBS_TAX_004 no test can show unassessed tax provided for.
- Not built: a test of whether the party still meets its debt service once a tax break ends, like the one [CAS_SECTOR_MARKET_001](CAS_SECTOR_MARKET_001.md) holds for a government measure. It belongs with the projections or a split of this topic, not here.
- To confirm: OBS_TAX_007 as the test of the first half, its reading that a contested claim only disclosed as a contingent liability is a no, and that its answer turns on each claim above the guide while smaller ones are only recorded.
- To confirm: OBS_TAX_005 as a risk signal, so that a large assessment that is fully provided for no longer gives the topic an adverse finding.
- To confirm: OBS_TAX_004 and OBS_TAX_006 kept as tests, although the statement as worded speaks of provision, not of filing or paying on time.
- To confirm: whether OBS_TAX_005 adds together assessments that are each below a tenth of profit.

## Sources

- Paper, section 6.
- CHANGES.md, versions 4.0.1, 4.1.0 and 5.0.0.

