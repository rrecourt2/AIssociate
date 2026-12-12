---
title: Inputs and suppliers
about: CAS_INPUT_CONC_001
---

# Inputs and suppliers

<!-- build:begin description -->
Most businesses depend on something they cannot work without: a feedstock, a fuel, a utility, a component or goods bought for resale. What matters is how much rests on one input or supplier, whether others could deliver it, and whether the state sets its price or allocation. The test is whether the business could carry a price rise as sharp as its worst on record, or switch to another source.
<!-- build:end -->

## When the price of the input rises

For a dairy, a flour mill, a refinery or a trader, one input is most of the cost of sales. That is the nature of the business and not a weakness. What matters is whether the gap between the selling price and the price of the input holds when the input costs more. A processor whose competitors all buy the same input can usually pass a rise on, after a delay. One bound by fixed selling prices, a regulated tariff or customers who will turn to imports may not.

The past is the best evidence. In a year in which the input rose sharply, what happened to the gross margin? A margin that held shows that the business passes rises on. A margin that fell shows that the input can squeeze it, but not yet that it cannot bear the squeeze. That depends on the cash flow left after a rise as steep as the worst of recent years, passed on no better than it was then, set against the service of all the debt. A modelled shortfall in that case is a measure of fragility, not a forecast of default.

## Whether the input keeps arriving

Supply is a separate question from price. A business with one source, such as one pipeline, one grid connection, one licensed producer or one allocation, stops when that source stops, and the supplier largely sets the terms. A second supplier counts only if it could deliver the full volume with the transport and the approvals that exist today.

Where a government body sets the price or decides the allocation, as is common for gas, electricity, water and some imported goods, a low price today says little about the years of the loan: a decree, a budget or a change of policy can raise the price or cut the volume. A recent interruption, even a brief one, and a dispute over a levy or a supply contract are direct evidence of what can go wrong. A business has every reason to understate past interruptions, so its account is best compared with production against capacity and with what the supplier or the press reported.

## What limits the damage

The protections differ in what they cover. A price fixed in a signed supply contract, sales contracts that pass a rise on to customers, or a hedge shift the rise to the supplier, the customers or a counterparty, for as long as they run and for the share of the need they cover. A tariff that an authority can change on its own decision protects nothing. The ability to switch to another fuel, feedstock or plant within a few months limits the loss of supply, but a switch that has never been made is a plan. Earnings from operations that do not need the input are a buffer if they are large enough to carry fixed costs and debt service.

The Cedar Foods example shows why the history matters. Cedar buys its raw milk from three cooperatives through which about 6,000 smallholder farmers deliver. The contracts fix volumes and leave the price open, so a rise reaches Cedar's costs directly. The CFO said that the gross margin fell in 2025 because the price of raw milk rose by 18% during the drought. That is the year to read: the accounts will show how far the margin fell, and whether Cedar could still have serviced its debt, the euro loan included, after a rise of that size. The plant already receives about a third less milk in the dry months from January to March. The three cooperatives look like three sources, but the files do not show whether they draw from the same area. If they do, a drought would reach all three at once, which a count of suppliers cannot show.

## How the framework examines it

The assumption is tested on two lines. On price, a risk signal asks whether the gross margin fell when the largest input last rose sharply; if it did, a modelled test asks whether cash flow would still cover all debt service after a rise as steep as the worst twelve months of ten years, and a question records the cover. On supply, four observed tests, asked only for a critical input, can each contradict the assumption: a single source, a price or allocation set by government, a cut in the last 24 months and a pending dispute. Three mitigation checks follow an adverse answer: price protection, a switch within three months, and earnings that do not need the input.

<!-- build:begin glance -->
- **Assumption:** The party can get the inputs it cannot work without, at a price it can bear, until the loan is repaid.
- **Assessment area:** Business. **Asked of:** borrower, repayment source. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, observed.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Matters more when:**
  - OBS_VALUE_CHAIN_001 is `manufacturer`. A manufacturer often turns one feedstock or one source of energy into its product.
  - OBS_VALUE_CHAIN_001 is `distributor`. A distributor lives on the right to sell the goods of one or a few principals.
  - OBS_VALUE_CHAIN_001 is `trader`. A trader that buys from one source has nothing to sell when that source stops.
- **Looked at again when a new source arrives:**
  - Supply agreement. A new or changed supply contract changes the end date and the price terms.
