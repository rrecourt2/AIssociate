---
title: How the loan is repaid
about: CAS_REPAYMENT_THESIS_001
---

# How the loan is repaid

<!-- build:begin description -->
Every loan needs a source of repayment that can be named, and a second one if that fails. That starts with whose cash flow repays the debt, whether it is earned, contracted or projected, and which few assumptions it rests on. The topic then asks whether the secondary source, from security, guarantors or the owners, would still repay the debt if the primary one failed for its most likely reason.
<!-- build:end -->

## The primary source of repayment

The first question about any loan is whose cash repays it, and from what. The answer is often less simple than the borrower's name suggests. A holding company repays from what its subsidiaries pay up to it. A borrower whose sales are invoiced by a sister company repays from cash that has first to be passed on. Where another company earns the cash, it has other creditors and other uses for it, and it is that company's business which has to be followed.

The second question is what the cash flow rests on. Cash flow the business has earned in past years can be read in its accounts. Payments due under signed contracts can be read in the contracts and weighed against the standing of those who must pay. Cash flow that exists only in projections depends on a plan being carried out. What decides the classification is what covers debt service, not how the business plan describes it.

Behind every primary source there are a few assumptions that must hold: a price, a volume, the renewal of a contract, a completion date, an exchange rate. Naming three or four of them gives the rest of the investigation its direction, because those are the assumptions to try to disprove. A list of ten has usually not been thought through. Practice adds a question that the client cannot answer: how do businesses of this kind, in this country, usually fail to repay? A lender's own experience and what is known of the sector point to two or three usual causes, and each points to where to look first.

## The secondary source, and why it must fail separately

A secondary source of repayment is what remains if the primary one fails: assets held as security, a guarantor, the owners, a refinancing or a sale of the business. A refinancing or a sale counts only if someone would still lend to the business, or buy it, after its cash flow has failed. Without security, the lender stands with every other unsecured creditor, and the secondary source has to come from a guarantee or from the owners.

What matters most is whether the two sources would fail for the same reason. A plant built to supply one customer is worth little once that customer has gone. A guarantor that lives on the borrower's dividends has nothing when the borrower stops paying them. The useful test is therefore not the value of the security or the guarantor's balance sheet today, but what each would bring in when the primary source fails for its most likely reason, after the costs of a sale and the claims that rank ahead.

Where the two are linked, the structure can often be improved. A guarantee or a standby letter of credit from a party whose income does not depend on the borrower's business gives a secondary source that does not move with the first. Where another company earns the cash, it can be made a co-borrower or a guarantor, or its receipts can be paid into an account that the lender controls.

In the Cedar Foods example, the primary source is the cash Cedar earns on its sales of milk and yoghurt in Kenya. A guarantee from a group company is proposed as the secondary source, and the company has not been chosen. When it is, the useful question is what that company earns apart from Cedar: a guarantor whose means are mostly Cedar's own dividends would fail with Cedar, in a drought or a sharp fall of the shilling.

## How the framework examines it

The assumption is that the primary source can be checked and the secondary would survive its failure. Three of the four tests are answered from documents: who earns the cash, whether the primary source rests on more than projections, and whether the loan is secured. The fourth is a downside case: would the secondary source still repay if the primary failed for its most likely reason? That reason and an asset's value then are judgments, so the basis is modelled. Any adverse answer opens a mitigation check: one for the earner of the cash, the other for the basis, the security or the downside case. Four questions name the sources, the usual causes of failure and the key assumptions.

<!-- build:begin glance -->
- **Assumption:** The loan has a primary source of repayment in cash flow that can be named and checked, a secondary source of repayment if that fails, and the two would not fail for the same reason.
- **Assessment area:** The opportunity. **Asked of:** deal. **Ideally by:** Screening.
- **Statement type:** resilience assumption, modelled.
- **Matters more when:**
  - OBS_BORROWER_001 is `holding_company`. A holding company is repaid from what its subsidiaries pay up to it, not from a business of its own.
  - OBS_LIFECYCLE_001 is `greenfield`. There is no cash flow yet, so the primary source of repayment is a plan.
  - OBS_INVESTOR_ROLE_001 is `subordinated`. A lender that ranks behind others reaches the secondary source of repayment only after they have been paid.
