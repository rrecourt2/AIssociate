---
title: Support undertaking
about: CAS_SUPPORT_UNDERTAKING_001
---

# Support undertaking

## What it is

A support undertaking that is not a guarantee counts as a second way out only when it binds its giver to a definite act that the lender can enforce in its own name until the loan is repaid. A letter of intent, a promise given only to the borrower, one that can lapse early, or one that a court would not enforce shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The undertaking binds its giver to do something definite that the lender itself can demand and enforce until the loan is repaid.
- **Pillar:** Links. **Asked of:** supports. **Ideally by:** Due diligence.
- **Checks:** 1 question, 5 tests. With a condition of their own: 0 of 6.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_SUPPORTLTR_001 | question | choice |  | What does the giver of the undertaking promise to do? |
| OBS_SUPPORTLTR_002 | test | yes/no |  | Is the undertaking given to the lender, so that the lender can demand performance and sue the giver in its ... |
| OBS_SUPPORTLTR_003 | test | yes/no |  | Can the giver withdraw the undertaking, or does it lapse, before the loan is repaid (an end date, a right to ... |
| OBS_SUPPORTLTR_004 | test | choice |  | When the giver was asked in the past to do what an undertaking of this kind promised, for the borrower or for ... |
| OBS_SUPPORTLTR_005 | test | yes/no |  | Does a legal opinion confirm that the undertaking binds the giver under the law that governs it, as a duty ... |
| OBS_SUPPORTLTR_006 | test | yes/no |  | Has the giver's board, or the body that its articles require, approved the giving of the undertaking? |
<!-- build:end -->

## What we know

**How it is tested today.** It is asked of each `supports` link that points at the loan under review. Such a link makes its giver a guarantor, so CAS_GUARANTOR_CAPACITY_001 asks separately whether it can pay (FRAMEWORK.md, section 4). None of the six checks has a condition. OBS_SUPPORTLTR_001 records what is promised. A no to OBS_SUPPORTLTR_002, whether the lender itself can enforce it, leads to CAS_REPAYMENT_THESIS_001. OBS_SUPPORTLTR_003 asks whether it can lapse early. OBS_SUPPORTLTR_005 and OBS_SUPPORTLTR_006, a legal opinion and the giver's approval, are due by legal documentation. No mitigant follows.

**In the paper's terms.** Our reading: a necessary condition, observed. The loan's second way out is at stake. OBS_SUPPORTLTR_001 is [discovery](../concepts/discovery.md), though its answer no_firm_promise contradicts "something definite" and today goes against nothing. OBS_SUPPORTLTR_002, OBS_SUPPORTLTR_003 and OBS_SUPPORTLTR_006 are [claim tests](../concepts/claim-test.md). OBS_SUPPORTLTR_005 is a claim test where an opinion says the undertaking does not bind; where no opinion exists yet, its no is missing evidence. OBS_SUPPORTLTR_004 is a [risk signal](../concepts/risk-signal.md): a past refusal speaks of willingness, not of whether this promise binds. Today it marks the claim challenged.

**What its tests can and cannot establish.** Counsel confirms legal effect (paper, section 4). A promise that binds does not show that the giver can perform: the paper's guarantee example has an enforceable promise that may fail under the borrower's own shock (paper, Annex A.5), which CAS_GUARANTOR_CAPACITY_001 takes up. The answer never_asked to OBS_SUPPORTLTR_004 is favourable, so the tool counts a passed test where the giver has shown nothing.

**History.** Since version 4.1.0 a `supports` link gives its role, and brings these checks, only where it points at a facility. A trial had shown roles arising from links to existing debt (CHANGES.md, version 4.1.0).

## Assumptions and open points

- Proposal: no_firm_promise in OBS_SUPPORTLTR_001 goes against the claim.
- Proposal: split OBS_SUPPORTLTR_005 into whether an opinion exists and what it says, so that a missing opinion leaves the check open.
- Proposal: never_asked in OBS_SUPPORTLTR_004 counts as no evidence, not as a passed test.
- To confirm whether a promise enforceable only for damages, such as keeping the borrower solvent, meets "something definite".
- To confirm, by governing law: an undertaking given only to the borrower gives the lender no claim (OBS_SUPPORTLTR_002, its note).

## Sources

- Paper, sections 4, 5 and 6, and Annex A.5.
- FRAMEWORK.md, section 4.
- CHANGES.md, version 4.1.0.
