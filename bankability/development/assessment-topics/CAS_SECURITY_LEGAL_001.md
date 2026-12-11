---
title: Security in law
about: CAS_SECURITY_LEGAL_001
---

# Security in law

<!-- build:begin description -->
Security has to work under the law that governs it. The topic asks whether each kind in the package can be created, registered and made to hold against other creditors and a liquidator, and whether lenders there have enforced it through to a sale. It also looks at claims that would rank ahead, at insolvency rules that could stall enforcement or keep proceeds in the country, and at counsel's opinion.
<!-- build:end -->

## What the law has to allow

Security is a set of rights over assets, and each exists only so far as the law that governs it recognises it. Four things have to be true. The security has to be capable of being created. Many legal systems treat a mortgage over land well, and are less settled about a charge over future receivables, over a changing pool of stock or over a bank account, about security held by an agent for several lenders, or about security given by someone other than the borrower. It has to be perfected: registered, notified or otherwise made to hold against other creditors and against a liquidator, often within a time limit and against a fee or stamp duty that can be a real share of the loan. A filing made late can lose its rank. It has to be enforceable when the borrower defaults. And lenders have to have enforced it in practice, through to a sale and a payment.

The last point is the one most often taken on trust. A statute that lets a lender sell a mortgaged plant says nothing of how long the courts take or whether the proceeds reach the lender. The best evidence is a record of cases in the country where the assets are: lenders who enforced security of this kind, how long it took and what share of the debt they recovered.

Each of these points is a judgment of counsel in the country whose law governs the security, and often also where the one giving security is incorporated. The judgments come together in a signed legal opinion. Its assumptions and qualifications matter as much as its opinion paragraph: an opinion that assumes the registration has been made, or leaves out the receivables, does not cover them. A draft has not been given.

## What can rank ahead of the lender

Two kinds of claim can come before the security. The first is already there: an earlier charge over all the assets of the one giving security, a lien that arises by law for unpaid taxes or wages, or a court attachment. Searches against the one giving security find them. Many are paid off from the first drawing of the new loan, and they matter only if they stay and could stop the lender enforcing. A release counts when a condition of the first drawing requires it, not when it is promised. In the Cedar Foods example the company already owes KES 1,300 million to Kenyan banks, and who those banks are and what security they hold is not yet known. Until the search is made, nobody can say whether the new lender would take its security free of an earlier general charge.

The second arises only on default. The law may rank wages, taxes and the costs of an insolvency ahead of secured creditors, which reduces what the lender receives. It may also suspend enforcement while a rescue is attempted, or stop a foreign lender from enforcing or from taking the proceeds out of the country. A suspension with a fixed end, or a transfer that the central bank allows as a matter of course, is a delay. One without end, or a bar on a foreign lender, means the security cannot be enforced at all.

## When the local law falls short

Where a kind of security cannot be created or will not hold, the structure can sometimes reach around the problem. A pledge over the shares of a holding company abroad, or over accounts abroad into which the revenue is paid, can be enforced under another law. A share pledge gives control of a company, not of its assets, so what it is worth depends on what the lender could then do with that company. The weakness in the local security remains, and is recorded beside it.

## How the framework examines it

The condition has to hold in full, for every kind of security in the package, and the topic is asked only once something is offered as security. Six of its nine checks are tests, and any one of them can contradict the condition on its own, the record of enforcement in practice and the signed opinion included. Two are risk signals: an earlier charge, lien or attachment found by the search, and claims that the law puts ahead on default. Neither counts against the condition by itself. Each opens a test of whether what was found would stop enforcement. The mitigation check on security enforceable abroad is asked after an adverse answer. Most answers are judgments of counsel, and the record keeps who gave them.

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

What the security is worth, and how claims ranked ahead reduce the forced-sale value, is examined under [Security package](CAS_SECURITY_PACKAGE_001.md). A charge or an obstacle that touches one asset only is asked about under [Asset given as security](CAS_SECURITY_ASSET_001.md). Where a charge found belongs to another lender, its rights are examined under [Other lenders](CAS_OTHER_LENDERS_001.md), and a limit on taking the proceeds out of the country is a transfer risk, examined under [Country](CAS_COUNTRY_RISK_001.md).

