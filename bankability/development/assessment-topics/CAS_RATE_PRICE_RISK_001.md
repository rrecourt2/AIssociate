---
title: Interest rate and price risk
about: CAS_RATE_PRICE_RISK_001
---

# Interest rate and price risk

<!-- build:begin description -->
Floating-rate debt and open commodity positions tie a business to markets it does not control. The topic tests whether debt service would survive a rise in interest rates, and an adverse move in the price of a commodity that the business holds in stock or has sold forward. It also asks whether its positions in futures and forwards are larger than its physical trade requires.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Assumption:** A rise in interest rates, or a move in commodity prices against the party's stock and forward contracts, would not stop the party from servicing its debt.
- **Assessment area:** Liquidity and financial risks. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, modelled.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Matters more when:**
  - OBS_VALUE_CHAIN_001 is `trader`. A trader lives on the difference between two prices and finances its stock with short-term debt.
  - OBS_SECTOR_002 is `agribusiness`. A crop is bought in one season and sold over the year, at prices that move in between.
  - OBS_VALUE_CHAIN_001 is `primary_producer`. A primary producer sells at the price the market gives on the day.
- **Looked at again when a new source arrives:**
  - Debt schedule. New debt, or debt that has been refinanced, changes the share that follows the market rate.
  - Hedging document. A new hedge, or one that has run off, changes what is covered.
  - Audited financial statements. The notes on derivatives and on stock show the positions at a new date.
  - Term sheet. The amount, the rate basis or the repayments of the proposed loan may have changed, and the tests on rates and prices are answered again on its terms.
- **Leads to:**
  - [Cash flow against debt service](CAS_DEBT_SERVICE_001.md), when OBS_RATE_002 or OBS_PRICE_006 is no. The cover for debt service is too thin to take a rise in rates. The cash flow does not carry the debt after the price move.
  - [Working capital](CAS_WORKING_CAP_001.md), when OBS_PRICE_002 is yes. Stock that is not sold is also financed, usually with short-term debt.
  - [Internal controls](CAS_INTERNAL_CONTROLS_001.md), when OBS_PRICE_005 is no. Trading without limits that someone else checks is a gap in control.
- **Checks:** 3 questions, 3 tests, 2 risk signals, 2 mitigation checks. Conditional: 6 of 10.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_RATE_001 | question | number |  | What share of the party's debt, the proposed loan included, carries a floating rate or falls due for ... |
| OBS_RATE_002 | test | yes/no |  | If interest rates rose by three percentage points, would the party's operating cash flow of the last full ... |
| OBS_RATE_004 | question | number | OBS_RATE_002 is answered | In the case of OBS_RATE_002, how many times would the party's operating cash flow of the last full year cover ... |
| OBS_PRICE_001 | question | yes/no |  | Does the party buy or sell a commodity whose price is set on a market and changes from day to day? |
| OBS_PRICE_002 | risk signal | yes/no | OBS_PRICE_001 is yes | Taken at its seasonal peak, is the party's open price position (stock that is neither sold nor hedged, and ... |
| OBS_PRICE_003 | test | yes/no |  | Do the accounts or the party's position reports show futures, options or forward contracts that are larger ... |
| OBS_PRICE_004 | risk signal | yes/no | OBS_PRICE_001 is yes | In the last five years, has a buyer or a supplier walked away from a forward contract at a fixed price with ... |
| OBS_PRICE_006 | test | yes/no | OBS_PRICE_002 or OBS_PRICE_004 goes against its assumption | If the price moved by a fifth against the party's open position at its seasonal peak, could the party still ... |
| OBS_RATE_003 | mitigation check | yes/no | OBS_RATE_002 goes against its assumption | Has the party fixed or capped the interest rate on enough of its floating-rate debt, by a swap, a cap or a ... |
| OBS_PRICE_005 | mitigation check | yes/no | OBS_PRICE_002 or OBS_PRICE_003 or OBS_PRICE_006 goes against its assumption | Does the party have a written price-risk policy with position limits, and does someone who does not trade ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** On rates, OBS_RATE_001 records the share of debt whose cost follows the market, and OBS_RATE_002 asks, before any hedge, whether last year's operating cash flow covers debt service after a rise of three points; OBS_RATE_004 records the cover in the same case. A no to OBS_RATE_002 opens OBS_RATE_003, the hedge or fixed rate, which reruns that case with the hedge in place. On prices, a yes to OBS_PRICE_001 opens the open position at the seasonal peak (OBS_PRICE_002) and forward contracts that were not honoured (OBS_PRICE_004). An adverse answer to either opens OBS_PRICE_006: after a move of a fifth against that position, with the forward contracts that might not be honoured counted as open, can the party still pay the next twelve months of debt service from a year's cash flow less the loss, unrestricted cash and the lines it could still draw? OBS_PRICE_003, on derivatives larger than the physical business, is asked whatever OBS_PRICE_001 says. An adverse answer to OBS_PRICE_002, OBS_PRICE_003 or OBS_PRICE_006 opens the policy on limits (OBS_PRICE_005), after which OBS_PRICE_006 is answered again with the position at its limit, or OBS_PRICE_003 again against the limit reports.

