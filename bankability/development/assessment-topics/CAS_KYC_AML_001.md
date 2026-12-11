---
title: Integrity record
about: CAS_KYC_AML_001
---

# Integrity record

<!-- build:begin description -->
The record of a business and of the people who run it follows them into every financing. The topic looks for fines, debarments, convictions and open charges for fraud, bribery, money laundering or other financial crime, and for allegations in the press or the courts not yet ruled on. It also asks whether the business has written rules against bribery and money laundering and knows whom it deals with.
<!-- build:end -->

## How the framework examines it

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

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** Five tests wait for no other answer: OBS_KYC_003 (a penalty or debarment), OBS_KYC_008 (a director or senior manager convicted, charged or investigated), OBS_KYC_006 (the lender's search), OBS_KYC_007 (an allegation the search found) and OBS_KYC_009 (rules against bribery). OBS_KYC_009, OBS_KYC_004 and OBS_KYC_002 are asked only of a borrower or a repayment source, the last two only where OBS_SECTOR_001 is `financial_institution` or OBS_SECTOR_003 is yes. Once OBS_KYC_003, OBS_KYC_008 or OBS_KYC_007 has gone against its assumption, the mitigation check OBS_KYC_005 is asked, and anything short of `full_remediation` fails it. Each test says in `if_unknown` what not knowing means for the topic.

**In the paper's terms.** The framework holds it as a necessary condition, observed. At stake are the lender's own obligations against financial crime, and repayment. OBS_KYC_003, OBS_KYC_008 and OBS_KYC_007 are [tests](../reference/test.md) of the first half, and OBS_KYC_009 of the second. OBS_KYC_007 stays a test: an allegation is something in the record that points to financial crime, so a yes contradicts the statement as worded. OBS_KYC_004, OBS_KYC_002 and OBS_KYC_006 were read here as [risk signals](../reference/risk-signal.md), and stay tests. A missing policy against money laundering, or a counterparty file that cannot be shown, leaves the statement as worded possibly true, but no test that a lender can answer shows that a party without those rules is not used to launder money. A missing search leaves the record unknown rather than unclean, but no other test can settle it: the only answer is the search, which is this check answered again. So each is a finding against the statement for the lender. OBS_KYC_005 is a [mitigation check](../reference/mitigation-measure.md) on a remedy: once it holds, the test that opened it is answered again on a new date and the earlier answer kept.

**What its tests can and cannot establish.** The set is the party, its directors and its senior managers, searched in each country and language where they are active. A clean answer counts only as far as the search could have found a matter (paper, section 6). A yes to OBS_KYC_009 shows three parts on paper, not that a report has ever reached anyone.

**History.** OBS_KYC_009 replaced a check that asked every company for a compliance officer, and the options of OBS_KYC_005 changed (CHANGES.md, version 4.0.1). A person has been asked this topic since version 4.1.0 (CHANGES.md, version 4.1.0). The rebuild gave the topic its statement type and basis, named the people who direct and manage the party in place of its owners, gave an `if_unknown` to each test that had none and said in OBS_KYC_005 what follows a remedy (CHANGES.md, version 5.0.0).

**Open points.**

- Proposal not built: mark OBS_KYC_007 a risk signal. "Points to" makes an unruled allegation contradict the statement, and no test here settles an allegation; OBS_KYC_005 answers it as a mitigation check.
- Proposal not built: record OBS_KYC_006 as the scope of the search behind OBS_KYC_003, OBS_KYC_007 and OBS_KYC_008, so that a no leaves them open. That is a choice about coverage for the owner; until then it stays a test, and the note of OBS_KYC_007 ties a clean answer to the reach of the search.
- The statement joins two statements: a clean record, and rules against bribery. OBS_KYC_009 is asked only of a borrower or a repayment source, so for a guarantor, a sponsor, a shareholder, a controller or a person the second half is not tested.
- OBS_KYC_004 and OBS_KYC_002 test rules against money laundering that the statement does not name. They may belong with a topic that names them for a financial institution.
- To confirm by someone who does credit work: the ten years in OBS_KYC_003, and a settlement without admission counting; that OBS_KYC_006, OBS_KYC_004 and OBS_KYC_002 should give the topic an adverse finding when they go the wrong way, rather than act as risk signals; and that the statement may leave out the owners, since each owner and controller is asked this topic as an entity of its own.

**Sources.**

- Paper, sections 5 and 6.
- CHANGES.md, versions 4.0.1, 4.1.0, 4.5.0 and 5.0.0.
