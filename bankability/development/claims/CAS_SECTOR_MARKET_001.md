---
title: Sector and market
about: CAS_SECTOR_MARKET_001
---

# Sector and market

## What it is

The lender relies on the party's market buying its output, through the life of the loan, at prices that still cover its cash costs and its debt service. A price as low as the worst of the last ten years that would leave costs and debt service uncovered shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** For the life of the loan, the market the party sells into will take its output at a price that covers its costs and its debt service.
- **Pillar:** Environment. **Asked of:** borrower, repayment_source. **Ideally by:** Concept note.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Checks:** 2 questions, 6 tests, 1 mitigant. With a condition of their own: 1 of 9.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_MARKET_001 | question | choice |  | In the party's main market, has the volume sold grown, stayed level or fallen over the last five years? |
| OBS_MARKET_002 | question | number |  | In the worst downturn of the last ten years, by how much did the market price of the party's main product ... |
| OBS_MARKET_003 | test | yes/no |  | Is the party's selling price set by a market or by its buyers, so that the party cannot raise it when its own ... |
| OBS_MARKET_004 | test | yes/no |  | At the lowest price of the last ten years (for a processor or a trader: in the year in which the gap between ... |
| OBS_MARKET_005 | test | yes/no |  | In the last five years, has a direct competitor of the party, of similar size or larger, become insolvent, ... |
| OBS_MARKET_006 | test | yes/no |  | Does the party's margin depend on an import tariff, a quota, an export ban or levy, a subsidy or a regulated ... |
| OBS_MARKET_007 | test | yes/no |  | Is there a substitute product, a source of cheaper imports, or new capacity already announced or being built, ... |
| OBS_MARKET_009 | test | yes/no |  | Over the last three years, has the party lost share in its main market (its sales grew more slowly than the ... |
| OBS_MARKET_008 | mitigant | yes/no | OBS_MARKET_003 or OBS_MARKET_004 or OBS_MARKET_007 goes against its assumption | Does the party hold signed sales contracts, at a fixed or floor price and for volumes the buyer must take or ... |
<!-- build:end -->

## What we know

**How it is tested today.** Two questions describe the main market: its volume trend over five years (OBS_MARKET_001) and the deepest price fall of ten years (OBS_MARKET_002). OBS_MARKET_004 asks whether revenue at the lowest price of ten years would still cover cash costs and debt service. Five tests look for pressure: a price the party cannot set (OBS_MARKET_003), a failed competitor (OBS_MARKET_005), a margin resting on a government measure (OBS_MARKET_006), a substitute or new capacity (OBS_MARKET_007) and lost share (OBS_MARKET_009). OBS_MARKET_003, OBS_MARKET_004 and OBS_MARKET_007 open OBS_MARKET_008: contracted sales at a fixed or floor price. Its yes calls for a `sells_to` link and leads to [CAS_OFFTAKER_CREDIT_001](CAS_OFFTAKER_CREDIT_001.md).

**In the paper's terms.** Our reading: a [robustness claim](../concepts/claim.md), observed and modelled: OBS_MARKET_004 rests on accounts or on a calculation. OBS_MARKET_001 and OBS_MARKET_002 are [discovery](../concepts/discovery.md). OBS_MARKET_004 is the one [claim test](../concepts/claim-test.md). The other five tests are [risk signals](../concepts/risk-signal.md): a price-taker that lost share can still cover its debt service. OBS_MARKET_008 is a [mitigant](../concepts/mitigant.md) test, a transfer to the buyer.

**What its tests can and cannot establish.** A yes to OBS_MARKET_004 holds at one point: the lowest price, or the narrowest spread, of ten years. It uses that year's accounts where the party traded then, and otherwise sets that price against today's cost per unit. It says nothing of a deeper or longer fall. Its yes or no hides the headroom and the point of failure (paper, section 6).

**History.** In version 4.0.1, OBS_MARKET_004 was reworded because tests like it challenged almost every sound deal, and OBS_MARKET_009 was added (CHANGES.md, version 4.0.1). OBS_MARKET_003 goes against many sound deals by design, so that the mitigant is asked (CHANGES.md, version 4, "For a credit reviewer"). Since 4.1.0 the note of OBS_MARKET_004 says to record an adverse answer on today's debt at once (CHANGES.md, version 4.1.0).

## Assumptions and open points

- Proposal: declare OBS_MARKET_002 an input of OBS_MARKET_004, so that a new answer reopens the test ([dependencies](../concepts/dependencies.md)).
- Proposal: record the headroom in OBS_MARKET_004 beside the yes or no.
- Proposal: treat the five risk signals as pointers to OBS_MARKET_004, without marking the claim challenged.
- OBS_MARKET_005, OBS_MARKET_006 and OBS_MARKET_009 open no mitigant.
- To confirm: whether ten years covers a full price cycle for the product (FRAMEWORK.md, section 8).

## Sources

- Paper, section 5 (claim types), section 6 ("What a test can establish").
- FRAMEWORK.md, section 8 (figures at their worst).
- CHANGES.md, versions 4.0.1 and 4.1.0, and "For a credit reviewer".