- **Looked at again when another check is answered:**
  - OBS_INPUT_005 is yes. An interruption has happened, so its length, its cause and the protections need a new look.
- **Leads to:**
  - [Key supplier](CAS_SUPPLIER_LINK_001.md), when OBS_INPUT_001 is yes. The supplier's own standing and the supply contract then need their own look.
  - [Interest rate and price risk](CAS_RATE_PRICE_RISK_001.md), when OBS_INPUT_001 is yes. Whether a rise in the price of the input can be passed on to customers is asked there.
  - [Cash flow against debt service](CAS_DEBT_SERVICE_001.md), when OBS_INPUT_011 is no. The cash flow does not carry the debt once the price of the input has risen.
  - [Licences and regulation](CAS_REGULATORY_001.md), when OBS_INPUT_004 is yes. The rule that sets the price or the allocation, and how it can change, is examined there.
  - [Litigation and disputes](CAS_LITIGATION_001.md), when OBS_INPUT_007 is yes. The amount at stake and the likely outcome are examined with the party's other disputes.
- **Checks:** 3 questions, 1 risk signal, 5 tests, 3 mitigation checks. Conditional: 9 of 12.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_INPUT_001 | question | yes/no |  | Is there one input (a feedstock, a fuel, a utility, a component or goods for resale) that the party cannot ... |
| OBS_INPUT_002 | question | number |  | What share of the party's cost of sales does its largest single bought-in input take? |
| OBS_INPUT_010 | risk signal | yes/no |  | In any of the last five financial years in which the price of the party's largest input rose by about a tenth ... |
| OBS_INPUT_011 | test | yes/no | OBS_INPUT_010 goes against its assumption | If the price of the party's largest input rose by as much as in its worst twelve months of the last ten ... |
| OBS_INPUT_012 | question | number | OBS_INPUT_011 is answered | In the case of OBS_INPUT_011, how many times would the party's cash flow cover the service of all its debt ... |
| OBS_INPUT_003 | test | choice | OBS_INPUT_001 is yes | How many suppliers could deliver the critical input in the volume the party needs? |
| OBS_INPUT_004 | test | yes/no | OBS_INPUT_001 is yes | Does a government body set the price of the critical input, or decide how much of it the party receives? |
| OBS_INPUT_005 | test | yes/no | OBS_INPUT_001 is yes | Has the supply of the critical input been cut, reduced or suspended in the last 24 months, even for a short ... |
| OBS_INPUT_007 | test | yes/no | OBS_INPUT_001 is yes | Is there a court case, a dispute with an authority or a regulatory proceeding, pending or threatened, that ... |
| OBS_INPUT_MIT_001 | mitigation check | choice | OBS_INPUT_010 or OBS_INPUT_011 or OBS_INPUT_003 or OBS_INPUT_004 goes against its assumption | What limits the effect on the party of a rise in the price of the critical input? |
| OBS_INPUT_MIT_002 | mitigation check | yes/no | OBS_INPUT_010 or OBS_INPUT_011 or OBS_INPUT_003 or OBS_INPUT_004 or OBS_INPUT_005 goes against its assumption | Could the party keep producing within three months of losing the critical input, by switching to another ... |
| OBS_INPUT_MIT_003 | mitigation check | number | OBS_INPUT_010 or OBS_INPUT_003 or OBS_INPUT_004 or OBS_INPUT_005 goes against its assumption | What share of the party's operating earnings comes from operations that do not need the critical input or its ... |
<!-- build:end -->

The supplier of a critical input, and the supply contract, are examined under [Key supplier](CAS_SUPPLIER_LINK_001.md), and whether a rise in its price can be passed on to customers under [Interest rate and price risk](CAS_RATE_PRICE_RISK_001.md). A cash flow that does not carry the debt after the rise is taken further under [Cash flow against debt service](CAS_DEBT_SERVICE_001.md). A price or allocation set by government leads to [Licences and regulation](CAS_REGULATORY_001.md), and a dispute over the input to [Litigation and disputes](CAS_LITIGATION_001.md).

## Limits and open questions

