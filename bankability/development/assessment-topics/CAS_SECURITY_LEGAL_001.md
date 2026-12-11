---
title: Security in law
about: CAS_SECURITY_LEGAL_001
---

# Security in law

<!-- build:begin description -->
Security has to work under the law that governs it. The topic asks whether each kind in the package can be created, registered and made to hold against other creditors and a liquidator, and whether lenders there have enforced it through to a sale. It also looks at claims that would rank ahead, at insolvency rules that could stall enforcement or keep proceeds in the country, and at counsel's opinion.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Condition:** The security can be created, registered and enforced under the law that governs it, and lenders have done so in practice.
- **Assessment area:** The facility. **Asked of:** facility. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Applies only when:** OBS_SECPKG_001 is `real_estate`; or OBS_SECPKG_001 is `equipment`; or OBS_SECPKG_001 is `receivables`; or OBS_SECPKG_001 is `inventory`; or OBS_SECPKG_001 is `shares`; or OBS_SECPKG_001 is `cash_deposits`; or OBS_SECPKG_001 is `contract_rights`.
- **Matters more when:**
  - OBS_INVESTOR_ROLE_001 is `senior_secured`. The lender's place as a secured lender holds only if the security holds in law.
  - OBS_COLLATERAL_001 is `enterprise`. Security over a whole business is made of several kinds of charge, and each must hold.
- **Looked at again when a new source arrives:**
  - Legal opinion. A new or final opinion can add a qualification.
  - Security agreement. A new draft can change what is created and under which law.
- **Leads to:**
  - [Country](CAS_COUNTRY_RISK_001.md), when OBS_SECLG_004 is yes. Where the obstacle is a limit on taking money out of the country, it is a transfer risk and is examined there.
