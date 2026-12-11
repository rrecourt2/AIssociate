---
title: Litigation and disputes
about: CAS_LITIGATION_001
---

# Litigation and disputes

<!-- build:begin description -->
Court cases, arbitrations and official inquiries can take cash or assets that a business needs to pay its debts. The topic asks what is pending and for how much, whether the accounts provide for likely losses, and whether register searches show anything undisclosed. It then tests whether the business could bear the worst outcome and still meet what it owes its lenders, and whether insurance or an indemnity covers it.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Assumption:** No lawsuit or investigation could take away the cash or the assets the lender counts on.
- **Assessment area:** People and governance. **Asked of:** borrower, repayment_source, guarantor. **Ideally by:** Due diligence.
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

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** OBS_LIT_001 opens the topic. A yes opens OBS_LIT_002 (the amount claimed), OBS_LIT_006 (could the party lose every case at that amount and still pay its lenders) and, for a borrower or a repayment source, OBS_LIT_003 (provisions), whose no also calls for OBS_LIT_006. OBS_LIT_004 (an inquiry by an authority) hangs on nothing; a yes opens OBS_LIT_009, which adds the heaviest penalty or sanction counsel sees open to the authority to the cases lost, and leads to [CAS_KYC_AML_001](CAS_KYC_AML_001.md) and [CAS_REGULATORY_001](CAS_REGULATORY_001.md). Once OBS_LIT_006 or OBS_LIT_009 is answered, OBS_LIT_010 records the largest amount the party could pay. OBS_LIT_007 (a search of the registers) also hangs on nothing, so the topic cannot close on the party's no; a case it finds also opens OBS_LIT_006 and is counted there. Once OBS_LIT_006 has gone against its assumption, the mitigation check OBS_LIT_008 asks for cover confirmed in writing, and OBS_LIT_006 is answered again with that cover.

**In the paper's terms.** A [resilience assumption](../reference/testable-statement.md) on a modelled basis: the shock is the loss of every pending case at the amount claimed (OBS_LIT_006) and the worst outcome of every open inquiry (OBS_LIT_009), set against what the party can pay; the objective is repayment. OBS_LIT_007 is the one test on an observed basis. OBS_LIT_001, OBS_LIT_002 and OBS_LIT_010 are [discovery](../reference/discovery.md) questions, OBS_LIT_010 the margin of the two modelled tests. OBS_LIT_006, OBS_LIT_009 and OBS_LIT_007 are [tests](../reference/test.md). OBS_LIT_003 is a [risk signal](../reference/risk-signal.md) answered by OBS_LIT_006: a missing provision overstates the accounts but does not by itself mean the party cannot pay, and the amount claimed is at least the loss the lawyers expect. OBS_LIT_004 is a risk signal answered by OBS_LIT_009: an open inquiry may end in a small fine. The page read OBS_LIT_007 as a risk signal; it stays a test, because OBS_LIT_006 counts pending cases only, so no test settles a judgment or an attachment it finds, and a case hidden from the lender is a finding that no other topic takes. OBS_LIT_008 is a [mitigation check](../reference/mitigation-measure.md) on a transfer.

**What its tests can and cannot establish.** The set is every case, judgment, attachment and inquiry against the party, searched where it is registered and where its main assets are (note of OBS_LIT_007). OBS_LIT_006 and OBS_LIT_009 take the worst case by default; an institution can set a milder severity and says so. Both assume the amounts fall due at the date of the answer unless counsel gives a later date. OBS_LIT_009 rests on counsel's judgment of the sanctions open on the facts known, and cannot weigh what an authority has not yet found. A dispute with no written claim yet is outside every check, though the statement says "could". Whether the insurer or the giver of an indemnity under OBS_LIT_008 can pay is not tested in this list.

**History.** OBS_LIT_004, once asked only when there was no litigation, is always asked (CHANGES.md, version 3.0.1). A dropped check of version 3 is asked in the checks on each authority, such as OBS_REG_003 (CHANGES.md, version 4.0.1). A person has been asked this topic since version 4.1.0 (CHANGES.md, version 4.1.0). The rebuild gave the topic a statement type and a basis, made OBS_LIT_003 and OBS_LIT_004 risk signals, added OBS_LIT_009 to test open inquiries and OBS_LIT_010 to record the margin (CHANGES.md, version 5.0.0).

**Open points.**

- The statement names assets, but OBS_LIT_006 and OBS_LIT_009 ask only about paying the lenders: a case against an asset offered as security reaches [CAS_SECURITY_ASSET_001](CAS_SECURITY_ASSET_001.md) only through OBS_LIT_001. Left so: that topic tests the security.
- Not built: narrowing the statement to pending cases and open inquiries. It would drop the judgments and attachments that OBS_LIT_007 finds; the dispute with no written claim is recorded as a limit under "What its tests can and cannot establish" instead.
- A hidden case under OBS_LIT_007 is also a finding about the party's honesty, which no integrity topic takes today.
- To confirm by someone who does credit work: the amount claimed, not the likely loss, as the basis of OBS_LIT_006; OBS_LIT_009, the new test of open inquiries, with the heaviest sanction counsel sees open as its default severity a licence or access to contracts the business depends on counted as a no unless the lenders could be paid without it, and the amounts of OBS_LIT_006 and OBS_LIT_009 taken as due at the date of the answer; OBS_LIT_010, the new margin; OBS_LIT_003 and OBS_LIT_004 as risk signals; OBS_LIT_007 kept as a test though the page read it as a risk signal.

**Sources.**

- Paper, sections 4, 5 and 6, and Annex A.1.
- CHANGES.md, versions 3.0.1, 4.0.1, 4.1.0 and 5.0.0.
