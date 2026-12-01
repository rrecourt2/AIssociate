---
title: Cash flow against debt service
about: CAS_DEBT_SERVICE_001
---

# Cash flow against debt service

## What it is

The lender relies on the party's own cash flow to pay the interest and principal on all its debt, this loan included, with room left over in a bad year. A thin cover last year or in the base case, or a recent bad year that could not have paid, would show it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The party's own cash flow covers the service of all its debt, this loan included, with room to spare in a bad year.
- **Pillar:** Cash flow and debt. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Checks:** 2 questions, 5 tests, 2 mitigants. With a condition of their own: 4 of 9.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_DS_001 | question | number |  | How much cash did the party generate in the last financial year that was free to service debt: cash from ... |
| OBS_DS_002 | question | number |  | How much interest and principal must the party pay on all its debt, this loan included, in the first full ... |
| OBS_DS_003 | test | number |  | How many times did the party's cash flow available for debt service in the last financial year cover the debt ... |
| OBS_DS_008 | test | number | OBS_SECTOR_001 is `project`; or OBS_LIFECYCLE_001 is `greenfield`; or OBS_CASHFLOW_BASIS_001 is `projected` | In the lender's base case, what is the lowest yearly cover of debt service by cash flow available for debt ... |
| OBS_DS_004 | test | yes/no |  | Would the party's cash flow available for debt service in the worst of the last five financial years have ... |
| OBS_DS_005 | test | number | OBS_SECTOR_001 is `corporate` | What is the party's total debt after this loan, as a multiple of its EBITDA (profit before interest, tax, ... |
| OBS_DS_006 | test | yes/no |  | Over the last three financial years taken together, was the party's cash from operations (before interest and ... |
| OBS_DS_MIT_001 | mitigant | yes/no | OBS_DS_003 or OBS_DS_008 or OBS_DS_004 goes against its assumption | Do the loan terms require a debt service reserve account that is funded in cash before the first repayment, ... |
| OBS_DS_MIT_003 | mitigant | yes/no | OBS_DS_003 or OBS_DS_008 or OBS_DS_004 goes against its assumption | Has an owner or sponsor undertaken in writing to pay in cash when the party's cash flow falls short of its ... |
<!-- build:end -->

## What we know

**How it is tested today.** The indicator applies once OBS_SECTOR_001 says the credit is corporate or a project. OBS_DS_001 and OBS_DS_002 give last year's cash flow available for debt service and the first full year's debt service. OBS_DS_003 divides one by the other and goes against the claim below 1.2. For a project, a greenfield business or a projected basis, OBS_DS_008 asks the lowest cover in the lender's base case. OBS_DS_004 asks whether the worst of five years would have paid; a no leads to [CAS_PROJECTIONS_001](CAS_PROJECTIONS_001.md). OBS_DS_005 (leverage) and OBS_DS_006 (cash against EBITDA) are tests too. An adverse answer to OBS_DS_003, OBS_DS_008 or OBS_DS_004 asks for a funded reserve (OBS_DS_MIT_001) or an owner's written undertaking (OBS_DS_MIT_003).

**In the paper's terms.** Our reading: a [robustness claim](../concepts/claim.md) on both bases: OBS_DS_008 is modelled, the other tests observed. The lender's repayment from the first way out is at stake. OBS_DS_001 and OBS_DS_002 are [discovery](../concepts/discovery.md). OBS_DS_003, OBS_DS_008 and OBS_DS_004 are [claim tests](../concepts/claim-test.md). OBS_DS_005 and OBS_DS_006 are [risk signals](../concepts/risk-signal.md): high leverage leaves the cover possibly sound. Today their adverse answer marks the claim challenged. OBS_DS_MIT_001 tests a buffer, and OBS_DS_MIT_003 a transfer that brings a new dependency (paper, Annex A.1, rule 7).

**What its tests can and cannot establish.** OBS_DS_003 sets last year's cash against one later year's debt service. The bad year is the party's own worst year, not a stated shock whose severity the institution sets (paper, Annex A.1, rule 3). A yes or no to OBS_DS_004 hides the margin and the point of failure (paper, section 5). A modelled shortfall shows fragility, not a default (paper, section 6). "All its debt" holds only as far as [CAS_DEBT_001](CAS_DEBT_001.md) finds it complete.

**History.** OBS_DS_005 and OBS_DS_008 were added when the financial core was found thin (CHANGES.md, version 4.0.1). OBS_DS_003, OBS_DS_004 and OBS_DS_005 no longer wait for the terms when today's debt already decides them, after a trial in which the test on leverage waited (CHANGES.md, version 4.1.0).

## Assumptions and open points

- Proposal: treat OBS_DS_005 and OBS_DS_006 as risk signals.
- Proposal: record with OBS_DS_004 how far cash flow could fall before the cover reaches 1.0.
- Outside the cases of OBS_DS_008, a rise in repayments later in the tenor is not tested here.
- To confirm: 1.2, four times EBITDA, and two thirds in OBS_DS_006.

## Sources

- Paper, section 5, section 6, Annex A.1, rules 3 and 7.
- CHANGES.md, versions 4.0.1 and 4.1.0.

