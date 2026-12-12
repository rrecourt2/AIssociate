---
title: Interest rate and price risk
about: CAS_RATE_PRICE_RISK_001
---

# Interest rate and price risk

<!-- build:begin description -->
Floating-rate debt and open commodity positions tie a business to markets it does not control. The topic tests whether debt service would survive a rise in interest rates, and an adverse move in the price of a commodity that the business holds in stock or has sold forward. It also asks whether its positions in futures and forwards are larger than its physical trade requires.
<!-- build:end -->

## Debt whose cost follows the market

A loan at a floating rate costs whatever the reference rate plus the margin comes to at each reset. Short-term debt at a fixed rate behaves in much the same way, because it is renewed at the rate of the day. The share of debt that follows the market is therefore the starting point, and it is often larger than the borrower's own description suggests, since overdrafts and seasonal lines are easily left out.

A rise in rates works on interest only, so its effect depends on how heavily the business is borrowed and how thin its cover already is. Take a company with operating cash flow of 30 million and debt service of 20 million, of which 6 million is interest on 100 million of floating-rate debt. A rise of three percentage points adds 3 million. Cover falls from 1.5 to about 1.3: uncomfortable, and perhaps close to a covenant, but paid. The same rise on a company whose cover was 1.1 leaves it short.

An interest rate swap, a cap or a switch to a fixed rate fixes or limits the cost of the debt it covers for as long as it runs. A hedge that ends before the loan covers only its own years, and a swap passes the risk to the bank that wrote it, which then has to pay when rates are high.

## Holding a commodity between two prices

A business that buys a crop at harvest and sells it over the year, or that sells forward at a fixed price before it has bought the goods, holds an open position: goods or commitments whose value moves with a market price until they are sold or hedged. Traders, processors and primary producers live with this as a matter of course. What matters is the size of the position at its seasonal peak, against the profit and the cash that would have to absorb a move. A year-end balance sheet rarely shows that peak.

Two things make the exposure larger than the stock report suggests. A forward contract fixes the price only as long as the other side performs, and when prices move sharply buyers and suppliers do walk away. And a business may hold futures, options or forwards larger than its physical trade, or in goods it does not deal in. That is no longer cover for its trade but a bet on the market, and the positions of one date say little about those its traders may take next month.

The two effects often compound for the same business, because its stock is usually financed with short-term debt that follows the market rate, and a borrowing base shrinks as the price of the stock it finances falls.

## What limits the damage

Hedging on an exchange or with a bank fixes the price of the stock that is hedged, apart from basis differences, though margin calls on an exchange position can strain cash when prices move. A written policy that sets position limits, with someone outside trading checking them each month, bounds the open position over time rather than on one date. A limit is only as good as its record: one that was raised each time it was reached does not bound anything.

## How the framework examines it

The assumption is tested on two risk drivers, each with a modelled test on a year of cash flow. On rates the test applies a rise of three percentage points before any hedge, and a question records the cover. On prices, a commodity business is asked two risk signals: an open position whose loss on a move of a fifth would exceed a year's operating profit, and forward contracts not honoured. Either leads to a test of whether debt service is still met after that loss. A further test, asked of every business, looks for derivatives beyond the physical trade. Mitigation checks on a hedge and on position limits follow an adverse answer.

<!-- build:begin glance -->
- **Assumption:** A rise in interest rates, or a move in commodity prices against the party's stock and forward contracts, would not stop the party from servicing its debt.
- **Assessment area:** Liquidity and financial risks. **Asked of:** borrower, repayment source. **Ideally by:** Due diligence.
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

Where cover is too thin after a rate rise or a price move, the cash flow is examined further under [Cash flow against debt service](CAS_DEBT_SERVICE_001.md). Unsold stock and the short-term lines that finance it are examined under [Working capital](CAS_WORKING_CAP_001.md), and trading without checked limits under [Internal controls](CAS_INTERNAL_CONTROLS_001.md). A fall in the currency, which often moves with rates and commodity prices, is tested under [Currency risk](CAS_FX_001.md).

## Limits and open questions

