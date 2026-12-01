---
title: Security package
about: CAS_SECURITY_PACKAGE_001
---

# Security package

## What it is


## At a glance

<!-- build:begin glance -->
- **Claim:** If the first way out fails, a forced sale of the security would repay what the lender is then owed under the facility.
- **Pillar:** The facility. **Asked of:** facility. **Ideally by:** Due diligence.
- **Checks:** 2 questions, 4 tests, 1 mitigant. With a condition of their own: 5 of 7.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_SECPKG_001 | question | choice |  | What is offered as security for the facility? |
| OBS_FACILITY_EXPOSURE_001 | question | number |  | What is the most the lender can be owed under the facility: the full amount committed, plus interest that is ... |
| OBS_SECPKG_004 | test | yes/no | OBS_SECPKG_001 is `real_estate`; or OBS_SECPKG_001 is `equipment`; or OBS_SECPKG_001 is `receivables`; or OBS_SECPKG_001 is `inventory`; or OBS_SECPKG_001 is `shares`; or OBS_SECPKG_001 is `cash_deposits`; or OBS_SECPKG_001 is `contract_rights` | Can the payments due under the main contracts, or from the main customers, be assigned to the lender and paid ... |
| OBS_SECPKG_007 | test | yes/no | OBS_SECPKG_001 is `real_estate`; or OBS_SECPKG_001 is `equipment`; or OBS_SECPKG_001 is `receivables`; or OBS_SECPKG_001 is `inventory`; or OBS_SECPKG_001 is `shares`; or OBS_SECPKG_001 is `cash_deposits`; or OBS_SECPKG_001 is `contract_rights` | Is any of the security shared with other creditors, or does the lender rank behind another creditor on any of ... |
| OBS_SECPKG_008 | test | yes/no | OBS_SECPKG_001 is `real_estate`; or OBS_SECPKG_001 is `equipment`; or OBS_SECPKG_001 is `receivables`; or OBS_SECPKG_001 is `inventory`; or OBS_SECPKG_001 is `shares`; or OBS_SECPKG_001 is `cash_deposits`; or OBS_SECPKG_001 is `contract_rights` | Does the security cover the assets the business cannot run without (the plant, the site, the main contracts, ... |
| OBS_SECPKG_006 | test | number | OBS_SECPKG_001 is `real_estate`; or OBS_SECPKG_001 is `equipment`; or OBS_SECPKG_001 is `receivables`; or OBS_SECPKG_001 is `inventory`; or OBS_SECPKG_001 is `shares`; or OBS_SECPKG_001 is `cash_deposits`; or OBS_SECPKG_001 is `contract_rights` | What would the security fetch in a forced sale, as a percentage of the most the lender can be owed under the ... |
| OBS_SECPKG_MIT_001 | mitigant | yes/no | OBS_SECPKG_006 goes against its assumption | Does a guarantee, or another promise to pay by someone other than the borrower (a standby letter of credit, ... |
<!-- build:end -->

## What we know


## Assumptions and open points


## Sources

