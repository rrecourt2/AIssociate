---
title: How the loan is repaid
about: CAS_REPAYMENT_THESIS_001
---

# How the loan is repaid

## What it is

The lender relies on knowing whose cash flow repays the loan, on a second source if it fails, and on the two not failing together. A secondary source of repayment that would bring in too little when the first fails for its most likely reason shows the statement wrong.

## At a glance

<!-- build:begin glance -->
- **Testable statement:** The loan has a primary source of repayment in cash flow that can be named and checked, a secondary source of repayment if that fails, and the two would not fail for the same reason.
- **Assessment area:** The opportunity. **Asked of:** deal. **Ideally by:** Screening.
- **Statement type:** resilience assumption, modelled.
- **Checks:** 4 questions, 4 tests, 2 mitigation checks. With a condition of their own: 2 of 10.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_WAYOUT_001 | question | text |  | What is the primary source of repayment: whose cash flow repays the loan, and what does that cash flow come ... |
| OBS_WAYOUT_002 | question | text |  | How do businesses of this kind, in this country, usually fail to repay their loans? |
| OBS_WAYOUT_003 | test | yes/no |  | Is the cash that repays the loan earned by the borrower itself, and not by a subsidiary, a parent, a sister ... |
| OBS_CASHFLOW_BASIS_001 | test | choice |  | What does the primary source of repayment rest on: cash flow the business has already earned, cash flow due ... |
| OBS_WAYOUT_004 | question | text |  | Which few assumptions must hold for the primary source of repayment to work (for example a price, a volume, ... |
| OBS_WAYOUT_005 | question | text |  | What is the secondary source of repayment: where would the money come from if the primary source of repayment ... |
| OBS_COLLATERAL_001 | test | choice |  | What is the loan secured on: one asset, several assets, the whole business, or nothing? |
| OBS_WAYOUT_006 | test | yes/no |  | If the primary source of repayment failed for its most likely reason, would the secondary source of repayment ... |
| OBS_WAYOUT_MIT_001 | mitigation check | yes/no | OBS_CASHFLOW_BASIS_001 or OBS_COLLATERAL_001 or OBS_WAYOUT_006 goes against its assumption | Has a party whose own income does not depend on the borrower's business promised in writing to pay the lender ... |
| OBS_WAYOUT_MIT_002 | mitigation check | yes/no | OBS_WAYOUT_003 goes against its assumption | Is every party that earns the cash bound to the loan as co-borrower or guarantor, or is its cash paid into an ... |
<!-- build:end -->

## What we know

**How it is tested today.** OBS_WAYOUT_001 names the primary source of repayment and calls for a `borrows` or `relies_on` relationship to whoever earns the cash. OBS_WAYOUT_002, OBS_WAYOUT_004 and OBS_WAYOUT_005 ask how such businesses fail, what the primary source of repayment assumes, and what the second is. The four tests wait for no other answer: OBS_WAYOUT_003, OBS_CASHFLOW_BASIS_001 on `projected`, OBS_COLLATERAL_001 on `unsecured`, and OBS_WAYOUT_006, which asks whether the secondary source of repayment still repays if the first fails for its most likely reason, and records the case, what the secondary source of repayment would bring in after the costs of a sale and claims that rank ahead (reusing OBS_SECASSET_004 for an asset), what would then be owed and the date, so that the margin shows. Each test now says what not knowing means. An adverse answer to OBS_WAYOUT_003 opens OBS_WAYOUT_MIT_002, and one to any of the other three tests opens OBS_WAYOUT_MIT_001. A yes to OBS_WAYOUT_MIT_001 reopens the topic, and OBS_WAYOUT_006 is answered again with the promise counted once. Once OBS_WAYOUT_MIT_002 holds, OBS_WAYOUT_003 is answered again: a co-borrower then counts as a borrower, while a guarantee or an account the lender controls leaves it as it was.

**In the paper's terms.** A [resilience assumption](../reference/testable-statement.md) about the lender's repayment: what a failure of the primary source of repayment would do to the second (paper, section 5). Its basis is modelled, after OBS_WAYOUT_006, which decides it as a case under assumptions; OBS_WAYOUT_003, OBS_CASHFLOW_BASIS_001 and OBS_COLLATERAL_001 are observed. The four questions are [discovery](../reference/discovery.md). All four tests are [tests](../reference/test.md). An earlier reading took OBS_WAYOUT_003, OBS_CASHFLOW_BASIS_001 and OBS_COLLATERAL_001 for [risk signals](../reference/risk-signal.md), since cash earned in a subsidiary, a projected primary source of repayment or an unsecured loan with a sound guarantor can each leave the statement true. They stay tests because no test in this topic settles their exposure: the tests that would are in CAS_GROUP_LINK_001 and CAS_PROJECTIONS_001, and OBS_WAYOUT_006, which would settle an unsecured loan, is asked of every deal and cannot wait for OBS_COLLATERAL_001. OBS_COLLATERAL_001 goes against the statement in many sound deals by design, so that the mitigation check is asked. OBS_WAYOUT_MIT_001 tests a transfer to an independent party, whose promise is examined on its own relationship; OBS_WAYOUT_MIT_002 a remedy where the party that earns the cash becomes a co-borrower, after which OBS_WAYOUT_003 is answered again, and otherwise binds that party or its cash to the loan without changing that answer: [mitigation checks](../reference/mitigation-measure.md) (paper, section 4).

**What its tests can and cannot establish.** OBS_WAYOUT_006 tests one cause of failure, as the analyst names it. The statement speaks of every cause, so a yes leaves the others untested (paper, section 6). Its margin shows only in the reason, not as a figure of its own (paper, Annex A.1, rule 6). The most likely reason, and what an asset would fetch then, are judgments. An adverse answer to OBS_WAYOUT_003 or OBS_CASHFLOW_BASIS_001 says where the primary source of repayment cannot yet be checked, not that it fails.

**History.** In the first trial, the reviewer judged the adverse finding on this topic justified (CHANGES.md, version 4.1.0). OBS_COLLATERAL_001 goes against the statement in many sound deals by design (CHANGES.md, version 4.0.1). Until version 4.5.0, OBS_WAYOUT_006 waited for OBS_WAYOUT_001 and OBS_WAYOUT_005 through `after`, the only use of that field in the framework. It is now open from the start, and its note still says to name the most likely reason first (CHANGES.md, version 4.5.0). The topic now has a statement type and a basis, each test says what not knowing means, OBS_WAYOUT_006 records its margin in the reason, both mitigation checks say what follows once they hold, and a yes to OBS_WAYOUT_MIT_001 reopens the topic (CHANGES.md, version 5.0.0).

## Assumptions and open points

- The statement joins a necessary condition, a checkable primary source of repayment, with a resilience assumption (paper, Annex A.1, rule 1). Not split here: a split needs another topic.
- Proposal not built: make OBS_WAYOUT_003, OBS_CASHFLOW_BASIS_001 and OBS_COLLATERAL_001 questions or risk signals, so that an adverse finding means a failed test. No test in this topic settles their exposure, and the tests that would are asked elsewhere or of every deal.
- Proposal not built as a check: the shortfall or surplus of the secondary source of repayment as a figure beside OBS_WAYOUT_006. It would be asked of every deal; the note asks for both amounts in the reason instead.
- To confirm: whether OBS_COLLATERAL_001 should give the topic an adverse finding on an unsecured loan with an independent guarantee.
- To confirm: whether a projected primary source of repayment (OBS_CASHFLOW_BASIS_001) and cash earned by another company (OBS_WAYOUT_003) should give the topic an adverse finding, as they do on every project and every holding company.
- To confirm: the basis modelled, although three of the four tests are observed.
- To confirm: that a party bound as co-borrower counts as the borrower when OBS_WAYOUT_003 is answered again, while a guarantee from it leaves OBS_WAYOUT_003 against the statement (note of OBS_WAYOUT_MIT_002).
- To confirm: that OBS_WAYOUT_006 counts what the secondary source of repayment brings in after the costs of a sale and claims that rank ahead, at what would then be owed (its note).

## Sources

- Paper, sections 4 to 6, worked example A, Annex A.1 (rules 1, 6 and 7).
- CHANGES.md, versions 4.0.1, 4.1.0, 4.5.0 and 5.0.0.
