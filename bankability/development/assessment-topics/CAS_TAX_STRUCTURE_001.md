---
title: Tax
about: CAS_TAX_STRUCTURE_001
---

# Tax

<!-- build:begin description -->
Tax reaches cash flow through a bill that has been neither paid nor provided for, or through a relief that ends before the loan is repaid. The questions are whether returns have been filed and tax paid on time, what assessments or disputes are open and whether the accounts provide for them, and whether any tax holiday or reduced rate will last. Cross-border withholding and transfer pricing are examined too.
<!-- build:end -->

## How tax reaches the cash flow

Tax rarely decides a loan on its own, but it can take cash at the worst moment and from a direction that the projections do not show. The first signs are administrative. A business that has not filed its returns has years that stay open to assessment for amounts nobody can yet measure, and a company that is not registered with the tax authority in its own name has, in effect, filed nothing. Overdue tax is more telling still. A business short of cash often stops paying the tax authority before it stops paying anyone else. It is then, in effect, borrowing from the state without its consent, and the state can often collect faster than a lender, through its own powers of seizure and, in many jurisdictions, with a preferred claim in insolvency. Tax payable that grows from year to year in the balance sheet, and penalties and interest on tax in the income statement, show it before the company says so.

Assessments and disputes are common, and a large one is not in itself bad news. Tax authorities audit, ask for more than was declared, and settle. What matters is whether the amount claimed, with penalties and interest, is already in the figures the loan is sized on: paid, or provided for in the accounts. A claim the company contests and only discloses as a contingent liability is not provided for, however confident its advisers are, and a provision is the company's own estimate, best read against the amount in the authority's notice.

## Reliefs that end

Many investments are made under a tax holiday, an exemption or a reduced rate, granted for a period or on conditions such as a level of investment, of employment or of exports. Such a relief is a real part of the return, and also a cliff in the cash flow. Suppose a packaging manufacturer in an export zone earns a profit before tax of 20 million a year and pays no income tax under a holiday granted while it exports most of its output. At a standard rate of 30% the holiday is worth 6 million a year. With cash flow of 22 million against debt service of 12 million, cover is about 1.8. When the holiday ends, or the export condition is missed in a weak year, cover falls to about 1.3 with nothing else changed. A projection that charges no tax for the life of the loan overstates every year after the relief ends.

A relief is not always mentioned. Comparing the tax actually paid with the standard rate on the profit is a quick way to find one: a wide gap suggests that a special regime is at work, or that losses carried forward or other reliefs are used, and is worth asking about.

## Tax across a border

Tax withheld on interest, dividends or fees takes cash on its way to the lender or on its way up from a subsidiary. Where interest on the new loan will cross a border, the rate of withholding tax and the clause that says who bears it, usually a gross-up that makes the borrower pay it on top, are terms of the loan. Prices and loans between related companies in different countries are among the matters tax authorities challenge most often, and an adjustment years later can bring a large assessment with it.

## How the framework examines it

The condition has two halves: no tax owed that is not paid or provided for, and no reliance on a tax position that can be taken away before the loan is repaid. Three tests can contradict it on their own: returns not filed, tax overdue, and a relief worth more than about a tenth of a year's profit that ends during the loan or whose conditions are not met now. An assessment or dispute above about a tenth of profit is a risk signal, not a finding: it opens the test of whether everything claimed is paid or provided for in full. A question on tax across a border opens the terms and related parties. There is no mitigation check.

<!-- build:begin glance -->
- **Condition:** The party owes no tax it has not provided for, and its cash flow does not depend on a tax position that can be taken away before the loan is repaid.
- **Assessment area:** Cash flow and debt. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_LIFECYCLE_001 is `distressed`. A business short of cash often stops paying the tax authority before it stops paying anyone else.
  - OBS_BORROWER_003 is yes. In a group, prices and loans between companies in different countries draw the tax authorities' attention.
  - OBS_CASHFLOW_BASIS_001 is `projected`. Projected cash flow may count on a tax holiday or a reduced rate that does not last.
- **Looked at again when a new source arrives:**
  - Tax clearance. A clearance certificate is good for a short time only.
  - Regulatory document. A notice or an assessment from the tax authority changes what is owed.
  - Audited financial statements. New accounts show new tax provisions and contingent liabilities.
  - Tax returns. A new return shows the tax charged and whether a tax holiday or reduced rate was still claimed.
- **Leads to:**
  - [Liquidity](CAS_LIQUIDITY_001.md), when OBS_TAX_006 is yes. Tax arrears are a sign that cash is short.
  - [Litigation and disputes](CAS_LITIGATION_001.md), when OBS_TAX_005 is yes. An open tax dispute is a claim against the party like any other.
  - [Projections and downside](CAS_PROJECTIONS_001.md), when OBS_TAX_008 is yes. The projections have to charge tax in full from the day the regime ends.
  - [Terms](CAS_TERM_SHEET_001.md), when OBS_TAX_003 is yes. Who bears tax withheld on interest paid to the lender is a term of the loan.
  - [Related parties](CAS_RELATED_PARTY_001.md), when OBS_TAX_003 is yes. Prices and loans between the party and related parties abroad are tested there.
