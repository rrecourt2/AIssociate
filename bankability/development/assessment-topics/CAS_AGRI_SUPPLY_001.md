---
title: Agribusiness: crop, supply and season
about: CAS_AGRI_SUPPLY_001
---

# Agribusiness: crop, supply and season

<!-- build:begin description -->
Farming and food processing live with weather, pests and disease, and with growers who may sell elsewhere. The topic looks at how much produce comes from farmers the business does not control, how far harvest or intake has fallen in bad years, and whether projected volumes are proven or contracted. It covers rejected shipments, lost certificates, the cold chain, seasonal cash lows and the cost of a bad season.
<!-- build:end -->

This topic applies to farming and food businesses, and to any business, whatever its sector, that grows, buys, processes or trades farm produce on a scale that matters to it.

## Where the produce comes from

A grower carries the weather, the pests and the disease on its own fields. A processor carries them at one remove, through the farmers who supply it, and adds fixed costs that have to be met whether the plant runs full or half empty. In many markets much of the produce comes from smallholders, often through cooperatives or outgrower schemes in which the buyer advances seed, fertiliser or cash against the coming harvest. Produce from the business's own farms is in its hands. Produce bought from independent farmers can go to another buyer, and does when a competitor or trader pays more at the farm gate. Such side-selling shows in the seasons when the market price rises above the agreed one, and advances paid to farmers who then sell elsewhere are lost twice: the money and the produce.

The same question arises when a business plans to grow. A processing line built ahead of its supply runs below capacity whatever the plant can do. The produce that the projections count on has to exist and has to be the business's to buy: delivered before, or contracted with named farmers, cooperatives or suppliers who have it to sell.

## How deep a bad season goes

The size of a bad season is best read from the business's own record: its lowest harvest or intake of the last ten years against the average of those years, or the record of the district or crop where its own is shorter. A drought, flood, frost, pest or disease that cut a recent season well below average shows the exposure. It does not show that the business could not pay. That depends on what such a season would do to the cash flow, with fixed costs carried in full, advances to farmers who did not deliver written off, and cash read month by month. An agribusiness usually buys its crop in a few weeks and sells it over many months, so its borrowing peaks after harvest, and a repayment due then is harder to meet than one set after the crop is sold.

Two other events stop sales rather than supply: a shipment stopped at a border for food safety, residues or pests, and a certificate needed to sell (food safety, organic, plant health, export approval) suspended or withdrawn. Produce that spoils for want of collection, cooling, testing, storage or a cold chain is lost as surely as produce never grown.

## What limits the damage

Irrigation reduces what a drought takes, though not what a flood or a disease takes. Buying from regions with different weather spreads the risk, and crop or weather insurance transfers part of it, for the perils and the area the policy names. The loan itself can be fitted to the season through its repayment dates and profile.

In the Cedar Foods example, an invented dairy processor in Kenya, the milk comes from about 6,000 smallholders through three cooperatives, under contracts that fix volumes but not prices. The plant receives about a third less milk from January to March, and the chief financial officer attributed the fall in the 2025 gross margin to an 18 per cent rise in milk prices during the drought, an explanation given on one call and not yet checked against any account. The second line would double processing capacity, and nothing read so far shows where the additional milk would come from.

## How the framework examines it

The assumption is decided on a modelled case. Two risk signals, farmers who sold elsewhere and a season cut by weather, pests or disease, lead to one test: would cash flow pay all debt service, the new loan included, through a season as bad as the worst of ten years, with unrecovered advances to farmers written off? Three tests stand on their own: projected volumes beyond what was delivered or contracted, a border rejection or lost certificate, and no control of collection, storage and the cold chain. Questions record the cover, the share bought from independent farmers, the worst season and the months of peak borrowing. The mitigation check on protections follows a bad season or a failed case, which is rerun with them.

<!-- build:begin glance -->
- **Assumption:** A bad season, a broken supply chain or a rejected shipment would not stop the party from servicing its debt.
- **Assessment area:** Business. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, modelled.
- **Applies only when:** OBS_SECTOR_002 is `agribusiness`; or OBS_ACTIVITY_001 is `farm_produce`.
- **Matters more when:**
  - OBS_VALUE_CHAIN_001 is `primary_producer`. A grower carries the weather, the pests and the disease itself.
  - OBS_VALUE_CHAIN_001 is `manufacturer`. A processor has fixed costs to cover and needs its full intake every season.
