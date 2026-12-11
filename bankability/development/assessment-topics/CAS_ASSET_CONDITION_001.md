---
title: Operating assets
about: CAS_ASSET_CONDITION_001
---

# Operating assets

<!-- build:begin description -->
Machines, buildings and networks wear out, and the cost of keeping them running rarely comes at a convenient time. The topic asks who owns each asset that earns the cash flow or secures the loan, what an independent inspection found, whether maintenance has been put off, and whether the asset will outlast the loan. Repair or replacement due before then should be in the projections, realistically costed and funded.
<!-- build:end -->

## How the framework examines it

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

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** OBS_ASSET_005 records the owner and calls for an `owns` relationship. The other checks wait for OBS_ASSET_007, on whether repayment or security rests on the asset, and a no leaves them unasked. OBS_ASSET_002 asks for an independent inspection and OBS_ASSET_003 for a maintenance budget in the projections. Poor condition (OBS_ASSET_001), a backlog (OBS_ASSET_004) or a life shorter than the loan (OBS_ASSET_006) each open OBS_ASSET_MIT_001, which asks whether the projections carry and fund the spending that the engineer or the valuer says the asset needs before the final repayment. Where the life ends with a lease or a concession, that spending is the cost of renewing it, and a yes needs a right to renew that the party can use on its own. OBS_ASSET_008 records by how much the projections carry more or less than that estimate.

**In the paper's terms.** The framework holds a [resilience assumption](../reference/testable-statement.md), observed, with the lender's repayment at stake. That the asset will last until the loan is repaid is a statement about the future, and spending the projections leave out shows how the deal might fail without ruling it out (paper, section 5). Its tests rest on inspection reports, valuations and the projections; the remaining life in OBS_ASSET_006 is an engineer's judgment. OBS_ASSET_005 and OBS_ASSET_007 are [discovery](../reference/discovery.md). OBS_ASSET_008 is a question that records the margin of OBS_ASSET_MIT_001. OBS_ASSET_001, OBS_ASSET_004 and OBS_ASSET_006 are [risk signals](../reference/risk-signal.md) that name OBS_ASSET_MIT_001: each shows spending that may come, and the statement holds if the projections carry it. OBS_ASSET_MIT_001 is the [test](../reference/test.md) they open, no longer a [mitigation check](../reference/mitigation-measure.md): a no is spending the projections do not show. OBS_ASSET_002 and OBS_ASSET_003 are tests too. An earlier reading took both for risk signals. OBS_ASSET_003 stays a test because a maintenance budget missing from the projections is the statement's own failure. OBS_ASSET_002 stays a test because without an independent inspection no test can set what the asset needs against the projections, so the statement rests on the party's word, which bears on [evidence quality](../reference/evidence-quality.md).

**What its tests can and cannot establish.** For OBS_ASSET_001, what the analyst saw on a site visit counts as stated. OBS_ASSET_006 uses the engineer's technical life, cut short where a lease or a concession ends first. OBS_ASSET_MIT_001 is asked only after a risk signal has gone against; an asset in good condition with no backlog and a long life is held to the projections through OBS_ASSET_003 alone, which shows a budget, not that it is enough; its note records the budget beside any estimate. A yes to OBS_ASSET_MIT_001 is only as good as the estimate it is compared with, so it leans on OBS_ASSET_002. Our reading: the lender relies on every asset that carries repayment, so full [test coverage](../reference/test-coverage.md) needs each one recorded and answered under OBS_ASSET_007, reconciled to an asset register (paper, Annex A.1 rule 2).

**History.** OBS_ASSET_007 is new in version 4.2.0, after every plant was examined as if repayment hung on it. Since 4.2.2 the earnings are the asset's own before financing costs (CHANGES.md, versions 4.2.0 and 4.2.2). The rebuild gave the topic a statement type and a basis, made OBS_ASSET_001, OBS_ASSET_004 and OBS_ASSET_006 risk signals with OBS_ASSET_MIT_001 as their test instead of a mitigation check, added the margin in OBS_ASSET_008 and said what not knowing means for four checks (CHANGES.md, version 5.0.0).

**Open points.**

- Not built: opening OBS_ASSET_MIT_001 when OBS_ASSET_003 goes against the statement. OBS_ASSET_003 is itself a test, on routine maintenance, while OBS_ASSET_MIT_001 asks about repair, overhaul and replacement.
- OBS_ASSET_MIT_001 also asks for funding, which the statement does not name. Its note reads funding as the source the projections show, so spending carried in the cash flow counts as funded. Its ID still reads as a mitigation check.
- OBS_ASSET_003 joins a written plan and a budget. Only the budget speaks to the statement: a no where the budget is in the projections but no written plan exists would give the topic an adverse finding.
- No mitigation check answers a no to OBS_ASSET_MIT_001, such as a maintenance reserve or an owner's promise to fund the spending.
- To confirm: the statement type, a resilience assumption, where the earlier reading was a necessary condition.
- To confirm: OBS_ASSET_MIT_001 as the test, and OBS_ASSET_001, OBS_ASSET_004 and OBS_ASSET_006 as the risk signals that open it.
- To confirm: that OBS_ASSET_002 and OBS_ASSET_003 stay tests, though an earlier reading took them for risk signals.
- To confirm: OBS_ASSET_008, the amount the projections carry above or below the estimate of the engineer or the valuer.
- To confirm: that OBS_ASSET_MIT_001 settles a life cut short by a lease or a concession only where the party can renew on its own and the projections carry the cost. The end of the term itself is asked in CAS_CONTRACT_REVIEW_001 and CAS_REGULATORY_001.
- To confirm: whether about a tenth of output or earnings is the right point at which an asset matters, and three years as the guide for an inspection in OBS_ASSET_002.

**Sources.**

- Paper, sections 5 and 6, and Annex A.1.
- CHANGES.md, versions 4.2.0, 4.2.2 and 5.0.0.

