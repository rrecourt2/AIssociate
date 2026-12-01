---
title: Legal standing
about: CAS_LEGAL_CAPACITY_001
---

# Legal standing

## What it is

The lender relies on each borrower and guarantor being a legal person that exists, is kept in order at its registry, is not in insolvency and has the power to take on what it signs. A missing registration, a lapse at the registry, proceedings or a pending petition, or articles that do not allow the act would show this wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The party exists in law, is in good standing, is not in insolvency proceedings, and has the power to take on what it signs in this deal.
- **Pillar:** The facility. **Asked of:** borrower, guarantor. **Ideally by:** Due diligence.
- **Checks:** 4 tests. With a condition of their own: 1 of 4.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_LEGAL_001 | test | yes/no |  | Is the party incorporated and registered as a legal person? |
| OBS_LEGAL_006 | test | yes/no |  | Is the party in insolvency proceedings, administration, receivership or a court-supervised restructuring, or ... |
| OBS_LEGAL_002 | test | yes/no | OBS_LEGAL_001 is yes | Does the company registry show the party in good standing: annual returns filed, fees paid, and no notice of ... |
| OBS_LEGAL_003 | test | yes/no |  | Do the party's constitutional documents give it the power to do its part in this deal (to borrow, to ... |
<!-- build:end -->

## What we know

**How it is tested today.** The indicator is asked of each borrower and guarantor. It has four tests, no question and no mitigant. OBS_LEGAL_001 and OBS_LEGAL_006 are due at screening, and the note of OBS_LEGAL_006 says it does not wait for OBS_LEGAL_001. OBS_LEGAL_002, the registry's record of good standing, waits for a yes to OBS_LEGAL_001. OBS_LEGAL_003 reads the objects and powers in the current articles; for a guarantor it looks for the power to answer for another's debt. A yes to OBS_LEGAL_006 leads to [CAS_LITIGATION_001](../claims/CAS_LITIGATION_001.md) and [CAS_DEBT_001](../claims/CAS_DEBT_001.md). A no to OBS_LEGAL_002 leads to [CAS_CONDITIONS_001](../claims/CAS_CONDITIONS_001.md), where a lapse not cured by approval becomes a condition precedent. The limits on what the directors may approve are tested on [CAS_AUTHORIZATION_001](../claims/CAS_AUTHORIZATION_001.md). A new registry extract, new articles or a legal opinion makes the tool look at the claim again.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed. At stake is the lender's power to enforce what the party signs. OBS_LEGAL_001, OBS_LEGAL_002 and OBS_LEGAL_003 are [claim tests](../concepts/claim-test.md). OBS_LEGAL_006 asks two things. Proceedings contradict the claim. A pending petition is a [risk signal](../concepts/risk-signal.md): the party is not yet in proceedings, and the claim as worded can still be true. Today a yes to either marks the claim challenged.

**What its tests can and cannot establish.** Each test speaks of one party at one date. Standing can lapse between diligence and signing, which is why the note of OBS_LEGAL_002 expects a fresh extract before signing. A no to OBS_LEGAL_006 rests on a search, and counts only for the registers searched, with what, where and when recorded (paper, section 6; Annex A.3). OBS_LEGAL_001 holds only if the name and number match the party that signs: a similar name is not the same company ([inferences that must not be drawn](../concepts/prohibited-inferences.md); paper, Annex A.3). A yes to OBS_LEGAL_003 rests on the articles alone. A limit set by the law that governs the party is not read there.

**History.** A person was asked whether it is incorporated. A person is now a kind of subject of its own and is not asked this indicator (CHANGES.md, version 4.1.0). Two earlier checks on legal standing were dropped: one because nothing used its answer, one because it repeated a neighbour (CHANGES.md, version 4.0.1).

## Assumptions and open points

- The note of OBS_LEGAL_001 says what replaces registration for a natural person, but a person is not asked this indicator. A guarantor who is a person is not tested here.
- A public body does not fit every check on legal standing (CHANGES.md, version 4.0.1, known gaps).
- Proposal: split OBS_LEGAL_006 into a claim test on proceedings and a risk signal on a pending petition.
- Proposal: date the claim to signing and to each drawing, and treat a new extract as a [reassessment](../concepts/reassessment.md) (paper, section 5: a claim holds at a given time).
- To confirm: whether OBS_LEGAL_003 should also ask counsel about limits set by law, not only by the articles.

## Sources

- Paper, section 5, section 6 ("What a test can establish"), Annex A.3.
- CHANGES.md, versions 4.0.1 and 4.1.0.

