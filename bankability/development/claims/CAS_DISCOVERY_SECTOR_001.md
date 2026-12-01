---
title: Kind of business
about: CAS_DISCOVERY_SECTOR_001
---

# Kind of business

## What it is

The lender relies on the business being what it is described as, because the description decides which checks apply and how every figure is read. Accounts whose largest revenue line is another activity, or whose profit comes mostly from trading gains, revaluation, financial income or related parties, show the claim wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The business earns its revenue and its profit from the activity it is described as, and not mainly from something else.
- **Pillar:** The opportunity. **Asked of:** deal. **Ideally by:** Screening.
- **Checks:** 6 questions, 2 tests. With a condition of their own: 2 of 8.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_SECTOR_001 | question | choice |  | What kind of credit is this: a company repaid from its business as a whole, a project or single asset repaid ... |
| OBS_SECTOR_002 | question | choice |  | Which sector is the business in? |
| OBS_SECTOR_003 | question | yes/no |  | Is the business supervised as a financial institution, by a central bank or another financial regulator (as a ... |
| OBS_VALUE_CHAIN_001 | question | choice |  | Where does the business sit in its value chain? |
| OBS_BUSINESS_MODEL_001 | question | text |  | How does the business earn its money: what does it buy, what does it do with it, whom does it sell to, and ... |
| OBS_BUSINESS_MODEL_002 | question | text |  | What is particular about this business compared with others of its kind, and how does that show in its ... |
| OBS_SECTOR_CONFIRM_003 | test | yes/no | OBS_LIFECYCLE_001 is `expanding`; or OBS_LIFECYCLE_001 is `established`; or OBS_LIFECYCLE_001 is `distressed` | Is the largest revenue line in the latest audited accounts the activity that the business is described as? |
| OBS_SECTOR_CONFIRM_004 | test | yes/no | OBS_LIFECYCLE_001 is `expanding`; or OBS_LIFECYCLE_001 is `established`; or OBS_LIFECYCLE_001 is `distressed` | Does more than half of the profit before tax come from something other than the stated business (for example ... |
<!-- build:end -->

## What we know

**How it is tested today.** Two of the six questions decide what else is asked. OBS_SECTOR_001, the kind of credit, is the condition of many indicators: those on a company or a project wait for `corporate` or `project`, and the five on a financial institution, such as [CAS_FI_GOVERNANCE_001](../claims/CAS_FI_GOVERNANCE_001.md), for `financial_institution`. OBS_SECTOR_002 switches on the three power indicators, [CAS_AGRI_SUPPLY_001](../claims/CAS_AGRI_SUPPLY_001.md) and three traceability checks of [CAS_LAND_SUPPLY_CHAIN_001](../claims/CAS_LAND_SUPPLY_CHAIN_001.md). OBS_SECTOR_003 cross-checks the kind of credit. The two tests, OBS_SECTOR_CONFIRM_003 and OBS_SECTOR_CONFIRM_004, are asked only of a business that operates. There is no mitigant. New audited accounts ask for the claim to be looked at again.

**In the paper's terms.** Our reading: a [discovery](../concepts/discovery.md) topic, observed, about the lender's repayment: the rest of the list reads the business through these answers. The six questions are discovery. OBS_SECTOR_CONFIRM_003 and OBS_SECTOR_CONFIRM_004 are [claim tests](../concepts/claim-test.md): either adverse answer makes the claim false as worded.

**What its tests can and cannot establish.** Neither test is asked of a `greenfield` business, and the tool makes no claim where every test is not relevant, so a new business has no claim here at all. The tests check the description against the accounts. They do not check the sector or the kind of credit chosen, and a wrong choice there switches on the wrong indicators. OBS_SECTOR_CONFIRM_004 reads three years where it can, so its yes or no hides the trend.

**History.** The two tests replaced cross-checks asked of property businesses only (CHANGES.md, version 4.0.1). After the first trial, the sector and the place in the value chain both go by profit, and the two questions on the business model were added because nothing asked what the business is (CHANGES.md, version 4.1.0).

## Assumptions and open points

- OBS_SECTOR_002 goes by profit, OBS_SECTOR_CONFIRM_003 by revenue. A business that trades more than it makes, described as a manufacturer by the list's own rule, then challenges the claim. Proposal: ask OBS_SECTOR_CONFIRM_003 about the largest source of gross profit.
- A fund has no checks on its own repayment (OBS_SECTOR_001, note).
- A sector suggests where to look (paper, section 3). Here one sector answer, chosen by profit, switches indicators on: power generation that earns less than the main activity opens no power indicator.
- Someone who does credit work should confirm "more than half" in OBS_SECTOR_CONFIRM_004.

## Sources

- Paper, section 3, section 6 ("What a test can establish").
- FRAMEWORK.md, section 7.
- CHANGES.md, versions 4.0.1 and 4.1.0.
