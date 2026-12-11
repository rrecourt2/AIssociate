---
title: Cash flow against debt service
about: CAS_DEBT_SERVICE_001
---

# Cash flow against debt service

<!-- build:begin description -->
The cash a business generates after tax, working capital and maintenance capital spending is what pays its lenders. The topic sets that cash against interest and principal on all its debt, this loan included, using last year's figures, the worst recent year and the base case. It also looks at leverage, cash conversion and any reserve account or sponsor support. The forecast itself is tested under Projections and downside.
<!-- build:end -->

## From EBITDA to the cash that pays lenders

EBITDA, profit before interest, tax, depreciation and amortisation, is the figure most often quoted for what a business earns, and it is a sensible measure of operating performance. It is not the cash available to a lender. Tax has to be paid. Working capital absorbs cash when sales grow or customers pay more slowly. Machines wear out and have to be replaced to keep the business as it is. What remains after these, before interest and repayments, is cash flow available for debt service. Revaluations and other gains without cash are left out, and so is money raised from new debt or new shares, since neither comes from the trade.

Debt service cover is that cash flow divided by the interest and principal due in the same period on all the company's debt: bank loans, leases, shareholder loans that must be repaid, and the proposed loan. The year that matters is the first full year of repayment, because a year in which only interest is paid flatters the figure. A cover of 1.0 means that every unit of cash goes to lenders. Lenders to operating businesses commonly look for about 1.2 or more, which lets cash flow fall by a sixth before a payment is missed. A business with contracted revenue can carry less headroom, and one that sells at market prices needs more.

Take a packaging manufacturer with EBITDA of 50. It pays tax of 6, puts 4 into working capital as sales grow, and spends 10 on keeping its machines running. Cash flow available for debt service is 30. With interest of 8 and repayments of 17, debt service is 25, and the cover is 1.2. Worked out from EBITDA, the same cover would read 2.0, and the business would appear to have far more room than it has.

## A bad year, and the years ahead

Last year's cover shows the present. The question is whether the cash flow would still pay in a bad year. The company's own worst year of the last five is a bad year that has already happened, and setting its cash flow against the coming debt service shows how much room there would be if it came again.

Two features of a business can leave last year's cover sound and a later year short. One is high leverage: European bank supervision uses total debt above about four times EBITDA as one marker of leveraged lending, and lenders elsewhere use similar rules of thumb. The other is profit that does not turn into cash, where cash from operations has stayed well below EBITDA for years because receivables and stock absorb it. In both cases, and for a project or a new business with no record, the test moves to the base case: the lowest yearly cover over the life of the loan, in a case the lender has built or an independent adviser has checked.

Where the cover is thin, a debt service reserve account funded in cash holds the next payment or two and buys time; it does not mend a cash flow that stays short. An owner's written undertaking to pay in cash moves the shortfall to the owner, whose standing then has to be examined. A longer tenor, a grace period or a repayment profile sculpted to the cash flow can change the cover itself.

## How the framework examines it

The assumption is that the company's own cash flow covers all its debt service with room to spare in a bad year. Two questions record last year's cash flow available for debt service and the first full year's debt service. Two tests use them: last year's cover, against a threshold of 1.2, and the worst of five years. Two risk signals, leverage above four times EBITDA (for a corporate) and cash from operations below two thirds of EBITDA, lead to a third test, the lowest cover in the lender's base case, which is asked directly of projects, new businesses and any deal whose repayment rests on a forecast. After an adverse answer, two mitigation checks ask about a funded reserve and an owner's undertaking. The thresholds are indicative.

<!-- build:begin glance -->
- **Assumption:** The party's own cash flow covers the service of all its debt, this loan included, with room to spare in a bad year.
- **Assessment area:** Cash flow and debt. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, observed.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Matters more when:**
  - OBS_COLLATERAL_001 is `unsecured`. Without security the party's cash flow is the only source of repayment.
  - OBS_CASHFLOW_BASIS_001 is `projected`. The cover then rests on a forecast, not on cash that has already been earned.
  - OBS_INVESTOR_ROLE_001 is `subordinated`. Senior lenders are paid first, so the cover has to hold after their debt service.
- **Looked at again when a new source arrives:**
  - Audited financial statements. A new year of cash flow changes the cover, and can be the new worst year.
  - Debt schedule. New or repaid debt changes what falls due.
  - Term sheet. A change in amount, tenor, grace period or repayment profile changes the debt service.
- **Leads to:**
  - [Projections and downside](CAS_PROJECTIONS_001.md), when OBS_DS_004 is no. The downside case shows whether such a year would lead to a missed payment under this loan.
  - [Working capital](CAS_WORKING_CAP_001.md), when OBS_DS_006 is yes. The gap between profit and cash usually sits in receivables and stock.
  - [Support undertaking](CAS_SUPPORT_UNDERTAKING_001.md), when OBS_DS_MIT_003 is yes. The undertaking counts only as far as the lender can enforce it and the giver can pay.
