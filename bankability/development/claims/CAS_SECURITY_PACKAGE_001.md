---
title: Security package
about: CAS_SECURITY_PACKAGE_001
---

# Security package

## What it is

The lender relies on the security, sold under pressure, bringing in enough to repay all it can be owed under the loan under review if the borrower's own cash flow fails. A forced-sale value below the most the lender can be owed would show this wrong.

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

**How it is tested today.** OBS_SECPKG_001 calls for a `secures` link for each kind offered, each asset examined under [CAS_SECURITY_ASSET_001](../claims/CAS_SECURITY_ASSET_001.md). The four tests wait until it names a kind. OBS_FACILITY_EXPOSURE_001 gives the peak the lender can be owed. The claim turns on OBS_SECPKG_006: the forced-sale values of the assets (OBS_SECASSET_004), the lender's share only, divided by that peak. Below 100 percent goes against the claim, and OBS_SECPKG_MIT_001 then asks whether a guarantee covers the shortfall within its cap. A yes to it leads to [CAS_GUARANTEE_001](../claims/CAS_GUARANTEE_001.md), and a yes to OBS_SECPKG_007 to [CAS_OTHER_LENDERS_001](../claims/CAS_OTHER_LENDERS_001.md). With "none", every test is not relevant and no claim is made here: an unsecured loan goes against OBS_COLLATERAL_001 in [CAS_REPAYMENT_THESIS_001](../claims/CAS_REPAYMENT_THESIS_001.md).

**In the paper's terms.** Our reading: a [robustness claim](../concepts/claim.md), on the lender's repayment if the first way out fails. The basis is both: OBS_SECPKG_006 is modelled, a sum of estimates under an assumed discount and time of sale, and the others are observed. OBS_SECPKG_001 and OBS_FACILITY_EXPOSURE_001 are [discovery](../concepts/discovery.md), and OBS_SECPKG_006 is the [claim test](../concepts/claim-test.md). OBS_SECPKG_MIT_001 is a [mitigant](../concepts/mitigant.md) test: it transfers the shortfall to a guarantor (paper, section 4). OBS_SECPKG_004, OBS_SECPKG_007 and OBS_SECPKG_008 are [risk signals](../concepts/risk-signal.md): with any of them adverse, a forced sale could still repay what is owed. Today an adverse answer to each marks the claim challenged.

**What its tests can and cannot establish.** OBS_SECPKG_006 is complete only when each asset has a forced-sale value and the list reconciles to the security agreement (paper, Annex A.1, rule 2). A shared asset counted in full overstates the cover. The values are not tested under the shock that breaks the first way out, and no [driver](../concepts/driver.md) links the two (paper, section 4).

**History.** OBS_SECPKG_006 replaced a check that measured the security against "the risk profile" (CHANGES.md, version 4.0.1). OBS_SECPKG_004 and OBS_SECPKG_006 wait until something is offered as security (CHANGES.md, version 4.2.0). Since 4.2.1 the note of OBS_SECPKG_001 keeps "none" for a loan that is to be unsecured, and leaves the question open while the security is not settled.

## Assumptions and open points

- The note of OBS_SECPKG_006 says the answer is zero where nothing is offered, but with "none" its condition makes it not relevant. Proposal: drop that sentence.
- Proposal: mark OBS_SECPKG_007 and OBS_SECPKG_008 as signals with OBS_SECPKG_006 in `tested_by`.
- To confirm: the reference point of 100 percent, which the `why` of OBS_SECPKG_006 says many lenders set higher.

## Sources

- Paper, section 4, Annex A.1.
- CHANGES.md, versions 4.0.1, 4.2.0 and 4.2.1.
