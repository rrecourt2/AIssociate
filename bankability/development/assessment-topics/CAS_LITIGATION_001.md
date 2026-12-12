---
title: Litigation and disputes
about: CAS_LITIGATION_001
---

# Litigation and disputes

<!-- build:begin description -->
Court cases, arbitrations and official inquiries can take cash or assets that a business needs to pay its debts. The topic asks what is pending and for how much, whether the accounts provide for likely losses, and whether register searches show anything undisclosed. It then tests whether the business could bear the worst outcome and still meet what it owes its lenders, and whether insurance or an indemnity covers it.
<!-- build:end -->

## What a dispute can cost

Most businesses of any size have a few disputes in hand: a customer who will not pay, a supplier claiming for a cancelled order, a former employee. Most are settled for small sums or fade away. The few that matter to a lender are those large enough, against the cash the business can spare, to compete with debt service, and those aimed at something the business cannot do without: the plant, a key contract, a licence. A judgment can be enforced by attaching bank accounts or seizing assets, and a creditor holding one does not wait for the lender's instalment to be paid first.

Official inquiries work differently. A regulator, a competition authority or a prosecutor may take years to finish, and the outcome can range from no action to a fine large enough to absorb a year's profit, or a sanction that removes the business itself: a withdrawn licence, a ban from public tenders. An inquiry into bribery or fraud also says something about the people running the company.

## What the documents show and what they leave out

The audited accounts show part of the picture. Under IFRS and most national standards a case is provided for when a loss is probable and can be estimated, and disclosed as a contingent liability when it is possible. The lawyers' letter to the auditor, where it can be seen, gives the case-by-case view behind those figures, and a gap between the two is telling: a case the lawyers expect to lose, with no provision, means profit and equity are overstated by the missing amount.

The company's own list of cases is a starting point, not a finding. Searches of the court and insolvency registers, where the business is registered and where its main assets are, and a commercial credit report often turn up a judgment, an attachment or a case that management forgot or preferred not to mention. A case found this way says something about the disclosure as well as the dispute.

The amount claimed and the likely loss are different figures. Take a maker of building materials sued by a former distributor for wrongful termination: 5.0 million in damages, with 0.8 million of interest and costs. Its lawyers expect a loss of about 1.5 million, and the accounts provide 0.6 million. After keeping its lenders paid, the business could find about 3.0 million from spare cash and an undrawn facility. At the lawyers' estimate it can bear the loss. At the amount claimed it falls 2.8 million short. The first is an opinion, the second a ceiling that is often not reached, and a credit committee needs to see the distance between them.

## What can be done about it

A case that is large against the business can often be dealt with before the loan is made. Insurance may cover it, though an insurer that has reserved its rights has not yet agreed to pay, and only a letter confirming cover for the named case settles that. A seller of the business, or a parent, may indemnify it, in which case the indemnity is worth what its giver can pay. Settlement before disbursement, an amount held back in escrow, a condition that the case is resolved, or a covenant to report any new claim above a set amount are all common answers. Investigating a dispute also often teaches something about the business: why a distributor was dropped, how contracts are written, how management deals with a customer it has fallen out with.

## How the framework examines it

The topic tests an assumption: that the business could lose what it is fighting and still pay its lenders. A case the lawyers expect to lose, with no provision, is a risk signal that leads to the test of losing every pending case at the amount claimed, also asked whenever a case is pending or found. An open inquiry, the other risk signal, leads to a test that adds the heaviest sanction counsel sees. The search of the registers is a test asked regardless. The mitigation check, on insurance or an indemnity, is asked after the test of cases has gone against the assumption. The sanction rests on counsel's judgment, the amount that could be paid on a model.

<!-- build:begin glance -->
- **Assumption:** No lawsuit or investigation could take away the cash or the assets the lender counts on.
- **Assessment area:** People and governance. **Asked of:** borrower, repayment source, guarantor. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, modelled.
- **Matters more when:**
  - OBS_LIFECYCLE_001 is `distressed`. The creditors of a business in distress go to court before they come to the table.
  - OBS_COLLATERAL_001 is `unsecured`. Without security the lender stands in line beside whoever wins a claim.
- **Looked at again when a new source arrives:**
  - Audited financial statements. New accounts can show a new provision or a new contingent liability.
  - Legal opinion. A new letter from the lawyers can change the amounts and the odds.
- **Looked at again when another check is answered:**
  - OBS_LIT_001 is yes. A new case has to be measured against what the party can pay.
- **Leads to:**
  - [Asset given as security](CAS_SECURITY_ASSET_001.md), when OBS_LIT_001 is yes. See whether a claim touches an asset that is to be given as security.
  - [Integrity record](CAS_KYC_AML_001.md), when OBS_LIT_004 is yes. An inquiry into fraud, bribery or money laundering is also a matter of integrity.
  - [Licences and regulation](CAS_REGULATORY_001.md), when OBS_LIT_004 is yes. An inquiry by a regulator can put a licence at risk.
