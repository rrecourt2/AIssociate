---
title: Kind of business
about: CAS_DISCOVERY_SECTOR_001
---

# Kind of business

<!-- build:begin description -->
How a business is described decides how its figures are read. The topic places it by the kind of credit, its sector, any supervision as a financial institution, its place in the value chain, how it earns its margin and what else it does. It then asks whether the audited accounts bear this out, or whether the profit comes mainly from trading gains, revaluation, financial income or related parties.
<!-- build:end -->

## Why the label matters

Before any figure is read, a business is placed. A loan to a company repaid from its business as a whole is read differently from a loan to a project repaid from one asset's cash flow, and both differ from a loan to a bank, an insurer or a microfinance company, whose capital, liquidity and supervisor matter more than its plant. The sector and the place in the value chain then say whom the business depends on. A trader depends on its suppliers and its bank lines, a concessionaire on the authority that granted the concession, a processor of farm produce on harvests and on the farmers who deliver. Each placement opens its own set of questions, and a wrong one sends the investigation in the wrong direction.

Labels are coarse, so practice asks for a description in the terms of the business itself: what it buys and from whom, what it does with it, whom it sells to, and on which step it earns its margin. What sets this business apart from others of its kind belongs in that description too, because it explains figures that would look wrong beside its peers. A thin margin is normal for a business that trades more than it makes. An owner who is also its largest customer explains revenue that does not follow the market.

Where activities are mixed, the sector goes by what earns most of the profit, not by what brings in most of the revenue. Some activities matter whatever the sector. A business that lends to its customers, gives inputs to farmers on credit or pays suppliers far in advance runs a loan book. One that sells electricity, or buys produce from growers, carries the risks of those trades. These are easy to miss when the business is described as something else.

## Whether the accounts bear it out

The description is the client's. The audited accounts can confirm it or contradict it. The revenue note or the segment note shows whether the largest line is the activity described. The notes on other income, finance income, gains on disposal and revaluation, the share of profit of associates and related parties show whether the profit comes from it.

Suppose a company described as a maker of concrete blocks reports profit before tax of 120 million over three years. The notes show 45 million of gains from revaluing land it holds, and 30 million of interest on advances to its dealers. The block business itself earned 45 million, three eighths of the total. That changes the reading of the loan. Revaluation gains pay no instalments. The dealer advances are a loan book whose quality has to be examined. The block business is smaller than the headline suggests. A better structure follows from knowing this: covenants measured on cash flow from operations rather than on profit, and limits on further advances to dealers.

Profit from trading gains, revaluation, financial income or related parties is not wrong in itself. It may simply not recur, and it is not examined by the questions asked of the business that was described.

## How the framework examines it

The condition has to hold in full, so this topic has no sequence of signal and downside test. Two of its ten checks are tests, asked only of a business that already operates, and either can contradict the condition on its own: whether the largest revenue line in the latest audited accounts is the activity described, and whether more than half of the profit before tax comes from something else. A question then records the share that came from the stated business. Seven questions place the business, and their answers decide which other topics and checks are asked. There is no risk signal and no mitigation check. New audited accounts call for a fresh reading.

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

A supervised financial institution is examined under [Bank: supervision and governance](CAS_FI_GOVERNANCE_001.md). Profit that does not come from the stated business is examined under [Profitability](CAS_COST_001.md), and income from related parties under [Related parties](CAS_RELATED_PARTY_001.md). Lending to customers or suppliers opens [Financing given to customers and suppliers](CAS_CLIENT_FINANCE_001.md), and farm produce [Agribusiness: crop, supply and season](CAS_AGRI_SUPPLY_001.md).

## Limits and open questions

