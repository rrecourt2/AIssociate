---
title: Who is in the deal
about: CAS_DISCOVERY_BORROWER_001
---

# Who is in the deal

## What it is

The lender relies on a map of the deal that leaves out no party, asset or contract that repayment depends on, and on a borrower that is the kind of party it is said to be. A party that the cash passes through and that nobody named, or a borrower said to run the business whose staff and assets sit in another company, shows the statement wrong.

## At a glance

<!-- build:begin glance -->
- **Testable statement:** Every party, asset and contract that repayment depends on is in the structure, and the borrower is the kind of party it is said to be.
- **Assessment area:** The opportunity. **Asked of:** deal. **Ideally by:** Screening.
- **Statement type:** necessary condition, observed.
- **Checks:** 6 questions, 3 tests. With a condition of their own: 2 of 9.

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

## What we know

**How it is tested today.** Six questions build the structure. OBS_TRANSACTION_TOPOLOGY_001 puts the parties, assets and contracts in, and OBS_BORROWER_001, OBS_BORROWER_003, OBS_SUPPORT_TOPOLOGY_001 and OBS_KEY_CONTRACTS_002 each call for a relationship or an entity on a given answer. Three tests follow. OBS_BORROWER_004 is asked only where OBS_BORROWER_001 is `operating_entity`, and a no calls for a `relies_on` relationship to the company that holds the staff or the assets. OBS_BORROWER_005, due by due diligence, is asked only where OBS_BORROWER_001 is `spv`: do the vehicle's own accounts and records show nothing but the project or asset, with no other business and no debt or guarantee for anything else. OBS_STRUCTURE_002, due by due diligence, follows the money, and its note defines the set as the path of the cash from the customers to the lender with the owners of the site, licences and brand. There is no risk signal and no mitigation check. A yes to OBS_STRUCTURE_001, or a new chart or term sheet, marks the topic for review.

**In the paper's terms.** A [necessary condition](../reference/testable-statement.md), observed (paper, section 5): a lender cannot be repaid as specified through a structure that leaves out a party able to stop the cash, or from a borrower that is not the party it lends to. The objective at stake is the lender's repayment. The six questions are [discovery](../reference/discovery.md). OBS_BORROWER_004, OBS_BORROWER_005 and OBS_STRUCTURE_002 are [tests](../reference/test.md): each adverse answer makes the statement false as worded. All three rest on documents and registers.

**What its tests can and cannot establish.** The statement speaks of a set, every party that repayment depends on, and the set has no register to reconcile to ([test coverage of a set](../reference/test-coverage.md)). A no to OBS_STRUCTURE_002 counts only for the search behind it, which its note asks to record (paper, Annex A.3). The second half of the statement is now tested for an operating company and for a vehicle for one project or asset. No test sets the accounts of a holding company or a fund against the kind recorded; a holding company is examined through CAS_GROUP_LINK_001. A yes to OBS_BORROWER_005 shows what the vehicle has done until the date of the records read, not that it will do nothing else.

**History.** OBS_BORROWER_004 replaced a check that asked only whether the borrower has employees (CHANGES.md, version 4.0.1). The topic was given its statement type and basis, OBS_BORROWER_005 was added for a vehicle for one project or asset, OBS_BORROWER_004 and OBS_STRUCTURE_002 now say what not knowing means, and OBS_STRUCTURE_002 what set a no covers (CHANGES.md, version 5.0.0).

## Assumptions and open points

- Proposal not built: a [mitigation check](../reference/mitigation-measure.md) that asks whether the party found is now in the structure with its relationship. The `calls_for` on a yes to OBS_STRUCTURE_002 already asks for that relationship, the tool lists it until it is there, and the party's own checks then test it.
- The statement joins two propositions, the completeness of the structure and the kind of borrower, and an adverse finding does not say which failed. A split is left to the review of the whole framework.
- The statement is about the record. It is read here as a necessary condition on the ground that an unknown party able to stop the cash leaves repayment unassessed. To confirm.
- To confirm: OBS_BORROWER_005, the new test, what it counts as part of the project (its own debt and guarantees, and shareholder loans that fund it), and that it can wait until due diligence. A guarantee for others that it finds is also counted in CAS_DEBT_001, where a guide of about a tenth applies to other borrowers.
- To confirm: that OBS_STRUCTURE_002 can wait until due diligence.

## Sources

- Paper, sections 5 and 6, Annex A.1 (rules 1 and 7), Annex A.3.
- FRAMEWORK.md, sections 1 and 7.
- CHANGES.md, versions 4.0.1 and 5.0.0.
