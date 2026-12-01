---
title: Terms
about: CAS_TERM_SHEET_001
---

# Terms

## What it is

The lender relies on each instalment of the loan falling due after the cash to pay it has come in, and on the loan being paid off from that cash by its final maturity. A repayment due before its cash arrives, or a final payment that only a refinancing or a sale can meet, would show this wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The loan's tenor and repayment schedule fit the cash flow that repays it.
- **Pillar:** The facility. **Asked of:** facility. **Ideally by:** Due diligence.
- **Checks:** 3 questions, 3 tests, 1 mitigant. With a condition of their own: 6 of 7.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_TS_011 | question | choice |  | How far have the terms of the facility got on paper: proposed by one side, agreed in a term sheet or heads of ... |
| OBS_TS_002 | test | yes/no | OBS_TS_011 is answered | Does the term sheet state the amount, the currency, the tenor, the grace period, the repayment schedule, the ... |
| OBS_TS_007 | test | yes/no | OBS_TS_011 is answered | Set against a month-by-month cash flow, does any repayment fall due before the cash to pay it has come in ... |
| OBS_TS_008 | test | yes/no | OBS_TS_011 is answered | Does repayment in full depend on a refinancing or a sale at maturity: a bullet, or a final instalment larger ... |
| OBS_TS_004 | question | yes/no | OBS_TS_011 is answered | Are the proposed tenor, grace period and repayment profile within what lenders have agreed for comparable ... |
| OBS_TS_010 | question | yes/no | OBS_TS_011 is answered | Does the price of the loan (margin and fees together) meet the return the lender requires for a credit of ... |
| OBS_TS_MIT_001 | mitigant | yes/no | OBS_TS_008 goes against its assumption | Do the loan terms require the borrower to use surplus cash to prepay this loan (a cash sweep), so that the ... |
<!-- build:end -->

## What we know

**How it is tested today.** OBS_TS_011 asks whether the terms are proposed, agreed or signed. Its tests and questions wait until it is answered, and so do [CAS_COVENANT_DESIGN_001](../claims/CAS_COVENANT_DESIGN_001.md) and [CAS_CONDITIONS_001](../claims/CAS_CONDITIONS_001.md). The fit is tested by OBS_TS_007, timing against a monthly or quarterly cash flow, and OBS_TS_008, reliance on a refinancing or a sale. A yes to OBS_TS_008 opens the cash sweep OBS_TS_MIT_001 and leads to [CAS_PROJECTIONS_001](../claims/CAS_PROJECTIONS_001.md). OBS_TS_004 (comparable loans) and OBS_TS_010 (price) are questions, with no assumption: they count only if two facts answer one differently, and the claim is then contested.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md) for the lender's repayment on time. The basis is both: a schedule set against a cash flow that is mostly a forecast, and terms observed on paper. OBS_TS_011 is [discovery](../concepts/discovery.md). OBS_TS_007 and OBS_TS_008 are [claim tests](../concepts/claim-test.md), and OBS_TS_MIT_001 is a [mitigant](../concepts/mitigant.md) test, a remedy that shrinks the final payment. OBS_TS_002 is a [risk signal](../concepts/risk-signal.md): a main term left open means the fit cannot yet be tested, not that it fails. Today a no to it marks the claim challenged. OBS_TS_004 reads as a risk signal that the list keeps as a question. OBS_TS_010 concerns another objective, the lender's own return.

**What its tests can and cannot establish.** OBS_TS_007 speaks of every instalment over the tenor, but its note asks for the fine cash flow over the grace period, the ramp-up and one full season only. Where the cash flow is projected, an adverse answer is a result under the model's assumptions, not an observation (paper, section 6). A yes hides how short the cash is, and in which month (paper, section 5). Answers on proposed terms hold only for those terms.

**History.** OBS_TS_007 and OBS_TS_008 replaced a check on terms "appropriate for the risk profile" (CHANGES.md, version 4.0.1). OBS_TS_011 replaced a yes/no check on an agreed term sheet, whose honest no at screening left 24 checks unasked (CHANGES.md, version 4.2.1).

## Assumptions and open points

- Our reading: the wait for OBS_TS_011 is for a minimum input, written terms, not merely for another check (paper, Annex A.4).
- Proposal: give OBS_TS_004 an assumption and mark it as a signal with OBS_TS_007 and OBS_TS_008 in `tested_by`.
- Proposal: move OBS_TS_010 to a claim on the lender's return. Its `why` says it does not test the borrower.

## Sources

- Paper, section 5, section 6, Annex A.4.
- CHANGES.md, versions 4.0.1 and 4.2.1.
