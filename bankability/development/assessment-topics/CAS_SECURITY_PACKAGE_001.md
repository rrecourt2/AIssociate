---
title: Security package
about: CAS_SECURITY_PACKAGE_001
---

# Security package

<!-- build:begin description -->
Security is the second way out when cash flow fails. The topic sets what a forced sale would fetch against the most the lender can be owed, after creditors who share it or rank ahead. It asks whether the security covers the plant, site, contracts and revenue accounts, and whether contract payments can be assigned to an account the lender controls. Each asset is examined under Asset given as security.
<!-- build:end -->

## What the cover measures

Security is valued for the day it is needed, and that day is a poor one. The borrower has failed, the sale has to be made within a limited time, and the buyers know it. A forced-sale value, after the costs of the sale, is therefore well below the market value in a valuation report, and for specialised assets the gap can be wide: a processing line fetches far less once it is taken out of the plant it was built for than its cost suggests.

The value is set against the most the lender can be owed, not against what is drawn today. That peak is the full amount committed plus any interest that is capitalised during a grace period or can run unpaid. A package that covers the opening balance comfortably can fall short at the peak. Many lenders ask for cover well above 100 percent, to allow for the time a sale takes and for prices that fall in the same downturn that broke the borrower.

## Who else has a hand on it

Security is often shared. Several lenders may hold it through a security agent, each for its share, or another creditor may rank ahead on part of it and be paid first. What the lender recovers then depends on what the others are owed at the time of the sale, and that is usually more than today: a credit line that is undrawn now is generally drawn by the time a borrower defaults. Taking each of them at the most it can be owed gives the honest figure. The other creditors also have a say, sometimes the deciding one, in when and how the assets are sold.

## Security as a hold on the business

Cover is only part of what a package is for. A lender that holds only assets the business can do without has no hold on the business itself; whoever holds the plant, the site, the main contracts and the accounts into which revenue is paid decides what happens to it. A business sold as a going concern usually fetches more than its assets sold one by one, and only a lender that holds the core can bring that about.

Revenue is the asset most often overstated. An assignment of receivables or of contract payments is worth having only if the contracts allow it, and many forbid assignment or require the customer's consent. A collection account the lender controls is worth having only if customers will in fact follow the instruction to pay into it.

Where the security would not repay the loan, a guarantee, a standby letter of credit or credit insurance can cover the gap, provided its limit is compared with the shortfall in money. That moves the shortfall to whoever gave the promise. It does not make the security larger.

In the Cedar Foods example, the request is for a senior loan with a guarantee from a group company, and no security has yet been named. Cedar already owes KES 1,300 million to Kenyan banks, and who they are and what security they hold is not known. The new line is to go into the existing hall at Nakuru. If another bank already holds security over that site, a charge over the line alone would give the lender a specialised asset inside premises it does not control, and those questions would come first.

## How the framework examines it

The topic holds an assumption: that a forced sale would repay what the lender is owed if the primary source of repayment fails. One question records what is offered; where nothing is, the other checks on the security are not asked. A second records the most the lender can be owed. Three tests follow: the forced-sale cover against that figure, at an indicative threshold of 100 percent; whether revenue can be assigned to an account the lender controls; and whether the security covers the core assets. Shared or junior security is a risk signal, tested by the lender's part of the cover with the other creditors at their peak. Cover below the threshold opens a mitigation check on a guarantee. The cover rests on valuations, with an assumed discount and time of sale.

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

Each asset in the package, its value and its condition, is examined under [Asset given as security](CAS_SECURITY_ASSET_001.md), and whether the security is valid, perfected and enforceable under [Security in law](CAS_SECURITY_LEGAL_001.md). Creditors that share the security or rank ahead on it are taken up under [Other lenders](CAS_OTHER_LENDERS_001.md). A shortfall covered by a guarantee passes to [The guarantee](CAS_GUARANTEE_001.md). A loan with no security at all is examined under [How the loan is repaid](CAS_REPAYMENT_THESIS_001.md).

