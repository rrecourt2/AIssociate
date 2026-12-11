---
title: Sector and market
about: CAS_SECTOR_MARKET_001
---

# Sector and market

<!-- build:begin description -->
Every business sells into a market it does not control. The topic follows the market's volume and the depth of its worst recent price fall, and asks whether the business would still cover cash costs and debt service at that low point. It also looks at failed competitors, substitutes and new capacity, lost market share, government support that could end, and sales contracts that fix price and volume.
<!-- build:end -->

## Who sets the price

A company's accounts show how it has done; its market decides how it will do. The first thing to learn is who sets the price. A producer of a commodity sells what buyers can get elsewhere, at the price of the day, and cannot raise it when its own costs rise. A supplier to a few large buyers is often in much the same position, whatever its invoices say. A processor or a trader lives on a spread, the gap between what it sells for and what its main input costs, and that gap can close from either side. A business with a brand, a contract or a protected position has more say, and it is worth finding out from its own history how quickly it raised prices the last time its costs went up.

Government measures belong in the same picture. An import tariff, a quota, an export ban or levy, a subsidy or a regulated price can hold a margin up in one year and squeeze it in the next. The question is not whether the measure is fair or likely to last, but whether the business would still pay if it were taken away.

## The last downturn as a measure

The size of the last downturn is the first measure of what the next one could do. Take the lowest price of the last ten years, or for a processor the year in which its spread was narrowest, and ask whether revenue at that point would still cover cash operating costs and debt service, the new loan included. A producer whose costs are among the highest in its market is the first to lose money when the price falls, and an average margin hides that. The cover in that case says more than the yes or no: well above one is headroom, just above one is a business that survives the last downturn and not a deeper one.

The market's direction matters as well as its depth. A market whose volume has fallen for five years needs a reason before anyone forecasts growth in it, and a business that has lost share for three years is being chosen less often, whatever the market does. Competitors are a source of evidence too. A similar business that failed in the same market is the first thing to rule out: either the business under review shares what brought it down, or it can show why not. New capacity that is already being built, cheap imports already landing and substitutes that buyers are already switching to can be named and counted; vaguer threats cannot.

In the Cedar Foods example the company processes raw milk and sells to supermarkets and distributors, so the test is about its spread. The CFO says the gross margin fell in 2025 because the drought raised the price of raw milk by 18%; whether that was the narrowest spread of ten years is not yet known. The second line would double capacity, so repayment rests on the market taking far more of Cedar's output, and the files do not yet give the market's volume or Cedar's share of it.

## What a sales contract changes

A signed contract at a fixed or floor price, for volumes the buyer must take or pay for, moves the price risk to the buyer. It counts only if it covers debt service in each year of the loan. A contract that follows the market price, or that the buyer can end at short notice, does not, and one that does count makes the buyer's own ability to pay the next question.

## How the framework examines it

This is an assumption about how the business withstands a downturn in its market. Three questions record the volume trend over five years, the deepest price fall in ten and the cover at that low point. The central test is a modelled case at the lowest price or narrowest spread of ten years. Three tests look at pressure on the business: a price it cannot set, a named substitute or new capacity, and lost share. Two risk signals, a failed competitor and a margin resting on a government measure, each open a test: whether the business shares the cause, which is the analyst's judgment, and whether it still pays without the measure. A mitigation check on sales contracts follows an adverse answer on price, the low point or new capacity.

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

A market that is falling, and the depth of its last downturn, are carried into [Projections and downside](CAS_PROJECTIONS_001.md), whose downside case should be at least as hard. A business that takes the market's price carries price risk on its stock and forward sales, examined under [Interest rate and price risk](CAS_RATE_PRICE_RISK_001.md). A government measure that the margin rests on is checked for pending change under [Licences and regulation](CAS_REGULATORY_001.md), and a sales contract is worth what the buyer can pay, which [Key customer](CAS_OFFTAKER_CREDIT_001.md) examines. For a power project, the case without a subsidy or a tariff is shared with [Power: tariff and regulation](CAS_ENERGY_REGULATORY_001.md).

## Limits and open questions

