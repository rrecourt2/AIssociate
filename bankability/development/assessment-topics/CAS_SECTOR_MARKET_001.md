---
title: Sector and market
about: CAS_SECTOR_MARKET_001
---

# Sector and market

<!-- build:begin description -->
Every business sells into a market it does not control. The topic follows the market's volume and the depth of its worst recent price fall, and asks whether the business would still cover cash costs and debt service at that low point. It also looks at failed competitors, substitutes and new capacity, lost market share, government support that could end, and sales contracts that fix price and volume.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Assumption:** For the life of the loan, the market the party sells into will take its output at a price that covers its costs and its debt service.
- **Assessment area:** Environment. **Asked of:** borrower, repayment_source. **Ideally by:** Concept note.
- **Statement type:** resilience assumption, modelled.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Matters more when:**
  - OBS_CASHFLOW_BASIS_001 is `projected`. Repayment rests on sales that have not been made yet.
  - OBS_LIFECYCLE_001 is `greenfield`. A new business has no record of selling through a downturn.
  - OBS_VALUE_CHAIN_001 is `primary_producer`. A primary producer sells what buyers can get elsewhere, at the price the market gives.
- **Looked at again when a new source arrives:**
  - Market study. A new market study can change the view on demand, prices and competitors.
  - Offtake agreement. A signed sales contract changes how much of the revenue is exposed to the market.
- **Leads to:**
  - [Projections and downside](CAS_PROJECTIONS_001.md), when OBS_MARKET_001 is `falling`. A forecast of growth in a market that is falling needs a reason.
  - [Projections and downside](CAS_PROJECTIONS_001.md), when OBS_MARKET_002 is given. The downside case should be at least as hard as the last downturn.
  - [Interest rate and price risk](CAS_RATE_PRICE_RISK_001.md), when OBS_MARKET_003 is yes. A party that takes the market's price carries price risk on its stock and its forward sales.
  - [Licences and regulation](CAS_REGULATORY_001.md), when OBS_MARKET_006 is yes. A measure the margin rests on should be checked for any change that is pending.
  - [Key customer](CAS_OFFTAKER_CREDIT_001.md), when OBS_MARKET_008 is yes. A sales contract is worth what the buyer behind it can pay.
