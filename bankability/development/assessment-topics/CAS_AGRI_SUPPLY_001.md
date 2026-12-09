---
title: Agribusiness: crop, supply and season
about: CAS_AGRI_SUPPLY_001
---

# Agribusiness: crop, supply and season

## What it is

The lender relies on an agribusiness still paying its debt through a poor harvest, produce that does not arrive, or a shipment that its market turns away. A season, a failure of supply or a rejection whose cost the party's cash flow could not carry shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Testable statement:** A bad season, a broken supply chain or a rejected shipment would not stop the party from servicing its debt.
- **Assessment area:** Business. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, modelled.
- **Applies only when:** OBS_SECTOR_002 is `agribusiness`; or OBS_ACTIVITY_001 is `farm_produce`.
- **Checks:** 4 questions, 2 risk signals, 4 tests, 1 mitigation check. With a condition of their own: 3 of 11.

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

## What we know

**How it is tested today.** The topic opens once OBS_SECTOR_002 says agribusiness, or OBS_ACTIVITY_001 records `farm_produce` for a business of another sector, such as a food manufacturer that buys from smallholders. Four tests can go against the statement: projected intake beyond what was delivered or contracted (OBS_AGRI_010), a border rejection or lost certificate (OBS_AGRI_007), no control of collection, storage or cold chain (OBS_AGRI_008), and OBS_AGRI_011, whether debt service is still paid through a season with harvest or intake as low as the worst of ten years, with advances to farmers who did not deliver counted as lost. Two risk signals open OBS_AGRI_011: side-selling by contracted or financed farmers (OBS_AGRI_002) and a season cut by weather, pests or disease (OBS_AGRI_005). OBS_AGRI_012 records the cover of debt service in that case. The mitigation check OBS_AGRI_MIT_001 follows OBS_AGRI_005 or OBS_AGRI_011, and its case is run again with the protection; crop or weather insurance leads to [CAS_COVERAGE_001](CAS_COVERAGE_001.md). A yes to OBS_AGRI_005 also marks the topic for review. OBS_AGRI_009 names the months of peak borrowing for [CAS_LIQUIDITY_001](CAS_LIQUIDITY_001.md), [CAS_WORKING_CAP_001](CAS_WORKING_CAP_001.md) and the case of OBS_AGRI_011.

**In the paper's terms.** The framework holds a [resilience assumption](../reference/testable-statement.md), modelled: OBS_AGRI_011 decides it on a case (paper, section 6 and Annex A.1, rule 3). OBS_AGRI_010, OBS_AGRI_007 and OBS_AGRI_008 are observed. OBS_AGRI_001, OBS_AGRI_004, OBS_AGRI_009 and OBS_AGRI_012 are questions; OBS_AGRI_004 gives the depth of the season for the case. OBS_AGRI_002 and OBS_AGRI_005 are [risk signals](../reference/risk-signal.md) tested by OBS_AGRI_011, the [test](../reference/test.md) of the one risk driver they share, intake that falls in a season (paper, section 4). The earlier reading of this page took all five tests as risk signals. Three stay tests, because no test here shows that their exposure leaves debt service whole: projected produce that may not exist (OBS_AGRI_010, which leads to [CAS_PROJECTIONS_001](CAS_PROJECTIONS_001.md)), a shipment stopped at a border or a certificate suspended or withdrawn (OBS_AGRI_007), and produce that spoils for want of control (OBS_AGRI_008). OBS_AGRI_MIT_001 is a [mitigation check](../reference/mitigation-measure.md): irrigation and other regions are remedies that reduce the fall, insurance a transfer.

**What its tests can and cannot establish.** OBS_AGRI_011 shows whether the debt is carried through a season as bad as one already on record, not through a worse one; a no shows how the loan might fail, not a default (paper, section 5). It opens only on the two risk signals, so a bad season six to ten years ago does not open it on its own. A no to OBS_AGRI_005 or OBS_AGRI_007 counts only as far as five years and the search could have found an event (paper, section 6, "What a test can establish"). OBS_AGRI_MIT_001 records that a protection exists; the case run again with it shows what it is worth against the event.

**History.** The two reviews behind version 4.0.1 added OBS_AGRI_010, and collection and cooling on the way in to OBS_AGRI_008. Since version 4.1.0 OBS_SECTOR_002 goes by where the profit comes from, which decides whether a trader of farm produce is asked this topic (CHANGES.md, versions 4.0.1 and 4.1.0). The rebuild gave the topic its statement type and basis, added the season test OBS_AGRI_011 with its margin OBS_AGRI_012, made OBS_AGRI_002 and OBS_AGRI_005 risk signals of it, and had the mitigation check rerun its case (CHANGES.md, version 5.0.0). For the whole framework, the topic also opens where OBS_ACTIVITY_001 finds farm produce grown, bought, processed or traded by a business of another sector (CHANGES.md, version 5.0.0).

## Assumptions and open points

- Not built: a mitigation check after OBS_AGRI_002, OBS_AGRI_007 or OBS_AGRI_008. The remedy for a lost certificate or a missing cold chain is to answer the test again on a new date, which needs no check; which protections against side-selling a lender should verify (a price that follows the market, joint liability among farmers) is left for credit review.
- Not built: naming OBS_PROJ_006 as this topic's test. `follow_up_test_ids` names only tests of the risk signal's own topic (CHANGES.md, version 4.5.0); OBS_AGRI_011 lets a downside case of OBS_PROJ_006 that cuts the intake as far answer it.
- The statement names a rejected shipment, but rejection by a customer is asked in OBS_OPS_006 of [CAS_OPERATIONS_001](CAS_OPERATIONS_001.md).
- OBS_AGRI_011 takes the advances to farmers from the records asked under OBS_WC_009, which moved to [CAS_CLIENT_FINANCE_001](CAS_CLIENT_FINANCE_001.md). That topic opens on the same answers as this one (OBS_SECTOR_002 is `agribusiness`, or OBS_ACTIVITY_001 is `farm_produce`) and is asked of the same parties, so the check stays asked wherever this topic is.
- To confirm: that `farm_produce` in OBS_ACTIVITY_001 should open this whole topic for a business whose sector is another, at the guide of about a tenth of revenue, profit or the cost of inputs.
- To confirm: OBS_AGRI_011 as the test, with its season (the worst of ten years, or the worst shortfall of contracted farmers where the party now buys more from them), its prices and costs, advances counted as lost, and the debt service of the first full year of repayment, which for a loan that funds new capacity sets the new debt against today's intake.
- To confirm: OBS_AGRI_012, the cover of debt service in that case, as the margin to record.
- To confirm: OBS_AGRI_002 and OBS_AGRI_005 as risk signals, so that a past shortfall no longer gives the topic an adverse finding until OBS_AGRI_011 is answered.
- To confirm: that OBS_AGRI_010, OBS_AGRI_007 and OBS_AGRI_008 should give the topic an adverse finding, as tests do; the earlier reading took them as risk signals, but no test here measures what produce that does not exist, a lost market or a missing cold chain would cost.
- To confirm: whether four fifths is the right guide in OBS_AGRI_002 and OBS_AGRI_005.

## Sources

- Paper, sections 4, 5 and 6, and Annex A.1.
- CHANGES.md, versions 4.0.1, 4.1.0 and 5.0.0.