- **One point on the cycle.** A yes at the lowest price of ten years says nothing of a deeper or a longer fall. Whether ten years covers a full price cycle depends on the product, and both the period and the case are indicative: an institution can set its own.
- **Only what a search can find.** No failed competitor and no new capacity count only as far as the search reached, and new capacity counts only when it can be named today. How much it would take, or how long a loss of share would last, is seldom known with any precision during due diligence.
- **A judgment on a competitor's failure.** Whether the business shares what brought a competitor down rests on the analyst's reading of stated figures. A failure whose cause is not known counts against the assumption.
- **Adverse by design.** A business that takes the market's price gives an adverse answer, although many sound businesses do, so that the question of sales contracts is asked. A failed competitor, a government measure and lost share open no mitigation check.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic applies when OBS_SECTOR_001 is `corporate` or `project`, and its basis is modelled because OBS_MARKET_004, the test that decides it most directly, sets a price of the past against the party's costs and the debt service with the new loan; it uses that year's accounts where the party traded then, and otherwise today's cost per unit. OBS_MARKET_010 records the cover in the same case. OBS_MARKET_005 and OBS_MARKET_006 are [risk signals](../reference/risk-signal.md) that open OBS_MARKET_011 and OBS_MARKET_012; OBS_MARKET_012 runs the end of the measure by default, or for a regulated price with no market behind it a cut or a freeze that the institution sets. An earlier reading took OBS_MARKET_003, OBS_MARKET_007 and OBS_MARKET_009 for risk signals too. They stay [tests](../reference/test.md). A price-taker is settled by OBS_MARKET_004, which is asked whenever the topic applies, so a risk signal pointing to it would hide the finding; and it goes against many sound deals by design, so that OBS_MARKET_008 is asked. For OBS_MARKET_007 and OBS_MARKET_009 no test opens that a lender can answer on an ordinary deal. OBS_MARKET_008 is a [mitigation check](../reference/mitigation-measure.md) that transfers the price risk; its yes calls for a `sells_to` relationship and leads to [CAS_OFFTAKER_CREDIT_001](CAS_OFFTAKER_CREDIT_001.md).

**History.** In version 4.0.1, OBS_MARKET_004 was reworded because tests like it gave an adverse finding on almost every sound deal, and OBS_MARKET_009 was added. OBS_MARKET_003 goes against many sound deals by design, so that the mitigation check is asked (version 4, "For a credit reviewer"). Since 4.1.0 the note of OBS_MARKET_004 says to record an adverse answer on today's debt at once. Version 5.0.0 gave the topic its statement type and basis, made OBS_MARKET_005 and OBS_MARKET_006 risk signals with the new tests OBS_MARKET_011 and OBS_MARKET_012, added OBS_MARKET_010, and said in the note of OBS_MARKET_004 how to record its case (`bankability/CHANGES.md`, versions 4, 4.0.1, 4.1.0 and 5.0.0).

**Open points.**

- Proposal not built: declare OBS_MARKET_002 an input of OBS_MARKET_004, so that a new answer reopens the test. The framework has no field for an input; the note of OBS_MARKET_004 now says to take the price from the same record and answer again when OBS_MARKET_002 changes ([dependencies](../reference/dependencies-between-checks.md)).
- Proposal not built for OBS_MARKET_003, OBS_MARKET_007 and OBS_MARKET_009, as risk signals pointing to OBS_MARKET_004: see the logic above.
- OBS_MARKET_005, OBS_MARKET_006 and OBS_MARKET_009, and the tests OBS_MARKET_011 and OBS_MARKET_012, open no mitigation check.
- For a power project, OBS_MARKET_012 overlaps a check of [CAS_ENERGY_REGULATORY_001](CAS_ENERGY_REGULATORY_001.md) on a subsidy or a tariff; its note says to reuse that case.
- To confirm: whether ten years covers a full price cycle for the product (FRAMEWORK.md, section 8).
- To confirm: the new tests OBS_MARKET_011 (whether the party shares what made a competitor fail) and OBS_MARKET_012 (the party without the government measure, ending it being the default case), and the risk signals OBS_MARKET_005 and OBS_MARKET_006 that open them.
- To confirm: that a price-taker (OBS_MARKET_003), named new capacity (OBS_MARKET_007) and lost share (OBS_MARKET_009) should each give the topic an adverse finding, as tests, although the earlier reading took them for risk signals.

**Sources.** Methodology paper, section 5 (statement types), section 6 ("What a test can establish") and Annex A.1 (rules 3, 5 and 6). FRAMEWORK.md, section 8 (figures at their worst). `bankability/CHANGES.md`, versions 4.0.1 and 4.1.0, and "For a credit reviewer".
