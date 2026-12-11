---
title: Bank: capital
about: CAS_FI_CAPITAL_001
---

# Bank: capital

<!-- build:begin description -->
A bank's capital stands between losses on its loans and the money it owes depositors and lenders. The topic measures the headroom above the regulator's minimum, in total and in tier 1 capital, and what would remain once bad loans not covered by provisions are written off. It also follows dividends and the business plan through the years ahead, counting only retained profit and new capital committed in writing.
<!-- build:end -->

This topic applies only when the borrower, or the source of repayment, is a bank or another financial institution. For a lender to such an institution, capital is what stands between its own loan and the losses in someone else's loan book.

## Reading a capital ratio

The capital adequacy ratio sets regulatory capital against risk-weighted assets, in which each loan or other asset counts according to its risk. Under the Basel framework, which most supervisors follow in some form, capital comes in layers. Tier 1, and within it common equity tier 1, absorbs losses while the institution is still running. Tier 2, mostly subordinated debt, takes losses only once the institution has failed, and counts for less in each of its last five years, so its maturity dates show when the ratio will fall without any loss at all. Where the regulator does not use risk weights, equity against total assets serves instead.

The minimum that matters is the one set for this institution: the general minimum, the buffers on top of it and any add-on the supervisor has imposed. At that level the supervisor can stop new lending and dividends, and a breach is an event of default under most loans to banks. Headroom above it is therefore the useful figure, read at the lowest quarter-end of the year rather than at the year-end alone, for which an institution can prepare. Where part of the capital is tier 2, the total ratio can clear its minimum comfortably while tier 1 is close to its own.

## Headroom, and what is already lost

A reported ratio counts the bad loans only as far as they are provided for. Where provisions fall short, part of the loss is already in the book and not yet in capital. Taking the non-performing loans less their provisions off capital, and off risk-weighted assets, shows what the ratio would be if that loss were recognised today. Collateral is left out of this on purpose, since it is realised late and for less than its book value.

Suppose a bank reports capital of 140 million against risk-weighted assets of 1,000 million, a ratio of 14%, with a minimum of 12.5% including buffers. Its headroom of 1.5 points is already thin. It also has non-performing loans of 60 million against provisions of 30 million. Writing off the uncovered 30 million leaves capital of 110 million against 970 million, a ratio of about 11.3%, below the minimum. Nothing has yet gone wrong that is not already in the book.

## Capital for the years ahead

Growth uses capital: each new loan adds to risk-weighted assets, and retained profit is the main way most banks replace it. A business plan that grows lending faster than profit can rebuild capital needs new money, and money that shareholders have not committed to is a hope rather than a source. Dividends and share buy-backs work against the same plan. An institution that pays out most of its profit, or pays out while its headroom is thin or in a year of loss, cannot carry its own growth or absorb a bad year, and shows that its owners take cash out before they build the cushion.

Where capital is short, the usual remedy is new capital from the shareholders, through a signed subscription, an approved and underwritten rights issue or a support undertaking. A letter of comfort is not such a commitment, and even a binding one is worth what the shareholder can actually pay.

## How the framework examines it

The assumption is that capital can absorb the losses the loan book is likely to bring and stay above the regulatory minimum. Three tests are asked of every institution: headroom above the total minimum, where less than about two points counts against the assumption; the ratio once the bad loans not provided for are written off, a modelled calculation whose margin is recorded; and a business plan that counts only retained profit and capital committed in writing. Where part of capital is subordinated debt, tier 1 headroom is tested on the same guide. A high payout is a risk signal that opens a rerun of the plan at past payouts. After any adverse answer, a mitigation check asks whether shareholders are bound in writing to add capital, and the failed test is worked out again with it.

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

How large the hole left by bad loans is depends on how loans are classified and provided for, which is examined under [Bank: loan quality](CAS_FI_PORTFOLIO_001.md). Whether profit can absorb a bad year before capital has to, and what the plan's profit should be set against, is read under [Bank: earnings](CAS_FI_EARNINGS_001.md). A shareholder's promise of capital is worth what it can pay, which is asked under [Owner and group](CAS_GROUP_LINK_001.md).

