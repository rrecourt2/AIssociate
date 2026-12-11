---
title: Security package
about: CAS_SECURITY_PACKAGE_001
---

# Security package

<!-- build:begin description -->
Security is the second way out when cash flow fails. The topic sets what a forced sale would fetch against the most the lender can be owed, after creditors who share it or rank ahead. It asks whether the security covers the plant, site, contracts and revenue accounts, and whether contract payments can be assigned to an account the lender controls. Each asset is examined under Asset given as security.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Assumption:** If the primary source of repayment fails, a forced sale of the security would repay what the lender is then owed under the facility.
- **Assessment area:** The facility. **Asked of:** facility. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, modelled.
- **Matters more when:**
  - OBS_INVESTOR_ROLE_001 is `senior_secured`. The lender's place as a secured lender is worth only what the security would fetch.
  - OBS_CASHFLOW_BASIS_001 is `projected`. The primary source of repayment is a forecast, so more weight falls on the second.
  - OBS_LIFECYCLE_001 is `distressed`. The security may have to be used, and soon.
- **Looked at again when a new source arrives:**
  - Valuation report. A new valuation changes what a forced sale would repay.
  - Security agreement. A new draft can add or take out an asset, or change the rank.
  - Term sheet. A change in the amount or the security changes the cover.
- **Leads to:**
  - [Other lenders](CAS_OTHER_LENDERS_001.md), when OBS_SECPKG_007 is yes. Whoever shares the security or ranks ahead on it decides, with the lender or before it, when and how it is sold.
  - [The guarantee](CAS_GUARANTEE_001.md), when OBS_SECPKG_MIT_001 is yes. That part of the loan then rests on the guarantee, which is tested on its own relationship.