- **One rise that has happened before.** The price test shows whether the business carries a rise as steep as the worst of ten years, passed on as it was then. A larger rise, or one that comes with a fall in volume, is outside it. The cover recorded in that case shows how close it comes.
- **No sharp rise, no evidence.** Where the price of the input never rose by about a tenth in five years, the record shows nothing either way: the risk signal stays open, and so the modelled test of cash flow after a rise is never asked.
- **The tests on supply read the present and the recent past.** A single source or a recent cut counts against the assumption even where the business may still get the input until the loan is repaid, and a clean record says nothing about later years. Where a search finds nothing, that counts only within what was searched.
- **One input followed, not all.** The assumption speaks of every input the business cannot work without. The tests follow one critical input, and the price test the largest.
- **Thresholds are indicative.** A tenth, a fifth, a third, three months and the worst twelve months of ten years are guides. An institution sets its own.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** A [resilience assumption](../reference/testable-statement.md), observed: it speaks of the inputs until the loan is repaid. OBS_INPUT_001 opens the topic; a yes names the critical input, calls for a `supplies_to` relationship and alone opens OBS_INPUT_003, OBS_INPUT_004, OBS_INPUT_005 and OBS_INPUT_007. OBS_INPUT_002 and OBS_INPUT_010 are read whatever OBS_INPUT_001 says, so that the topic cannot close on one answer. OBS_INPUT_010 is a [risk signal](../reference/risk-signal.md) settled by OBS_INPUT_011, the one modelled test, with OBS_INPUT_012 as its margin. An earlier reading took OBS_INPUT_003, OBS_INPUT_004, OBS_INPUT_005 and OBS_INPUT_007 for risk signals. They stay [tests](../reference/test.md) because nothing here settles what they show: OBS_INPUT_011 covers the price only, and a single source or a cut has no stress here that would show the party still gets the input. The [mitigation checks](../reference/mitigation-measure.md) are a transfer (OBS_INPUT_MIT_001), a remedy (OBS_INPUT_MIT_002) and a buffer (OBS_INPUT_MIT_003); the case of OBS_INPUT_011 is run again with the first two. OBS_INPUT_MIT_003 is not opened by OBS_INPUT_011, whose case already counts those earnings.

**History.** A test on the share of the largest input in cost gave an adverse finding on almost every sound deal. OBS_INPUT_002 became a question, and OBS_INPUT_010 asks instead whether the margin held (`bankability/CHANGES.md`, version 4.0.1). Version 5.0.0 gave the topic its statement type and basis, made OBS_INPUT_010 a risk signal settled by a new test of debt service after a rise in the input's price (OBS_INPUT_011, with its cover in OBS_INPUT_012), let a single source open price protection, named where to search for OBS_INPUT_007, and added what not knowing means to the tests.

**Open points.**

- Not built: a test of debt service with the critical input cut for a stated period, like OBS_REV_008. The assumption says the party can get the input; surviving a stop is a different topic, and the loss of supply is met by OBS_INPUT_MIT_002, OBS_INPUT_MIT_003 and the supplier's relationship.
- Left as it is: the note of OBS_INPUT_002 asks to look at OBS_INPUT_001 again when one input takes about a third of the cost of sales. A new answer to OBS_INPUT_001 then opens the tests; a second route would ask them twice.
- To confirm: "about a tenth" and "about a fifth" in OBS_INPUT_010 as the guides for a rise and a fall.
- To confirm: OBS_INPUT_011, its rise (the worst twelve months of ten years, as in OBS_FX_009) and its pass-on as it was then, and OBS_INPUT_012 as the margin to record.
- To confirm: OBS_INPUT_010 as a risk signal, so that a margin that fell no longer gives the topic an adverse finding until OBS_INPUT_011 is answered.
- To confirm: that OBS_INPUT_003, OBS_INPUT_004, OBS_INPUT_005 and OBS_INPUT_007, which an earlier reading took for risk signals, should give the topic an adverse finding, as tests do. A regulated tariff makes OBS_INPUT_004 go against on many sound deals, and a brief past cut does the same for OBS_INPUT_005.
- To confirm: the statement type resilience assumption, observed, where the earlier reading had a necessary condition.
- To confirm: whether a fall in supply that returns with the season counts under OBS_INPUT_005. As worded, a business supplied by farmers answers yes every year: in the Cedar Foods example the plant receives about a third less milk in the dry months. The note does not say whether a fall that returns every year, and that the projections already carry, is an interruption.

**Sources.** Methodology paper, section 4 (mitigation measures), section 5 (statement types), section 6 ("What a test can establish") and Annex A.1. `bankability/CHANGES.md`, versions 4.0.1 and 5.0.0.
