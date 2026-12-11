---
title: Integrity record
about: CAS_KYC_AML_001
---

# Integrity record

<!-- build:begin description -->
The record of a business and of the people who run it follows them into every financing. The topic looks for fines, debarments, convictions and open charges for fraud, bribery, money laundering or other financial crime, and for allegations in the press or the courts not yet ruled on. It also asks whether the business has written rules against bribery and money laundering and knows whom it deals with.
<!-- build:end -->

## What the record can hold

An integrity matter reaches a financing in several ways. A fine or a conviction for bribery, fraud or money laundering brings the institution's own obligations against financial crime into play. A debarment from public contracts, or from the financing of development banks, which often recognise each other's debarments, can cut off revenue the business depends on. And a business that won its contracts by paying for them may lose them when that stops. The record that matters covers the company and the people who direct and manage it, over a period of about ten years, longer where an older matter is still talked about. A settlement without admission is still part of it.

Two sources feed the record, and they are worth keeping apart. The first is what the business discloses or its documents show: a regulator's letter, a note on penalties in the audited accounts, an answer to a direct question. A party that declares a matter is believed. The second is what only the institution's own search can establish: its screening, the press, court records and the debarment lists, searched for the company, its directors and senior managers in each country and language in which they are active. A search in English of a business that works in Portuguese has not been done. A clean result counts only as far as the search reached, and a match on a name is confirmed against date of birth, nationality and address before anything is recorded.

## Weighing what is found

Allegations that no court or authority has ruled on are the hardest part. A press report, a civil claim or a whistleblower's account is recorded with who made it, when and what became of it. One report from a source with a known grudge weighs less than several that do not depend on each other, but it is still recorded.

What follows a finding is a question of how far the matter has been dealt with. Three things are looked for: the matter closed by the authority or by an independent inquiry, those responsible gone, and the weakness that allowed it put right. For an allegation, an independent inquiry that found no basis for it closes the matter. Anything less leaves the financing exposed to the same people or the same gap. A business that has been through this properly can come out of it with controls that have been tested in practice.

## The business's own rules

Every business can be asked for written rules against bribery: a code or policy approved by its board or owners, a named person who answers for it, and a way for staff to report a breach without going through their own manager. In a small company the person can be an owner with other duties, and the route can be a named director or an outside address. What counts is that a report can reach someone other than the manager it concerns. Rules on paper do not show that a report has ever been made.

A bank, an insurer, a leasing or microfinance company or a fund manager handles other people's money, and its controls against money laundering are part of its licence. Of such a business more is asked: a written policy on identifying customers and handling suspicious payments, and evidence that it checks whom it deals with. Asking to see the file of one recent counterparty tells more than the policy does.

## How the framework examines it

The condition has to hold in full: nothing in the record points to financial crime, and the business has its own rules against bribery. Seven of the eight checks are tests, and any one can contradict the condition on its own: a penalty or debarment, a person convicted, charged or investigated, a search not made, an unruled allegation, and missing rules against bribery. Two further tests, on rules against money laundering and on knowing counterparties, are asked only of a supervised financial institution. A mitigation check on how far a matter has been dealt with is asked after a penalty, a person or an allegation has gone against the condition. Whether a clean answer holds depends on the reach of the search.

<!-- build:begin glance -->
- **Condition:** Nothing in the record of the party or of the people who direct and manage it points to fraud, corruption or money laundering, and the party has its own rules against bribery.
- **Assessment area:** People and governance. **Asked of:** borrower, repayment_source, guarantor, sponsor, shareholder, controller. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_SECTOR_001 is `financial_institution`. A financial institution handles other people's money: its controls against money laundering are part of its licence.
  - OBS_INVESTOR_ROLE_001 is `common_equity`. A shareholder is tied to the party's name for longer and more closely than a lender.
- **Looked at again when a new source arrives:**
  - Adverse media screen. A new search can find a report or a case that was not there before.
  - Regulatory document. A letter or an order from an authority can open or close a matter.
- **Checks:** 7 tests, 1 mitigation check. Conditional: 3 of 8.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_KYC_003 | test | yes/no |  | In the last ten years, has a court or an authority fined or penalised the party, or debarred it from public ... |
| OBS_KYC_008 | test | yes/no |  | Has any director or senior manager of the party, or the party itself where it is a person, been convicted of ... |
| OBS_KYC_006 | test | yes/no |  | Has the lender searched the press, the court records and the development banks' lists of debarred firms and ... |
| OBS_KYC_007 | test | yes/no |  | Did the search find an allegation of fraud, corruption, money laundering or another financial crime against ... |
| OBS_KYC_009 | test | yes/no |  | Does the party have a written code of conduct or policy against bribery, approved by its board or its owners, ... |
| OBS_KYC_004 | test | yes/no | OBS_SECTOR_001 is `financial_institution`; or OBS_SECTOR_003 is yes | Does the party have a written policy against money laundering, approved by its board or its owners, that says ... |
| OBS_KYC_002 | test | yes/no | OBS_SECTOR_001 is `financial_institution`; or OBS_SECTOR_003 is yes | Does the party check who its customers, agents and other main counterparties are before it deals with them, ... |
| OBS_KYC_005 | mitigation check | choice | OBS_KYC_003 or OBS_KYC_008 or OBS_KYC_007 goes against its assumption | How far has the matter been dealt with: closed by the authority or by an independent inquiry, those ... |
<!-- build:end -->