- **One shock, one year.** Each test applies one move to one year's cash flow, at a severity the institution can change: three percentage points on rates, a fifth on prices. Where the reference rate has stood more than three points above today's level within ten years, or the price has moved by more than a fifth within a season, the larger figure is used.
- **Rates and prices are tested apart.** No check moves them together, although a trader's stock is often financed with short-term debt. How far to combine them is a choice of scenario left to the institution, and the two cases recorded give it the inputs.
- **The search for speculative positions.** Finding no derivatives beyond the physical trade counts only as far as the search could have found them.
- **The hedge counterparty is not examined.** A swap or a cap moves the risk to the bank that wrote it, and no check here asks whether that bank could pay.
- **No figure for the headroom on prices.** The cover after a rate rise is recorded as a number. After a price move the headroom is recorded only in the reasoning.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** OBS_RATE_001 and OBS_PRICE_001 are [discovery](../reference/discovery.md); OBS_RATE_004 records the margin of OBS_RATE_002. OBS_RATE_003 reruns the rate case with the hedge, leaving OBS_RATE_002 and OBS_RATE_004 as they were, before any hedge (paper, section 6). OBS_PRICE_002 and OBS_PRICE_004 are [risk signals](../reference/risk-signal.md): a loss above a year's operating profit, or a buyer who walked away, leaves the party possibly able to pay, and both name OBS_PRICE_006, which takes them together and counts as open each forward contract whose other side would gain by walking away. OBS_PRICE_006 counts unrestricted cash and committed lines still drawable after the move, and leaves out the principal of short-term lines that the sale of the stock repays. OBS_PRICE_003 is asked whatever OBS_PRICE_001 says, so the topic cannot close on one answer, and it stays a [test](../reference/test.md), the only observed one: speculation is a practice, not a position, and a case run on the positions of one date cannot show that later positions would not contradict the assumption. OBS_PRICE_005 caps the position, after which OBS_PRICE_006 is answered again with the position at its limit, or OBS_PRICE_003 again against the limit reports. The tests do not wait for the terms of the loan. The two [risk drivers](../reference/risk-driver.md) are kept apart under paper Annex A.1, rule 3, on joint effects.

**History.** OBS_RATE_002 is answered on today's debt as soon as it goes against the assumption, without waiting for the terms of the loan (`bankability/CHANGES.md`, version 4.1.0). Version 5.0.0 gave the topic its statement type and basis, added the price test OBS_PRICE_006 with OBS_PRICE_002 and OBS_PRICE_004 as its risk signals, recorded the margin of the rate test in OBS_RATE_004, said what follows each mitigation check, and added the term sheet as a reason for review.

**Open points.**

- Not built: a joint test of a rise in rates and a fall in the price for a party whose stock is financed with floating-rate or short-term debt. The two risk drivers are separate and need not move together, and how far to combine them is a choice of scenario for the institution; the two cases recorded give the inputs for it.
- Not built: a figure for the headroom of OBS_PRICE_006. Its reason records the loss, the cash and lines counted and the debt service; a figure can be added if the reasons show it is needed.
- To confirm: the guides of three percentage points (OBS_RATE_002) and a move of a fifth (OBS_PRICE_002 and OBS_PRICE_006).
- To confirm: the new test OBS_PRICE_006, in particular that it counts unrestricted cash and the lines still drawable after the move, leaves out of the debt service the short-term lines that the sale of the stock repays, and treats as open the forward contracts whose other side would gain by walking away once one has walked away before.
- To confirm: OBS_PRICE_002 and OBS_PRICE_004 as risk signals that OBS_PRICE_006 settles, and the new margin OBS_RATE_004.
- To confirm: that OBS_PRICE_003, read before as a risk signal, should stay a test with OBS_PRICE_005 as its mitigation check.

**Sources.** Methodology paper, section 4 (several exposures to one risk driver, mitigation measures), section 5 (statement types), section 6 (the five kinds, "What a test can establish"), Worked example A, and Annex A.1 (rules 3, 6 and 7). `bankability/CHANGES.md`, versions 4.1.0, 4.5.0 and 5.0.0.
