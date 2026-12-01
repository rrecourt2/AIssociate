---
title: Changes that need a cause
about: CAS_CHANGES_001
---

# Changes that need a cause

## What it is

The lender relies on knowing why the party's figures moved: every large change over the last three years has a cause that a document bears out. A large move in revenue, margin, working capital, debt, cash against profit, or equity that only management's word explains would show it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** Every large change in the party's figures over the last three years has a cause that is known and that a document supports.
- **Pillar:** Cash flow and debt. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Checks:** 6 tests. With a condition of their own: 0 of 6.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_CHG_001 | test | yes/no |  | Did the party's revenue rise or fall by about a fifth or more in any of the last three years, without a cause ... |
| OBS_CHG_002 | test | yes/no |  | Did the party's gross or operating margin move by about three percentage points or more in any of the last ... |
| OBS_CHG_003 | test | yes/no |  | Did the party's receivables or stock, counted in days of sales, grow by about a fifth or more in any of the ... |
| OBS_CHG_004 | test | yes/no |  | Did the party's debt rise in any of the last three years by more than it spent in that year on fixed assets, ... |
| OBS_CHG_005 | test | yes/no |  | Did the party's cash from operations fall while its reported profit rose in any of the last three years, ... |
| OBS_CHG_006 | test | yes/no |  | Did the party's equity change in any of the last three years by an amount that the year's profit or loss does ... |
<!-- build:end -->

## What we know

**How it is tested today.** The indicator applies once OBS_SECTOR_001 says the credit is corporate or a project. It has six yes/no tests and nothing else. Each looks at one part of the figures across three years, from revenue (OBS_CHG_001) to equity (OBS_CHG_006). A yes, a large move with no supported cause, goes against the claim and points to where the cause is examined, such as [CAS_WORKING_CAP_001](CAS_WORKING_CAP_001.md) for receivables and stock (OBS_CHG_003) or [CAS_RELATED_PARTY_001](CAS_RELATED_PARTY_001.md) for borrowing that did not go into assets (OBS_CHG_004). Management's explanation alone is not support. FRAMEWORK.md calls an unexplained change a discovery whose cause points at a topic (section 7).

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed, about a set: the large changes in six measures over three years. The lender's reliance on the past figures for its repayment analysis is at stake. As worded, all six checks are [claim tests](../concepts/claim-test.md): one unsupported change contradicts "every". For the claims they lead to, the same answers are [risk signals](../concepts/risk-signal.md): an unexplained jump in receivables says where to test collection, not that collection fails.

**What its tests can and cannot establish.** A supported cause shows that the change is understood, not that it is harmless. OBS_CHG_001 and OBS_CHG_002 see only a move above their guide in one year, a fifth or three points, so a slow drift below it each year passes. Full coverage needs each measure worked out on one basis for every year. A no merges no large change with a change whose cause is supported.

## Assumptions and open points

- Proposal: record a yes here as a risk signal for the indicator it leads to, and let this claim say only whether the causes are known.
- OBS_CHG_003 asks about "any of the last three years", while its note compares the start and the end of the three years. A rise inside the period can pass the second reading.
- To confirm: the guides of a fifth, three points, and a fifth of the margin for a trader on thin margins.

## Sources

- Paper, section 5 (claim types), section 6 ("What a test can establish").
- FRAMEWORK.md, section 7 (an unexplained change is a discovery).

