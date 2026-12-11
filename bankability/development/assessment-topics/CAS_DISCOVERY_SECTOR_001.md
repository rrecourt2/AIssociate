---
title: Kind of business
about: CAS_DISCOVERY_SECTOR_001
---

# Kind of business

<!-- build:begin description -->
How a business is described decides how its figures are read. The topic places it by the kind of credit, its sector, any supervision as a financial institution, its place in the value chain, how it earns its margin and what else it does. It then asks whether the audited accounts bear this out, or whether the profit comes mainly from trading gains, revaluation, financial income or related parties.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Condition:** The business earns its revenue and its profit from the activity it is described as, and not mainly from something else.
- **Assessment area:** The opportunity. **Asked of:** deal. **Ideally by:** Screening.
- **Statement type:** necessary condition, observed.
- **Looked at again when a new source arrives:**
  - Audited financial statements. New accounts can show a different mix of revenue and profit.
- **Leads to:**
  - [Bank: supervision and governance](CAS_FI_GOVERNANCE_001.md), when OBS_SECTOR_003 is yes. What the supervisor requires, and what it has found, is examined there.
  - [Related parties](CAS_RELATED_PARTY_001.md), when OBS_SECTOR_CONFIRM_004 is yes. Income from related parties may not be earned at market terms, and may not last.
  - [Profitability](CAS_COST_001.md), when OBS_SECTOR_CONFIRM_004 is yes. Profit that does not come from the stated business has to be understood before it is counted on.
