---
title: Bank: capital
about: CAS_FI_CAPITAL_001
---

# Bank: capital

<!-- build:begin description -->
A bank's capital stands between losses on its loans and the money it owes depositors and lenders. The topic measures the headroom above the regulator's minimum, in total and in tier 1 capital, and what would remain once bad loans not covered by provisions are written off. It also follows dividends and the business plan through the years ahead, counting only retained profit and new capital committed in writing.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Assumption:** The institution's capital can absorb the losses its loan book is likely to bring and still stay above the regulatory minimum.
- **Assessment area:** Cash flow and debt. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, modelled.
- **Applies only when:** OBS_SECTOR_001 is `financial_institution`.
- **Matters more when:**
  - OBS_INVESTOR_ROLE_001 is `subordinated`. A subordinated loan to a bank takes losses itself once the capital is gone.
  - OBS_LIFECYCLE_001 is `expanding`. Growth in lending uses up capital faster than profit rebuilds it.
- **Looked at again when a new source arrives:**
  - Regulatory document. A new prudential return shows the ratio at a new date, and the regulator can set a new minimum.
  - Audited financial statements. New accounts show equity, provisions and the dividends paid.
- **Leads to:**
  - [Bank: loan quality](CAS_FI_PORTFOLIO_001.md), when OBS_FIC_006 is no. The size of the hole depends on how the loans are classified and provided for.
  - [Owner and group](CAS_GROUP_LINK_001.md), when OBS_FIC_MIT_001 is yes. A promise of capital is worth what the shareholder can pay.
- **Checks:** 3 questions, 5 tests, 1 risk signal, 1 mitigation check. Conditional: 4 of 10.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_FIC_001 | question | number |  | What is the institution's total capital adequacy ratio (regulatory capital as a percentage of risk-weighted ... |
| OBS_FIC_002 | test | number |  | By how many percentage points does the total capital adequacy ratio exceed the minimum the regulator requires ... |
| OBS_FIC_006 | test | yes/no |  | If the non-performing loans that are not covered by provisions were written off against capital today, would ... |
| OBS_FIC_007 | question | number | OBS_FIC_006 is answered | After the write-off of OBS_FIC_006, by how many percentage points does the capital adequacy ratio stand above ... |
| OBS_FIC_003 | risk signal | choice |  | Set against its profit and its capital headroom, how much has the institution paid out to its shareholders ... |
| OBS_FIC_008 | test | yes/no | OBS_FIC_003 goes against its assumption | If the institution kept paying out to its shareholders at the rate of the last three years, would its capital ... |
| OBS_FIC_005 | test | yes/no |  | Does the institution's business plan keep its capital adequacy ratio above the regulatory minimum in every ... |
| OBS_FIC_004 | question | yes/no |  | Does part of the institution's regulatory capital consist of subordinated debt (tier 2 capital)? |
| OBS_FIC_009 | test | number | OBS_FIC_004 is yes | By how many percentage points does the institution's tier 1 ratio exceed the tier 1 minimum the regulator ... |
| OBS_FIC_MIT_001 | mitigation check | yes/no | OBS_FIC_002 or OBS_FIC_006 or OBS_FIC_005 or OBS_FIC_008 or OBS_FIC_009 goes against its assumption | Have the shareholders bound themselves in writing to pay in new capital of a stated amount by a stated date ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** The topic applies when OBS_SECTOR_001 is `financial_institution`. OBS_FIC_001 opens it at screening. Three tests are asked of every such deal: OBS_FIC_002 (headroom above the total capital minimum, under two points goes against the statement), OBS_FIC_006 (the ratio after the bad loans not provided for are written off, with OBS_FIC_007 recording the margin left) and OBS_FIC_005 (the business plan, counting only capital committed in writing). Where part of the capital is subordinated debt (OBS_FIC_004), OBS_FIC_009 tests the headroom above the tier 1 minimum on the same two-point guide. OBS_FIC_003, on payouts, is a risk signal: an aggressive answer opens OBS_FIC_008, which runs the capital plan again with payouts at the rate of the last three years. An adverse answer to OBS_FIC_002, OBS_FIC_006, OBS_FIC_005, OBS_FIC_008 or OBS_FIC_009 opens the mitigation check OBS_FIC_MIT_001, on shareholders bound in writing to add capital; the failed test is then worked out again with it, and capital that OBS_FIC_005 or OBS_FIC_008 already counted does not count again. A no to OBS_FIC_006 points to [CAS_FI_PORTFOLIO_001](CAS_FI_PORTFOLIO_001.md).