- **Checks:** 3 questions, 3 tests, 2 risk signals, 1 mitigation check. Conditional: 6 of 9.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_LIT_001 | question | yes/no |  | Is a court case, an arbitration or a written claim pending against the party? |
| OBS_LIT_002 | question | number | OBS_LIT_001 is yes | What is the total amount claimed against the party in all pending cases, with interest and costs? |
| OBS_LIT_006 | test | yes/no | OBS_LIT_001 is yes; or OBS_LIT_003 or OBS_LIT_007 goes against its assumption | If the party lost every pending case at the amount claimed, could it pay and still meet what it owes its ... |
| OBS_LIT_003 | risk signal | yes/no | OBS_LIT_001 is yes | Do the latest audited accounts carry a provision for every case the party's lawyers expect it to lose, at the ... |
| OBS_LIT_004 | risk signal | yes/no |  | Is a regulator, a competition authority or a prosecutor investigating the party, or has one given notice that ... |
| OBS_LIT_009 | test | yes/no | OBS_LIT_004 goes against its assumption | If each inquiry found under OBS_LIT_004 ended in the heaviest penalty or sanction that counsel thinks open to ... |
| OBS_LIT_010 | question | number | OBS_LIT_006 or OBS_LIT_009 is answered | What is the largest amount the party could pay on losing its cases and inquiries and still meet what it owes ... |
| OBS_LIT_007 | test | yes/no |  | Does a search of the court and insolvency registers, a credit report or the lawyers' letter to the auditor ... |
| OBS_LIT_008 | mitigation check | yes/no | OBS_LIT_006 goes against its assumption | Is the amount at stake covered by insurance, or by an indemnity from someone able to pay it, and has the ... |
<!-- build:end -->

A claim that touches an asset to be given as security is followed under [Asset given as security](CAS_SECURITY_ASSET_001.md). An inquiry into fraud, bribery or money laundering is also a question for the [Integrity record](CAS_KYC_AML_001.md), and an inquiry by a regulator that could cost a licence is taken up under [Licences and regulation](CAS_REGULATORY_001.md). Tax audits and tax disputes are asked under [Tax](CAS_TAX_STRUCTURE_001.md).

## Limits and open questions

- **The worst case, by design.** The tests take the amount claimed and the heaviest sanction counsel sees open, and assume both fall due at once unless counsel gives a later date. An institution can set a milder severity, such as the loss its lawyers expect, and says so.
- **What has not yet been claimed.** A dispute with no written claim is outside every check, although the assumption speaks of what could happen. An inquiry is weighed on the facts known, not on what the authority may still find.
- **Assets as well as cash.** The assumption names the assets the lender counts on, but the tests ask only whether the lenders can be paid. A claim against an asset offered as security is examined where the security is.
- **The insurer's own standing.** The check asks for written confirmation of cover, and for an indemnity from someone able to pay it, but it does not test the insurer's financial strength or the giver's means.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** OBS_LIT_001 opens the topic. A yes opens OBS_LIT_002, OBS_LIT_006 and, for a borrower or repayment source, OBS_LIT_003, whose no also calls for OBS_LIT_006. A missing provision overstates the accounts but does not by itself show that the party cannot pay, and the amount claimed is at least the loss the lawyers expect, so OBS_LIT_003 is a [risk signal](../reference/risk-signal.md) answered by OBS_LIT_006. OBS_LIT_004 hangs on nothing and is a risk signal answered by OBS_LIT_009, because an inquiry may end in a small fine. OBS_LIT_007 also hangs on nothing, so the topic cannot close on the party's own no; a case it finds is counted under OBS_LIT_006. The page once read OBS_LIT_007 as a risk signal. It stays a [test](../reference/test.md), the topic's one test on an observed basis, because OBS_LIT_006 counts pending cases only, so no test settles a judgment or attachment it finds, and a case hidden from the lender is a finding no other topic takes. OBS_LIT_010 is the margin of the two modelled tests. Once OBS_LIT_008 holds, OBS_LIT_006 is answered again on a new date with only confirmed cover.

**History.** OBS_LIT_004, once asked only when there was no litigation, is always asked (`bankability/CHANGES.md`, version 3.0.1). A check dropped in version 3 is asked in the checks on each authority, such as OBS_REG_003 (version 4.0.1). A person has been asked this topic since version 4.1.0. Version 5.0.0 gave the topic a statement type and a basis, made OBS_LIT_003 and OBS_LIT_004 risk signals, and added OBS_LIT_009 to test open inquiries and OBS_LIT_010 to record the margin.

**Open points.**

- The assumption names assets, but OBS_LIT_006 and OBS_LIT_009 ask only about paying the lenders: a case against an asset offered as security reaches [CAS_SECURITY_ASSET_001](CAS_SECURITY_ASSET_001.md) only through OBS_LIT_001. Left so: that topic tests the security.
- Not built: narrowing the assumption to pending cases and open inquiries. It would drop the judgments and attachments that OBS_LIT_007 finds; the dispute with no written claim is recorded as a limit under "Limits and open questions" instead.
- A hidden case under OBS_LIT_007 is also a finding about the party's honesty, which no integrity topic takes today.
- To confirm by someone who does credit work: the amount claimed, not the likely loss, as the basis of OBS_LIT_006; OBS_LIT_009, the new test of open inquiries, with the heaviest sanction counsel sees open as its default severity, a licence or access to contracts the business depends on counted as a no unless the lenders could be paid without it, and the amounts of OBS_LIT_006 and OBS_LIT_009 taken as due at the date of the answer; OBS_LIT_010, the new margin; OBS_LIT_003 and OBS_LIT_004 as risk signals; OBS_LIT_007 kept as a test though the page read it as a risk signal.

**Sources.** Methodology paper, sections 4, 5 and 6, and Annex A.1. `bankability/CHANGES.md`, versions 3.0.1, 4.0.1, 4.1.0 and 5.0.0.