Whether anyone in the structure is on a sanctions list, and whether the business deals with listed persons or embargoed countries, is examined under [Sanctions](CAS_SANCTIONS_001.md). Ties to public office are examined under [Political exposure](CAS_PEP_001.md), and whether the money the owners put in is lawful under [Source of the owners' funds](CAS_SOURCE_OF_FUNDS_001.md). Each owner and controller found under [Owners and control](CAS_BENEFICIAL_OWNERSHIP_001.md) is asked this topic as a party of its own.

## Limits and open questions

- **Only as far as the search reached.** A clean record means that the searches made, in the countries and languages recorded, found nothing. It is the institution's own screening that sets that reach, not the analyst's reading of the documents.
- **Unruled allegations.** An allegation counts against the condition while it stands, though no test here can settle whether it is true. Only an authority's decision or an independent inquiry closes it.
- **Ten years** is a guide, and a settlement without admission counts. Both await confirmation by practitioners.
- **Rules on paper.** Written rules against bribery show the three parts on paper, not that a report has ever reached anyone. For an owner, a guarantor or a sponsor the rules are not asked.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** Five tests wait for no other answer: OBS_KYC_003, OBS_KYC_008, OBS_KYC_006, OBS_KYC_007 and OBS_KYC_009. OBS_KYC_009, OBS_KYC_004 and OBS_KYC_002 are asked only of a borrower or a repayment source, the last two only where OBS_SECTOR_001 is `financial_institution` or OBS_SECTOR_003 is yes. After OBS_KYC_003, OBS_KYC_008 or OBS_KYC_007 has gone against the condition, OBS_KYC_005 is asked, and anything short of `full_remediation` fails it; once it holds, the test that opened it is answered again on a new date and the earlier answer kept. OBS_KYC_007 stays a [test](../reference/test.md): an allegation is something in the record that points to financial crime, so a yes contradicts the condition as worded. OBS_KYC_004, OBS_KYC_002 and OBS_KYC_006 were read as [risk signals](../reference/risk-signal.md) and stay tests: no test a lender can answer shows that a party without those rules is not used to launder money, and the only answer to a missing search is the search itself, which is this check answered again. The set is the party, its directors and its senior managers (paper, section 6).

**History.** OBS_KYC_009 replaced a check that asked every company for a compliance officer, and the options of OBS_KYC_005 changed (`bankability/CHANGES.md`, version 4.0.1). A person has been asked this topic since version 4.1.0. The rebuild gave the topic its statement type and basis, named the people who direct and manage the party in place of its owners, gave each test what not knowing means and said in OBS_KYC_005 what follows a remedy (version 5.0.0).

**Open points.**

- Proposal not built: mark OBS_KYC_007 a risk signal. "Points to" makes an unruled allegation contradict the condition, and no test here settles an allegation; OBS_KYC_005 answers it as a mitigation check.
- Proposal not built: record OBS_KYC_006 as the scope of the search behind OBS_KYC_003, OBS_KYC_007 and OBS_KYC_008, so that a no leaves them open. That is a choice about coverage for the owner; until then it stays a test, and the note of OBS_KYC_007 ties a clean answer to the reach of the search.
- The condition joins two statements: a clean record, and rules against bribery. OBS_KYC_009 is asked only of a borrower or a repayment source, so for a guarantor, a sponsor, a shareholder, a controller or a person the second half is not tested.
- OBS_KYC_004 and OBS_KYC_002 test rules against money laundering that the condition does not name. They may belong with a topic that names them for a financial institution.
- To confirm by someone who does credit work: the ten years in OBS_KYC_003, and a settlement without admission counting; that OBS_KYC_006, OBS_KYC_004 and OBS_KYC_002 should give the topic an adverse finding when they go the wrong way, rather than act as risk signals; and that the condition may leave out the owners, since each owner and controller is asked this topic as an entity of its own.

**Sources.** Methodology paper, sections 5 and 6. `bankability/CHANGES.md`, versions 4.0.1, 4.1.0, 4.5.0 and 5.0.0.
