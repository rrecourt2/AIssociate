---
title: Legal standing
about: CAS_LEGAL_CAPACITY_001
---

# Legal standing

<!-- build:begin description -->
Before anything else, a borrower or guarantor has to exist in law and be able to commit itself. That means being incorporated and registered, in good standing at the registry with no notice of striking off, and free of insolvency proceedings or a petition to wind it up. Its constitution must also allow it to borrow, guarantee or give security as the deal requires.
<!-- build:end -->

## Is this the company that signs?

The first step sounds trivial and is not always so. The party that will sign has to be found on a register, under its own name and number, as a legal person: a company in the country where it is incorporated or, for a public body, in the law or decree that set it up. Groups often hold several companies with similar names, and a certificate, a set of accounts and a draft agreement can each refer to a different one. Matching the name and the registration number to the party named in the documents is what settles it. A company set up for the deal has no history to fall back on, which makes the match more important, not less.

Being registered is not the same as being in order. Most registries expect annual returns and fees, and a company that lets them lapse can receive notice that it will be struck off. A company struck off may cease to exist as a legal person, and what it signed can then be hard to hold it to. Standing can lapse between the diligence and the signing, so a fresh extract or certificate of good standing is usually among the documents delivered at signing, and a lapse not cured by then is made a condition precedent.

## Proceedings, and a petition

A party in insolvency proceedings, administration, receivership or a restructuring under the court's protection is no longer free to take on new debt or give security as it chooses. A petition to wind it up is less visible and almost as serious. In many legal systems a winding-up, once ordered, dates back to the petition, so payments made and security given while it was pending can be undone. A petition brought by a single creditor and disputed by the company is still a petition. Searches of the company registry, the insolvency or court register and the press find it, and a search that finds nothing holds only for where and when it was made. Whether a particular court process counts as insolvency proceedings is often a question for counsel. A petition seldom comes alone: it usually follows debts that were not paid, and other claims in court tend to stand behind it.

## The power to do what it signs

A company can do what its constitution and the law allow. Company law in many jurisdictions gives companies broad capacity, but articles can still limit a company's objects, and a power to borrow does not always include a power to guarantee someone else's debt or to give security for it. Take a group company asked to guarantee the loan of a sister company. Its articles allow it to borrow for its own trading and say nothing of guarantees. Until the articles are amended, or counsel confirms that the power exists, the guarantee may be challenged at the moment it is called. The current articles, with every amendment, are the document to read, and counsel's opinion on capacity is where the reading is confirmed.

Whether the company has the power is one question. Whether its directors and shareholders have used that power to approve this deal is another, and comes next.

## How the framework examines it

The condition has to hold for each borrower and each guarantor that is a company or a public body. All four checks are tests, and any one of them can contradict the condition on its own. There is no risk signal and no mitigation check. Existence and insolvency are asked first, at screening, and the search for proceedings does not wait until the party has been found on a register. Good standing is asked once the party has been found there. A pending petition counts against the condition. Whether a court process counts as insolvency, and whether the articles give the power, are readings that counsel makes where they are not plain.

<!-- build:begin glance -->
- **Condition:** The party exists in law, is in good standing, is not in insolvency proceedings, and has the power to take on what it signs in this deal.
- **Assessment area:** The facility. **Asked of:** borrower, guarantor. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_LIFECYCLE_001 is `distressed`. A business in distress is the one most likely to face a creditor's petition or to have let its filings lapse.
  - OBS_BORROWER_001 is `spv`. A company set up for the deal has no record to show that it exists and is kept in order.
- **Looked at again when a new source arrives:**
  - Registry extract. A new extract shows the party's standing at a new date.
  - Memorandum and articles. Amended articles can widen or narrow what the party may do.
  - Legal opinion. Counsel's opinion can confirm the party's existence and powers, or qualify them.
  - Conditions precedent checklist. The documents delivered at signing, usually with a fresh extract, and the certificates delivered before a drawing show the party's standing at the date the lender relies on it.
- **Leads to:**
  - [Litigation and disputes](CAS_LITIGATION_001.md), when OBS_LEGAL_006 is yes. A petition is a claim in court, and it is seldom the only one.
  - [Existing debt](CAS_DEBT_001.md), when OBS_LEGAL_006 is yes. Proceedings follow from debts that were not paid.
  - [Conditions and follow-up](CAS_CONDITIONS_001.md), when OBS_LEGAL_002 is no. A lapse that is not cured by approval has to become a condition precedent.
