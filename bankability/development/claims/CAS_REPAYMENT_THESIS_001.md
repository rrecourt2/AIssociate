---
title: How the loan is repaid
about: CAS_REPAYMENT_THESIS_001
---

# How the loan is repaid

## What it is

The lender relies on knowing whose cash flow repays the loan, on a second source if it fails, and on the two not failing together. A second way out that would bring in too little when the first fails for its most likely reason shows the claim wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The loan has a first way out in cash flow that can be named and checked, a second way out if that fails, and the two would not fail for the same reason.
- **Pillar:** The opportunity. **Asked of:** deal. **Ideally by:** Screening.
- **Checks:** 4 questions, 4 tests, 2 mitigants. With a condition of their own: 2 of 10.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_WAYOUT_001 | question | text |  | What is the first way out: whose cash flow repays the loan, and what does that cash flow come from? |
| OBS_WAYOUT_002 | question | text |  | How do businesses of this kind, in this country, usually fail to repay their loans? |
| OBS_WAYOUT_003 | test | yes/no |  | Is the cash that repays the loan earned by the borrower itself, and not by a subsidiary, a parent, a sister ... |
| OBS_CASHFLOW_BASIS_001 | test | choice |  | What does the first way out rest on: cash flow the business has already earned, cash flow due under signed ... |
| OBS_WAYOUT_004 | question | text |  | Which few assumptions must hold for the first way out to work (for example a price, a volume, the renewal of ... |
| OBS_WAYOUT_005 | question | text |  | What is the second way out: where would the money come from if the first way out failed (the sale of assets ... |
| OBS_COLLATERAL_001 | test | choice |  | What is the loan secured on: one asset, several assets, the whole business, or nothing? |
| OBS_WAYOUT_006 | test | yes/no |  | If the first way out failed for its most likely reason, would the second way out still bring in enough to ... |
| OBS_WAYOUT_MIT_001 | mitigant | yes/no | OBS_CASHFLOW_BASIS_001 or OBS_COLLATERAL_001 or OBS_WAYOUT_006 goes against its assumption | Has a party whose own income does not depend on the borrower's business promised in writing to pay the lender ... |
| OBS_WAYOUT_MIT_002 | mitigant | yes/no | OBS_WAYOUT_003 goes against its assumption | Is every party that earns the cash bound to the loan as co-borrower or guarantor, or is its cash paid into an ... |
<!-- build:end -->

## What we know

**How it is tested today.** OBS_WAYOUT_001 names the first way out and calls for a `borrows` or `relies_on` link to whoever earns the cash. OBS_WAYOUT_002, OBS_WAYOUT_004 and OBS_WAYOUT_005 ask how such businesses fail, what the first way out assumes, and what the second is. The four tests wait for no other answer: OBS_WAYOUT_003, OBS_CASHFLOW_BASIS_001 on `projected`, OBS_COLLATERAL_001 on `unsecured`, and OBS_WAYOUT_006, which asks whether the second way out still repays if the first fails for its most likely reason. An adverse answer to OBS_WAYOUT_003 opens OBS_WAYOUT_MIT_002, and one to any of the other three tests opens OBS_WAYOUT_MIT_001.

**In the paper's terms.** Our reading: a [robustness claim](../concepts/claim.md) about the lender's repayment, observed and modelled. The four questions are [discovery](../concepts/discovery.md). OBS_WAYOUT_006 is the [claim test](../concepts/claim-test.md). OBS_WAYOUT_003, OBS_CASHFLOW_BASIS_001 and OBS_COLLATERAL_001 are [risk signals](../concepts/risk-signal.md): cash earned in a subsidiary, a projected first way out or an unsecured loan with a sound guarantor can each leave the claim true. Today an adverse answer to any of them marks the claim challenged. OBS_WAYOUT_MIT_001 tests a transfer, and OBS_WAYOUT_MIT_002 a remedy.

**What its tests can and cannot establish.** OBS_WAYOUT_006 tests one cause of failure, as the analyst names it. The claim speaks of every cause, so a yes leaves the others untested (paper, section 6). The yes or no also hides the margin (paper, Annex A.1, rule 6).

**History.** In the first trial, the reviewer judged the challenge to this claim justified (CHANGES.md, version 4.1.0). OBS_COLLATERAL_001 goes against the claim in many sound deals by design (CHANGES.md, version 4.0.1). Until version 4.5.0, OBS_WAYOUT_006 waited for OBS_WAYOUT_001 and OBS_WAYOUT_005 through `after`, the only use of that field in the list. It is now open from the start, and its note still says to name the most likely reason first (CHANGES.md, standard 4.5.0).

## Assumptions and open points

- A guarantor whose income does not depend on the borrower is itself a second way out, yet a yes to OBS_WAYOUT_MIT_001 leaves OBS_WAYOUT_006 as it was. Proposal: that yes reopens OBS_WAYOUT_006, with the guarantee counted once (paper, worked example A).
- Proposal: record the shortfall or surplus of the second way out with the answer to OBS_WAYOUT_006.
- Proposal: make the three risk signals questions that open the mitigants, so that a challenge means a failed test.
- The claim joins a necessary condition, a checkable first way out, with a robustness claim (paper, Annex A.1, rule 1).
- Someone who does credit work should confirm whether an unsecured loan with an independent guarantee is challenged.

## Sources

- Paper, section 6 ("What a test can establish"), worked example A, Annex A.1 (rules 1 and 6).
- CHANGES.md, versions 4.0.1, 4.1.0 and 4.5.0.
