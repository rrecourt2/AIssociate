---
title: Integrity record
about: CAS_KYC_AML_001
---

# Integrity record

## What it is

The lender relies on the party and the people who run it having no record of financial crime, and on the party having rules against bribery. A penalty, a conviction or an allegation of fraud, bribery or money laundering would show it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** Nothing in the record of the party or of the people who own and run it points to fraud, corruption or money laundering, and the party has its own rules against bribery.
- **Pillar:** People and governance. **Asked of:** borrower, repayment_source, guarantor, sponsor, shareholder, controller. **Ideally by:** Due diligence.
- **Checks:** 7 tests, 1 mitigant. With a condition of their own: 3 of 8.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_KYC_003 | test | yes/no |  | In the last ten years, has a court or an authority fined or penalised the party, or debarred it from public ... |
| OBS_KYC_008 | test | yes/no |  | Has any director or senior manager of the party, or the party itself where it is a person, been convicted of ... |
| OBS_KYC_006 | test | yes/no |  | Has the lender searched the press, the court records and the development banks' lists of debarred firms and ... |
| OBS_KYC_007 | test | yes/no |  | Did the search find an allegation of fraud, corruption, money laundering or another financial crime against ... |
| OBS_KYC_009 | test | yes/no |  | Does the party have a written code of conduct or policy against bribery, approved by its board or its owners, ... |
| OBS_KYC_004 | test | yes/no | OBS_SECTOR_001 is `financial_institution`; or OBS_SECTOR_003 is yes | Does the party have a written policy against money laundering, approved by its board or its owners, that says ... |
| OBS_KYC_002 | test | yes/no | OBS_SECTOR_001 is `financial_institution`; or OBS_SECTOR_003 is yes | Does the party check who its customers, agents and other main counterparties are before it deals with them, ... |
| OBS_KYC_005 | mitigant | choice | OBS_KYC_003 or OBS_KYC_008 or OBS_KYC_007 goes against its assumption | How far has the matter been dealt with: closed by the authority or by an independent inquiry, those ... |
<!-- build:end -->

## What we know

**How it is tested today.** Five tests wait for no other answer: OBS_KYC_003 (a penalty or debarment), OBS_KYC_008 (a director or senior manager convicted, charged or investigated), OBS_KYC_006 (the lender's search), OBS_KYC_007 (an allegation the search found) and OBS_KYC_009 (rules against bribery). OBS_KYC_009, OBS_KYC_004 and OBS_KYC_002 are asked only of a borrower or a repayment source, the last two only where OBS_SECTOR_001 is `financial_institution` or OBS_SECTOR_003 is yes. Once OBS_KYC_003, OBS_KYC_008 or OBS_KYC_007 has gone against its assumption, the mitigant OBS_KYC_005 is asked, and anything short of `full_remediation` fails it.

**In the paper's terms.** Our reading: a necessary condition, observed. At stake are the lender's own obligations against financial crime, and repayment. OBS_KYC_003, OBS_KYC_008 and OBS_KYC_007 are [claim tests](../concepts/claim-test.md) of the first half, and OBS_KYC_009 of the second. OBS_KYC_004 and OBS_KYC_002 are [risk signals](../concepts/risk-signal.md): the claim names no rules against money laundering. So is OBS_KYC_006: a no leaves the record unknown, not unclean. Today a no to any of these three marks the claim challenged. OBS_KYC_005 is a [mitigant](../concepts/mitigant.md) test of a remedy.

**What its tests can and cannot establish.** The set is the party, its directors and its senior managers, searched in each country and language where they are active. A clean answer counts only as far as the search could have found a matter (paper, section 6). A yes to OBS_KYC_009 shows three parts on paper, not that a report has ever reached anyone.

**History.** OBS_KYC_009 replaced a check that asked every company for a compliance officer, and the options of OBS_KYC_005 changed (CHANGES.md, version 4.0.1). A person has been asked this indicator since version 4.1.0 (CHANGES.md, version 4.1.0).

## Assumptions and open points

- Proposal: mark OBS_KYC_007 a risk signal, since "points to" makes an unruled allegation contradict the claim. It would need a test of this claim in `tested_by` (CHANGES.md, version 4.5.0), and none here settles an allegation.
- Proposal: record OBS_KYC_006 as the scope of the search behind OBS_KYC_003, OBS_KYC_007 and OBS_KYC_008, so that a no leaves them open.
- The claim names the owners, but an owner gets these checks on its own subject (note of OBS_KYC_008), so the claim at the party can stand while an owner's record is adverse.
- To confirm by someone who does credit work: the ten years in OBS_KYC_003, and a settlement without admission counting.

## Sources

- Paper, sections 5 and 6.
- CHANGES.md, versions 4.0.1, 4.1.0 and 4.5.0.