- **Checks:** 8 questions, 2 tests. Conditional: 3 of 10.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_SECTOR_001 | question | choice |  | What kind of credit is this: a company repaid from its business as a whole, a project or single asset repaid ... |
| OBS_SECTOR_002 | question | choice |  | Which sector is the business in? |
| OBS_SECTOR_003 | question | yes/no |  | Is the business supervised as a financial institution, by a central bank or another financial regulator (as a ... |
| OBS_VALUE_CHAIN_001 | question | choice |  | Where does the business sit in its value chain? |
| OBS_BUSINESS_MODEL_001 | question | text |  | How does the business earn its money: what does it buy, what does it do with it, whom does it sell to, and ... |
| OBS_BUSINESS_MODEL_002 | question | text |  | What is particular about this business compared with others of its kind, and how does that show in its ... |
| OBS_ACTIVITY_001 | question | choice |  | Besides what the business is described as, which of these does it do at a scale that matters for repayment, ... |
| OBS_SECTOR_CONFIRM_003 | test | yes/no | OBS_LIFECYCLE_001 is `expanding`; or OBS_LIFECYCLE_001 is `established`; or OBS_LIFECYCLE_001 is `distressed` | Is the largest revenue line in the latest audited accounts the activity that the business is described as? |
| OBS_SECTOR_CONFIRM_004 | test | yes/no | OBS_LIFECYCLE_001 is `expanding`; or OBS_LIFECYCLE_001 is `established`; or OBS_LIFECYCLE_001 is `distressed` | Does more than half of the profit before tax come from something other than the stated business (for example ... |
| OBS_SECTOR_CONFIRM_005 | question | number | OBS_SECTOR_CONFIRM_004 is answered | Over the years read for OBS_SECTOR_CONFIRM_004, what share of the profit before tax came from the stated ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** Three of the seven questions decide what else is asked. OBS_SECTOR_001, the kind of credit, is the condition of many topics: those on a company or a project wait for `corporate` or `project`, and the five on a financial institution, such as [CAS_FI_GOVERNANCE_001](CAS_FI_GOVERNANCE_001.md), for `financial_institution`. OBS_SECTOR_002 switches on the three power topics, [CAS_AGRI_SUPPLY_001](CAS_AGRI_SUPPLY_001.md) and three traceability checks of [CAS_LAND_SUPPLY_CHAIN_001](CAS_LAND_SUPPLY_CHAIN_001.md). OBS_ACTIVITY_001, asked of every deal, finds what the business does besides what it is described as: `finances_customers_or_suppliers` opens [CAS_CLIENT_FINANCE_001](CAS_CLIENT_FINANCE_001.md), `power_for_sale` the three power topics and `farm_produce` the agribusiness topic and the three traceability checks, each as an alternative to the sector. Its note says what counts for each option, and that `none` is recorded only once the description, the notes of the accounts and the use of proceeds have been read for it. OBS_SECTOR_003 cross-checks the kind of credit. The two tests, OBS_SECTOR_CONFIRM_003 and OBS_SECTOR_CONFIRM_004, are asked only of a business that operates. OBS_SECTOR_CONFIRM_004 names the notes of the accounts a no rests on. OBS_SECTOR_CONFIRM_005 records the share of profit before tax that comes from the stated business, once OBS_SECTOR_CONFIRM_004 is answered. There is no mitigation check. New audited accounts mark the topic for review.

**In the paper's terms.** A [necessary condition](../reference/testable-statement.md), observed, about the lender's repayment: the business is what it is described as, and the accounts settle it. The seven questions are [discovery](../reference/discovery.md): the rest of the framework reads the business through them. OBS_SECTOR_CONFIRM_003 and OBS_SECTOR_CONFIRM_004 are [tests](../reference/test.md): either adverse answer makes the statement false as worded. OBS_SECTOR_CONFIRM_005 is a question that gives the margin of OBS_SECTOR_CONFIRM_004 (paper, Annex A.1, rule 6). No check here is a [risk signal](../reference/risk-signal.md).

**What its tests can and cannot establish.** Neither test is asked of a `greenfield` business, and the tool gives the topic no status where no test is applicable, so a new business has no assessment here at all. The tests check the description against the accounts. They do not check the sector or the kind of credit chosen, and a wrong choice there switches on the wrong topics. OBS_SECTOR_CONFIRM_004 reads three years where it can; its yes or no hides how close the share came to half and whether it falls, and OBS_SECTOR_CONFIRM_005 now records both. A no to OBS_SECTOR_CONFIRM_004 holds only for the notes named in its reason. A business that trades more than it makes, placed in manufacturing by OBS_SECTOR_002 because most of its profit comes from what it makes, answers no to OBS_SECTOR_CONFIRM_003, and the statement fails on revenue alone.

**History.** The two tests replaced cross-checks asked of property businesses only (CHANGES.md, version 4.0.1). After the first trial, the sector and the place in the value chain both go by profit, and the two questions on the business model were added because nothing asked what the business is (CHANGES.md, version 4.1.0). The rebuild gave the topic a statement type and a basis, gave both tests a reason and a meaning for unknown, named the notes of the accounts a no to OBS_SECTOR_CONFIRM_004 rests on, and added OBS_SECTOR_CONFIRM_005 for the margin of OBS_SECTOR_CONFIRM_004 (CHANGES.md, version 5.0.0). For the whole framework, it added OBS_ACTIVITY_001, which opens the financing of customers and suppliers, and the power and agribusiness checks, on what the business does rather than on its sector alone (CHANGES.md, version 5.0.0).

**Open points.**

- A business that trades more than it makes is placed in manufacturing by OBS_SECTOR_002, while OBS_SECTOR_CONFIRM_003 goes by revenue. Proposal: ask OBS_SECTOR_CONFIRM_003 about the largest source of gross profit. Not built: it would change what an existing test means, and OBS_SECTOR_CONFIRM_004 already tests where the profit comes from. Reading "described as" against the description in OBS_BUSINESS_MODEL_001 was tried and taken back: that description is written from the same accounts and names every activity, so it cannot contradict them. For the owner: whether the statement should go by profit alone.
- A fund has no checks on its own repayment (OBS_SECTOR_001, note). Not built here: it needs topics of its own.
- A sector suggests where to look (paper, section 3). OBS_ACTIVITY_001 now finds three activities whatever the sector. The other topics that wait for a sector or a kind of credit stay as they are. The power topics are asked of whatever project the loan finances, so where the loan finances a project other than a plant that sells power, the note of OBS_ACTIVITY_001 asks that `power_for_sale` not be chosen and that the power sold be named in the reason; such a plant is asked nothing yet.

**To confirm**

- OBS_ACTIVITY_001: its three options, the tenth of revenue, profit or the cost of inputs as the guide for power and farm produce, any regular practice as the guide for financing, and the cost of one more check asked of every deal.
- "More than half" in OBS_SECTOR_CONFIRM_004.
- The statement type, a necessary condition: a business that trades more than it makes then shows a failed necessary condition on revenue alone.
- That the share in OBS_SECTOR_CONFIRM_005 is taken over the years together, with each year in the reason, as what is left of profit before tax once the other sources are taken out.

**Sources.**

- Paper, section 3, section 6 ("What a test can establish"), Annex A.1, rule 6.
- FRAMEWORK.md, section 7.
- CHANGES.md, versions 4.0.1, 4.1.0 and 5.0.0.
