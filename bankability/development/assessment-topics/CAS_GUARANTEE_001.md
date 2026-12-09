---
title: The guarantee
about: CAS_GUARANTEE_001
---

# The guarantee

## What it is

The lender relies on being able to claim the guaranteed amount from the guarantor, in full, as soon as the borrower fails to pay. A promise that pays late or only in part, ends early, or can be resisted or not enforced shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Testable statement:** If the borrower does not pay, the lender can claim the guaranteed amount from the guarantor, at once and in full.
- **Assessment area:** Relationships. **Asked of:** guarantees. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Checks:** 7 tests, 1 question, 1 mitigation check. With a condition of their own: 1 of 9.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_GUARANTEE_KIND_001 | test | choice |  | What does the guarantor promise to do? |
| OBS_GUARANTEE_CAP_001 | question | number |  | What is the most the guarantor can be made to pay? |
| OBS_GUARANTEE_SCOPE_001 | test | yes/no |  | Does the guarantee cover everything owed under the facility (principal, interest, default interest, fees and ... |
| OBS_GUARANTEE_DEFENCES_001 | test | yes/no |  | Could the guarantor refuse or delay payment by raising the borrower's defences, a set-off or a dispute about ... |
| OBS_GUARANTEE_RELEASE_001 | test | yes/no |  | Can the guarantee end or shrink before the loan is repaid (an expiry date, a release on a ratio or an event, ... |
| OBS_GUARANTEE_POWER_001 | test | yes/no |  | Does the guarantor receive a benefit of its own from the loan it guarantees, or has counsel confirmed that ... |
| OBS_GUARANTEE_ENFORCE_001 | test | yes/no |  | Could the lender enforce a claim under the guarantee where the guarantor's assets are, and collect within ... |
| OBS_GUARANTEE_SIGNED_001 | test | yes/no |  | Is the guarantee signed by the guarantor and in force? |
| OBS_GUARANTEE_MIT_001 | mitigation check | yes/no | OBS_GUARANTEE_KIND_001 or OBS_GUARANTEE_DEFENCES_001 or OBS_GUARANTEE_ENFORCE_001 goes against its assumption | Is the guarantee backed by something the lender can reach without going to court (cash collateral, a standby ... |
<!-- build:end -->

## What we know

**How it is tested today.** The topic is asked of each `guarantees` relationship that points at a facility ([roles and relationships](../reference/roles-and-relationships.md)). It matters more where OBS_COLLATERAL_001 says the loan is unsecured. OBS_GUARANTEE_KIND_001 opens it and is already a test: only payment on first demand meets the statement. The cap, OBS_GUARANTEE_CAP_001, is recorded against the most the lender can be owed (OBS_FACILITY_EXPOSURE_001) and read on [the guarantor's capacity](CAS_GUARANTOR_CAPACITY_001.md). The other six tests have no condition, and each says what not knowing it means. OBS_GUARANTEE_MIT_001 is asked only after the kind, OBS_GUARANTEE_DEFENCES_001 or OBS_GUARANTEE_ENFORCE_001 has gone against the statement; its note says that the failed test keeps its answer, that how much the backing covers is recorded, and that the bank behind a standby letter of credit then needs to be examined.

**In the paper's terms.** A [necessary condition](../reference/testable-statement.md), observed: the tests read the guarantee, counsel's opinion and the signed document. The lender's recovery is at stake. OBS_GUARANTEE_CAP_001 is [discovery](../reference/discovery.md). OBS_GUARANTEE_KIND_001, OBS_GUARANTEE_SCOPE_001, OBS_GUARANTEE_DEFENCES_001, OBS_GUARANTEE_RELEASE_001, OBS_GUARANTEE_POWER_001, OBS_GUARANTEE_ENFORCE_001 and OBS_GUARANTEE_SIGNED_001 are [tests](../reference/test.md). An earlier reading made two of them [risk signals](../reference/risk-signal.md); both stay tests. OBS_GUARANTEE_SCOPE_001: a guarantee that ends before the loan does contradicts the statement outright, and where it leaves out default interest, fees or costs no test a lender could answer would show that the gap does not contradict the statement. OBS_GUARANTEE_POWER_001: counsel's confirmation is already inside the question, so a no means counsel could not confirm the guarantee will stand, and nothing is left to test. OBS_GUARANTEE_MIT_001 is a [mitigation check](../reference/mitigation-measure.md).

**What its tests can and cannot establish.** OBS_GUARANTEE_DEFENCES_001, OBS_GUARANTEE_POWER_001 and OBS_GUARANTEE_ENFORCE_001 rest at best on counsel's [interpretation](../reference/information-and-inference.md), not an observation; their notes ask who gave it. A yes to OBS_GUARANTEE_SCOPE_001 needs each of five kinds of amount found in the definition of what is guaranteed; a cap does not by itself make it no. No test sets the cap against the debt, so a cap well below it leaves the statement, as worded, true; the shortfall is recorded with both figures under OBS_GUARANTEE_CAP_001. "At once" is tested by the kind of promise and the waiver of defences; a yes to OBS_GUARANTEE_ENFORCE_001 allows collection from a guarantor who refuses to take about two years.

**History.** A trial made an owner who had guaranteed existing bank loans a guarantor of the deal, so the relationship now counts only for a facility (CHANGES.md, version 4.1.0). A guarantee of existing debt has no record of its own (CHANGES.md, "Known gaps"). OBS_GUARANTEE_KIND_001 has had new options since version 3 (CHANGES.md, version 4.0.1). The rebuild gave the topic its statement type and basis, gave each test what not knowing means, tied the cap to the most that can be owed, named counsel's judgments and said what follows once the mitigation check holds (CHANGES.md, version 5.0.0).

## Assumptions and open points

- The paper records a guarantee once, as a relationship naming the guarantor, the creditor and the obligation (paper, Annex A.3). Today it is a relationship from the guarantor to the facility.
- Not built: asking OBS_GUARANTEE_MIT_001 also after OBS_GUARANTEE_SCOPE_001 or OBS_GUARANTEE_RELEASE_001 has gone against the statement. Backing given for the guarantee secures only what the guarantee covers and usually falls away with it.
- Not built: a test that sets OBS_GUARANTEE_CAP_001 against OBS_FACILITY_EXPOSURE_001. The statement relies on the guaranteed amount, and a partial guarantee is often the structure agreed; both figures are now recorded side by side, and OBS_SECPKG_MIT_001 already sets the cap against what the security would not repay. Whether the statement should rely on cover of all that is owed is for the owner.
- To confirm: before signing, OBS_GUARANTEE_SIGNED_001 is left open or given an agreed action, not answered no (now in its note).
- To confirm: OBS_GUARANTEE_SCOPE_001 and OBS_GUARANTEE_POWER_001 stay tests, so a no to either gives the topic an adverse finding.
- To confirm: a cap below the most that can be owed does not by itself make OBS_GUARANTEE_SCOPE_001 no.
- To confirm: OBS_GUARANTEE_POWER_001 is left open, not answered no, while counsel has not been asked (now in its note).
- To confirm: the two-year guide in OBS_GUARANTEE_ENFORCE_001 fits "at once", read as the right to demand payment.

## Sources

- Paper, sections 5 and 6, and Annex A.3.
- CHANGES.md, versions 4.0.1 and 4.1.0, and "Known gaps".