- **Checks:** 4 tests, 1 risk signal, 1 question. Conditional: 1 of 6.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_TAX_004 | test | yes/no |  | Has the party filed every tax return that fell due in the last three years: income tax, value added or sales ... |
| OBS_TAX_006 | test | yes/no |  | Does the party owe tax that is past its due date, or is it paying off tax arrears under a plan agreed with ... |
| OBS_TAX_005 | risk signal | yes/no |  | In the last three years, has the tax authority raised an additional assessment against the party, or is a tax ... |
| OBS_TAX_008 | test | yes/no |  | Does the party save more than about a tenth of a year's profit through a tax holiday, an exemption or a ... |
| OBS_TAX_003 | question | yes/no |  | Does tax arise across a border in the party's dealings: tax withheld on interest, dividends or fees, prices ... |
| OBS_TAX_007 | test | yes/no | OBS_TAX_005 goes against its assumption | Is the full amount that the tax authority claims, with penalties and interest, either paid or provided for in ... |
<!-- build:end -->

Tax arrears send the question of cash to [Liquidity](CAS_LIQUIDITY_001.md), and an open dispute is a claim against the party like any other under [Litigation and disputes](CAS_LITIGATION_001.md). [Projections and downside](CAS_PROJECTIONS_001.md) has to charge tax in full from the day a relief ends. Who bears tax withheld on interest is settled under [Terms](CAS_TERM_SHEET_001.md), and prices and loans between related parties abroad are tested under [Related parties](CAS_RELATED_PARTY_001.md).

## Limits and open questions

- **Three years, three taxes.** The condition covers all tax owed, and so every year still open to assessment, while the filing test covers only three years and three kinds of tax: income tax, value added or sales tax and payroll taxes. A clean answer on assessments says nothing of tax still to be assessed for a year with no return.
- **Provided for means in full.** A contested claim that is only disclosed counts as not provided for, whatever counsel expects, and the provision is set against the authority's notice rather than against what a court might decide. Some will find this strict.
- **A relief lost later.** The test catches a relief that ends during the loan or whose conditions are not met now. A condition missed in a later year shows only when the next tax return arrives, and a return shows that a relief was claimed, not that its conditions were met.
- **The effect on debt service.** Whether the party still meets its debt service once a relief ends is not tested here; it belongs with the projections.
- **Indicative thresholds.** About a tenth of a year's profit, for assessments and for reliefs, is a guide. Whether several smaller assessments should be added together is undecided.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** OBS_TAX_006 is due at screening and OBS_TAX_004 at concept. OBS_TAX_005 is a [risk signal](../reference/risk-signal.md): an assessment that is paid or provided for leaves the condition true, and OBS_TAX_007, the [test](../reference/test.md) it opens, settles that from the accounts and the authority's notice, claim by claim above the guide. OBS_TAX_004 stays a test because a missing return is a breach of tax law and the tax for that year cannot be measured until the return is filed and assessed, so no test could show it provided for. OBS_TAX_006 stays a test because overdue tax is a breach the authority can collect ahead of the lender, and OBS_TAX_007 reads the latest audited accounts, which may predate the arrears. OBS_TAX_008 is the test of the second half; it points to [CAS_PROJECTIONS_001](CAS_PROJECTIONS_001.md). OBS_TAX_003 is [discovery](../reference/discovery.md) and points to [CAS_TERM_SHEET_001](CAS_TERM_SHEET_001.md) and [CAS_RELATED_PARTY_001](CAS_RELATED_PARTY_001.md). A new tax return [reopens](../reference/reassessment.md) the topic, since it shows whether a relief was still claimed. A favourable answer to OBS_TAX_005 says nothing of an assessment still to come for a year with no return (paper, section 6).

**History.** OBS_TAX_004 replaced an earlier check; tax disputes moved here as OBS_TAX_005 and were reworded because the test gave an adverse finding on almost every sound deal; and a question whose answer nothing used was dropped (`bankability/CHANGES.md`, version 4.0.1). OBS_TAX_008 then asked about an amount that matters, and a yes on a small amount became a no (version 4.1.0). Version 5.0.0 gave the topic its statement type and basis, made OBS_TAX_005 a risk signal and OBS_TAX_007 the test it opens, and added a trigger on new tax returns.

**Open points.**

- Not built: asking OBS_TAX_007 after OBS_TAX_006 too. OBS_TAX_006 stays a test, and OBS_TAX_007 reads the latest audited accounts, which may not show current arrears.
- Not built: marking OBS_TAX_004 and OBS_TAX_006 as risk signals. Each is a breach of tax law, and for OBS_TAX_004 no test can show unassessed tax provided for.
- Not built: a test of whether the party still meets its debt service once a tax break ends, like the one [CAS_SECTOR_MARKET_001](CAS_SECTOR_MARKET_001.md) holds for a government measure. It belongs with the projections or a split of this topic, not here.
- To confirm: OBS_TAX_007 as the test of the first half, its reading that a contested claim only disclosed as a contingent liability is a no, and that its answer turns on each claim above the guide while smaller ones are only recorded.
- To confirm: OBS_TAX_005 as a risk signal, so that a large assessment that is fully provided for no longer gives the topic an adverse finding.
- To confirm: OBS_TAX_004 and OBS_TAX_006 kept as tests, although the statement as worded speaks of provision, not of filing or paying on time.
- To confirm: whether OBS_TAX_005 adds together assessments that are each below a tenth of profit.

**Sources.** Methodology paper, section 6. `bankability/CHANGES.md`, versions 4.0.1, 4.1.0 and 5.0.0.