- **Checks:** 2 questions, 3 tests, 2 risk signals, 2 mitigation checks. Conditional: 4 of 9.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_DS_001 | question | number |  | How much cash did the party generate in the last financial year that was free to service debt: cash from ... |
| OBS_DS_002 | question | number |  | How much interest and principal must the party pay on all its debt, this loan included, in the first full ... |
| OBS_DS_003 | test | number |  | How many times did the party's cash flow available for debt service in the last financial year cover the debt ... |
| OBS_DS_008 | test | number | OBS_SECTOR_001 is `project`; or OBS_LIFECYCLE_001 is `greenfield`; or OBS_CASHFLOW_BASIS_001 is `projected`; or OBS_DS_005 or OBS_DS_006 goes against its assumption | In the lender's base case, what is the lowest yearly cover of debt service by cash flow available for debt ... |
| OBS_DS_004 | test | yes/no |  | Would the party's cash flow available for debt service in the worst of the last five financial years have ... |
| OBS_DS_005 | risk signal | number | OBS_SECTOR_001 is `corporate` | What is the party's total debt after this loan, as a multiple of its EBITDA (profit before interest, tax, ... |
| OBS_DS_006 | risk signal | yes/no |  | Over the last three financial years taken together, was the party's cash from operations (before interest and ... |
| OBS_DS_MIT_001 | mitigation check | yes/no | OBS_DS_003 or OBS_DS_008 or OBS_DS_004 goes against its assumption | Do the loan terms require a debt service reserve account that is funded in cash before the first repayment, ... |
| OBS_DS_MIT_003 | mitigation check | yes/no | OBS_DS_003 or OBS_DS_008 or OBS_DS_004 goes against its assumption | Has an owner or sponsor undertaken in writing to pay in cash when the party's cash flow falls short of its ... |
<!-- build:end -->

The forward case, and what a stress does to it, is tested under [Projections and downside](CAS_PROJECTIONS_001.md), to which a worst year that would not have paid leads. A gap between profit and cash usually sits in receivables and stock, examined under [Working capital](CAS_WORKING_CAP_001.md). An owner's undertaking counts only as far as it can be enforced and its giver can pay, which [Support undertaking](CAS_SUPPORT_UNDERTAKING_001.md) checks. "All its debt" is only as complete as [Existing debt](CAS_DEBT_001.md) finds it, and gains without cash are identified under [The accounts](CAS_ACCOUNTS_001.md).

## Limits and open questions

- **The thresholds are conventions.** A cover of 1.2, four times EBITDA, two thirds of EBITDA and five years are guides, and an institution sets its own.
- **The bad year is the company's own.** The worst of five years is not a stated shock, and five years may not include a severe one. An institution can set a longer period or a deeper shock.
- **A modelled shortfall shows fragility, not a default**, and the base-case test is only as good as the base case. The company's own model as received does not count.
- **A later rise in repayments** is not tested here for a business that trades on its record with neither risk signal adverse, since the base case is then not asked for.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic applies once OBS_SECTOR_001 says the credit is corporate or a project. OBS_DS_003 divides OBS_DS_001 by OBS_DS_002. OBS_DS_004 records the worst year's cover in its reason, so the margin is not hidden behind the yes or no (paper, section 5); a no leads to [CAS_PROJECTIONS_001](CAS_PROJECTIONS_001.md). OBS_DS_005 and OBS_DS_006 are [risk signals](../reference/risk-signal.md) with OBS_DS_008 as their test: high leverage, or profit that does not turn into cash, leaves last year's cover possibly sound. OBS_DS_008 counts a single-sum repayment within the life of the loan as debt service, recording the lowest cover in the other years where such a sum decides it, and, when OBS_DS_006 opened it, holds cash conversion at its past rate unless the reason says why. The basis is observed: OBS_DS_004 and OBS_DS_003 decide the topic most directly, and OBS_DS_008 is the one modelled test. OBS_DS_MIT_001 tests a buffer, set against the shortfall without changing the cover; OBS_DS_MIT_003 a transfer that brings a new dependency, checked in [CAS_SUPPORT_UNDERTAKING_001](CAS_SUPPORT_UNDERTAKING_001.md) (paper, section 4 and Annex A.1, rule 7).

**History.** OBS_DS_005 and OBS_DS_008 were added when the financial core was found thin (`bankability/CHANGES.md`, version 4.0.1). OBS_DS_003, OBS_DS_004 and OBS_DS_005 no longer wait for the terms when today's debt already decides them, after a trial in which the test on leverage waited (version 4.1.0). Version 5.0.0 gave the topic its statement type and basis, made OBS_DS_005 and OBS_DS_006 risk signals that open OBS_DS_008, recorded the worst year's cover with OBS_DS_004, and said in the mitigation checks what follows once they hold.

**Open points.**

- Outside the cases that open OBS_DS_008, a rise in repayments later in the tenor is not tested here. Not built: a new trigger for every corporate would add a modelled test to every deal.
- A new or revised base case changes the answer to OBS_DS_008, but `review_when` has no trigger for it. A reading of ours, not built: whether to add one is for the owner.
- To confirm: 1.2 in OBS_DS_003 and OBS_DS_008, four times EBITDA in OBS_DS_005, two thirds in OBS_DS_006, and five years in OBS_DS_004.
- To confirm: OBS_DS_005 and OBS_DS_006 as risk signals, settled by the lowest base-case cover in OBS_DS_008 rather than giving the topic an adverse finding; and that a lender usually has its own base case for a corporate loan by due diligence.
- To confirm: in OBS_DS_008, cash conversion held at the last three years' rate when OBS_DS_006 opens it, and a single-sum repayment counted as debt service rather than refinanced.

**Sources.** Methodology paper, sections 4, 5 and 6, and Annex A.1, rules 1, 3, 5, 6 and 7. `bankability/CHANGES.md`, versions 4.0.1, 4.1.0 and 5.0.0.
