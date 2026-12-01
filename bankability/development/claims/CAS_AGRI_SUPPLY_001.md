---
title: Agribusiness: crop, supply and season
about: CAS_AGRI_SUPPLY_001
---

# Agribusiness: crop, supply and season

## What it is

The lender relies on an agribusiness still paying its debt through a poor harvest, produce that does not arrive, or a shipment that its market turns away. A season, a failure of supply or a rejection whose cost the party's cash flow could not carry shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** A bad season, a broken supply chain or a rejected shipment would not stop the party from servicing its debt.
- **Pillar:** Business. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Applies only when:** OBS_SECTOR_002 is `agribusiness`.
- **Checks:** 3 questions, 5 tests, 1 mitigant. With a condition of their own: 1 of 9.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_AGRI_001 | question | number |  | What share of the crop or other farm produce that the party processes or trades, by volume, does it buy from ... |
| OBS_AGRI_002 | test | yes/no |  | In any of the last five seasons, did farmers that the party had contracted or financed deliver less than ... |
| OBS_AGRI_010 | test | yes/no |  | Is the highest yearly volume of crop, milk or other farm produce that the projections count on no more than ... |
| OBS_AGRI_004 | question | number |  | What was the party's lowest yearly harvest or intake in the last ten years, as a percentage of the average of ... |
| OBS_AGRI_005 | test | yes/no |  | In the last five years, has drought, flood, frost, a pest or a disease cut the party's harvest or intake in a ... |
| OBS_AGRI_007 | test | yes/no |  | In the last five years, was a shipment of the party stopped at a border for food safety, residues or pests, ... |
| OBS_AGRI_008 | test | yes/no |  | Does the party own, or hold under a contract that runs through the season, what it needs to keep the produce ... |
| OBS_AGRI_009 | question | text |  | In which months of the year is the party's cash lowest and its borrowing highest, and what causes it? |
| OBS_AGRI_MIT_001 | mitigant | choice | OBS_AGRI_005 goes against its assumption | What protects the party against a bad season? |
<!-- build:end -->

## What we know

**How it is tested today.** The indicator opens once OBS_SECTOR_002 says agribusiness. Five tests can go against the claim: side-selling (OBS_AGRI_002), projected intake beyond what was delivered or contracted (OBS_AGRI_010), a season cut by weather or disease (OBS_AGRI_005), a border rejection or lost certificate (OBS_AGRI_007), and no control of collection, storage or cold chain (OBS_AGRI_008). Only OBS_AGRI_005 opens the mitigant OBS_AGRI_MIT_001, and a yes to it also marks the claim for a new look. OBS_AGRI_009 names the months of peak borrowing for [CAS_LIQUIDITY_001](CAS_LIQUIDITY_001.md) and [CAS_WORKING_CAP_001](CAS_WORKING_CAP_001.md).

**In the paper's terms.** Our reading: a [robustness claim](../concepts/claim.md), modelled. OBS_AGRI_001, OBS_AGRI_004 and OBS_AGRI_009 are [discovery](../concepts/discovery.md). The five tests are [risk signals](../concepts/risk-signal.md): each shows a past shortfall, an exposure or a missing control, and the party could still pay. Today each marks the claim challenged. OBS_AGRI_MIT_001 tests a buffer or a transfer. No check here is a [claim test](../concepts/claim-test.md). The nearest is OBS_PROJ_006, a downside case in [CAS_PROJECTIONS_001](CAS_PROJECTIONS_001.md), the indicator that OBS_AGRI_005 and OBS_AGRI_010 lead to.

**What its tests can and cannot establish.** A no to OBS_AGRI_005 or OBS_AGRI_007 counts only as far as five years and the search could have found an event (paper, section 6, "What a test can establish"). OBS_AGRI_MIT_001 records that a protection exists, not that it answers the event: its note says irrigation does not help against a flood.

**History.** The two reviews behind version 4.0.1 added OBS_AGRI_010, and collection and cooling on the way in to OBS_AGRI_008. Since version 4.1.0 OBS_SECTOR_002 goes by where the profit comes from, which decides whether a trader of farm produce is asked this indicator (CHANGES.md, versions 4.0.1 and 4.1.0).

## Assumptions and open points

- Proposal: name OBS_PROJ_006, run on the season OBS_AGRI_004 finds, as this claim's test. OBS_PROJ_006 looks back five years and OBS_AGRI_004 ten.
- Proposal: treat the five tests as risk signals that point to that test, without marking the claim challenged. `tested_by` names only tests of the signal's own indicator, and the build refuses any other (CHANGES.md, standard 4.5.0), so OBS_PROJ_006 cannot be named from here.
- Proposal: a mitigant after OBS_AGRI_002, OBS_AGRI_007 or OBS_AGRI_008 goes against the claim. Today they open none.
- The claim names a rejected shipment, but rejection by a customer is asked in OBS_OPS_006 of [CAS_OPERATIONS_001](CAS_OPERATIONS_001.md).
- To confirm: whether four fifths is the right guide in OBS_AGRI_002 and OBS_AGRI_005.

## Sources

- Paper, sections 4, 5 and 6.
- CHANGES.md, versions 4.0.1 and 4.1.0.