**In the paper's terms.** A [resilience assumption](../reference/testable-statement.md), modelled, on the lender's repayment, with two [risk drivers](../reference/risk-driver.md): rates and the price of the commodity. OBS_RATE_001 and OBS_PRICE_001 are [discovery](../reference/discovery.md), and OBS_RATE_004 records the margin of OBS_RATE_002. OBS_RATE_002 and OBS_PRICE_006 are the modelled [tests](../reference/test.md) on each risk driver. OBS_PRICE_002 and OBS_PRICE_004 are [risk signals](../reference/risk-signal.md): a loss above a year's operating profit, or a buyer who walked away, leaves the party possibly able to pay, and both name OBS_PRICE_006, which takes them together. OBS_PRICE_003 stays a test, and the only observed one: speculation is a practice, not a position, and a case run on the positions of one date cannot show that positions the traders choose later would not contradict the statement. OBS_RATE_003 and OBS_PRICE_005 are [mitigation checks](../reference/mitigation-measure.md): the first reruns the rate case with the hedge (paper, section 6), the second caps the position and calls for the price test, or OBS_PRICE_003, again on a new date.

**What its tests can and cannot establish.** Each modelled test takes one shock on one year's cash flow, at a guide severity the institution can change. OBS_RATE_004 shows the headroom on rates; on prices the headroom is in the reason of OBS_PRICE_006, not in a figure of its own. No check moves rates and prices together, though the topic notes that a trader finances its stock with short-term debt (paper, Annex A.1, rule 3, on joint effects). OBS_PRICE_003 is a search: a no counts only as far as the search could have found the contracts (paper, section 6). A hedge or a swap moves the risk to the bank that wrote it, which no check here examines.

**History.** OBS_RATE_002 is answered on today's debt as soon as it goes against the assumption, without waiting for the terms of the loan (CHANGES.md, version 4.1.0). The rebuild gave the topic its statement type and basis, added the price test OBS_PRICE_006 with OBS_PRICE_002 and OBS_PRICE_004 as its risk signals, recorded the margin of the rate test in OBS_RATE_004, said what follows each mitigation check, and added the term sheet as a reason for review (CHANGES.md, version 5.0.0).

**Open points.**

- Not built: a joint test of a rise in rates and a fall in the price for a party whose stock is financed with floating-rate or short-term debt. The two risk drivers are separate and need not move together, and how far to combine them is a choice of scenario for the institution; the two cases recorded give the inputs for it.
- Not built: a figure for the headroom of OBS_PRICE_006. Its reason records the loss, the cash and lines counted and the debt service; a figure can be added if the reasons show it is needed.
- To confirm: the guides of three percentage points (OBS_RATE_002) and a move of a fifth (OBS_PRICE_002 and OBS_PRICE_006).
- To confirm: the new test OBS_PRICE_006, in particular that it counts unrestricted cash and the lines still drawable after the move, leaves out of the debt service the short-term lines that the sale of the stock repays, and treats as open the forward contracts whose other side would gain by walking away once one has walked away before.
- To confirm: OBS_PRICE_002 and OBS_PRICE_004 as risk signals that OBS_PRICE_006 settles, and the new margin OBS_RATE_004.
- To confirm: that OBS_PRICE_003, read before as a risk signal, should stay a test with OBS_PRICE_005 as its mitigation check.

**Sources.**

- Paper, section 4 (several exposures to one risk driver, mitigation measures), section 5 (statement types), section 6 (the five kinds, "What a test can establish"), Worked example A, Annex A.1 (rules 3, 6 and 7).
- CHANGES.md, versions 4.1.0, 4.5.0 and 5.0.0.