## Limits and open questions

- **Losses still to come.** No check states what the performing book is still to lose. The write-off takes only today's uncovered bad loans, and the headroom tests read against a guide bad year, not against this book.
- **Which count decides.** Where restructured loans are counted as performing, the write-off is worked out twice, with and without them, and the lower margin is recorded. Which count decides the answer is not yet stated.
- **The quality of capital.** Tier 1 is tested only where there is subordinated debt, so a gap between total and tier 1 or common equity tier 1 capital that comes from other items is not tested.
- **A modelled breach.** A breach in the write-off or in the plan shows fragility, not an actual breach, and a binding promise of capital shows a commitment, not that the shareholders can pay.
- **Indicative thresholds.** Two points of headroom, about what a bank loses when three or four per cent of its loans go bad and half is never recovered, is a guide, as are the payout bands and the rate of past payouts. An institution sets its own.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic applies when OBS_SECTOR_001 is `financial_institution`; OBS_FIC_001 opens it at screening. The assumption decides most directly on OBS_FIC_006, a write-off under stated assumptions; OBS_FIC_005 and OBS_FIC_008 are modelled too, while OBS_FIC_002 and OBS_FIC_009 rest on observed ratios read against a guide shock of one bad year. OBS_FIC_002 stays a [test](../reference/test.md), though an earlier reading took it for a risk signal: its why states the shock (three or four percent of loans going bad, half never recovered, about two points of risk-weighted assets), so headroom below it shows the assumption fails under that shock, and no check could settle it, since OBS_FIC_006 takes only today's uncovered bad loans. OBS_FIC_003 is a [risk signal](../reference/risk-signal.md) tested by OBS_FIC_008. OBS_FIC_MIT_001 is a [mitigation check](../reference/mitigation-measure.md), a buffer: once it holds, the failed test is worked out again with the new capital, and capital that OBS_FIC_005 or OBS_FIC_008 already counted does not count again (paper, Annex A.1, rule 7). A no to OBS_FIC_006 points to [CAS_FI_PORTFOLIO_001](CAS_FI_PORTFOLIO_001.md); a yes to OBS_FIC_MIT_001 to [CAS_GROUP_LINK_001](CAS_GROUP_LINK_001.md).

**History.** The two-point guide of OBS_FIC_002 was listed for a credit reviewer to confirm, and the quality of capital was named as a gap (`bankability/CHANGES.md`, version 4.0.1). Version 5.0.0 gave the topic its statement type and basis, made OBS_FIC_003 a risk signal tested by the new OBS_FIC_008, added the margin OBS_FIC_007 and the tier 1 test OBS_FIC_009, and stopped OBS_FIC_MIT_001 counting committed capital twice.

**Open points.**

- Not built: the earlier proposal to name OBS_FIC_006 in `follow_up_test_ids` of OBS_FIC_002 and OBS_FIC_003. OBS_FIC_006 is asked of every deal and tests bad loans, not payouts; OBS_FIC_002 stays a test for the reason above.
- To confirm: OBS_FIC_002 kept as a test rather than a risk signal.
- To confirm: OBS_FIC_008, the new test opened by OBS_FIC_003, and its guide of payouts at the rate of the last three years (the amounts paid where those years made no profit), or a binding limit on payouts where one exists.
- To confirm: OBS_FIC_003 made a risk signal, so an aggressive payout no longer gives the topic an adverse finding by itself.
- To confirm: OBS_FIC_009, the new tier 1 test, its two-point guide taken over from OBS_FIC_002 (a loss takes the same points off tier 1 as off total capital), the smaller margin where common equity tier 1 has its own minimum, and its condition on subordinated debt (OBS_FIC_004).
- To confirm: whether a no on the count with restructured loans should decide OBS_FIC_006. Today its note asks for both counts and does not say which decides; OBS_FIC_007 gives the lower margin.
- To confirm: the two-point guide of OBS_FIC_002 (`bankability/CHANGES.md`, version 4.0.1).

**Sources.** Methodology paper, sections 5 and 6, and Annex A.1. `bankability/CHANGES.md`, versions 4.0.1 and 5.0.0.
