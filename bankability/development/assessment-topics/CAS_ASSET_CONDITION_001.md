---
title: Operating assets
about: CAS_ASSET_CONDITION_001
---

# Operating assets

<!-- build:begin description -->
Machines, buildings and networks wear out, and the cost of keeping them running rarely comes at a convenient time. The topic asks who owns each asset that earns the cash flow or secures the loan, what an independent inspection found, whether maintenance has been put off, and whether the asset will outlast the loan. Repair or replacement due before then should be in the projections, realistically costed and funded.
<!-- build:end -->

## What an asset will cost before the loan is repaid

The question is less whether an asset is old than whether its future cost is in the numbers. A twenty-year-old turbine, kiln or cold store can run well for another decade if it has been maintained, and a new one can need expensive work in its fifth year if that was the design. What harms a loan is spending that nobody planned: an overhaul that falls due in the middle of the repayment schedule, a backlog of postponed repairs that a new owner inherits, or a replacement needed before the final instalment because the asset reaches the end of its working life first.

Three things tell the story. The condition of the asset today, ideally reported by an engineer, surveyor or valuer who has inspected it within the last few years, because the owner's own description is an interested one. The maintenance record, where spending that falls while the asset ages often means that work has been put off. And the remaining life, which is the engineer's technical estimate, not the period over which the accounts depreciate the asset. Where the asset is leased or held under a concession, its working life for the business ends when the lease or concession does, however long the steel would last.

Ownership matters for the same reason. An asset that the business uses but does not own can be taken back, and cannot be given as security. Who holds the title belongs at the start of the inquiry.

## Bringing the cost into the projections

None of this is examined for every asset a business has. It matters for the assets that carry a material part of the output or earnings, and for any asset offered as security, where its condition also sets the value of the security. In real estate and infrastructure the asset is the business: a building's condition sets its rent, and an infrastructure asset has to stay available to earn its payments.

A weakness found here is usually resolved by bringing the spending into the plan rather than by declining the loan. Take a flour mill that borrows over eight years. Its milling line is twenty years old and runs at its rated output, and the projections carry a yearly maintenance budget. An engineer's inspection finds that the rollers and drives will need a full overhaul in the fourth year, at about 3 million, and that the silos carry 0.5 million of repairs that were put off. The projections show neither. Once the 3.5 million is added, the question becomes how it will be funded: from a reserve built up over the first three years, from the owners, or from new debt agreed in advance. A maintenance reserve or a covenant on capital expenditure can make that answer binding. Without the inspection, nobody would have known the amount to plan for.

## How the framework examines it

The assumption is examined for each asset that carries about a tenth of the output or earnings that repay the loan, or is offered as security. Two tests apply to every such asset: an independent inspection in the last three years, and a maintenance budget carried into the projections. Three risk signals, poor condition, a backlog of maintenance and a life shorter than the loan, each open a third test, which asks whether the projections carry and fund the spending that the engineer or the valuer says is needed. A question then records how far the projections are from that estimate. The remaining life rests on an engineer's judgment. There is no mitigation check.

<!-- build:begin glance -->
- **Assumption:** The asset can do its work until the loan is repaid without spending that the projections do not show.
- **Assessment area:** Business. **Asked of:** asset. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, observed.
- **Matters more when:**
  - OBS_COLLATERAL_001 is `single_asset`. One asset secures the loan, so its condition decides both the cash flow and the value of the security.
  - OBS_SECTOR_002 is `real_estate`. In real estate the building is the business, and its condition sets the rent and the value.
  - OBS_SECTOR_002 is `infrastructure`. An infrastructure asset has to stay available to earn its payments and to keep its concession.
- **Looked at again when a new source arrives:**
  - Technical feasibility. An engineer's report can change the view of the condition, the remaining life and the spending needed.
  - Valuation report. A valuer who has inspected the asset reports on its condition and its remaining life.
- **Checks:** 3 questions, 3 risk signals, 3 tests. Conditional: 7 of 9.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_ASSET_005 | question | choice |  | Who owns the asset? |
| OBS_ASSET_007 | question | yes/no |  | Does repayment depend on this asset: does it carry about a tenth or more of the output or the earnings that ... |
| OBS_ASSET_001 | risk signal | choice | OBS_ASSET_007 is yes | What condition is the asset in? |
| OBS_ASSET_002 | test | yes/no | OBS_ASSET_007 is yes | Has someone independent of the party (an engineer, a surveyor or a valuer) inspected the asset and reported ... |
| OBS_ASSET_003 | test | yes/no | OBS_ASSET_007 is yes | Is there a written maintenance plan for the asset, with a budget that is carried into the projections? |
| OBS_ASSET_004 | risk signal | yes/no | OBS_ASSET_007 is yes | Has maintenance that was due on the asset been put off, so that a backlog has built up? |
| OBS_ASSET_006 | risk signal | yes/no | OBS_ASSET_007 is yes | Is the remaining useful life of the asset shorter than the time until the final repayment of the proposed ... |
| OBS_ASSET_MIT_001 | test | yes/no | OBS_ASSET_001 or OBS_ASSET_004 or OBS_ASSET_006 goes against its assumption | Is the cost of the repair, overhaul or replacement that the asset needs included in the projections, with its ... |
| OBS_ASSET_008 | question | number | OBS_ASSET_MIT_001 is answered | By how much does the amount that the projections carry for the repair, overhaul or replacement of the asset ... |
<!-- build:end -->

