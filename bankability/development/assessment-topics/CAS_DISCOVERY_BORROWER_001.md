---
title: Who is in the deal
about: CAS_DISCOVERY_BORROWER_001
---

# Who is in the deal

<!-- build:begin description -->
Repayment often depends on companies, assets and contracts beyond the borrower. The topic maps the parties and contracts in the deal, the group around the borrower and any support one party gives another. It tests whether the borrower is the operating company or single-project vehicle it is said to be, and looks for an unmentioned party that the cash passes through, or a structure still changing before signing.
<!-- build:end -->

## What kind of borrower it is

The borrower's legal form says where the cash that repays the loan is earned, and what stands between that cash and the lender. A company that runs its business itself earns its revenue, employs its staff and holds its plant. A holding company earns nothing of its own: it lives on what its subsidiaries are able, and allowed, to pay up to it, and their own lenders are paid first. A vehicle set up for one project or asset is meant to carry that project and nothing else, so that no other creditor or loss can reach the project's cash. A fund repays from its investments and from the commitments of its investors.

Each of these labels can be wrong in a way that matters. An operating company may turn out to employ no one, because the staff are on the payroll of a sister company, and to own no plant, because the machinery is leased from the owner's family. The business then runs on people and assets that the loan does not reach. A company presented as a vehicle for one project may have been bought or reused, and still carry the debts or guarantees of an earlier business. An objects clause that limits it to the project says what it may do, not what it has done. In both cases the borrower's own accounts settle the question, not the consolidated accounts of its group.

## Following the cash

A structure chart shows ownership. It seldom shows who invoices the customer, into whose account the customer pays, or who owns the site, the licences and the brand. These are the parties that can stop the cash, and a client rarely mentions them, often because it does not think of them as part of the deal.

Take a tea packer that asks for a loan to modernise its factory. Its accounts show a sound business, yet export sales are invoiced by a trading company in another country owned by the same family, which passes on the proceeds after deducting a commission. The brand is registered to the founder personally, and the factory stands on land leased from his family's holding company on a five-year lease. None of these parties is a borrower or a guarantor, and each could stop or divert the cash that repays the loan. Once they are found, the structure can be improved: the trading company can be made to pay into an account the lender controls, the brand can be assigned to the borrower, and the lease can be extended beyond the life of the loan.

The same reading covers support and contracts. A guarantee, an undertaking to complete a project, or cash shared between projects through a sweep or common reserves is examined only once it is in the structure, as a relationship between named parties. So is a contract that debt service depends on, such as a sales contract, a concession, a lease of the site or a supply contract: its terms and the party on the other side are examined on their own.

Parties sometimes change before signing. A guarantor may not yet be chosen, a borrowing company may still have to be set up, or a group may be in the middle of a reorganisation. The investigation can proceed on the role, and the structure is read again once the names are fixed.

## How the framework examines it

The condition has to hold in full, so this topic has no sequence of signal and downside test. Three of its nine checks are tests, and any one of them can contradict the condition on its own. For an operating company, its own accounts must show staff and operating assets; for a vehicle for one project or asset, its records must show nothing besides that project. For every deal, a party that the cash passes through, or that could stop it, and that the client has not mentioned is an adverse answer. Six questions build the structure. There is no risk signal and no mitigation check. A new structure chart or term sheet, or parties that may still change, call for a fresh reading.

<!-- build:begin glance -->
- **Condition:** Every party, asset and contract that repayment depends on is in the structure, and the borrower is the kind of party it is said to be.
- **Assessment area:** The opportunity. **Asked of:** deal. **Ideally by:** Screening.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_BORROWER_003 is yes. In a group, the cash, the assets and the obligations can sit in a company other than the borrower.
  - OBS_SECTOR_001 is `project`. A project stands on its contracts and on the parties behind them.
- **Looked at again when a new source arrives:**
  - Organizational chart. A new structure chart can show parties that were not in the deal before.
  - Term sheet. A new term sheet can change who borrows, who supports and what is given as security.
- **Looked at again when another check is answered:**
  - OBS_STRUCTURE_001 is yes. The parties can still change, so the structure has to be read again when they are fixed.
- **Leads to:**
  - [Owner and group](CAS_GROUP_LINK_001.md), when OBS_BORROWER_001 is `holding_company`. A holding company depends on what the companies below it are able and allowed to pay up.
  - [Owner and group](CAS_GROUP_LINK_001.md), when OBS_BORROWER_003 is yes. Whether the group would support the borrower, and whether it can take cash out, is examined there.
  - [Related parties](CAS_RELATED_PARTY_001.md), when OBS_BORROWER_003 is yes. Companies of one group deal with each other, and not always at market terms.
  - [Completion support](CAS_COMPLETION_SUPPORT_001.md), when OBS_SUPPORT_TOPOLOGY_001 is yes. Support for completion ends at a defined event, and that event has to be examined.
  - [Support between projects](CAS_PORTFOLIO_SUPPORT_001.md), when OBS_SUPPORT_TOPOLOGY_001 is yes. Cash shared between projects ties the fate of one to the others.
  - [Material contract](CAS_CONTRACT_REVIEW_001.md), when OBS_KEY_CONTRACTS_002 is yes. The terms of each such contract decide whether the cash flow can be counted on.
  - [Key customer](CAS_OFFTAKER_CREDIT_001.md), when OBS_KEY_CONTRACTS_002 is yes. A sales contract is worth what the customer is able to pay.