- **Looked at again when a new source arrives:**
  - Audited financial statements. The accounts of a new season show intake and stock written off.
- **Looked at again when another check is answered:**
  - OBS_AGRI_005 is yes. A season has been lost, so what it cost and whether the protections worked need a new look.
- **Leads to:**
  - [Projections and downside](CAS_PROJECTIONS_001.md), when OBS_AGRI_010 is no. The volumes in the projections then have to be cut to what the supply can deliver.
  - [Projections and downside](CAS_PROJECTIONS_001.md), when OBS_AGRI_005 is yes. The downside case should repeat a season of that kind.
  - [Liquidity](CAS_LIQUIDITY_001.md), when OBS_AGRI_009 is given. Cash has to be read in the months this answer names, not at the year-end.
  - [Working capital](CAS_WORKING_CAP_001.md), when OBS_AGRI_009 is given. Stock and seasonal borrowing peak in the months this answer names.
  - [Terms](CAS_TERM_SHEET_001.md), when OBS_AGRI_011 is no. The amount, the repayment profile and the dates of the loan can still be set to the season.
  - [Insurance](CAS_COVERAGE_001.md), when OBS_AGRI_MIT_001 is `crop_or_weather_insurance`. The party now relies on the insurer to pay.
- **Checks:** 4 questions, 2 risk signals, 4 tests, 1 mitigation check. Conditional: 3 of 11.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_AGRI_001 | question | number |  | What share of the crop or other farm produce that the party processes or trades, by volume, does it buy from ... |
| OBS_AGRI_002 | risk signal | yes/no |  | In any of the last five seasons, did farmers that the party had contracted or financed deliver less than ... |
| OBS_AGRI_010 | test | yes/no |  | Is the highest yearly volume of crop, milk or other farm produce that the projections count on no more than ... |
| OBS_AGRI_004 | question | number |  | What was the party's lowest yearly harvest or intake in the last ten years, as a percentage of the average of ... |
| OBS_AGRI_005 | risk signal | yes/no |  | In the last five years, has drought, flood, frost, a pest or a disease cut the party's harvest or intake in a ... |
| OBS_AGRI_007 | test | yes/no |  | In the last five years, was a shipment of the party stopped at a border for food safety, residues or pests, ... |
| OBS_AGRI_008 | test | yes/no |  | Does the party own, or hold under a contract that runs through the season, what it needs to keep the produce ... |
| OBS_AGRI_009 | question | text |  | In which months of the year is the party's cash lowest and its borrowing highest, and what causes it? |
| OBS_AGRI_011 | test | yes/no | OBS_AGRI_005 or OBS_AGRI_002 goes against its assumption | If the party's harvest or intake fell for one season by as much as in its worst season of the last ten years, ... |
| OBS_AGRI_012 | question | number | OBS_AGRI_011 is answered | In the case of OBS_AGRI_011, how many times would the party's cash flow cover the service of all its debt in ... |
| OBS_AGRI_MIT_001 | mitigation check | choice | OBS_AGRI_005 or OBS_AGRI_011 goes against its assumption | What protects the party against a bad season? |
<!-- build:end -->

Volumes the supply cannot deliver, and a season of the kind found, go into the downside case under [Projections and downside](CAS_PROJECTIONS_001.md). Cash and seasonal borrowing are read in the months of the low point under [Liquidity](CAS_LIQUIDITY_001.md) and [Working capital](CAS_WORKING_CAP_001.md). A loan that fails the season case can still be fitted to it under [Terms](CAS_TERM_SHEET_001.md), and crop or weather insurance is examined under [Insurance](CAS_COVERAGE_001.md).

## Limits and open questions

