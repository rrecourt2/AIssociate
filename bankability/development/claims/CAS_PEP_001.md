---
title: Political exposure
about: CAS_PEP_001
---

# Political exposure

## What it is

The lender relies on any politically exposed person behind the party having wealth that can be explained, and on the business not living on what that person's office can give or take away. A licence or a contract that the office controls would show it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** Where a politically exposed person owns, controls or directs the party, the wealth behind that person's stake is explained and the business does not depend on that person's office.
- **Pillar:** People and governance. **Asked of:** borrower, repayment_source, guarantor, sponsor, shareholder, controller. **Ideally by:** Due diligence.
- **Checks:** 2 questions, 4 tests, 1 mitigant. With a condition of their own: 5 of 7.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_PEP_001 | question | yes/no |  | Is the party, or any of its directors or senior managers, a politically exposed person: someone who holds or ... |
| OBS_PEP_002 | question | choice | OBS_PEP_001 is yes | What is the tie: does the person hold the office, or is the person a close relative or a close associate of ... |
| OBS_PEP_006 | test | yes/no |  | Did a screening against a database of politically exposed persons, or a search of public sources, find a ... |
| OBS_PEP_005 | test | yes/no | OBS_PEP_001 is yes | Does the business that the lender finances hold a licence, a concession, a public contract, a subsidy or a ... |
| OBS_PEP_003 | test | yes/no | OBS_PEP_001 is yes | Has the lender examined the person more closely and put the result on file: where the person's wealth comes ... |
| OBS_PEP_004 | test | yes/no | OBS_PEP_001 is yes | While the loan is outstanding, does the lender look again at least once a year at the person's office and at ... |
| OBS_PEP_007 | mitigant | yes/no | OBS_PEP_005 goes against its assumption | Was that licence, contract, subsidy or loan won in an open procedure (a public tender, or a published rule ... |
<!-- build:end -->

## What we know

**How it is tested today.** OBS_PEP_006 hangs on nothing and checks a no to OBS_PEP_001 against a screening. A yes to OBS_PEP_001 leads to [CAS_SOURCE_OF_FUNDS_001](CAS_SOURCE_OF_FUNDS_001.md) and opens OBS_PEP_002 (the tie), OBS_PEP_005 (something the office can grant or influence), OBS_PEP_003 (the lender's closer look at the person's wealth) and OBS_PEP_004 (a look again each year, due at monitoring). Once OBS_PEP_005 has gone against its assumption, the mitigant OBS_PEP_007 asks whether the award was open and its record seen.

**In the paper's terms.** Our reading: a necessary condition, observed, made only where such a person is found. At stake are repayment and the lender's own duties on such persons. OBS_PEP_001 and OBS_PEP_002 are [discovery](../concepts/discovery.md). OBS_PEP_005 is the [claim test](../concepts/claim-test.md) of the second half. OBS_PEP_003 tests the first half, since wealth the lender has not examined is not explained, but its no can also mean only a missing approval by senior management, a [requirement](../concepts/requirement.md) of the lender. OBS_PEP_006 is a [risk signal](../concepts/risk-signal.md): an undeclared tie leaves the claim possibly true. OBS_PEP_004 asks whether the lender's monitoring exists, not whether anything changed, so we read it as a risk signal, not a [reassessment](../concepts/reassessment.md). Today an adverse answer to any of these four marks the claim challenged. OBS_PEP_007 is a [mitigant](../concepts/mitigant.md) test, closest to a remedy.

**What its tests can and cannot establish.** The set is the party, its directors and its senior managers, each screened (OBS_PEP_006). A yes to OBS_PEP_003 says that a file exists, not what it found.

**History.** The claim was rewritten to say what a lender relies on (CHANGES.md, version 4.0.1). A person has been asked this indicator since version 4.1.0 (CHANGES.md, version 4.1.0).

## Assumptions and open points

- Proposal: split OBS_PEP_003 into a test of where the person's wealth comes from and a requirement of the lender for its senior management's approval (paper, section 5).
- Proposal: make OBS_PEP_004 a reason to look again rather than a test, since it asks about the lender's own monitoring.
- The claim names owners and controllers, but OBS_PEP_001 asks about the party, its directors and its senior managers: an owner is examined on its own subject (note of OBS_PEP_001).
- To confirm by someone who does credit work: whether an open award under OBS_PEP_007 is enough, since it does not show who decides the renewal (note of OBS_PEP_005).

## Sources

- Paper, sections 5 and 6.
- CHANGES.md, versions 4.0.1 and 4.1.0.