- **Checks:** 4 tests. Conditional: 1 of 4.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_LEGAL_001 | test | yes/no |  | Is the party incorporated and registered as a legal person? |
| OBS_LEGAL_006 | test | yes/no |  | Is the party in insolvency proceedings, administration, receivership or a court-supervised restructuring, or ... |
| OBS_LEGAL_002 | test | yes/no | OBS_LEGAL_001 is yes | Does the company registry show the party in good standing: annual returns filed, fees paid, and no notice of ... |
| OBS_LEGAL_003 | test | yes/no |  | Do the party's constitutional documents give it the power to do its part in this deal (to borrow, to ... |
<!-- build:end -->

A pending petition or proceedings lead to [Litigation and disputes](CAS_LITIGATION_001.md), for the other claims in court, and to [Existing debt](CAS_DEBT_001.md), for the debts that were not paid. A lapse in standing that approval does not cure becomes a condition precedent under [Conditions and follow-up](CAS_CONDITIONS_001.md). Limits on what the directors may approve, and the approvals themselves, are asked under [Authorisation](CAS_AUTHORIZATION_001.md).

## Limits and open questions

- **One party, one date.** Each answer speaks of one party at the date of the extract or the search. Standing can change before signing and before each drawing, and the topic is looked at again on the documents delivered then.
- **A search holds within its bounds.** A finding of no proceedings counts only for the registers searched, and the record keeps what was searched, where and when.
- **The articles, not the law.** The power is read from the constitution. Limits that the law places on what a particular kind of party may do are not tested here.
- **A person, and a public body.** A guarantor who is a person is not asked this topic, and no topic asks directly whether a person is bankrupt. A public body does not fit every check.
- **A disputed petition.** That a pending petition counts against the condition, even one that the party disputes, awaits confirmation.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic is asked of each borrower and guarantor. OBS_LEGAL_001 and OBS_LEGAL_006 are due at screening, and the note of OBS_LEGAL_006 says it does not hang on OBS_LEGAL_001; OBS_LEGAL_002 waits for a yes to OBS_LEGAL_001. OBS_LEGAL_006 stays a [test](../reference/test.md): its single yes joins proceedings and a pending petition, and no test in the framework could show that a pending petition leaves the condition true, so it cannot be a [risk signal](../reference/risk-signal.md). The notes of OBS_LEGAL_006 and OBS_LEGAL_003 say which answers are classifications that counsel makes. OBS_LEGAL_001 holds only if the name and number are those of the party that signs: a similar name is not the same company ([inferences that must not be drawn](../reference/limits-of-inference.md); paper, Annex A.3). The topic is reopened on a new registry extract, amended articles, counsel's opinion, and the conditions precedent checklist delivered at signing and before a drawing.

**History.** A person, once asked whether it is incorporated, is now a kind of entity of its own and is not asked this topic (`bankability/CHANGES.md`, version 4.1.0). Two earlier checks were dropped, one because nothing used its answer and one because it repeated a neighbour (`bankability/CHANGES.md`, version 4.0.1). Version 5.0.0 gave the topic its statement type and basis, gave three tests what not knowing means, said in the notes why a pending petition counts against the condition and who makes the classifications, removed from OBS_LEGAL_001 a sentence on natural persons, and added the review rule on the documents delivered at signing and before a drawing (`bankability/CHANGES.md`, version 5.0.0).

**Open points.**

- A guarantor who is a person is not tested here, and no topic asked of a person asks directly whether it is bankrupt. [CAS_LITIGATION_001](CAS_LITIGATION_001.md) searches the insolvency registers, but only for cases the party had not mentioned.
- A public body does not fit every check on legal standing (`bankability/CHANGES.md`, version 4.0.1, known gaps).
- Not built: splitting OBS_LEGAL_006 into a test on proceedings and a risk signal on a pending petition. The question cannot change its meaning, and a lender has no test that would show a pending petition leaves the condition true.
- Not built: dating the condition to signing and each drawing. Each answer carries its date, and the review rule reopens the topic on the documents delivered at signing and before a drawing.
- To confirm: that a pending petition should count against the condition, as the note of OBS_LEGAL_006 now says, including a creditor's petition that the party disputes.
- To confirm: that the conditions precedent checklist is the right document to reopen the topic at signing and before a drawing.

**Sources.** Methodology paper, section 5, section 6 ("What a test can establish"), Annex A.1 and Annex A.3. `bankability/CHANGES.md`, versions 4.0.1, 4.1.0 and 5.0.0.
