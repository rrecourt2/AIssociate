---
title: Cash flow against debt service
about: CAS_DEBT_SERVICE_001
---

# Cash flow against debt service

<!-- build:begin description -->
The cash a business generates after tax, working capital and maintenance capital spending is what pays its lenders. The topic sets that cash against interest and principal on all its debt, this loan included, using last year's figures, the worst recent year and the base case. It also looks at leverage, cash conversion and any reserve account or sponsor support. The forecast itself is tested under Projections and downside.
<!-- build:end -->

## How the framework examines it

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

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** The topic applies once OBS_SECTOR_001 says the credit is corporate or a project. OBS_DS_001 and OBS_DS_002 give last year's cash flow available for debt service and the first full year's debt service. OBS_DS_003 divides one by the other and goes against the statement below 1.2. OBS_DS_004 asks whether the worst of five years would have paid, and records that year's cover so the margin shows; a no leads to [CAS_PROJECTIONS_001](CAS_PROJECTIONS_001.md). OBS_DS_005 (leverage above four times EBITDA, for a corporate) and OBS_DS_006 (cash from operations below two thirds of EBITDA) are risk signals that open OBS_DS_008. OBS_DS_008 asks the lowest yearly cover in the lender's base case over the life of the loan, for a project, a greenfield business, a projected basis, or when either risk signal goes the wrong way; it counts a single-sum repayment within the life of the loan as debt service, recording the lowest cover in the other years where such a sum decides it, and, when OBS_DS_006 opened it, holds cash conversion at its past rate unless the reason says why it will do better. An adverse answer to OBS_DS_003, OBS_DS_008 or OBS_DS_004 asks for a funded reserve (OBS_DS_MIT_001) or an owner's written undertaking (OBS_DS_MIT_003).

**In the paper's terms.** The framework holds a [resilience assumption](../reference/testable-statement.md) (`statement_type: resilience_assumption`), because it says what a bad year would do. Its basis is observed (`basis: observed`): OBS_DS_004, the party's own worst year, decides the topic most directly, with OBS_DS_003; OBS_DS_008 is the one modelled test. The lender's repayment from the primary source of repayment is at stake. OBS_DS_001 and OBS_DS_002 are questions ([discovery](../reference/discovery.md)). OBS_DS_003, OBS_DS_004 and OBS_DS_008 are [tests](../reference/test.md). OBS_DS_005 and OBS_DS_006 are [risk signals](../reference/risk-signal.md) with OBS_DS_008 as their test: high leverage, or profit that does not turn into cash, leaves last year's cash cover possibly sound, and a lender's base case shows whether a later year falls short. OBS_DS_MIT_001 tests a buffer, set against the shortfall the test found without changing the cover; OBS_DS_MIT_003 a transfer that brings a new dependency, checked in [CAS_SUPPORT_UNDERTAKING_001](CAS_SUPPORT_UNDERTAKING_001.md) (paper, section 4 and Annex A.1, rule 7).

**What its tests can and cannot establish.** OBS_DS_003 sets last year's cash against one later year's debt service. The bad year of OBS_DS_004 is the party's own worst year in five, not a stated shock; five years is a guide and an institution can set a longer period or a deeper shock (paper, Annex A.1, rule 3). OBS_DS_004 now records the worst year's cover, so the margin is no longer hidden behind the yes or no (paper, section 5). A modelled shortfall in OBS_DS_008 shows fragility, not a default (paper, section 6), and its answer is only as good as the base case: the party's model as received does not count. For a corporate with a historical basis and neither risk signal adverse, a rise in repayments later in the tenor is still not tested here. "All its debt" holds only as far as [CAS_DEBT_001](CAS_DEBT_001.md) finds it complete.

**History.** OBS_DS_005 and OBS_DS_008 were added when the financial core was found thin (CHANGES.md, version 4.0.1). OBS_DS_003, OBS_DS_004 and OBS_DS_005 no longer wait for the terms when today's debt already decides them, after a trial in which the test on leverage waited (CHANGES.md, version 4.1.0). The rebuild gave the topic its statement type and basis, made OBS_DS_005 and OBS_DS_006 risk signals that open OBS_DS_008, recorded the worst year's cover with OBS_DS_004, and said in the mitigation checks what follows once they hold (CHANGES.md, version 5.0.0).

**Open points.**

- Outside the cases that open OBS_DS_008, a rise in repayments later in the tenor is not tested here. Not built: a new trigger for every corporate would add a modelled test to every deal.
- A new or revised base case changes the answer to OBS_DS_008, but `review_when` has no trigger for it. A reading of ours, not built: whether to add one is for the owner.
- To confirm: 1.2 in OBS_DS_003 and OBS_DS_008, four times EBITDA in OBS_DS_005, two thirds in OBS_DS_006, and five years in OBS_DS_004.
- To confirm: OBS_DS_005 and OBS_DS_006 as risk signals, settled by the lowest base-case cover in OBS_DS_008 rather than giving the topic an adverse finding; and that a lender usually has its own base case for a corporate loan by due diligence.
- To confirm: in OBS_DS_008, cash conversion held at the last three years' rate when OBS_DS_006 opens it, and a single-sum repayment counted as debt service rather than refinanced.

**Sources.**

- Paper, section 4, section 5, section 6, Annex A.1, rules 1, 3, 5, 6 and 7.
- CHANGES.md, versions 4.0.1, 4.1.0 and 5.0.0.

