---
title: Litigation and disputes
about: CAS_LITIGATION_001
---

# Litigation and disputes

## What it is

The lender relies on no court case, claim or inquiry being able to take the cash or the assets that repay it. Pending cases that the party could not pay if it lost them all would show it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** No lawsuit or investigation could take away the cash or the assets the lender counts on.
- **Pillar:** People and governance. **Asked of:** borrower, repayment_source, guarantor. **Ideally by:** Due diligence.
- **Checks:** 2 questions, 4 tests, 1 mitigant. With a condition of their own: 4 of 7.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_LIT_001 | question | yes/no |  | Is a court case, an arbitration or a written claim pending against the party? |
| OBS_LIT_002 | question | number | OBS_LIT_001 is yes | What is the total amount claimed against the party in all pending cases, with interest and costs? |
| OBS_LIT_006 | test | yes/no | OBS_LIT_001 is yes | If the party lost every pending case at the amount claimed, could it pay and still meet what it owes its ... |
| OBS_LIT_003 | test | yes/no | OBS_LIT_001 is yes | Do the latest audited accounts carry a provision for every case the party's lawyers expect it to lose, at the ... |
| OBS_LIT_004 | test | yes/no |  | Is a regulator, a competition authority or a prosecutor investigating the party, or has one given notice that ... |
| OBS_LIT_007 | test | yes/no |  | Does a search of the court and insolvency registers, a credit report or the lawyers' letter to the auditor ... |
| OBS_LIT_008 | mitigant | yes/no | OBS_LIT_006 goes against its assumption | Is the amount at stake covered by insurance, or by an indemnity from someone able to pay it, and has the ... |
<!-- build:end -->

## What we know

**How it is tested today.** OBS_LIT_001 opens the topic. A yes opens OBS_LIT_002, OBS_LIT_003 and OBS_LIT_006: could the party lose every case at the amount claimed and still pay its lenders? Once OBS_LIT_006 has gone against the claim, the mitigant OBS_LIT_008 asks for written cover from an insurer or an indemnity's giver. Two tests hang on nothing, so the topic cannot close on the party's no: OBS_LIT_007 searches the registers and the lawyers' letter to the auditor, and OBS_LIT_004 asks about an inquiry by an authority. Its yes leads to [CAS_KYC_AML_001](CAS_KYC_AML_001.md) and [CAS_REGULATORY_001](CAS_REGULATORY_001.md).

**In the paper's terms.** Our reading: a robustness claim, modelled on observed inputs. The objective is repayment, the shock the loss of the cases. OBS_LIT_001 and OBS_LIT_002 are [discovery](../concepts/discovery.md). OBS_LIT_006 is the [claim test](../concepts/claim-test.md): everything lost at the amount claimed. OBS_LIT_003, OBS_LIT_004 and OBS_LIT_007 are [risk signals](../concepts/risk-signal.md): after each, the party may still be able to pay. Today each of their adverse answers marks the claim challenged. OBS_LIT_008 is a [mitigant](../concepts/mitigant.md) test of a transfer.

**What its tests can and cannot establish.** The set is every case, judgment, attachment and inquiry against the party. Full [coverage](../concepts/coverage.md) needs a search where the party is registered and where its main assets are (note of OBS_LIT_007). OBS_LIT_006 counts pending cases only: an inquiry has no amount claimed, so no check of this claim sets a possible penalty against what the party can pay. A yes to OBS_LIT_006 hides the margin, which the paper asks to quantify where useful (paper, section 5). A dispute with no written claim yet is outside every check, though the claim says "could".

**History.** OBS_LIT_004 was asked only when there was no litigation, and is now always asked (CHANGES.md, version 3.0.1). A dropped check of version 3 is now asked in the checks on each authority, such as OBS_REG_003 or OBS_KYC_003 (CHANGES.md, version 4.0.1).

## Assumptions and open points

- Proposal: count in OBS_LIT_006 the largest penalty an open inquiry under OBS_LIT_004 could bring.
- Proposal: record beside OBS_LIT_006 what the party could pay, as a number.
- Our reading: a case found by OBS_LIT_007 opens OBS_LIT_002 and OBS_LIT_006 only once a yes to OBS_LIT_001 is recorded from the search.
- The claim names assets, but OBS_LIT_006 asks only about paying the lenders. A case against an asset to be given as security reaches [CAS_SECURITY_ASSET_001](CAS_SECURITY_ASSET_001.md) only through a yes to OBS_LIT_001.
- To confirm by someone who does credit work: the amount claimed, not the likely loss, as the basis of OBS_LIT_006.

## Sources

- Paper, sections 5 and 6.
- CHANGES.md, versions 3.0.1 and 4.0.1.
