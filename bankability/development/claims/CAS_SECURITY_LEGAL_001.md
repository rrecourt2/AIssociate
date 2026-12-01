---
title: Security in law
about: CAS_SECURITY_LEGAL_001
---

# Security in law

## What it is

The lender relies on the law letting each kind of security in the package be created, made to hold against other creditors and enforced, and on lenders having in fact enforced such security there. A kind of security the law does not allow, security that cannot be made to hold against other creditors, or a bar on enforcement would show this wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The security can be created, registered and enforced under the law that governs it, and lenders have done so in practice.
- **Pillar:** The facility. **Asked of:** facility. **Ideally by:** Due diligence.
- **Applies only when:** OBS_SECPKG_001 is `real_estate`; or OBS_SECPKG_001 is `equipment`; or OBS_SECPKG_001 is `receivables`; or OBS_SECPKG_001 is `inventory`; or OBS_SECPKG_001 is `shares`; or OBS_SECPKG_001 is `cash_deposits`; or OBS_SECPKG_001 is `contract_rights`.
- **Checks:** 6 tests, 1 mitigant. With a condition of their own: 1 of 7.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_SECLG_001 | test | yes/no |  | Under the law that governs it, can each kind of security in the package be validly created in favour of the ... |
| OBS_SECLG_006 | test | yes/no |  | Can the lender or its counsel name cases in the country where the assets are in which a lender enforced ... |
| OBS_SECLG_002 | test | yes/no |  | Do searches against each one who gives security show a charge over all its assets, a lien that arises by law ... |
| OBS_SECLG_003 | test | yes/no |  | Can each kind of security in the package be registered, or otherwise made to hold against other creditors and ... |
| OBS_SECLG_004 | test | yes/no |  | If the borrower defaults or becomes insolvent, does the law put other claims ahead of the lender's security ... |
| OBS_SECLG_005 | test | yes/no |  | Has counsel signed a legal opinion which confirms that the security is validly created, holds against other ... |
| OBS_SECLG_MIT_001 | mitigant | yes/no | OBS_SECLG_001 or OBS_SECLG_003 or OBS_SECLG_004 or OBS_SECLG_006 goes against its assumption | Does the lender hold security that can be enforced outside the country and under another law (a pledge over ... |
<!-- build:end -->

## What we know

**How it is tested today.** The indicator is asked of the facility, and waits until OBS_SECPKG_001 names a kind of security. OBS_SECLG_001 and OBS_SECLG_006 are due by the concept stage, and the signed opinion, OBS_SECLG_005, by the legal stage. OBS_SECLG_002 and OBS_SECLG_004 concern the package as a whole: what touches one asset is asked under [CAS_SECURITY_ASSET_001](../claims/CAS_SECURITY_ASSET_001.md). A yes to OBS_SECLG_004 leads to [CAS_COUNTRY_RISK_001](../claims/CAS_COUNTRY_RISK_001.md). Once any test but OBS_SECLG_002 and OBS_SECLG_005 has gone against its assumption, OBS_SECLG_MIT_001 asks for security enforceable abroad.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed, though most answers are counsel's reading of the law ([fact and interpretation](../concepts/fact-and-interpretation.md)). At stake is the lender's recovery as a secured lender. OBS_SECLG_001 and OBS_SECLG_003 are [claim tests](../concepts/claim-test.md). OBS_SECLG_004 asks several things: an open-ended suspension or a bar on a foreign lender contradicts the claim, while wages or taxes ranked ahead do not, so as one check it reads as a [risk signal](../concepts/risk-signal.md). So is OBS_SECLG_002: an earlier general charge changes what the lender receives, not whether the security holds. A no to OBS_SECLG_006 means no case was named, and a no to OBS_SECLG_005 that no signed opinion covers the whole package: each leaves the claim unverified, not false, so both read as risk signals. OBS_SECLG_MIT_001 is a [mitigant](../concepts/mitigant.md) test. Today an adverse answer to any of the six tests marks the claim challenged.

**What its tests can and cannot establish.** The claim covers every kind of security in the package, so full coverage needs each kind gone through, as the note of OBS_SECLG_001 asks. A yes to OBS_SECLG_006 shows that enforcement has happened, not that it would here, in the time and with the recovery counted on. A no to it, or to OBS_SECLG_002, counts only within the search recorded (paper, Annex A.3).

**History.** The checks on security in law are asked once something is offered as security (CHANGES.md, version 4.2.0).

## Assumptions and open points

- Proposal: split OBS_SECLG_004 into a claim test on a bar or an open-ended suspension, and a risk signal on claims ranked ahead by law.
- Proposal: mark OBS_SECLG_002 as a signal settled by OBS_SECPKG_006. `tested_by` allows only a test of the same indicator.
- To confirm: whether a missing signed opinion should go against the claim, or be a gap with an agreed action (FRAMEWORK.md, section 9).

## Sources

- Paper, Annex A.3.
- FRAMEWORK.md, section 9.
- CHANGES.md, version 4.2.0.