- **A new business is not assessed here.** Neither test is asked of a business that does not yet operate, so such a business has no assessment in this topic at all.
- **The placement itself is not tested.** The tests set the description against the accounts. A wrong kind of credit or sector is not caught here, and it opens the wrong topics.
- **Revenue and profit can point different ways.** A business that trades more than it makes is placed in manufacturing because most of its profit comes from what it makes, yet it fails the revenue test. Whether the condition should go by profit alone is undecided.
- **Half is indicative.** More than half of profit from elsewhere is a threshold that an institution can set for itself. The share is recorded year by year, so a business just above half, or one whose share falls, can be seen. A finding that profit comes from the stated business holds only for the notes read.
- **Funds.** The framework has no checks yet on a fund's own repayment.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** Three questions decide what else is asked. OBS_SECTOR_001 is the condition of many topics: those on a company or a project wait for `corporate` or `project`, and the five on a financial institution, such as [CAS_FI_GOVERNANCE_001](CAS_FI_GOVERNANCE_001.md), for `financial_institution`. OBS_SECTOR_002 switches on the three power topics, [CAS_AGRI_SUPPLY_001](CAS_AGRI_SUPPLY_001.md) and three traceability checks of [CAS_LAND_SUPPLY_CHAIN_001](CAS_LAND_SUPPLY_CHAIN_001.md). OBS_ACTIVITY_001, asked of every deal, opens [CAS_CLIENT_FINANCE_001](CAS_CLIENT_FINANCE_001.md) on `finances_customers_or_suppliers`, the power topics on `power_for_sale` and the agribusiness topic and traceability checks on `farm_produce`, each as an alternative to the sector; `none` is recorded only once the description, the notes of the accounts and the use of proceeds have been read for it. OBS_SECTOR_003 cross-checks the kind of credit. The two tests are not asked of a `greenfield` business, and the tool gives the topic no status where no test applies. OBS_SECTOR_CONFIRM_004 reads three years where it can and names the notes a no rests on. OBS_SECTOR_CONFIRM_005 gives its margin (paper, Annex A.1, rule 6).

**History.** The two tests replaced cross-checks asked of property businesses only (version 4.0.1). After the first trial, the sector and the place in the value chain both go by profit, and the two questions on the business model were added because nothing asked what the business is (version 4.1.0). Version 5.0.0 gave the topic a statement type and a basis, gave both tests a reason and a meaning for unknown, named the notes a no to OBS_SECTOR_CONFIRM_004 rests on, and added OBS_SECTOR_CONFIRM_005; for the whole framework it added OBS_ACTIVITY_001, which opens the financing of customers and suppliers and the power and agribusiness checks on what the business does rather than on its sector alone. All in `bankability/CHANGES.md`.

**Open points.**

- A business that trades more than it makes is placed in manufacturing by OBS_SECTOR_002, while OBS_SECTOR_CONFIRM_003 goes by revenue. Proposal: ask OBS_SECTOR_CONFIRM_003 about the largest source of gross profit. Not built: it would change what an existing test means, and OBS_SECTOR_CONFIRM_004 already tests where the profit comes from. Reading "described as" against the description in OBS_BUSINESS_MODEL_001 was tried and taken back: that description is written from the same accounts and names every activity, so it cannot contradict them. For the owner: whether the condition should go by profit alone.
- A fund has no checks on its own repayment (OBS_SECTOR_001, note). Not built here: it needs topics of its own.
- A sector suggests where to look (paper, section 3). OBS_ACTIVITY_001 now finds three activities whatever the sector. The other topics that wait for a sector or a kind of credit stay as they are. The power topics are asked of whatever project the loan finances, so where the loan finances a project other than a plant that sells power, the note of OBS_ACTIVITY_001 asks that `power_for_sale` not be chosen and that the power sold be named in the reason; such a plant is asked nothing yet.
- To confirm: in OBS_ACTIVITY_001, the three options, the tenth of revenue, profit or the cost of inputs as the guide for power and farm produce, any regular practice as the guide for financing, and the cost of one more check asked of every deal.
- To confirm: "more than half" in OBS_SECTOR_CONFIRM_004.
- To confirm: the statement type, a necessary condition. A business that trades more than it makes then shows a failed necessary condition on revenue alone.
- To confirm: that the share in OBS_SECTOR_CONFIRM_005 is taken over the years together, with each year in the reason, as what is left of profit before tax once the other sources are taken out.
- To confirm: whether the texts of OBS_SECTOR_001 should speak of "the bank module" (`why`) and "the tool" (`if_unknown`). The framework is written to stand apart from any one implementation, and "module" is not one of its words.

**Sources.** Methodology paper, section 3, section 6 ("What a test can establish") and Annex A.1, rule 6. FRAMEWORK.md, section 7. `bankability/CHANGES.md`, versions 4.0.1, 4.1.0 and 5.0.0.