- **Checks:** 2 questions, 4 tests, 1 risk signal, 1 mitigation check. Conditional: 6 of 8.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_SECPKG_001 | question | choice |  | What is offered as security for the facility? |
| OBS_FACILITY_EXPOSURE_001 | question | number |  | What is the most the lender can be owed under the facility: the full amount committed, plus interest that is ... |
| OBS_SECPKG_004 | test | yes/no | OBS_SECPKG_001 is `real_estate`; or OBS_SECPKG_001 is `equipment`; or OBS_SECPKG_001 is `receivables`; or OBS_SECPKG_001 is `inventory`; or OBS_SECPKG_001 is `shares`; or OBS_SECPKG_001 is `cash_deposits`; or OBS_SECPKG_001 is `contract_rights` | Can the payments due under the main contracts, or from the main customers, be assigned to the lender and paid ... |
| OBS_SECPKG_007 | risk signal | yes/no | OBS_SECPKG_001 is `real_estate`; or OBS_SECPKG_001 is `equipment`; or OBS_SECPKG_001 is `receivables`; or OBS_SECPKG_001 is `inventory`; or OBS_SECPKG_001 is `shares`; or OBS_SECPKG_001 is `cash_deposits`; or OBS_SECPKG_001 is `contract_rights` | Is any of the security shared with other creditors, or does the lender rank behind another creditor on any of ... |
| OBS_SECPKG_008 | test | yes/no | OBS_SECPKG_001 is `real_estate`; or OBS_SECPKG_001 is `equipment`; or OBS_SECPKG_001 is `receivables`; or OBS_SECPKG_001 is `inventory`; or OBS_SECPKG_001 is `shares`; or OBS_SECPKG_001 is `cash_deposits`; or OBS_SECPKG_001 is `contract_rights` | Does the security cover the assets the business cannot run without (the plant, the site, the main contracts, ... |
| OBS_SECPKG_006 | test | number | OBS_SECPKG_001 is `real_estate`; or OBS_SECPKG_001 is `equipment`; or OBS_SECPKG_001 is `receivables`; or OBS_SECPKG_001 is `inventory`; or OBS_SECPKG_001 is `shares`; or OBS_SECPKG_001 is `cash_deposits`; or OBS_SECPKG_001 is `contract_rights` | What would the security fetch in a forced sale, as a percentage of the most the lender can be owed under the ... |
| OBS_SECPKG_009 | test | number | OBS_SECPKG_007 goes against its assumption | What would the lender's part of a forced sale of the security fetch, as a percentage of the most the lender ... |
| OBS_SECPKG_MIT_001 | mitigation check | yes/no | OBS_SECPKG_006 or OBS_SECPKG_009 goes against its assumption | Does a guarantee, or another promise to pay by someone other than the borrower (a standby letter of credit, ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** OBS_SECPKG_001 calls for a `secures` relationship for each kind offered, each asset examined under [CAS_SECURITY_ASSET_001](CAS_SECURITY_ASSET_001.md). The other checks on the security wait until it names a kind. OBS_FACILITY_EXPOSURE_001 gives the peak the lender can be owed. The statement turns on OBS_SECPKG_006: the forced-sale values of the assets (OBS_SECASSET_004), the lender's share only, less what ranks ahead of the package as a whole (OBS_SECLG_007, OBS_SECLG_008), divided by that peak, with the valuations, discounts and times of sale recorded. A yes to OBS_SECPKG_007 opens OBS_SECPKG_009, the same cover with every creditor that shares the security or ranks ahead on it taken at the most it can be owed, and leads to [CAS_OTHER_LENDERS_001](CAS_OTHER_LENDERS_001.md). Below 100 percent on OBS_SECPKG_006 or OBS_SECPKG_009 opens OBS_SECPKG_MIT_001, whether a guarantee covers the shortfall within its cap, taking the shortfall of OBS_SECPKG_009 where it was answered; a yes to it leads to [CAS_GUARANTEE_001](CAS_GUARANTEE_001.md). With "none", the checks on the security are not asked and the topic is not assessed here: an unsecured loan goes against OBS_COLLATERAL_001 in [CAS_REPAYMENT_THESIS_001](CAS_REPAYMENT_THESIS_001.md).

**In the paper's terms.** A [resilience assumption](../reference/testable-statement.md), modelled, on the lender's repayment if the primary source of repayment fails: a forced-sale value is an estimate under an assumed discount and time of sale (paper, section 5). OBS_SECPKG_006 and OBS_SECPKG_009 are modelled [tests](../reference/test.md); OBS_SECPKG_004 and OBS_SECPKG_008 are observed tests. OBS_SECPKG_001 and OBS_FACILITY_EXPOSURE_001 are [discovery](../reference/discovery.md). OBS_SECPKG_007 is a [risk signal](../reference/risk-signal.md) settled by OBS_SECPKG_009: security shared through an agent, or held behind a senior creditor, takes part of the proceeds but does not by itself leave the lender unpaid. OBS_SECPKG_004 and OBS_SECPKG_008 stay tests, though the page earlier read them as risk signals: the only test that could settle them, OBS_SECPKG_006, is asked anyway, and no test that opens on them could show that the lender can do without the revenue or the assets the business runs on. OBS_SECPKG_MIT_001 is a [mitigation check](../reference/mitigation-measure.md) that transfers the shortfall to a guarantor (paper, section 4); it does not change the answer of the test that failed.

**What its tests can and cannot establish.** OBS_SECPKG_006 is complete only when each asset has a forced-sale value and the framework reconciles to the security agreement (paper, Annex A.1, rule 2). A shared asset counted in full overstates the cover, and so does another creditor taken at what it is owed today rather than at its peak, which OBS_SECPKG_009 corrects. The values are not tested under the shock that breaks the primary source of repayment, and no [risk driver](../reference/risk-driver.md) links the two (paper, section 4). A no to OBS_SECPKG_004 or OBS_SECPKG_008 gives the topic an adverse finding even where the cover is ample, because nothing here measures what the revenue or the core assets add to it.

**History.** OBS_SECPKG_006 replaced a check that measured the security against "the risk profile" (CHANGES.md, version 4.0.1). OBS_SECPKG_004 and OBS_SECPKG_006 wait until something is offered as security (CHANGES.md, version 4.2.0). Since 4.2.1 the note of OBS_SECPKG_001 keeps "none" for a loan that is to be unsecured, and leaves the question open while the security is not settled. The topic was given a statement type and a basis, OBS_SECPKG_007 became a risk signal settled by the new test OBS_SECPKG_009, OBS_SECPKG_006 now deducts what ranks ahead of the package and records how its figure was made, and each test says what not knowing means (CHANGES.md, version 5.0.0).

**Open points.**

- Not built: OBS_SECPKG_008 as a risk signal settled by OBS_SECPKG_006. A test asked anyway cannot settle a risk signal, and its why is about control of the business more than about value.
- Open: OBS_SECPKG_004 asks about control of the revenue, a first-way-out matter, and is asked even where only land is offered. Whether it belongs to this topic is for the whole framework.
- Open: the cover is not run under the shock that stops the primary source of repayment, when the assets may be worth less too.
- To confirm: OBS_SECPKG_009, and its reading that other creditors are taken at their full commitment.
- To confirm: OBS_SECPKG_007 as a risk signal.
- To confirm: that a no to OBS_SECPKG_004 or OBS_SECPKG_008 should go against the statement. The page earlier read both as risk signals.
- To confirm: the threshold of 100 percent in OBS_SECPKG_006 and OBS_SECPKG_009, which the `why` of OBS_SECPKG_006 says many lenders set higher.

**Sources.**

- Paper, sections 4 and 5, Annex A.1.
- CHANGES.md, versions 4.0.1, 4.2.0, 4.2.1 and 5.0.0.