Where one asset carries most of the output, the topic is reached from [Operations](CAS_OPERATIONS_001.md), and the cover for its loss is examined under [Insurance](CAS_COVERAGE_001.md). An asset offered as security is examined for its value and title under [Asset given as security](CAS_SECURITY_ASSET_001.md). Where a lease or a concession ends before the loan, its term and the right to renew are read under [Material contract](CAS_CONTRACT_REVIEW_001.md) and [Licences and regulation](CAS_REGULATORY_001.md).

## Limits and open questions

- **A budget is not proof that it is enough.** An asset in good condition with no backlog and a long life is held to the projections only by whether a maintenance budget is in them. The budget is recorded beside any estimate, but nothing tests that it is sufficient.
- **The answer is as good as the estimate.** Whether the projections carry what the asset needs is judged against the engineer's or valuer's estimate, so it leans on the inspection. What the analyst saw on a site visit counts as stated, not as an inspection.
- **No mitigation once the spending is missing.** If the projections do not carry the spending, nothing here asks about a maintenance reserve or an owner's promise to fund it.
- **Which assets matter.** About a tenth of output or earnings and an inspection within three years are indicative thresholds. Full coverage needs every asset that carries repayment recorded and reconciled to an asset register.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** A [resilience assumption](../reference/testable-statement.md), observed: spending the projections leave out shows how the deal might fail without ruling it out (paper, section 5). OBS_ASSET_005 records the owner and calls for an `owns` relationship. The other checks wait for OBS_ASSET_007, and a no leaves them unasked; its earnings are the asset's own before financing costs. OBS_ASSET_001, OBS_ASSET_004 and OBS_ASSET_006 are [risk signals](../reference/risk-signal.md) that name OBS_ASSET_MIT_001: each shows spending that may come, and the assumption holds if the projections carry it. OBS_ASSET_MIT_001 is therefore the [test](../reference/test.md) they open, no longer a [mitigation check](../reference/mitigation-measure.md); where the life ends with a lease or a concession, the spending is the cost of renewing it, and a yes needs a right to renew that the party can use on its own. OBS_ASSET_008 records its margin. An earlier reading took OBS_ASSET_002 and OBS_ASSET_003 for risk signals. OBS_ASSET_003 stays a test because a maintenance budget missing from the projections is the assumption's own failure. OBS_ASSET_002 stays a test because without an independent inspection nothing can set what the asset needs against the projections, which bears on [evidence quality](../reference/evidence-quality.md). Full [test coverage](../reference/test-coverage.md) needs every asset that carries repayment answered under OBS_ASSET_007 and reconciled to an asset register (paper, Annex A.1 rule 2).

**History.** OBS_ASSET_007 is new in version 4.2.0, after every plant was examined as if repayment hung on it. Since 4.2.2 the earnings are the asset's own before financing costs (`bankability/CHANGES.md`, versions 4.2.0 and 4.2.2). Version 5.0.0 gave the topic a statement type and a basis, made OBS_ASSET_001, OBS_ASSET_004 and OBS_ASSET_006 risk signals with OBS_ASSET_MIT_001 as their test instead of a mitigation check, added the margin in OBS_ASSET_008 and said what not knowing means for four checks.

**Open points.**

- Not built: opening OBS_ASSET_MIT_001 when OBS_ASSET_003 goes against the assumption. OBS_ASSET_003 is itself a test, on routine maintenance, while OBS_ASSET_MIT_001 asks about repair, overhaul and replacement.
- OBS_ASSET_MIT_001 also asks for funding, which the assumption does not name. Its note reads funding as the source the projections show, so spending carried in the cash flow counts as funded. Its ID still reads as a mitigation check.
- OBS_ASSET_003 joins a written plan and a budget. Only the budget speaks to the assumption: a no where the budget is in the projections but no written plan exists would give the topic an adverse finding.
- No mitigation check answers a no to OBS_ASSET_MIT_001, such as a maintenance reserve or an owner's promise to fund the spending.
- To confirm: the statement type, a resilience assumption, where the earlier reading was a necessary condition.
- To confirm: OBS_ASSET_MIT_001 as the test, and OBS_ASSET_001, OBS_ASSET_004 and OBS_ASSET_006 as the risk signals that open it.
- To confirm: that OBS_ASSET_002 and OBS_ASSET_003 stay tests, though an earlier reading took them for risk signals.
- To confirm: OBS_ASSET_008, the amount the projections carry above or below the estimate of the engineer or the valuer.
- To confirm: that OBS_ASSET_MIT_001 settles a life cut short by a lease or a concession only where the party can renew on its own and the projections carry the cost. The end of the term itself is asked in CAS_CONTRACT_REVIEW_001 and CAS_REGULATORY_001.
- To confirm: whether about a tenth of output or earnings is the right point at which an asset matters, and three years as the guide for an inspection in OBS_ASSET_002.

**Sources.** Methodology paper, sections 5 and 6, and Annex A.1. `bankability/CHANGES.md`, versions 4.2.0, 4.2.2 and 5.0.0.