- **Checks:** 6 tests, 2 risk signals, 1 mitigation check. Conditional: 3 of 9.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_SECLG_001 | test | yes/no |  | Under the law that governs it, can each kind of security in the package be validly created in favour of the ... |
| OBS_SECLG_006 | test | yes/no |  | Can the lender or its counsel name cases in the country where the assets are in which a lender enforced ... |
| OBS_SECLG_002 | risk signal | yes/no |  | Do searches against each one who gives security show a charge over all its assets, a lien that arises by law ... |
| OBS_SECLG_007 | test | yes/no | OBS_SECLG_002 goes against its assumption | Will each charge, lien or attachment found under OBS_SECLG_002 be discharged before the first drawing, or ... |
| OBS_SECLG_003 | test | yes/no |  | Can each kind of security in the package be registered, or otherwise made to hold against other creditors and ... |
| OBS_SECLG_004 | risk signal | yes/no |  | If the borrower defaults or becomes insolvent, does the law put other claims ahead of the lender's security ... |
| OBS_SECLG_008 | test | yes/no | OBS_SECLG_004 goes against its assumption | Does the obstacle found under OBS_SECLG_004 suspend the lender's enforcement with no fixed end, or stop a ... |
| OBS_SECLG_005 | test | yes/no |  | Has counsel signed a legal opinion which confirms that the security is validly created, holds against other ... |
| OBS_SECLG_MIT_001 | mitigation check | yes/no | OBS_SECLG_001 or OBS_SECLG_003 or OBS_SECLG_004 or OBS_SECLG_008 or OBS_SECLG_006 goes against its assumption | Does the lender hold security that can be enforced outside the country and under another law (a pledge over ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** The topic is asked of the facility, and waits until OBS_SECPKG_001 names a kind of security. OBS_SECLG_001 and OBS_SECLG_006 are due by the concept stage, and the signed opinion, OBS_SECLG_005, by the legal stage. OBS_SECLG_002 and OBS_SECLG_004 concern the package as a whole: what touches one asset is asked under [CAS_SECURITY_ASSET_001](CAS_SECURITY_ASSET_001.md). A yes to OBS_SECLG_002 opens OBS_SECLG_007, which asks whether each charge, lien or attachment found will be discharged before the first drawing or else leaves the lender free to enforce; what one that stays secures is deducted from the forced-sale value under OBS_SECPKG_006. A yes to OBS_SECLG_004 opens OBS_SECLG_008, which asks whether the obstacle is a suspension without end or a bar on a foreign lender, and leads to [CAS_COUNTRY_RISK_001](CAS_COUNTRY_RISK_001.md). Once OBS_SECLG_001, OBS_SECLG_003, OBS_SECLG_004, OBS_SECLG_006 or OBS_SECLG_008 has gone against its assumption, OBS_SECLG_MIT_001 asks for security enforceable abroad.

**In the paper's terms.** A [necessary condition](../reference/testable-statement.md), observed: the tests rest on counsel's reading of the law and on registers, cases and documents, not on a model, though most answers are judgments of counsel ([information and inference](../reference/information-and-inference.md)). At stake is the lender's recovery as a secured lender. OBS_SECLG_001, OBS_SECLG_003, OBS_SECLG_006, OBS_SECLG_005, OBS_SECLG_007 and OBS_SECLG_008 are [tests](../reference/test.md). OBS_SECLG_002 is a [risk signal](../reference/risk-signal.md) settled by OBS_SECLG_007: an earlier general charge that is paid off at the first drawing does not touch the statement. OBS_SECLG_004 is a risk signal settled by OBS_SECLG_008: claims put ahead by law reduce what the lender receives but do not stop enforcement. OBS_SECLG_006 stays a test because the statement says lenders have enforced such security in practice, and no further test could show that they have. OBS_SECLG_005 stays a test because the only tests it could open, OBS_SECLG_001, OBS_SECLG_003 and OBS_SECLG_004, are asked anyway. OBS_SECLG_MIT_001 is a [mitigation check](../reference/mitigation-measure.md): it adds a route to recovery and does not change the answer of the test that failed.

**What its tests can and cannot establish.** The statement covers every kind of security in the package, so full coverage needs each kind gone through, as the notes of OBS_SECLG_001 and OBS_SECLG_003 ask, and every charge found gone through under OBS_SECLG_007. A yes to OBS_SECLG_006 shows that enforcement has happened, not that it would here, in the time and with the recovery counted on. A no to it, or to OBS_SECLG_002, counts only within the search recorded (paper, Annex A.3). OBS_SECLG_008 shows whether enforcement can happen, not how much the claims put ahead by law would take: that belongs to the forced-sale value, OBS_SECPKG_006.

**History.** The checks on security in law are asked once something is offered as security (CHANGES.md, version 4.2.0). The topic was given a statement type and a basis, OBS_SECLG_002 and OBS_SECLG_004 became risk signals settled by the new tests OBS_SECLG_007 and OBS_SECLG_008, and each test says what not knowing means (CHANGES.md, version 5.0.0).

**Open points.**

- Not built: OBS_SECLG_002 settled by OBS_SECPKG_006. `follow_up_test_ids` names a test of the same topic; OBS_SECLG_007 settles it here, and its note sends what stays ahead to OBS_SECPKG_006.
- Not built as proposed: a split of OBS_SECLG_004. Its meaning stays; OBS_SECLG_008 now asks the part that contradicts the statement.
- Open: that the forced-sale value, OBS_SECPKG_006, deducts the claims put ahead by law and any general charge, lien or attachment that stays ahead, as the notes of OBS_SECLG_007 and OBS_SECLG_008 ask. It is decided under CAS_SECURITY_PACKAGE_001.
- To confirm: whether a missing signed opinion should go against the statement, or be a gap with an agreed action (FRAMEWORK.md, section 9).
- To confirm: OBS_SECLG_007, and that a release counts only where a condition of the first drawing requires it.
- To confirm: OBS_SECLG_008, and that a suspension with a fixed end, or a transfer limit lifted as a matter of course, does not go against it, and how a rescue procedure's stay that lasts until a plan is approved, with the secured lender's value protected, should be answered.
- To confirm: OBS_SECLG_002 and OBS_SECLG_004 as risk signals.
- To confirm: that a no to OBS_SECLG_006, with the search recorded, should go against the statement. The page earlier read it as a risk signal.

**Sources.**

- Paper, Annex A.3.
- FRAMEWORK.md, section 9.
- CHANGES.md, version 4.2.0.
