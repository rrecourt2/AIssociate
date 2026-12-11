---
title: Political exposure
about: CAS_PEP_001
---

# Political exposure

<!-- build:begin description -->
An owner, director or manager in prominent public office, past or present, or close to someone who is, calls for a closer look. The topic looks for such ties, declared or not, and asks whether the person's wealth has a known and lawful source. It matters most where the office can influence a licence, concession, public contract or subsidy the business holds, and the topic asks how that was awarded.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Condition:** Where a politically exposed person owns, controls or directs the party, the wealth behind that person's stake is explained and the business does not depend on that person's office.
- **Assessment area:** People and governance. **Asked of:** borrower, repayment_source, guarantor, sponsor, shareholder, controller. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_SECTOR_002 is `power`. The business lives on a licence and a tariff that the state grants.
  - OBS_SECTOR_002 is `infrastructure`. The business lives on a concession or a contract that the state grants.
- **Looked at again when a new source arrives:**
  - AML and sanctions screening. A new screening can show a person who has taken or left office.
  - Operational license. A new licence, permit or concession from the state can make the business depend on the person's office.
- **Looked at again when another check is answered:**
  - OBS_PEP_001 is yes. A political tie that is newly found has not been examined.
- **Leads to:**
  - [Source of the owners' funds](CAS_SOURCE_OF_FUNDS_001.md), when OBS_PEP_001 is yes. Where the person's money comes from is part of the closer look.
  - [Licences and regulation](CAS_REGULATORY_001.md), when OBS_PEP_005 is yes. A licence that came through a political tie can go when the tie goes.
- **Checks:** 2 questions, 5 tests, 1 mitigation check. Conditional: 6 of 8.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_PEP_001 | question | yes/no |  | Is the party, or any of its directors or senior managers, a politically exposed person: someone who holds or ... |
| OBS_PEP_002 | question | choice | OBS_PEP_001 is yes | What is the tie: does the person hold the office, or is the person a close relative or a close associate of ... |
| OBS_PEP_006 | test | yes/no |  | Did a screening against a database of politically exposed persons, or a search of public sources, find a ... |
| OBS_PEP_005 | test | yes/no | OBS_PEP_001 is yes | Does the business that the lender finances hold a licence, a concession, a public contract, a subsidy or a ... |
| OBS_PEP_003 | test | yes/no | OBS_PEP_001 is yes | Has the lender examined the person more closely and put the result on file: where the person's wealth comes ... |
| OBS_PEP_008 | test | yes/no | OBS_PEP_001 is yes | Does the lender's closer look show where the person's wealth comes from: sources that are known, lawful and ... |
| OBS_PEP_004 | test | yes/no | OBS_PEP_001 is yes | While the loan is outstanding, does the lender look again at least once a year at the person's office and at ... |
| OBS_PEP_007 | mitigation check | yes/no | OBS_PEP_005 goes against its assumption | Was that licence, contract, subsidy or loan won in an open procedure (a public tender, or a published rule ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** OBS_PEP_006 hangs on nothing and checks a no to OBS_PEP_001 against a screening of the party, its directors and its senior managers. A yes to OBS_PEP_001 leads to [CAS_SOURCE_OF_FUNDS_001](CAS_SOURCE_OF_FUNDS_001.md) and opens OBS_PEP_002 (the tie), OBS_PEP_005 (something the office can grant or influence), OBS_PEP_003 (whether the lender has made its closer look and its senior management has approved), OBS_PEP_008 (whether that look explains the wealth behind the person's stake) and OBS_PEP_004 (a review each year, due at monitoring). Once OBS_PEP_005 has gone against its assumption, the mitigation check OBS_PEP_007 asks whether the award was open and its record seen. A new licence, permit or concession, or a newly found tie, is a reason to review the topic.

**In the paper's terms.** A [necessary condition](../reference/testable-statement.md), observed, made only where such a person is found. At stake are repayment and the lender's own duties on such persons. OBS_PEP_001 and OBS_PEP_002 are [discovery](../reference/discovery.md). OBS_PEP_008 is the [test](../reference/test.md) of the first half, the wealth; whether the wealth is explained is a judgment of the lender's compliance function. OBS_PEP_005 is the test of the second half. OBS_PEP_003 stays a test: wealth the lender has not examined is not explained, though a no that rests only on a missing approval is a gap in the lender's own [requirement](../reference/requirement.md), and its note says to record it so. OBS_PEP_006 and OBS_PEP_004 were read here as [risk signals](../reference/risk-signal.md); both stay tests. An undeclared tie bears on both halves and on the party's word, and no one test settles it. A missing yearly review has no test that could show it harmless. OBS_PEP_007 is a [mitigation check](../reference/mitigation-measure.md): its record gives no sign that the award came through the tie, and it leaves the answer to OBS_PEP_005 as it is.

**What its tests can and cannot establish.** The set is the party, its directors and its senior managers, each screened (OBS_PEP_006); one undeclared tie, confirmed to be the same person, is enough. A yes to OBS_PEP_003 says that a file exists; OBS_PEP_008 says what it found, within the records the lender could compare. An open award (OBS_PEP_007) does not prove that the tie played no part, and does not show who decides the renewal.

**History.** The statement was rewritten to say what a lender relies on (CHANGES.md, version 4.0.1). A person has been asked this topic since version 4.1.0 (CHANGES.md, version 4.1.0). The rebuild gave the topic its statement type and basis, added OBS_PEP_008 on what the closer look found, a reason for review on a new licence, and what not knowing means to each test (CHANGES.md, version 5.0.0).

**Open points.**

- Not built: moving the approval of senior management out of OBS_PEP_003 into a requirement of the lender. A check keeps its meaning; OBS_PEP_008 now tests the wealth, and the owner decides whether OBS_PEP_003 should stop giving the topic an adverse finding.
- Not built: replacing OBS_PEP_004 by a reason for review. A check is not removed; a reason for review on a new licence, permit or concession was added beside it.
- The statement joins two statements, the person's wealth and the business's independence from the office. Whether to split it is decided for the whole framework.
- The statement names owners and controllers, but OBS_PEP_001 asks about the party, its directors and its senior managers: an owner is examined on its own entity (note of OBS_PEP_001).
- To confirm by someone who does credit work:
  - OBS_PEP_008, the new test: the records it compares, and that a person with no stake answers yes.
  - The new reason for review on a new licence, permit or concession: it reopens the topic for every party, with or without a political tie.
  - Whether an open award under OBS_PEP_007 is enough, since it does not show who decides the renewal (note of OBS_PEP_005).
  - That OBS_PEP_006 and OBS_PEP_004, read here as risk signals, rightly stay tests.

**Sources.**

- Paper, sections 5 and 6, Annex A.1 and Annex A.4.
- CHANGES.md, versions 4.0.1, 4.1.0 and 5.0.0.