- **Looked at again when a new source arrives:**
  - Term sheet. A new term sheet can change the security, the guarantee or who borrows.
  - Financial model. A new model can change what repayment rests on and which assumptions carry it.
- **Looked at again when another check is answered:**
  - OBS_LIFECYCLE_001 is `distressed`. In a business in distress, the cash flow that was relied on is already failing.
  - OBS_WAYOUT_MIT_001 is yes. A promise to pay from an independent party changes the secondary source of repayment, so OBS_WAYOUT_006 is answered again with it.
- **Leads to:**
  - [Owner and group](CAS_GROUP_LINK_001.md), when OBS_WAYOUT_003 is no. Cash earned elsewhere in a group has to be passed up or across before it can repay the loan.
  - [Projections and downside](CAS_PROJECTIONS_001.md), when OBS_CASHFLOW_BASIS_001 is `projected`. The projections then carry the whole primary source of repayment.
  - [Key customer](CAS_OFFTAKER_CREDIT_001.md), when OBS_CASHFLOW_BASIS_001 is `contracted`. A contract is worth what the party that must pay under it is worth.
- **Checks:** 4 questions, 4 tests, 2 mitigation checks. Conditional: 2 of 10.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_WAYOUT_001 | question | text |  | What is the primary source of repayment: whose cash flow repays the loan, and what does that cash flow come ... |
| OBS_WAYOUT_002 | question | text |  | How do businesses of this kind, in this country, usually fail to repay their loans? |
| OBS_WAYOUT_003 | test | yes/no |  | Is the cash that repays the loan earned by the borrower itself, and not by a subsidiary, a parent, a sister ... |
| OBS_CASHFLOW_BASIS_001 | test | choice |  | What does the primary source of repayment rest on: cash flow the business has already earned, cash flow due ... |
| OBS_WAYOUT_004 | question | text |  | Which few assumptions must hold for the primary source of repayment to work (for example a price, a volume, ... |
| OBS_WAYOUT_005 | question | text |  | What is the secondary source of repayment: where would the money come from if the primary source of repayment ... |
| OBS_COLLATERAL_001 | test | choice |  | What is the loan secured on: one asset, several assets, the whole business, or nothing? |
| OBS_WAYOUT_006 | test | yes/no |  | If the primary source of repayment failed for its most likely reason, would the secondary source of repayment ... |
| OBS_WAYOUT_MIT_001 | mitigation check | yes/no | OBS_CASHFLOW_BASIS_001 or OBS_COLLATERAL_001 or OBS_WAYOUT_006 goes against its assumption | Has a party whose own income does not depend on the borrower's business promised in writing to pay the lender ... |
| OBS_WAYOUT_MIT_002 | mitigation check | yes/no | OBS_WAYOUT_003 goes against its assumption | Is every party that earns the cash bound to the loan as co-borrower or guarantor, or is its cash paid into an ... |
<!-- build:end -->

Cash earned elsewhere in a group is examined under [Owner and group](CAS_GROUP_LINK_001.md), projected cash flow under [Projections and downside](CAS_PROJECTIONS_001.md), and a contract's worth under [Key customer](CAS_OFFTAKER_CREDIT_001.md). A promise to pay from another party is examined as such under [The guarantee](CAS_GUARANTEE_001.md).

## Limits and open questions

- **One cause of failure.** The downside case takes the most likely cause, as the analyst names it. The assumption speaks of every cause, so a secondary source that survives this one leaves the others untested. An institution can set its own case.
- **The margin is in the reasoning.** What the secondary source would bring in, and what would then be owed, are recorded with the answer, not as figures of their own.
- **Adverse answers that do not show failure.** Cash earned by another company and a projected primary source count against the assumption on every project and every holding company, and an unsecured loan counts against it wherever there is no security. They say where the primary source cannot yet be checked, not that it fails. Whether they should give the topic an adverse finding is to be confirmed.
- **Two things in one.** The assumption joins a necessary condition, a primary source that can be checked, with a resilience assumption about the secondary source. Its basis is modelled, although three of the four tests are observed.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** OBS_WAYOUT_001 calls for a `borrows` or `relies_on` relationship to whoever earns the cash. The four tests wait for no other answer. OBS_WAYOUT_006 records the case, what the secondary source would bring in after the costs of a sale and claims ahead (reusing OBS_SECASSET_004 for an asset), what would then be owed and the date. An adverse answer to OBS_WAYOUT_003 opens OBS_WAYOUT_MIT_002, and one to any other test opens OBS_WAYOUT_MIT_001. A yes to OBS_WAYOUT_MIT_001 reopens the topic, and OBS_WAYOUT_006 is answered again with the promise counted once. Once OBS_WAYOUT_MIT_002 holds, OBS_WAYOUT_003 is answered again: a co-borrower then counts as a borrower, while a guarantee or a controlled account leaves it as it was. An earlier reading took OBS_WAYOUT_003, OBS_CASHFLOW_BASIS_001 and OBS_COLLATERAL_001 for [risk signals](../reference/risk-signal.md). They stay [tests](../reference/test.md) because no test in this topic settles their exposure: those that would are in CAS_GROUP_LINK_001 and CAS_PROJECTIONS_001, and OBS_WAYOUT_006 is asked of every deal and cannot wait for OBS_COLLATERAL_001. OBS_WAYOUT_MIT_001 tests a transfer; OBS_WAYOUT_MIT_002 a remedy or a binding of the party or its cash ([mitigation checks](../reference/mitigation-measure.md); paper, section 4).

**History.** In the first trial, the reviewer judged the adverse finding on this topic justified (version 4.1.0). OBS_COLLATERAL_001 goes against the assumption in many sound deals by design (version 4.0.1). Until version 4.5.0, OBS_WAYOUT_006 waited for OBS_WAYOUT_001 and OBS_WAYOUT_005 through `after`, the only use of that field in the framework; it is now open from the start, and its note still says to name the most likely reason first. Version 5.0.0 gave the topic a statement type and a basis, said for each test what not knowing means, had OBS_WAYOUT_006 record its margin in the reason, said in both mitigation checks what follows once they hold, and made a yes to OBS_WAYOUT_MIT_001 reopen the topic. All in `bankability/CHANGES.md`.

**Open points.**

- The assumption joins a necessary condition, a checkable primary source of repayment, with a resilience assumption (paper, Annex A.1, rule 1). Not split here: a split needs another topic.
- Proposal not built: make OBS_WAYOUT_003, OBS_CASHFLOW_BASIS_001 and OBS_COLLATERAL_001 questions or risk signals, so that an adverse finding means a failed test. No test in this topic settles their exposure, and the tests that would are asked elsewhere or of every deal.
- Proposal not built as a check: the shortfall or surplus of the secondary source of repayment as a figure beside OBS_WAYOUT_006. It would be asked of every deal; the note asks for both amounts in the reason instead.
- To confirm: whether OBS_COLLATERAL_001 should give the topic an adverse finding on an unsecured loan with an independent guarantee.
- To confirm: whether a projected primary source of repayment (OBS_CASHFLOW_BASIS_001) and cash earned by another company (OBS_WAYOUT_003) should give the topic an adverse finding, as they do on every project and every holding company.
- To confirm: the basis modelled, although three of the four tests are observed.
- To confirm: that a party bound as co-borrower counts as the borrower when OBS_WAYOUT_003 is answered again, while a guarantee from it leaves OBS_WAYOUT_003 against the assumption (note of OBS_WAYOUT_MIT_002).
- To confirm: that OBS_WAYOUT_006 counts what the secondary source of repayment brings in after the costs of a sale and claims that rank ahead, at what would then be owed (its note).

**Sources.** Methodology paper, sections 4 to 6, worked example A, and Annex A.1 (rules 1, 6 and 7). `bankability/CHANGES.md`, versions 4.0.1, 4.1.0, 4.5.0 and 5.0.0.