**In the paper's terms.** A [resilience assumption](../reference/testable-statement.md), modelled, about the lender's repayment (paper, section 5 and Annex A.1). It decides most directly on OBS_FIC_006, a write-off worked out under stated assumptions; OBS_FIC_005 and OBS_FIC_008 are modelled too. OBS_FIC_002 and OBS_FIC_009 rest on observed ratios read against a guide shock of one bad year. OBS_FIC_001, OBS_FIC_004 and OBS_FIC_007 are [questions](../reference/discovery.md). OBS_FIC_002, OBS_FIC_006, OBS_FIC_005, OBS_FIC_008 and OBS_FIC_009 are [tests](../reference/test.md). OBS_FIC_003 is a [risk signal](../reference/risk-signal.md), tested by OBS_FIC_008: a high payout leaves the statement possibly true, and the plan rerun with that payout settles it. OBS_FIC_002 stays a test, though an earlier reading took it for a risk signal: its why states the shock (three or four percent of loans going bad, half never recovered, about two points of risk-weighted assets), so headroom below it shows the statement fails under that assumption, and no check could settle it: OBS_FIC_006 takes only today's uncovered bad loans, not the losses still to come. OBS_FIC_MIT_001 tests a [mitigation check](../reference/mitigation-measure.md), a buffer: once it holds, the failed test is worked out again with the new capital, counting nothing twice (paper, Annex A.1, rule 7).

**What its tests can and cannot establish.** No check states the losses the performing book is still to bring: OBS_FIC_006 takes today's uncovered bad loans, and OBS_FIC_002 and OBS_FIC_009 read headroom against a guide bad year, not against this book. OBS_FIC_007 shows how close the write-off leaves the ratio, using the lower of the two counts where restructured loans were added; which count decides the yes or no of OBS_FIC_006 is not stated. OBS_FIC_009 is asked only where there is subordinated debt, so a gap between total and tier 1 or common equity tier 1 capital from other items is not tested. A modelled breach shows fragility, not an actual breach (paper, section 6). A yes to OBS_FIC_MIT_001 shows a binding promise, not that the shareholders can pay: [CAS_GROUP_LINK_001](CAS_GROUP_LINK_001.md) asks that.

**History.** The two-point guide of OBS_FIC_002 was listed for a credit reviewer to confirm, and the quality of capital was named as a gap (CHANGES.md, version 4.0.1). The rebuild gave the topic its statement type and basis, made OBS_FIC_003 a risk signal tested by the new OBS_FIC_008, added the margin OBS_FIC_007 and the tier 1 test OBS_FIC_009, and stopped OBS_FIC_MIT_001 counting committed capital twice (CHANGES.md, version 5.0.0).

**Open points.**

- Not built: the earlier proposal to name OBS_FIC_006 in `follow_up_test_ids` of OBS_FIC_002 and OBS_FIC_003. OBS_FIC_006 is asked of every deal and tests bad loans, not payouts; OBS_FIC_002 stays a test for the reason above.
- To confirm: OBS_FIC_002 kept as a test rather than a risk signal.
- To confirm: OBS_FIC_008, the new test opened by OBS_FIC_003, and its guide of payouts at the rate of the last three years (the amounts paid where those years made no profit), or a binding limit on payouts where one exists.
- To confirm: OBS_FIC_003 made a risk signal, so an aggressive payout no longer gives the topic an adverse finding by itself.
- To confirm: OBS_FIC_009, the new tier 1 test, its two-point guide taken over from OBS_FIC_002 (a loss takes the same points off tier 1 as off total capital), the smaller margin where common equity tier 1 has its own minimum, and its condition on subordinated debt (OBS_FIC_004).
- To confirm: whether a no on the count with restructured loans should decide OBS_FIC_006. Today its note asks for both counts and does not say which decides; OBS_FIC_007 gives the lower margin.
- To confirm: the two-point guide of OBS_FIC_002 (CHANGES.md, version 4.0.1).

**Sources.**

- Paper, sections 5 and 6, and Annex A.1.
- CHANGES.md, versions 4.0.1 and 5.0.0.

