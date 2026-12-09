---
title: Legal standing
about: CAS_LEGAL_CAPACITY_001
---

# Legal standing

## What it is

The lender relies on each borrower and guarantor being a legal person that exists, is kept in order at its registry, is not in insolvency and has the power to take on what it signs. A missing registration, a lapse at the registry, proceedings or a pending petition, or articles that do not allow the act would show this wrong.

## At a glance

<!-- build:begin glance -->
- **Testable statement:** The party exists in law, is in good standing, is not in insolvency proceedings, and has the power to take on what it signs in this deal.
- **Assessment area:** The facility. **Asked of:** borrower, guarantor. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Checks:** 4 tests. With a condition of their own: 1 of 4.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_LEGAL_001 | test | yes/no |  | Is the party incorporated and registered as a legal person? |
| OBS_LEGAL_006 | test | yes/no |  | Is the party in insolvency proceedings, administration, receivership or a court-supervised restructuring, or ... |
| OBS_LEGAL_002 | test | yes/no | OBS_LEGAL_001 is yes | Does the company registry show the party in good standing: annual returns filed, fees paid, and no notice of ... |
| OBS_LEGAL_003 | test | yes/no |  | Do the party's constitutional documents give it the power to do its part in this deal (to borrow, to ... |
<!-- build:end -->

## What we know

**How it is tested today.** The topic is asked of each borrower and guarantor: four tests, no question and no mitigation check. OBS_LEGAL_001 and OBS_LEGAL_006 are due at screening, and the note of OBS_LEGAL_006 says it does not wait for OBS_LEGAL_001. OBS_LEGAL_002 waits for a yes to OBS_LEGAL_001. Each test says in `if_unknown` what not knowing means for the topic. A yes to OBS_LEGAL_006 leads to [CAS_LITIGATION_001](CAS_LITIGATION_001.md) and [CAS_DEBT_001](CAS_DEBT_001.md), and a no to OBS_LEGAL_002 to [CAS_CONDITIONS_001](CAS_CONDITIONS_001.md). The topic is marked for review on a new registry extract, amended articles, counsel's opinion, and the documents delivered at signing and before a drawing.

**In the paper's terms.** The framework holds it as a [necessary condition](../reference/testable-statement.md), observed: registers, articles and counsel's opinion settle it. At stake is the lender's power to enforce what the party signs. All four checks are [tests](../reference/test.md). OBS_LEGAL_006 stays one: its single yes joins proceedings and a pending petition, and its note says why a petition counts against the statement (in many legal systems a winding-up dates back to the petition, so what the party pays or gives while it is pending can be undone). No test in the framework could show that a pending petition does not contradict the statement, so it cannot be a [risk signal](../reference/risk-signal.md). The notes of OBS_LEGAL_006 and OBS_LEGAL_003 say which answers are classifications that counsel makes.

**What its tests can and cannot establish.** Each test speaks of one party at one date, and the note of OBS_LEGAL_002 expects a fresh extract before signing. A no to OBS_LEGAL_006 counts only for the registers searched, with what, where and when recorded (paper, section 6; Annex A.3). OBS_LEGAL_001 holds only if the name and number are those of the party that signs: a similar name is not the same company ([inferences that must not be drawn](../reference/limits-of-inference.md); paper, Annex A.3). OBS_LEGAL_003 reads the articles, not limits set by law.

**History.** A person, once asked whether it is incorporated, is now a kind of entity of its own and is not asked this topic (CHANGES.md, version 4.1.0). Two earlier checks on legal standing were dropped: one because nothing used its answer, one because it repeated a neighbour (CHANGES.md, version 4.0.1). The rebuild gave the topic its statement type and basis, gave three tests `if_unknown`, said in the notes why a pending petition counts against the statement and who makes the classifications, removed from OBS_LEGAL_001 a sentence on natural persons, who are not asked this topic, and added a review rule on the documents delivered at signing and before a drawing (CHANGES.md, version 5.0.0).

## Assumptions and open points

- A guarantor who is a person is not tested here, and no topic asked of a person asks directly whether it is bankrupt. [CAS_LITIGATION_001](CAS_LITIGATION_001.md) searches the insolvency registers, but only for cases the party had not mentioned.
- A public body does not fit every check on legal standing (CHANGES.md, version 4.0.1, known gaps).
- Not built: splitting OBS_LEGAL_006 into a test on proceedings and a risk signal on a pending petition. The question cannot change its meaning, and a lender has no test that would show a pending petition leaves the statement true.
- Not built: dating the statement to signing and each drawing. Each answer carries its date, and the new review rule reopens the topic on the documents delivered at signing and before a drawing.
- To confirm: that a pending petition should count against the statement, as the note of OBS_LEGAL_006 now says, including a creditor's petition that the party disputes.
- To confirm: that the conditions precedent checklist is the right document to reopen the topic at signing and before a drawing.

## Sources

- Paper, section 5, section 6 ("What a test can establish"), Annex A.1, Annex A.3.
- CHANGES.md, versions 4.0.1 and 4.1.0.
