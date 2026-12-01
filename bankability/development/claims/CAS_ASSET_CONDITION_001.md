---
title: Operating assets
about: CAS_ASSET_CONDITION_001
---

# Operating assets

## What it is

The lender relies on each asset that carries repayment or secures the loan working until the last repayment, with its upkeep and replacement already in the projections. Repair, overhaul or replacement that falls due before maturity and that the projections leave out shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The asset can do its work until the loan is repaid without spending that the projections do not show.
- **Pillar:** Business. **Asked of:** asset. **Ideally by:** Due diligence.
- **Checks:** 2 questions, 5 tests, 1 mitigant. With a condition of their own: 6 of 8.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_ASSET_005 | question | choice |  | Who owns the asset? |
| OBS_ASSET_007 | question | yes/no |  | Does repayment depend on this asset: does it carry about a tenth or more of the output or the earnings that ... |
| OBS_ASSET_001 | test | choice | OBS_ASSET_007 is yes | What condition is the asset in? |
| OBS_ASSET_002 | test | yes/no | OBS_ASSET_007 is yes | Has someone independent of the party (an engineer, a surveyor or a valuer) inspected the asset and reported ... |
| OBS_ASSET_003 | test | yes/no | OBS_ASSET_007 is yes | Is there a written maintenance plan for the asset, with a budget that is carried into the projections? |
| OBS_ASSET_004 | test | yes/no | OBS_ASSET_007 is yes | Has maintenance that was due on the asset been put off, so that a backlog has built up? |
| OBS_ASSET_006 | test | yes/no | OBS_ASSET_007 is yes | Is the remaining useful life of the asset shorter than the time until the final repayment of the proposed ... |
| OBS_ASSET_MIT_001 | mitigant | yes/no | OBS_ASSET_001 or OBS_ASSET_004 or OBS_ASSET_006 goes against its assumption | Is the cost of the repair, overhaul or replacement that the asset needs included in the projections, with its ... |
<!-- build:end -->

## What we know

**How it is tested today.** OBS_ASSET_005 records the owner and calls for an `owns` link. The five tests wait for OBS_ASSET_007, on whether repayment or security rests on the asset, and a no leaves them unasked. They ask about condition (OBS_ASSET_001), an independent inspection (OBS_ASSET_002), a maintenance budget in the projections (OBS_ASSET_003), a backlog (OBS_ASSET_004) and a life shorter than the loan (OBS_ASSET_006). Poor condition, a backlog or a short life opens OBS_ASSET_MIT_001.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md) for the projections, observed. OBS_ASSET_005 and OBS_ASSET_007 are [discovery](../concepts/discovery.md). OBS_ASSET_001, OBS_ASSET_004 and OBS_ASSET_006 are [risk signals](../concepts/risk-signal.md): each names spending that may come, and the claim holds if the projections carry it. OBS_ASSET_003 is a risk signal too, because a no can mean only that no written plan exists. OBS_ASSET_002, a risk signal, bears on [evidence quality](../concepts/evidence-quality.md). Today all five mark the claim challenged. OBS_ASSET_MIT_001 is in the paper's terms the [claim test](../concepts/claim-test.md): a no is spending the projections do not show. The list counts it as a [mitigant](../concepts/mitigant.md), so a no to it does not by itself challenge the claim.

**What its tests can and cannot establish.** For OBS_ASSET_001, what the analyst saw on a site visit counts as stated. OBS_ASSET_006 uses the engineer's technical life, cut short where a lease or a concession ends first. Our reading: the lender relies on every asset that carries repayment, so full [coverage](../concepts/coverage.md) needs each one recorded and answered under OBS_ASSET_007, reconciled to an asset register (paper, Annex A.1 rule 2).

**History.** OBS_ASSET_007 is new in version 4.2.0, after every plant was examined as if repayment hung on it. Since 4.2.2 the earnings are the asset's own before financing costs (CHANGES.md, versions 4.2.0 and 4.2.2).

## Assumptions and open points

- Proposal: count a no to OBS_ASSET_MIT_001 against the claim, and treat OBS_ASSET_001, OBS_ASSET_004 and OBS_ASSET_006 as risk signals that open it.
- Proposal: open OBS_ASSET_MIT_001 also when OBS_ASSET_003 goes against the claim.
- OBS_ASSET_MIT_001 also asks for funding, which the claim does not name.
- OBS_ASSET_003 joins a written plan and a budget. Only the budget speaks to the claim.
- To confirm: whether about a tenth of output or earnings is the right point at which an asset matters.

## Sources

- Paper, sections 5 and 6, and Annex A.1.
- CHANGES.md, versions 4.2.0 and 4.2.2.

