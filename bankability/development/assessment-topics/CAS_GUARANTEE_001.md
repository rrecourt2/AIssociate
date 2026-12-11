---
title: The guarantee
about: CAS_GUARANTEE_001
---

# The guarantee

<!-- build:begin description -->
A guarantee is worth what can be collected under it when it is called. That depends on what the guarantor has promised, on what the promise covers and for how long, and on whether a guarantor who refuses can be made to pay. Whether the guarantor has the means to pay is a separate question, examined under The guarantor's capacity.
<!-- build:end -->

## What to read in a guarantee

The word covers promises of very different value. A guarantor may undertake to pay on first demand, to pay only once the lender has enforced against the borrower, to share a loss, or only to see that something is done. Only the first gives the lender money when it needs it, and a term sheet does not always say which is meant.

Four further points decide what the document is worth. The first is what it covers: principal alone, or also interest, default interest, fees and the costs of enforcement, and up to what cap. The second is how long it lasts. An expiry date, a release when a ratio is met, or a change to the loan made without the guarantor's consent can end it before the loan is repaid. The third is whether the guarantor can resist a demand by raising the borrower's own defences, a set-off or a dispute about the loan, unless it has waived them. The fourth is whether the guarantee will stand. In many jurisdictions a guarantee that brings its giver no benefit, such as one given by a subsidiary for its parent, can be challenged, and a claim is only as good as the courts of the country where the guarantor's assets are.

The last two are legal judgments. A summary that calls a guarantee "unconditional" settles neither: the waiver clause has to be read, and counsel's opinion holds for a named guarantor, a governing law and a document of a given date. It does not carry over if the guarantor changes.

A guarantee that falls short on one of these points is not worthless. Backing that the lender can reach without going to court, such as cash collateral or a standby letter of credit, limits the loss, and moves part of the question to the bank that issued the letter of credit.

In the Cedar Foods example a group company is asked to guarantee the loan, and which company has not been decided. Until it is, there is no document to read and none of this can be tested. The checks stand open against a party not yet named, so the topic shows as untested rather than as met. The first questions are simple ones: which company, what kind of promise, and up to what amount.

## How the framework examines it

The condition has to hold in full, so this topic has no sequence of signal and downside test. Seven of its nine checks are tests, and any one of them can contradict the condition on its own. One question records the cap, which is read against the most the lender can be owed and against the guarantor's means. The mitigation check on backing is asked only when the kind of promise, the defences or enforcement has gone against the condition. Three of the tests turn on counsel's judgment, which is an interpretation, and the record keeps who gave it.

<!-- build:begin glance -->
- **Condition:** If the borrower does not pay, the lender can claim the guaranteed amount from the guarantor, at once and in full.
- **Assessment area:** Relationships. **Asked of:** guarantees. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_COLLATERAL_001 is `unsecured`. Without security the guarantee is the only secondary source of repayment.
- **Looked at again when a new source arrives:**
  - Guarantee agreement. A new draft or the signed guarantee can change what it covers.
- **Checks:** 7 tests, 1 question, 1 mitigation check. Conditional: 1 of 9.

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

Whether the guarantor could pay is examined under [The guarantor's capacity](CAS_GUARANTOR_CAPACITY_001.md). Its power to give the guarantee, and the approvals it needs, are asked under [Legal standing](CAS_LEGAL_CAPACITY_001.md) and [Authorisation](CAS_AUTHORIZATION_001.md).

## Limits and open questions

- **A partial guarantee.** No test sets the cap against the debt. A cap well below what is owed leaves the condition, as worded, met, and the two figures are recorded side by side. A partial guarantee is often the structure agreed, so whether the condition should ask for cover of all that is owed is undecided.
- **"At once", and two years.** Payment on demand is tested through the kind of promise and the waiver of defences. Against a guarantor who refuses, the framework accepts collection within about two years.
- **A guarantee of existing debt** has no record of its own. The topic concerns the proposed facility.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic is asked of each `guarantees` relationship that points at a facility. OBS_GUARANTEE_KIND_001 opens it and is already a test: only payment on first demand meets the condition. OBS_GUARANTEE_MIT_001 is asked only after OBS_GUARANTEE_KIND_001, OBS_GUARANTEE_DEFENCES_001 or OBS_GUARANTEE_ENFORCE_001 has gone against the condition. Its note says that the failed test keeps its answer, and that the bank behind a standby letter of credit then needs to be examined.

**History.** A trial made an owner who had guaranteed existing bank loans a guarantor of the deal, so the relationship now counts only for a facility (version 4.1.0). OBS_GUARANTEE_KIND_001 has had new options since version 3 (`bankability/CHANGES.md`, version 4.0.1). Version 5.0.0 gave each test what not knowing means, tied the cap to the most that can be owed and named counsel's judgments.

**Open points.**

- The paper records a guarantee once, as a relationship naming the guarantor, the creditor and the obligation (paper, Annex A.3). Today it is a relationship from the guarantor to the facility.
- Not built: asking OBS_GUARANTEE_MIT_001 also after OBS_GUARANTEE_SCOPE_001 or OBS_GUARANTEE_RELEASE_001 has gone against the condition. Backing given for the guarantee secures only what the guarantee covers and usually falls away with it.
- Not built: a test that sets OBS_GUARANTEE_CAP_001 against OBS_FACILITY_EXPOSURE_001.
- To confirm: before signing, OBS_GUARANTEE_SIGNED_001 is left open or given an agreed action, not answered no.
- To confirm: OBS_GUARANTEE_SCOPE_001 and OBS_GUARANTEE_POWER_001 stay tests, so a no to either gives the topic an adverse finding.
- To confirm: a cap below the most that can be owed does not by itself make OBS_GUARANTEE_SCOPE_001 no.
- To confirm: OBS_GUARANTEE_POWER_001 is left open, not answered no, while counsel has not been asked.
- To confirm: the two years in OBS_GUARANTEE_ENFORCE_001 fit "at once", read as the right to demand payment.

**Sources.** Methodology paper, sections 5 and 6, and Annex A.3. `bankability/CHANGES.md`, versions 4.0.1, 4.1.0 and 5.0.0, and "Known gaps".
