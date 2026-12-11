---
title: Inputs and suppliers
about: CAS_INPUT_CONC_001
---

# Inputs and suppliers

<!-- build:begin description -->
Most businesses depend on something they cannot work without: a feedstock, a fuel, a utility, a component or goods bought for resale. What matters is how much rests on one input or supplier, whether others could deliver it, and whether the state sets its price or allocation. The test is whether the business could carry a price rise as sharp as its worst on record, or switch to another source.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Assumption:** The party can get the inputs it cannot work without, at a price it can bear, until the loan is repaid.
- **Assessment area:** Business. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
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

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** OBS_INPUT_001 opens the topic. A yes names the critical input, calls for a `supplies_to` relationship and leads to [CAS_SUPPLIER_LINK_001](CAS_SUPPLIER_LINK_001.md) and [CAS_RATE_PRICE_RISK_001](CAS_RATE_PRICE_RISK_001.md). Only a yes opens four tests: a single source (OBS_INPUT_003), a price or allocation set by government (OBS_INPUT_004), a cut in the last 24 months (OBS_INPUT_005) and a dispute (OBS_INPUT_007). Whatever OBS_INPUT_001 says, OBS_INPUT_002 reads the largest input's share of cost of sales, and OBS_INPUT_010 asks whether the margin fell when its price rose. A margin that fell opens OBS_INPUT_011: would the cash flow still cover debt service, the proposed loan included, after a rise in that input's price as steep as the worst twelve months of ten years, passed on no more than it was then? Once it is answered, OBS_INPUT_012 records the cover in that case. Price protection (OBS_INPUT_MIT_001) follows OBS_INPUT_010, OBS_INPUT_011, OBS_INPUT_003 or OBS_INPUT_004, and the case of OBS_INPUT_011 is then run again with it. A switch (OBS_INPUT_MIT_002) follows those or OBS_INPUT_005. Earnings that do not need the input (OBS_INPUT_MIT_003) follow OBS_INPUT_010, OBS_INPUT_003, OBS_INPUT_004 or OBS_INPUT_005; it is not opened by OBS_INPUT_011, whose case already counts those earnings.

**In the paper's terms.** The framework holds it as a [resilience assumption](../reference/testable-statement.md), observed, with the lender's repayment at stake: it speaks of the inputs until the loan is repaid, which is a statement about the future. Its tests that are asked whenever there is a critical input (OBS_INPUT_003, OBS_INPUT_004, OBS_INPUT_005, OBS_INPUT_007) rest on documents, registers and records; OBS_INPUT_011 is the one modelled test. OBS_INPUT_001 and OBS_INPUT_002 are [discovery](../reference/discovery.md), and OBS_INPUT_012 records the margin of OBS_INPUT_011. OBS_INPUT_010 is a [risk signal](../reference/risk-signal.md): a margin that fell when the input cost more leaves the price one the party may still bear, and OBS_INPUT_011 settles it for the same input. OBS_INPUT_011, OBS_INPUT_003, OBS_INPUT_004, OBS_INPUT_005 and OBS_INPUT_007 are [tests](../reference/test.md). An earlier reading took the last four for risk signals. They stay tests because no test in this topic settles what they show: OBS_INPUT_011 covers the price only, while each of them bears on the supply itself, and a single source or a cut has no stress here that would show the party still gets the input. The [mitigation checks](../reference/mitigation-measure.md) are a transfer (OBS_INPUT_MIT_001), a remedy (OBS_INPUT_MIT_002) and a buffer (OBS_INPUT_MIT_003).

**What its tests can and cannot establish.** OBS_INPUT_011 says whether the party carries one rise that has happened before, at the pass-on it managed then; a larger rise, or one that comes with a fall in volume, is outside it, and OBS_INPUT_012 shows how close it comes. Where the price never rose by about a tenth, OBS_INPUT_010 stays open and OBS_INPUT_011 is not asked. OBS_INPUT_003, OBS_INPUT_004, OBS_INPUT_005 and OBS_INPUT_007 read the present and the recent past: an adverse answer gives the topic an adverse finding even where the party may still get the input until the loan is repaid, and a favourable one says nothing of later years. OBS_INPUT_005 and OBS_INPUT_007 are searches: finding nothing counts only within what was searched (paper, section 6). The statement speaks of every input the party cannot work without, while the tests follow one critical input and the price test follows the largest.

**History.** A test on the share of the largest input in cost gave an adverse finding on almost every sound deal. OBS_INPUT_002 became a question, and OBS_INPUT_010 asks instead whether the margin held (CHANGES.md, version 4.0.1). The rebuild gave the topic its statement type and basis, made OBS_INPUT_010 a risk signal settled by a new test of debt service after a rise in the input's price (OBS_INPUT_011, with its cover in OBS_INPUT_012), let a single source open price protection, named where to search for OBS_INPUT_007, and added what not knowing means to the tests (CHANGES.md, version 5.0.0).

**Open points.**

- Not built: a test of debt service with the critical input cut for a stated period, like OBS_REV_008. The statement says the party can get the input; surviving a stop is a different topic, and the loss of supply is met by OBS_INPUT_MIT_002, OBS_INPUT_MIT_003 and the supplier's relationship.
- Left as it is: the note of OBS_INPUT_002 asks to look at OBS_INPUT_001 again when one input takes about a third of the cost of sales. A new answer to OBS_INPUT_001 then opens the tests; a second route would ask them twice.
- To confirm: "about a tenth" and "about a fifth" in OBS_INPUT_010 as the guides for a rise and a fall.
- To confirm: OBS_INPUT_011, its rise (the worst twelve months of ten years, as in OBS_FX_009) and its pass-on as it was then, and OBS_INPUT_012 as the margin to record.
- To confirm: OBS_INPUT_010 as a risk signal, so that a margin that fell no longer gives the topic an adverse finding until OBS_INPUT_011 is answered.
- To confirm: that OBS_INPUT_003, OBS_INPUT_004, OBS_INPUT_005 and OBS_INPUT_007, which an earlier reading took for risk signals, should give the topic an adverse finding, as tests do. A regulated tariff makes OBS_INPUT_004 go against on many sound deals, and a brief past cut does the same for OBS_INPUT_005.
- To confirm: the statement type resilience assumption, observed, where the earlier reading had a necessary condition.

**Sources.**

- Paper, section 4 (mitigation measures), section 5 (statement types), section 6 ("What a test can establish"), Annex A.1.
- CHANGES.md, versions 4.0.1 and 5.0.0.
