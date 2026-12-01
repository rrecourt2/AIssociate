---
title: Liquidity
about: CAS_LIQUIDITY_001
---

# Liquidity

## What it is

The lender relies on the party having the cash to pay all it owes over the next twelve months, month by month, without having to borrow again. A monthly forecast in which cash runs out, once blocked cash and lines a bank can cancel are left out, would show it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The party can pay everything that falls due in the next twelve months from its free cash, its committed credit lines and the cash its business brings in, without new borrowing, even in its weakest month.
- **Pillar:** Liquidity and financial risks. **Asked of:** borrower, repayment_source, guarantor. **Ideally by:** Due diligence.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Checks:** 1 question, 4 tests, 1 mitigant. With a condition of their own: 1 of 6.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_LIQ_006 | question | number |  | How much cash and bank deposits does the party hold today that it is free to use to pay its own debts? |
| OBS_LIQ_007 | test | yes/no |  | Does a month-by-month cash forecast for the next twelve months show the party paying everything that falls ... |
| OBS_LIQ_008 | test | yes/no |  | Is about a fifth or more of the cash in the party's balance sheet out of its reach: pledged or blocked in ... |
| OBS_LIQ_003 | test | yes/no |  | Is every undrawn credit line that the party counts on for the next twelve months committed: the bank is bound ... |
| OBS_LIQ_004 | test | yes/no |  | In the last two years, has the party paid wages, taxes or suppliers late for lack of cash, or needed money ... |
| OBS_LIQ_MIT_001 | mitigant | yes/no | OBS_LIQ_007 goes against its assumption | Is the shortfall covered by money that is promised in writing and has not been counted: a signed undertaking ... |
<!-- build:end -->

## What we know

**How it is tested today.** OBS_LIQ_006, due at screening, records the free cash. OBS_LIQ_008 tests whether cash out of reach was left out, and OBS_LIQ_003 whether every line counted on is committed. The note of OBS_LIQ_007 leaves out cash and lines that fail those two, so they shape the inputs of the monthly forecast it asks for. An adverse answer there opens the one mitigant, OBS_LIQ_MIT_001, whose yes calls for a `supports` or `lends_to` link. OBS_LIQ_004 looks back two years.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md) for repayment over the coming year, modelled: its one claim test is a forecast. OBS_LIQ_006 is [discovery](../concepts/discovery.md). OBS_LIQ_007 is the one [claim test](../concepts/claim-test.md). OBS_LIQ_008, OBS_LIQ_003 and OBS_LIQ_004 are [risk signals](../concepts/risk-signal.md): blocked cash, an uncommitted line or past late payments leave the claim, worded on free cash and committed lines, possibly true. Today their adverse answer marks the claim challenged. OBS_LIQ_MIT_001 is a [mitigant](../concepts/mitigant.md) test of a buffer.

**What its tests can and cannot establish.** OBS_LIQ_007 runs on the lender's base case: a yes says nothing of a weaker year, and hides the lowest balance its note asks to record. Treating cash as blocked is an interpretation: its basis belongs with the fact (paper, section 5; [Fact and interpretation](../concepts/fact-and-interpretation.md)). The claim speaks of everything that falls due: full coverage needs the forecast reconciled to the debt schedule and to reported debt (paper, section 5). For a guarantor, OBS_LIQ_007, OBS_LIQ_004 and the mitigant are not asked, so the claim can stand on risk signals alone.

**History.** OBS_LIQ_006 replaced a yes or no on "cash reserves", and two questions whose answer nothing used were dropped (CHANGES.md, version 4.0.1). OBS_LIQ_004 had been asked only where there were no cash reserves, and is now always asked (CHANGES.md, version 3.0.1).

## Assumptions and open points

- Proposal: test the lowest balance under a shock the institution chooses, as the paper's customer example does under a stated loss (paper, section 6, Example A).
- Proposal: mark OBS_LIQ_008 and OBS_LIQ_003 as signals with `tested_by` naming OBS_LIQ_007, as OBS_FX_008 is marked (CHANGES.md, version 4.5.0). A guarantor is not asked OBS_LIQ_007, so there the signal would never be settled.
- To confirm: whether a guarantor's liquidity needs a test of its own here, or belongs to [CAS_GUARANTOR_CAPACITY_001](CAS_GUARANTOR_CAPACITY_001.md).
- To confirm: the guide of a fifth of cash out of reach in OBS_LIQ_008.

## Sources

- Paper, section 5 (claim types, the blocked-cash example), section 6, Example A.
- CHANGES.md, versions 3.0.1, 4.0.1 and 4.5.0.