- **Checks:** 6 questions, 3 tests. Conditional: 2 of 9.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_BORROWER_001 | question | choice |  | What kind of party is the borrower: a company that runs a business itself, a holding company that owns other ... |
| OBS_BORROWER_003 | question | yes/no |  | Is the borrower part of a larger group, with a parent, subsidiaries or sister companies under the same owners? |
| OBS_TRANSACTION_TOPOLOGY_001 | question | text |  | Which parties, projects, assets, facilities and contracts are part of the proposed deal? |
| OBS_SUPPORT_TOPOLOGY_001 | question | yes/no |  | Does any party support another party or the loan, through a guarantee, a support undertaking, completion ... |
| OBS_KEY_CONTRACTS_002 | question | yes/no |  | Does repayment depend on one contract or a few contracts (for example a sales or offtake contract, a ... |
| OBS_STRUCTURE_001 | question | yes/no |  | Could the borrower, or another party that repayment relies on, still change before signing (a company that is ... |
| OBS_BORROWER_004 | test | yes/no | OBS_BORROWER_001 is `operating_entity` | Do the borrower's own accounts show that it carries on the business itself, with its own employees and with ... |
| OBS_BORROWER_005 | test | yes/no | OBS_BORROWER_001 is `spv` | Do the borrower's own accounts and records show that it does nothing but the project or asset it was set up ... |
| OBS_STRUCTURE_002 | test | yes/no |  | Is there a party that the cash passes through on its way to the borrower or to the lender, or that could stop ... |
<!-- build:end -->

A borrower in a group, or a holding company, is examined further under [Owner and group](CAS_GROUP_LINK_001.md), and dealings between companies of one group under [Related parties](CAS_RELATED_PARTY_001.md). A contract that debt service depends on is read under [Material contract](CAS_CONTRACT_REVIEW_001.md), and the customer under it under [Key customer](CAS_OFFTAKER_CREDIT_001.md). Support for the completion of a project is examined under [Completion support](CAS_COMPLETION_SUPPORT_001.md).

## Limits and open questions

- **No register to reconcile to.** The condition speaks of every party that repayment depends on, and no list of such parties exists to check against. A finding that none is missing holds only for the path of the cash that was followed and the documents read.
- **Two questions in one condition.** An adverse finding does not say whether the structure is incomplete or the borrower is not the kind of party it was said to be.
- **Holding companies and funds.** No test here sets the accounts of a holding company or a fund against the kind recorded. A holding company is examined through its group.
- **A vehicle's past, not its future.** The records show what a vehicle for one project has done until their date, not that it will do nothing else.
- **Timing.** The search for an unmentioned party and the test of a vehicle are due by due diligence, not at screening. Whether they can wait that long is to be confirmed.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** OBS_TRANSACTION_TOPOLOGY_001 puts the parties, assets and contracts in, and OBS_BORROWER_001, OBS_BORROWER_003, OBS_SUPPORT_TOPOLOGY_001 and OBS_KEY_CONTRACTS_002 each call for a relationship or an entity on a given answer. A no to OBS_BORROWER_004 calls for a `relies_on` relationship to the company that holds the staff or the assets. OBS_STRUCTURE_002 does not hang on what the client said; its note defines the set as the path of the cash from the customers to the lender, with the owners of the site, licences and brand, and a no needs that path followed and named. OBS_BORROWER_005 counts the project's own debt and guarantees, and shareholder loans that fund it, as part of the project. A yes to OBS_STRUCTURE_001 marks the topic for review, since the checks follow the role and wait for whoever takes it. The condition is about the record, and is read as a [necessary condition](../reference/testable-statement.md) because an unknown party able to stop the cash leaves repayment unassessed. The set has no register to reconcile to ([test coverage of a set](../reference/test-coverage.md); paper, Annex A.3).

**History.** OBS_BORROWER_004 replaced a check that asked only whether the borrower has employees (version 4.0.1). Version 5.0.0 gave the topic its statement type and basis, added OBS_BORROWER_005 for a vehicle for one project or asset, said for OBS_BORROWER_004 and OBS_STRUCTURE_002 what not knowing means, and for OBS_STRUCTURE_002 what set a no covers. Both in `bankability/CHANGES.md`.

**Open points.**

- Proposal not built: a [mitigation check](../reference/mitigation-measure.md) that asks whether the party found is now in the structure with its relationship. The `calls_for` on a yes to OBS_STRUCTURE_002 already asks for that relationship, the tool lists it until it is there, and the party's own checks then test it.
- The condition joins two propositions, the completeness of the structure and the kind of borrower, and an adverse finding does not say which failed. A split is left to the review of the whole framework.
- The condition is about the record. It is read here as a necessary condition on the ground that an unknown party able to stop the cash leaves repayment unassessed. To confirm.
- To confirm: OBS_BORROWER_005, the new test, what it counts as part of the project (its own debt and guarantees, and shareholder loans that fund it), and that it can wait until due diligence. A guarantee for others that it finds is also counted in CAS_DEBT_001, where a guide of about a tenth applies to other borrowers.
- To confirm: that OBS_STRUCTURE_002 can wait until due diligence.

**Sources.** Methodology paper, sections 5 and 6, Annex A.1 (rules 1 and 7) and Annex A.3. FRAMEWORK.md, sections 1 and 7. `bankability/CHANGES.md`, versions 4.0.1 and 5.0.0.
