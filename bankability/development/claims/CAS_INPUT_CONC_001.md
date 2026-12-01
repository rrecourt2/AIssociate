---
title: Inputs and suppliers
about: CAS_INPUT_CONC_001
---

# Inputs and suppliers

## What it is

The lender relies on the party getting the inputs it cannot work without, at a price it can carry, until the loan is repaid. A supply that stops, or a price the party cannot bear, shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The party can get the inputs it cannot work without, at a price it can bear, until the loan is repaid.
- **Pillar:** Business. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Checks:** 2 questions, 5 tests, 3 mitigants. With a condition of their own: 7 of 10.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_INPUT_001 | question | yes/no |  | Is there one input (a feedstock, a fuel, a utility, a component or goods for resale) that the party cannot ... |
| OBS_INPUT_002 | question | number |  | What share of the party's cost of sales does its largest single bought-in input take? |
| OBS_INPUT_010 | test | yes/no |  | In any of the last five financial years in which the price of the party's largest input rose by about a tenth ... |
| OBS_INPUT_003 | test | choice | OBS_INPUT_001 is yes | How many suppliers could deliver the critical input in the volume the party needs? |
| OBS_INPUT_004 | test | yes/no | OBS_INPUT_001 is yes | Does a government body set the price of the critical input, or decide how much of it the party receives? |
| OBS_INPUT_005 | test | yes/no | OBS_INPUT_001 is yes | Has the supply of the critical input been cut, reduced or suspended in the last 24 months, even for a short ... |
| OBS_INPUT_007 | test | yes/no | OBS_INPUT_001 is yes | Is there a court case, a dispute with an authority or a regulatory proceeding, pending or threatened, that ... |
| OBS_INPUT_MIT_001 | mitigant | choice | OBS_INPUT_010 or OBS_INPUT_004 goes against its assumption | What limits the effect on the party of a rise in the price of the critical input? |
| OBS_INPUT_MIT_002 | mitigant | yes/no | OBS_INPUT_010 or OBS_INPUT_003 or OBS_INPUT_004 or OBS_INPUT_005 goes against its assumption | Could the party keep producing within three months of losing the critical input, by switching to another ... |
| OBS_INPUT_MIT_003 | mitigant | number | OBS_INPUT_010 or OBS_INPUT_003 or OBS_INPUT_004 or OBS_INPUT_005 goes against its assumption | What share of the party's operating earnings comes from operations that do not need the critical input or its ... |
<!-- build:end -->

## What we know

**How it is tested today.** OBS_INPUT_001 opens the topic. A yes names the critical input, calls for a `supplies_to` link and leads to [CAS_SUPPLIER_LINK_001](CAS_SUPPLIER_LINK_001.md) and [CAS_RATE_PRICE_RISK_001](CAS_RATE_PRICE_RISK_001.md). Only a yes opens four tests: a single source (OBS_INPUT_003), a price or allocation set by government (OBS_INPUT_004), a cut in the last 24 months (OBS_INPUT_005) and a dispute (OBS_INPUT_007). Whatever OBS_INPUT_001 says, OBS_INPUT_002 reads the largest input's share of cost of sales, and OBS_INPUT_010 asks whether the margin fell when its price rose. Price protection (OBS_INPUT_MIT_001) follows OBS_INPUT_010 or OBS_INPUT_004. A switch (OBS_INPUT_MIT_002) and earnings that do not need the input (OBS_INPUT_MIT_003) follow those, OBS_INPUT_003 or OBS_INPUT_005.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed, with the lender's repayment at stake. OBS_INPUT_002 is [discovery](../concepts/discovery.md). OBS_INPUT_001 is discovery and reads as a [risk signal](../concepts/risk-signal.md) too: a yes shows a dependence on one input or supplier. It is a question in the list and marks nothing. All five tests are risk signals: after each adverse answer the party may still get the input at a price it can bear. Today an adverse answer to each marks the claim challenged. There is no [claim test](../concepts/claim-test.md). The mitigant tests are a transfer (OBS_INPUT_MIT_001), a remedy (OBS_INPUT_MIT_002) and a buffer (OBS_INPUT_MIT_003).

**What its tests can and cannot establish.** Every test reads the past or the present. A margin that held for five years says nothing of a larger rise. Where the price never rose by about a tenth, OBS_INPUT_010 stays open. OBS_INPUT_005 and OBS_INPUT_007 are searches: finding nothing counts only within what was searched (paper, section 6). The claim speaks of every input the party cannot work without, while the tests follow one.

**History.** A test on the share of the largest input in cost challenged almost every sound deal. OBS_INPUT_002 became a question, and OBS_INPUT_010 asks instead whether the margin held (CHANGES.md, version 4.0.1).

## Assumptions and open points

- Proposal: a claim test of debt service with the critical input at a stated price rise, or cut for a stated period, like OBS_REV_008.
- The note of OBS_INPUT_002 asks to look at OBS_INPUT_001 again when one input takes about a third of the cost of sales. Nothing in the list makes this a rule.
- A single source lets the supplier set the price (OBS_INPUT_003), yet it does not open OBS_INPUT_MIT_001.
- To confirm: "about a tenth" and "about a fifth" in OBS_INPUT_010 as the guides for a rise and a fall.

## Sources

- Paper, section 4 (mitigants), section 5 (claim types), section 6 ("What a test can establish").
- CHANGES.md, version 4.0.1.