## Limits and open questions

- **Enforcement elsewhere is not enforcement here.** Cases in which lenders enforced and were paid show that it can happen in the country, not that it would on this deal, in the time and with the recovery counted on.
- **A search holds within its bounds.** A finding of no cases, or of no earlier charge, counts only for the registers and sources searched and for the date of the search, and the record keeps both.
- **The amount ranked ahead is measured elsewhere.** The tests show whether enforcement can happen. How much wages, taxes and the costs of an insolvency would take belongs to the forced-sale value, under the security package.
- **Undecided cases.** Whether a missing signed opinion should count against the condition before signing, or be a gap with an agreed action, is not settled. Nor is the answer for a rescue procedure whose stay lasts until a plan is approved while the secured lender's value is protected.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic is asked of the facility and waits until OBS_SECPKG_001 names a kind of security. OBS_SECLG_001 and OBS_SECLG_006 are due by the concept stage, and the signed opinion, OBS_SECLG_005, by the legal stage. OBS_SECLG_002 and OBS_SECLG_004 concern the package as a whole; what touches one asset is asked under [CAS_SECURITY_ASSET_001](CAS_SECURITY_ASSET_001.md). A yes to OBS_SECLG_002 opens OBS_SECLG_007: an earlier general charge paid off at the first drawing does not touch the condition, and what one that stays secures is deducted from the forced-sale value under OBS_SECPKG_006. A yes to OBS_SECLG_004 opens OBS_SECLG_008 and leads to [CAS_COUNTRY_RISK_001](CAS_COUNTRY_RISK_001.md); claims put ahead by law reduce recovery but do not stop enforcement. OBS_SECLG_006 stays a [test](../reference/test.md) because the condition says lenders have enforced in practice, and no further test could show that they have. OBS_SECLG_005 stays a test because the only tests it could open, OBS_SECLG_001, OBS_SECLG_003 and OBS_SECLG_004, are asked anyway. Full coverage needs each kind of security gone through under OBS_SECLG_001 and OBS_SECLG_003, and each charge found under OBS_SECLG_007. OBS_SECLG_MIT_001 adds a route to recovery and does not change the answer of the test that failed ([information and inference](../reference/information-and-inference.md)).

**History.** The checks are asked once something is offered as security (`bankability/CHANGES.md`, version 4.2.0). Version 5.0.0 gave the topic a statement type and a basis, made OBS_SECLG_002 and OBS_SECLG_004 risk signals settled by the new tests OBS_SECLG_007 and OBS_SECLG_008, and gave each test what not knowing means (`bankability/CHANGES.md`, version 5.0.0).

**Open points.**

- Not built: OBS_SECLG_002 settled by OBS_SECPKG_006. `follow_up_test_ids` names a test of the same topic; OBS_SECLG_007 settles it here, and its note sends what stays ahead to OBS_SECPKG_006.
- Not built as proposed: a split of OBS_SECLG_004. Its meaning stays; OBS_SECLG_008 now asks the part that contradicts the condition.
- Open: that the forced-sale value, OBS_SECPKG_006, deducts the claims put ahead by law and any general charge, lien or attachment that stays ahead, as the notes of OBS_SECLG_007 and OBS_SECLG_008 ask. It is decided under CAS_SECURITY_PACKAGE_001.
- To confirm: whether a missing signed opinion should go against the condition, or be a gap with an agreed action (FRAMEWORK.md, section 9).
- To confirm: OBS_SECLG_007, and that a release counts only where a condition of the first drawing requires it.
- To confirm: OBS_SECLG_008, and that a suspension with a fixed end, or a transfer limit lifted as a matter of course, does not go against it, and how a rescue procedure's stay that lasts until a plan is approved, with the secured lender's value protected, should be answered.
- To confirm: OBS_SECLG_002 and OBS_SECLG_004 as risk signals.
- To confirm: that a no to OBS_SECLG_006, with the search recorded, should go against the condition. The page earlier read it as a risk signal.

**Sources.** Methodology paper, Annex A.3. FRAMEWORK.md, section 9. `bankability/CHANGES.md`, versions 4.2.0 and 5.0.0.