## Limits and open questions

- **The values are not stressed.** The cover is not run under the shock that stops the primary source of repayment, although the same event may lower what the assets would fetch.
- **A threshold of 100 percent is a floor.** Many lenders set it higher, and an institution sets its own.
- **The cover is only as complete as the values behind it.** It holds only when each asset has a forced-sale value and the sum agrees with the security agreement. A shared asset counted in full, or another creditor taken at today's balance, overstates it.
- **Cover does not settle control.** Where the revenue cannot be assigned, or the core assets are left out, the topic gets an adverse finding however ample the cover, because nothing here measures what they would add.
- **Revenue in the second way out.** Control of the revenue is as much a matter of the first way out, and it is asked even where only land is offered. Where it belongs is undecided.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** OBS_SECPKG_001 and OBS_FACILITY_EXPOSURE_001 are [discovery](../reference/discovery.md). OBS_SECPKG_001 calls for a `secures` relationship for each kind offered, each asset examined under [CAS_SECURITY_ASSET_001](CAS_SECURITY_ASSET_001.md); with "none" the topic is not assessed here, and an unsecured loan goes against OBS_COLLATERAL_001 in [CAS_REPAYMENT_THESIS_001](CAS_REPAYMENT_THESIS_001.md). OBS_SECPKG_006 sums the forced-sale values (OBS_SECASSET_004), the lender's share only, less what ranks ahead of the package as a whole (OBS_SECLG_007, OBS_SECLG_008) once, over the peak exposure. OBS_SECPKG_007 is a [risk signal](../reference/risk-signal.md) settled by OBS_SECPKG_009, which takes each sharing or prior creditor at its peak. OBS_SECPKG_MIT_001 takes the shortfall of OBS_SECPKG_009 where that was answered, and does not change the answer of the test that failed (paper, section 4). OBS_SECPKG_004 and OBS_SECPKG_008 stay observed [tests](../reference/test.md), though the page earlier read them as risk signals: the only test that could settle them, OBS_SECPKG_006, is asked anyway, and none could show that the lender can do without the revenue or the core assets. No [risk driver](../reference/risk-driver.md) links the values to the failure of the primary source (paper, section 4; Annex A.1, rule 2).

**History.** OBS_SECPKG_006 replaced a check that measured the security against "the risk profile" (`bankability/CHANGES.md`, version 4.0.1). OBS_SECPKG_004 and OBS_SECPKG_006 wait until something is offered as security (version 4.2.0). Since 4.2.1 the note of OBS_SECPKG_001 keeps "none" for a loan that is to be unsecured, and leaves the question open while the security is not settled. Version 5.0.0 gave the topic a statement type and a basis, made OBS_SECPKG_007 a risk signal settled by the new test OBS_SECPKG_009, made OBS_SECPKG_006 deduct what ranks ahead of the package and record how its figure was made, and said for each test what not knowing means.

**Open points.**

- Not built: OBS_SECPKG_008 as a risk signal settled by OBS_SECPKG_006. A test asked anyway cannot settle a risk signal, and its why is about control of the business more than about value.
- Open: OBS_SECPKG_004 asks about control of the revenue, a first-way-out matter, and is asked even where only land is offered. Whether it belongs to this topic is for the whole framework.
- Open: the cover is not run under the shock that stops the primary source of repayment, when the assets may be worth less too.
- To confirm: OBS_SECPKG_009, and its reading that other creditors are taken at their full commitment.
- To confirm: OBS_SECPKG_007 as a risk signal.
- To confirm: that a no to OBS_SECPKG_004 or OBS_SECPKG_008 should go against the assumption. The page earlier read both as risk signals.
- To confirm: the threshold of 100 percent in OBS_SECPKG_006 and OBS_SECPKG_009, which the `why` of OBS_SECPKG_006 says many lenders set higher.

**Sources.** Methodology paper, sections 4 and 5, and Annex A.1. `bankability/CHANGES.md`, versions 4.0.1, 4.2.0, 4.2.1 and 5.0.0.
