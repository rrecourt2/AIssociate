---
title: Interest rate and price risk
about: CAS_RATE_PRICE_RISK_001
---

# Interest rate and price risk

## What it is

The lender relies on the party still servicing its debt if interest rates rise or if the price of a commodity it holds or has sold forward moves against it. Cash flow that no longer covers debt service after a stated rise in rates, or a loss on an open position too large to carry, would show it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** A rise in interest rates, or a move in commodity prices against the party's stock and forward contracts, would not stop the party from servicing its debt.
- **Pillar:** Liquidity and financial risks. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Checks:** 2 questions, 4 tests, 2 mitigants. With a condition of their own: 4 of 8.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_RATE_001 | question | number |  | What share of the party's debt, the proposed loan included, carries a floating rate or falls due for ... |
| OBS_RATE_002 | test | yes/no |  | If interest rates rose by three percentage points, would the party's operating cash flow of the last full ... |
| OBS_PRICE_001 | question | yes/no |  | Does the party buy or sell a commodity whose price is set on a market and changes from day to day? |
| OBS_PRICE_002 | test | yes/no | OBS_PRICE_001 is yes | Taken at its seasonal peak, is the party's open price position (stock that is neither sold nor hedged, and ... |
| OBS_PRICE_003 | test | yes/no |  | Do the accounts or the party's position reports show futures, options or forward contracts that are larger ... |
| OBS_PRICE_004 | test | yes/no | OBS_PRICE_001 is yes | In the last five years, has a buyer or a supplier walked away from a forward contract at a fixed price with ... |
| OBS_RATE_003 | mitigant | yes/no | OBS_RATE_002 goes against its assumption | Has the party fixed or capped the interest rate on enough of its floating-rate debt, by a swap, a cap or a ... |
| OBS_PRICE_005 | mitigant | yes/no | OBS_PRICE_002 or OBS_PRICE_003 goes against its assumption | Does the party have a written price-risk policy with position limits, and does someone who does not trade ... |
<!-- build:end -->

## What we know

**How it is tested today.** On rates, OBS_RATE_001 records the share of debt whose cost follows the market, and OBS_RATE_002 asks, before any hedge, whether last year's operating cash flow covers debt service after a rise of three points. A no opens OBS_RATE_003. On prices, a yes to OBS_PRICE_001 opens the open position at the seasonal peak (OBS_PRICE_002) and forward contracts that were not honoured (OBS_PRICE_004). OBS_PRICE_003, on derivatives larger than the physical business, is asked whatever OBS_PRICE_001 says. An adverse answer to OBS_PRICE_002 or OBS_PRICE_003 opens the policy on limits (OBS_PRICE_005).

**In the paper's terms.** Our reading: a [robustness claim](../concepts/claim.md), modelled, on the lender's repayment, with two [drivers](../concepts/driver.md). OBS_RATE_001 and OBS_PRICE_001 are [discovery](../concepts/discovery.md). OBS_RATE_002 is the [claim test](../concepts/claim-test.md) on rates. OBS_PRICE_002, OBS_PRICE_003 and OBS_PRICE_004 are [risk signals](../concepts/risk-signal.md): a loss above a year's operating profit, speculation or a buyer who walked away leave the party possibly able to pay. Today their adverse answer marks the claim challenged. OBS_RATE_003 reruns the rate test with the hedge in place, as the paper's [mitigant](../concepts/mitigant.md) test does (paper, section 6).

**What its tests can and cannot establish.** The price side has no claim test: nothing asks whether debt service holds after the price move. OBS_RATE_002 takes one shock on one year's cash flow, and its yes/no hides the headroom. No check moves rates and prices together, though the indicator notes that a trader finances its stock with short-term debt (paper, Annex A.1, rule 3, on joint effects). OBS_PRICE_003 is a search: a no counts only as far as the search could have found the contracts (paper, section 6).

**History.** OBS_RATE_002 is answered on today's debt as soon as it goes against the assumption, without waiting for the terms of the loan (CHANGES.md, version 4.1.0).

## Assumptions and open points

- Proposal: add a claim test of debt service after the price move used in OBS_PRICE_002, and mark OBS_PRICE_002 as a signal with `tested_by` naming it, as OBS_FX_008 is marked (CHANGES.md, version 4.5.0).
- Proposal: for a party whose stock is financed with floating-rate or short-term debt, test a rise in rates and a fall in the price together.
- To confirm: the guides of three percentage points (OBS_RATE_002) and a move of a fifth (OBS_PRICE_002).

## Sources

- Paper, section 5 (claim types), section 6 (the five kinds, "What a test can establish"), Annex A.1 (rule 3).
- CHANGES.md, versions 4.1.0 and 4.5.0.

