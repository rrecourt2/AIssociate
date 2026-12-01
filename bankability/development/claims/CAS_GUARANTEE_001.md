---
title: The guarantee
about: CAS_GUARANTEE_001
---

# The guarantee

## What it is

The lender relies on a guarantee it can call for the whole debt as soon as the borrower fails to pay. A promise that pays late or only in part, ends early, or can be resisted or not enforced shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** If the borrower does not pay, the lender can claim the guaranteed amount from the guarantor, at once and in full.
- **Pillar:** Links. **Asked of:** guarantees. **Ideally by:** Due diligence.
- **Checks:** 7 tests, 1 question, 1 mitigant. With a condition of their own: 1 of 9.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_GUARANTEE_KIND_001 | test | choice |  | What does the guarantor promise to do? |
| OBS_GUARANTEE_CAP_001 | question | number |  | What is the most the guarantor can be made to pay? |
| OBS_GUARANTEE_SCOPE_001 | test | yes/no |  | Does the guarantee cover everything owed under the facility (principal, interest, default interest, fees and ... |
| OBS_GUARANTEE_DEFENCES_001 | test | yes/no |  | Could the guarantor refuse or delay payment by raising the borrower's defences, a set-off or a dispute about ... |
| OBS_GUARANTEE_RELEASE_001 | test | yes/no |  | Can the guarantee end or shrink before the loan is repaid (an expiry date, a release on a ratio or an event, ... |
| OBS_GUARANTEE_POWER_001 | test | yes/no |  | Does the guarantor receive a benefit of its own from the loan it guarantees, or has counsel confirmed that ... |
| OBS_GUARANTEE_ENFORCE_001 | test | yes/no |  | Could the lender enforce a claim under the guarantee where the guarantor's assets are, and collect within ... |
| OBS_GUARANTEE_SIGNED_001 | test | yes/no |  | Is the guarantee signed by the guarantor and in force? |
| OBS_GUARANTEE_MIT_001 | mitigant | yes/no | OBS_GUARANTEE_KIND_001 or OBS_GUARANTEE_DEFENCES_001 or OBS_GUARANTEE_ENFORCE_001 goes against its assumption | Is the guarantee backed by something the lender can reach without going to court (cash collateral, a standby ... |
<!-- build:end -->

## What we know

**How it is tested today.** The claim is asked of each `guarantees` link that points at a facility ([role and link](../concepts/role-and-link.md)). It matters more where OBS_COLLATERAL_001 says the loan is unsecured. OBS_GUARANTEE_KIND_001 opens it and is already a test: any promise other than payment on first demand goes against the claim. The cap, OBS_GUARANTEE_CAP_001, is read on [the guarantor's capacity](../claims/CAS_GUARANTOR_CAPACITY_001.md). Six tests follow without a condition, on the terms, the law and the signature. OBS_GUARANTEE_MIT_001 is asked only after the kind, the defences (OBS_GUARANTEE_DEFENCES_001) or enforcement (OBS_GUARANTEE_ENFORCE_001) has gone against the claim. An adverse answer on scope, release, benefit or signature has no mitigant.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed. The lender's recovery when the borrower defaults is at stake. OBS_GUARANTEE_CAP_001 is [discovery](../concepts/discovery.md). The kind, scope, defences, release, enforcement and signature checks are [claim tests](../concepts/claim-test.md). OBS_GUARANTEE_POWER_001 is a [risk signal](../concepts/risk-signal.md): a guarantee that brings its giver no benefit may be set aside, and may also hold. Today its no marks the claim challenged. OBS_GUARANTEE_MIT_001 is a [mitigant](../concepts/mitigant.md) test.

**What its tests can and cannot establish.** Most answers are counsel's [interpretation](../concepts/fact-and-interpretation.md) of a clause. A yes to OBS_GUARANTEE_SCOPE_001 speaks of a set of five kinds of amount over the life of the loan, and needs each found in the clause. No test sets the cap against the debt, so a cap well below it leaves the claim, as worded, true. A yes to OBS_GUARANTEE_ENFORCE_001 hides how long collection would take.

**History.** A trial made an owner who had guaranteed existing bank loans a guarantor of the deal, so the link now counts only for a facility (CHANGES.md, version 4.1.0). A guarantee of existing debt has no record of its own (CHANGES.md, "Known gaps"). The options of OBS_GUARANTEE_KIND_001 changed from version 3 (CHANGES.md, version 4.0.1, "Answers that no longer fit").

## Assumptions and open points

- The paper records a guarantee once, as a relationship naming the guarantor, the creditor and the obligation (paper, Annex A.3). Today it is a link from the guarantor to the facility.
- Proposal: ask OBS_GUARANTEE_MIT_001 also after OBS_GUARANTEE_SCOPE_001 or OBS_GUARANTEE_RELEASE_001 has gone against the claim.
- Proposal: a test that sets OBS_GUARANTEE_CAP_001 against the most that can be owed under the facility.
- To confirm: before signing, OBS_GUARANTEE_SIGNED_001 is left open or given an agreed action, not answered no.

## Sources

- Paper, sections 5 and 6, and Annex A.3.
- CHANGES.md, versions 4.0.1 and 4.1.0, and "Known gaps".