- **Checks:** 3 questions, 6 tests, 2 risk signals, 1 mitigation check. Conditional: 4 of 12.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_MARKET_001 | question | choice |  | In the party's main market, has the volume sold grown, stayed level or fallen over the last five years? |
| OBS_MARKET_002 | question | number |  | In the worst downturn of the last ten years, by how much did the market price of the party's main product ... |
| OBS_MARKET_003 | test | yes/no |  | Is the party's selling price set by a market or by its buyers, so that the party cannot raise it when its own ... |
| OBS_MARKET_004 | test | yes/no |  | At the lowest price of the last ten years (for a processor or a trader: in the year in which the gap between ... |
| OBS_MARKET_010 | question | number | OBS_MARKET_004 is answered | In the case of OBS_MARKET_004, how many times would the party's revenue less its cash operating costs cover ... |
| OBS_MARKET_005 | risk signal | yes/no |  | In the last five years, has a direct competitor of the party, of similar size or larger, become insolvent, ... |
| OBS_MARKET_011 | test | yes/no | OBS_MARKET_005 goes against its assumption | Does the party share what made that competitor fail, so that it could fail the same way during the life of ... |
| OBS_MARKET_006 | risk signal | yes/no |  | Does the party's margin depend on an import tariff, a quota, an export ban or levy, a subsidy or a regulated ... |
| OBS_MARKET_012 | test | yes/no | OBS_MARKET_006 goes against its assumption | If the measure named under OBS_MARKET_006 were taken away during the life of the loan, would the party's ... |
| OBS_MARKET_007 | test | yes/no |  | Is there a substitute product, a source of cheaper imports, or new capacity already announced or being built, ... |
| OBS_MARKET_009 | test | yes/no |  | Over the last three years, has the party lost share in its main market (its sales grew more slowly than the ... |
| OBS_MARKET_008 | mitigation check | yes/no | OBS_MARKET_003 or OBS_MARKET_004 or OBS_MARKET_007 goes against its assumption | Does the party hold signed sales contracts, at a fixed or floor price and for volumes the buyer must take or ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** Two questions describe the main market: its volume trend over five years (OBS_MARKET_001) and the deepest price fall of ten years (OBS_MARKET_002). OBS_MARKET_004 asks whether revenue at the lowest price, or the narrowest spread, of ten years would still cover cash costs and debt service; OBS_MARKET_010 records the cover in that case. Three tests look for pressure on the party itself: a price it cannot set (OBS_MARKET_003), a substitute or new capacity (OBS_MARKET_007) and lost share (OBS_MARKET_009). Two checks show an exposure and open the test that settles it: a failed competitor (OBS_MARKET_005) opens OBS_MARKET_011, whether the party shares the cause; a margin resting on a government measure (OBS_MARKET_006) opens OBS_MARKET_012, whether the party still pays without it. OBS_MARKET_003, OBS_MARKET_004 and OBS_MARKET_007 open OBS_MARKET_008: contracted sales at a fixed or floor price. Its yes calls for a `sells_to` relationship and leads to [CAS_OFFTAKER_CREDIT_001](CAS_OFFTAKER_CREDIT_001.md).

**In the paper's terms.** A [resilience assumption](../reference/testable-statement.md) about the future, with the lender's repayment at stake (paper, section 5). Its basis is modelled: OBS_MARKET_004, the test that decides it most directly, sets a price of the past against the party's costs and the debt service with the new loan, and OBS_MARKET_012 runs a case without the measure. OBS_MARKET_003, OBS_MARKET_007, OBS_MARKET_009 and OBS_MARKET_011 rest on what is observed. OBS_MARKET_001, OBS_MARKET_002 and OBS_MARKET_010 are questions. OBS_MARKET_005 and OBS_MARKET_006 are [risk signals](../reference/risk-signal.md), each with the test it opens. OBS_MARKET_003, OBS_MARKET_004, OBS_MARKET_007, OBS_MARKET_009, OBS_MARKET_011 and OBS_MARKET_012 are [tests](../reference/test.md). OBS_MARKET_008 is a [mitigation check](../reference/mitigation-measure.md), a transfer of the price risk to the buyer.

The earlier reading took OBS_MARKET_003, OBS_MARKET_007 and OBS_MARKET_009 for risk signals too. They stay tests. A price-taker (OBS_MARKET_003) is settled by OBS_MARKET_004, which is asked whenever this topic applies, so a risk signal that pointed to it would hide the finding; and it goes against many sound deals by design, so that the mitigation check is asked (CHANGES.md, version 4). For named new capacity (OBS_MARKET_007) and lost share (OBS_MARKET_009) no test opens that a lender can answer on an ordinary deal: how much the new capacity would take, or how long the loss of share would last, is not known with any precision by diligence.

**What its tests can and cannot establish.** A yes to OBS_MARKET_004 holds at one point: the lowest price, or the narrowest spread, of ten years. It uses that year's accounts where the party traded then, and otherwise sets that price against today's cost per unit. It says nothing of a deeper or longer fall. OBS_MARKET_010 shows how close the result is. OBS_MARKET_012 holds for the change it runs, which by default is the end of the measure, or for a regulated price with no market behind it a cut or a freeze that the institution sets. OBS_MARKET_011 is a judgment on stated figures, and a failure whose cause is not known stands against the statement. A "no" to OBS_MARKET_005 or OBS_MARKET_007 counts only as far as the search it records reached.

**History.** In version 4.0.1, OBS_MARKET_004 was reworded because tests like it gave an adverse finding on almost every sound deal, and OBS_MARKET_009 was added (CHANGES.md, version 4.0.1). OBS_MARKET_003 goes against many sound deals by design, so that the mitigation check is asked (CHANGES.md, version 4, "For a credit reviewer"). Since 4.1.0 the note of OBS_MARKET_004 says to record an adverse answer on today's debt at once (CHANGES.md, version 4.1.0). The rebuild gave the topic its statement type and basis, made OBS_MARKET_005 and OBS_MARKET_006 risk signals with the new tests OBS_MARKET_011 and OBS_MARKET_012, added the cover in the case of OBS_MARKET_004 (OBS_MARKET_010), and said in the note of OBS_MARKET_004 how to record its case (CHANGES.md, version 5.0.0).

**Open points.**

- Proposal not built: declare OBS_MARKET_002 an input of OBS_MARKET_004, so that a new answer reopens the test. The framework has no field for an input; the note of OBS_MARKET_004 now says to take the price from the same record and answer again when OBS_MARKET_002 changes ([dependencies](../reference/dependencies-between-checks.md)).
- Proposal not built for OBS_MARKET_003, OBS_MARKET_007 and OBS_MARKET_009, as risk signals pointing to OBS_MARKET_004: see "In the paper's terms".
- OBS_MARKET_005, OBS_MARKET_006 and OBS_MARKET_009, and the tests OBS_MARKET_011 and OBS_MARKET_012, open no mitigation check.
- For a power project, OBS_MARKET_012 overlaps a check of [CAS_ENERGY_REGULATORY_001](CAS_ENERGY_REGULATORY_001.md) on a subsidy or a tariff; its note says to reuse that case.
- To confirm: whether ten years covers a full price cycle for the product (FRAMEWORK.md, section 8).
- To confirm: the new tests OBS_MARKET_011 (whether the party shares what made a competitor fail) and OBS_MARKET_012 (the party without the government measure, ending it being the default case), and the risk signals OBS_MARKET_005 and OBS_MARKET_006 that open them.
- To confirm: that a price-taker (OBS_MARKET_003), named new capacity (OBS_MARKET_007) and lost share (OBS_MARKET_009) should each give the topic an adverse finding, as tests, although the earlier reading took them for risk signals.

**Sources.**

- Paper, section 5 (statement types), section 6 ("What a test can establish"), Annex A.1 (rules 3, 5 and 6).
- FRAMEWORK.md, section 8 (figures at their worst).
- CHANGES.md, versions 4.0.1 and 4.1.0, and "For a credit reviewer".

