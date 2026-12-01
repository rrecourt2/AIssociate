---
title: Who is in the deal
about: CAS_DISCOVERY_BORROWER_001
---

# Who is in the deal

## What it is

The lender relies on a map of the deal that leaves out no party, asset or contract that repayment depends on, and on a borrower that is the kind of party it is said to be. A party that the cash passes through and that nobody named, or a borrower said to run the business whose staff and assets sit in another company, shows the claim wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** Every party, asset and contract that repayment depends on is in the structure, and the borrower is the kind of party it is said to be.
- **Pillar:** The opportunity. **Asked of:** deal. **Ideally by:** Screening.
- **Checks:** 6 questions, 2 tests. With a condition of their own: 1 of 8.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_BORROWER_001 | question | choice |  | What kind of party is the borrower: a company that runs a business itself, a holding company that owns other ... |
| OBS_BORROWER_003 | question | yes/no |  | Is the borrower part of a larger group, with a parent, subsidiaries or sister companies under the same owners? |
| OBS_TRANSACTION_TOPOLOGY_001 | question | text |  | Which parties, projects, assets, facilities and contracts are part of the proposed deal? |
| OBS_SUPPORT_TOPOLOGY_001 | question | yes/no |  | Does any party support another party or the loan, through a guarantee, a support undertaking, completion ... |
| OBS_KEY_CONTRACTS_002 | question | yes/no |  | Does repayment depend on one contract or a few contracts (for example a sales or offtake contract, a ... |
| OBS_STRUCTURE_001 | question | yes/no |  | Could the borrower, or another party that repayment relies on, still change before signing (a company that is ... |
| OBS_BORROWER_004 | test | yes/no | OBS_BORROWER_001 is `operating_entity` | Do the borrower's own accounts show that it carries on the business itself, with its own employees and with ... |
| OBS_STRUCTURE_002 | test | yes/no |  | Is there a party that the cash passes through on its way to the borrower or to the lender, or that could stop ... |
<!-- build:end -->

## What we know

**How it is tested today.** Six questions build the structure. OBS_TRANSACTION_TOPOLOGY_001 puts the parties, assets and contracts in, and OBS_BORROWER_001, OBS_BORROWER_003, OBS_SUPPORT_TOPOLOGY_001 and OBS_KEY_CONTRACTS_002 each call for a link or a subject on a given answer. The test OBS_BORROWER_004 is asked only where OBS_BORROWER_001 is `operating_entity`, and a no calls for a `relies_on` link to the company that holds the staff or the assets. The test OBS_STRUCTURE_002, due by due diligence, follows the money. There is no mitigant. A yes to OBS_STRUCTURE_001, or a new chart or term sheet, asks for a fresh look.

**In the paper's terms.** Our reading: a [discovery](../concepts/discovery.md) topic, observed. The objective at stake is the lender's repayment, but the claim speaks of the record, not of whether the business can pay. The six questions are discovery. OBS_BORROWER_004 and OBS_STRUCTURE_002 are [claim tests](../concepts/claim-test.md): either adverse answer makes the claim false as worded.

**What its tests can and cannot establish.** The claim speaks of a set, every party that repayment depends on, and the set has no register to reconcile to ([coverage of a set](../concepts/coverage.md)). A no to OBS_STRUCTURE_002 counts only for the search behind it, which its note asks to record (paper, Annex A.3). The second half of the claim is tested for one kind of borrower only: no test sets the accounts of a holding company, a vehicle for one project or a fund against the kind recorded.

**History.** OBS_BORROWER_004 replaced a check that asked only whether the borrower has employees (CHANGES.md, version 4.0.1).

## Assumptions and open points

- Once the missing party is in the structure, nothing records the repair. Proposal: a [mitigant](../concepts/mitigant.md) check, a remedy (paper, Annex A.1, rule 7), that asks whether the party found is now in the structure with its link.
- Proposal: a test for a borrower recorded as `spv`: do its own accounts show any business or debt besides the project or asset?
- The claim joins two propositions, and a challenge does not say which failed.
- The claim is about the record, which none of the paper's types of claim names.
- Someone who does credit work should confirm that OBS_STRUCTURE_002 can wait until due diligence.

## Sources

- Paper, section 6, Annex A.1 (rule 7), Annex A.3.
- FRAMEWORK.md, sections 1 and 7.
- CHANGES.md, version 4.0.1.
