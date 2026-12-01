---
title: Projections and downside
about: CAS_PROJECTIONS_001
---

# Projections and downside

## What it is

The lender relies on a forecast whose assumptions can be traced to the party's own past, and on debt service still being paid when revenue, margin and timing turn out as bad as the party has already seen. A downside case of that depth in which a payment is missed would show it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The projections rest on assumptions that can be checked against the party's own record, and debt service is still paid when revenue, margin and timing are as bad as the party has seen.
- **Pillar:** Cash flow and debt. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Checks:** 3 questions, 5 tests. With a condition of their own: 4 of 8.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_PROJ_001 | question | yes/no |  | Has the party prepared financial projections (a financial model, a business plan with figures, or a budget ... |
| OBS_PROJ_002 | question | choice | OBS_PROJ_001 is yes | What period do the projections cover? |
| OBS_PROJ_003 | test | yes/no | OBS_PROJ_001 is yes | Are the assumptions behind the projections written down, so that each can be checked against a source: ... |
| OBS_PROJ_004 | test | yes/no | OBS_PROJ_001 is yes | Has someone independent of the party, and of whoever built the projections, reviewed them: the arithmetic of ... |
| OBS_PROJ_005 | test | choice | OBS_PROJ_001 is yes | How do the revenue growth and the margin in the projections compare with what the party achieved in the last ... |
| OBS_PROJ_008 | test | yes/no |  | Did the party's revenue or operating profit in the last financial year fall short of its own budget or ... |
| OBS_PROJ_006 | test | yes/no |  | Is all debt service still paid when due in a downside case that sets revenue, margin and timing no better ... |
| OBS_PROJ_007 | question | number |  | By what share can revenue fall below the base case, with costs behaving as they did in the party's past, ... |
<!-- build:end -->

## What we know

**How it is tested today.** The indicator has no condition. OBS_PROJ_001 opens the topic. A yes opens OBS_PROJ_002 and three tests: written assumptions (OBS_PROJ_003), an independent review (OBS_PROJ_004), and growth and margin against the last five years (OBS_PROJ_005). A no does not close the topic: last year's budget (OBS_PROJ_008), the downside case (OBS_PROJ_006) and the room for a fall in revenue (OBS_PROJ_007) are asked either way. OBS_PROJ_006 stays open until a downside case is run. A no to it points to [CAS_TERM_SHEET_001](CAS_TERM_SHEET_001.md), where the loan can still be reshaped. No mitigant follows.

**In the paper's terms.** Our reading: a [robustness claim](../concepts/claim.md) about the lender's repayment, observed in its first half and modelled in its second. OBS_PROJ_001, OBS_PROJ_002 and OBS_PROJ_007 are [discovery](../concepts/discovery.md). OBS_PROJ_003 and OBS_PROJ_006 are [claim tests](../concepts/claim-test.md): a no to either contradicts one half of the claim as worded. OBS_PROJ_004, OBS_PROJ_005 and OBS_PROJ_008 are [risk signals](../concepts/risk-signal.md): an unreviewed forecast, one above the party's best years, or a missed budget says where to look, and the downside case can still pass. Today each adverse answer marks the claim challenged. OBS_PROJ_007 is the margin that the paper asks a claim test to record (paper, section 6), held as a separate question.

**What its tests can and cannot establish.** A yes to OBS_PROJ_006 shows payments met in one scenario, the party's worst of five years, and nothing of a deeper shock. The paper leaves severity to the institution (paper, section 5). OBS_PROJ_007 gives the margin for revenue only, not for margin or timing. A period in OBS_PROJ_002 that stops before the final repayment leaves the last years untested, and no check acts on it. A yes to OBS_PROJ_003 says the assumptions can be checked, not that they were.

**History.** The claim was rewritten to say what a lender relies on, and a downside check asked elsewhere in version 3 is now asked as OBS_PROJ_006 (CHANGES.md, version 4.0.1).

## Assumptions and open points

- Proposal: record OBS_PROJ_007 as the margin of OBS_PROJ_006, with the year in which it is lowest.
- Proposal: a test that the projections and the downside case reach the final repayment of this loan.
- The downside looks back five years, while OBS_MARKET_002 in [CAS_SECTOR_MARKET_001](CAS_SECTOR_MARKET_001.md) looks back ten and points here. To confirm which horizon to use.
- To confirm: whether the party's own model may settle OBS_PROJ_006. The list counts it only as supporting.

## Sources

- Paper, sections 5 and 6.
- CHANGES.md, version 4.0.1.