- **A season on record, not a worse one.** The case shows whether the debt is carried through a season as bad as one already seen in ten years. A failed case shows how the loan might fail, not a default.
- **What opens the case.** It is asked only after one of the two risk signals, so a bad season six to ten years ago does not open it on its own.
- **A clean record is only as good as the search.** A finding of no bad season or no border rejection counts only as far as five years of record and the search could have found one.
- **Indicative thresholds.** Four fifths of the agreed or average volume, and the worst season of ten years, are guides. An institution sets its own.
- **Rejection by a customer.** A batch or shipment that a customer rejects is examined under [Operations](CAS_OPERATIONS_001.md), not here.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic opens on OBS_SECTOR_002 `agribusiness`, or on OBS_ACTIVITY_001 `farm_produce` for a business of another sector, such as a food manufacturer that buys from smallholders. OBS_AGRI_002 and OBS_AGRI_005 are [risk signals](../reference/risk-signal.md) of the one risk driver they share, intake that falls in a season, and OBS_AGRI_011 is its [test](../reference/test.md) (paper, section 4, and Annex A.1, rule 3). OBS_AGRI_004 gives the depth of the season for the case, OBS_AGRI_009 its months, and OBS_AGRI_012 records the cover. The earlier reading took all five tests for risk signals. OBS_AGRI_010, OBS_AGRI_007 and OBS_AGRI_008 stay tests, observed, because no test here shows that their exposure leaves debt service whole: produce that may not exist, a market lost at the border, produce that spoils. OBS_AGRI_MIT_001 is a [mitigation check](../reference/mitigation-measure.md): irrigation and other regions reduce the fall, insurance is a transfer, and the case is run again with them; it records that a protection exists, and the rerun shows what it is worth. A yes to OBS_AGRI_005 also marks the topic for review.

**History.** The two reviews behind version 4.0.1 added OBS_AGRI_010, and collection and cooling on the way in to OBS_AGRI_008. Since version 4.1.0 OBS_SECTOR_002 goes by where the profit comes from, which decides whether a trader of farm produce is asked this topic (`bankability/CHANGES.md`, versions 4.0.1 and 4.1.0). Version 5.0.0 gave the topic its statement type and basis, added the season test OBS_AGRI_011 with its margin OBS_AGRI_012, made OBS_AGRI_002 and OBS_AGRI_005 risk signals of it, had the mitigation check rerun its case, and opened the topic also where OBS_ACTIVITY_001 finds farm produce grown, bought, processed or traded by a business of another sector (`bankability/CHANGES.md`, version 5.0.0).

**Open points.**

- Not built: a mitigation check after OBS_AGRI_002, OBS_AGRI_007 or OBS_AGRI_008. The remedy for a lost certificate or a missing cold chain is to answer the test again on a new date, which needs no check; which protections against side-selling a lender should verify (a price that follows the market, joint liability among farmers) is left for credit review.
- Not built: naming OBS_PROJ_006 as this topic's test. `follow_up_test_ids` names only tests of the risk signal's own topic (`bankability/CHANGES.md`, version 4.5.0); OBS_AGRI_011 lets a downside case of OBS_PROJ_006 that cuts the intake as far answer it.
- The assumption names a rejected shipment, but rejection by a customer is asked in OBS_OPS_006 of [CAS_OPERATIONS_001](CAS_OPERATIONS_001.md).
- OBS_AGRI_011 takes the advances to farmers from the records asked under OBS_WC_009, which moved to [CAS_CLIENT_FINANCE_001](CAS_CLIENT_FINANCE_001.md). That topic opens on the same answers as this one (OBS_SECTOR_002 is `agribusiness`, or OBS_ACTIVITY_001 is `farm_produce`) and is asked of the same parties, so the check stays asked wherever this topic is.
- To confirm: that `farm_produce` in OBS_ACTIVITY_001 should open this whole topic for a business whose sector is another, at the guide of about a tenth of revenue, profit or the cost of inputs.
- To confirm: OBS_AGRI_011 as the test, with its season (the worst of ten years, or the worst shortfall of contracted farmers where the party now buys more from them), its prices and costs, advances counted as lost, and the debt service of the first full year of repayment, which for a loan that funds new capacity sets the new debt against today's intake.
- To confirm: OBS_AGRI_012, the cover of debt service in that case, as the margin to record.
- To confirm: OBS_AGRI_002 and OBS_AGRI_005 as risk signals, so that a past shortfall no longer gives the topic an adverse finding until OBS_AGRI_011 is answered.
- To confirm: that OBS_AGRI_010, OBS_AGRI_007 and OBS_AGRI_008 should give the topic an adverse finding, as tests do; the earlier reading took them as risk signals, but no test here measures what produce that does not exist, a lost market or a missing cold chain would cost.
- To confirm: whether four fifths is the right guide in OBS_AGRI_002 and OBS_AGRI_005.

**Sources.** Methodology paper, sections 4, 5 and 6, and Annex A.1. `bankability/CHANGES.md`, versions 4.0.1, 4.1.0, 4.5.0 and 5.0.0.
