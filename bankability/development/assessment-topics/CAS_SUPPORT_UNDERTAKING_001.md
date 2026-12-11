---
title: Support undertaking
about: CAS_SUPPORT_UNDERTAKING_001
---

# Support undertaking

<!-- build:begin description -->
Comfort letters, keepwell agreements and other promises short of a guarantee vary widely in worth. Their worth depends on what the giver has promised, whether the lender can enforce the promise in its own name, whether it can lapse or be withdrawn before the loan is repaid, and whether it was properly approved and confirmed by legal opinion. How the giver acted when called on before is examined too.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Condition:** The undertaking binds its giver to do something definite that the lender itself can demand and enforce until the loan is repaid.
- **Assessment area:** Relationships. **Asked of:** supports. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_COLLATERAL_001 is `unsecured`. Without security the undertaking may be all that stands behind the borrower.
  - OBS_BORROWER_001 is `spv`. A special-purpose borrower has only what its supporter is bound to put in.
- **Looked at again when a new source arrives:**
  - Guarantee agreement. A new draft or the signed undertaking can change what is promised and to whom.
  - Legal opinion. The opinion says whether the undertaking binds.
- **Leads to:**
  - [How the loan is repaid](CAS_REPAYMENT_THESIS_001.md), when OBS_SUPPORTLTR_002 is no. An undertaking that the lender cannot enforce is not a secondary source of repayment.
  - [The guarantor's capacity](CAS_GUARANTOR_CAPACITY_001.md), when OBS_SUPPORTLTR_004 is given. The giver's record with guarantees and with companies it stood behind is searched there, once, for the same giver.
  - [How the loan is repaid](CAS_REPAYMENT_THESIS_001.md), when OBS_SUPPORTLTR_007 is yes. An undertaking that the giver can leave as it left one before is not a secondary source of repayment.
- **Checks:** 6 tests, 1 risk signal. Conditional: 1 of 7.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_SUPPORTLTR_001 | test | choice |  | What does the giver of the undertaking promise to do? |
| OBS_SUPPORTLTR_002 | test | yes/no |  | Is the undertaking given to the lender, so that the lender can demand performance and sue the giver in its ... |
| OBS_SUPPORTLTR_003 | test | yes/no |  | Can the giver withdraw the undertaking, or does it lapse, before the loan is repaid (an end date, a right to ... |
| OBS_SUPPORTLTR_004 | risk signal | choice |  | When the giver was asked in the past to do what an undertaking of this kind promised, for the borrower or for ... |
| OBS_SUPPORTLTR_005 | test | yes/no |  | Does a legal opinion confirm that the undertaking binds the giver under the law that governs it, as a duty ... |
| OBS_SUPPORTLTR_006 | test | yes/no |  | Has the giver's board, or the body that its articles require, approved the giving of the undertaking? |
| OBS_SUPPORTLTR_007 | test | yes/no | OBS_SUPPORTLTR_004 goes against its assumption | Does this undertaking leave the giver free to walk away on the ground it relied on when it refused or ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** It is asked of each `supports` relationship that points at the loan under review. Such a relationship makes its giver a guarantor, so CAS_GUARANTOR_CAPACITY_001 asks separately whether it can pay (FRAMEWORK.md, section 4). Six checks are asked of every such relationship; OBS_SUPPORTLTR_007 is asked only once OBS_SUPPORTLTR_004 has gone against its assumption. OBS_SUPPORTLTR_001 records what is promised, and its answer no_firm_promise goes against the statement. A no to OBS_SUPPORTLTR_002, whether the lender itself can enforce it, leads to CAS_REPAYMENT_THESIS_001. OBS_SUPPORTLTR_003 asks whether it can lapse early. OBS_SUPPORTLTR_005 and OBS_SUPPORTLTR_006, a legal opinion and the giver's approval, are due by legal documentation; where no opinion has been given yet, OBS_SUPPORTLTR_005 stays open (its note). A past refusal at OBS_SUPPORTLTR_004 opens OBS_SUPPORTLTR_007: does this undertaking leave the giver the way out it used before? A yes leads to CAS_REPAYMENT_THESIS_001. OBS_SUPPORTLTR_004 leads to CAS_GUARANTOR_CAPACITY_001, and its note says to search the giver's record once, for OBS_GTOR_007 there, and to answer here from that search, counting only undertakings of this kind. No mitigation check follows.

**In the paper's terms.** A necessary condition, observed (paper, section 5 and Annex A.1, rule 1). The loan's secondary source of repayment is at stake. OBS_SUPPORTLTR_001 is a [test](../reference/test.md): a letter that promises nothing definite contradicts the statement as worded. OBS_SUPPORTLTR_002, OBS_SUPPORTLTR_003, OBS_SUPPORTLTR_005 and OBS_SUPPORTLTR_006 are tests. OBS_SUPPORTLTR_005 and OBS_SUPPORTLTR_007 are legal judgments made by counsel (paper, section 5). OBS_SUPPORTLTR_004 is a [risk signal](../reference/risk-signal.md): a past refusal speaks of the giver's willingness, not of whether this promise binds, so the statement can still hold. It opens OBS_SUPPORTLTR_007, a test of this very exposure: whether the ground of that refusal is open again under this undertaking. The refusal itself still goes against OBS_GTOR_007 of CAS_GUARANTOR_CAPACITY_001, asked of the same giver.

**What its tests can and cannot establish.** Counsel confirms legal effect (paper, section 4). A promise that binds does not show that the giver can perform: the paper's guarantee example has an enforceable promise that may fail under the borrower's own shock (paper, Annex A.5), which CAS_GUARANTOR_CAPACITY_001 takes up. Nor does it show that the giver is willing: a no to OBS_SUPPORTLTR_007 closes the way out used before, or finds that the giver relied on no term at all, and the lender may still have to sue (paper, Annex A.5: willingness cannot be inferred from a contract). The answer never_asked to OBS_SUPPORTLTR_004 raises no risk signal and passes no test: the giver has shown nothing either way.

**History.** Since version 4.1.0 a `supports` relationship gives its role, and brings these checks, only where it points at a facility. A trial had shown roles arising from relationships to existing debt (CHANGES.md, version 4.1.0). The rebuild gave the topic its statement type and basis, made OBS_SUPPORTLTR_001 a test on no_firm_promise, made OBS_SUPPORTLTR_004 a risk signal with the new test OBS_SUPPORTLTR_007, and said what a missing opinion means for OBS_SUPPORTLTR_005 (CHANGES.md, version 5.0.0). For the whole framework, OBS_SUPPORTLTR_004 now leads to CAS_GUARANTOR_CAPACITY_001, where the same giver's record is searched for OBS_GTOR_007, so that the search is done once (CHANGES.md, version 5.0.0).

**Open points.**

- Not built: splitting OBS_SUPPORTLTR_005 into whether an opinion exists and what it says. Its note now keeps a missing opinion open without a further check asked of every relationship.
- OBS_SUPPORTLTR_004 asks of undertakings of this kind what OBS_GTOR_007 of CAS_GUARANTOR_CAPACITY_001 asks of every guarantee and every company the giver stood behind. Both stay: earlier folders hold answers to each, and OBS_SUPPORTLTR_004 opens OBS_SUPPORTLTR_007, which needs the ground of a refusal. Its note now points to the one search. The tool cannot carry the answer across, since one is asked of the relationship and the other of the giver as a party.
- To confirm whether a promise enforceable only for damages, such as keeping the borrower solvent, meets "something definite" (OBS_SUPPORTLTR_001 treats it as definite).
- To confirm, by governing law: an undertaking given only to the borrower gives the lender no claim (OBS_SUPPORTLTR_002, its note).
- To confirm: OBS_SUPPORTLTR_001 as a test on no_firm_promise; OBS_SUPPORTLTR_004 as a risk signal; the new test OBS_SUPPORTLTR_007, and whether the ground of an earlier refusal can usually be found.
- To confirm: earlier answers of no to OBS_SUPPORTLTR_005 may mean only that no opinion had been given yet.

**Sources.**

- Paper, sections 4, 5 and 6, and Annexes A.1 and A.5.
- FRAMEWORK.md, section 4.
- CHANGES.md, versions 4.1.0 and 5.0.0.
