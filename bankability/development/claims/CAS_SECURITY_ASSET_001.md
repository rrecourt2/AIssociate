---
title: Asset given as security
about: CAS_SECURITY_ASSET_001
---

# Asset given as security

## What it is

The lender relies on each asset given as security being the giver's to give, worth in a forced sale what the lender counts on, and open to the lender to take and sell. Another owner on the register, a rule against selling it, or security not effective against other creditors would show this wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The asset belongs to the one who gives it as security, would fetch the value counted on in a forced sale, and can be taken and sold by the lender.
- **Pillar:** The facility. **Asked of:** secures. **Ideally by:** Due diligence.
- **Checks:** 2 questions, 8 tests. With a condition of their own: 1 of 10.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_SECASSET_001 | question | choice |  | What kind of asset is it? |
| OBS_SECASSET_002 | test | yes/no |  | Does a title document or a public register show the one who gives the security as the owner of the asset? |
| OBS_SECASSET_003 | test | yes/no |  | Has someone independent of the borrower and of the one who gives the security valued the asset within the ... |
| OBS_SECASSET_004 | question | number |  | What would the asset fetch in a forced sale, after the costs of the sale and after any claim that ranks ahead ... |
| OBS_SECASSET_005 | test | yes/no |  | Have assets of this kind been sold in this country in the last three years to buyers outside the business ... |
| OBS_SECASSET_006 | test | yes/no |  | Does the title document or a search of the registers show any charge, lien, lease, attachment or other claim ... |
| OBS_SECASSET_007 | test | yes/no |  | Does a rule or a contract stop the lender or its security agent from holding security over the asset, or from ... |
| OBS_SECASSET_008 | test | yes/no |  | Can the lender take and sell the asset without first obtaining a court judgment (a private sale, taking the ... |
| OBS_SECASSET_009 | test | yes/no |  | Is the lender's security over the asset registered, or otherwise made effective against other creditors, at ... |
| OBS_SECASSET_010 | test | yes/no | OBS_SECASSET_001 is `real_estate`; or OBS_SECASSET_001 is `equipment`; or OBS_SECASSET_001 is `inventory` | Is the asset insured against loss and damage for at least its replacement value, and is the lender named on ... |
<!-- build:end -->

## What we know

**How it is tested today.** The indicator is asked of each `secures` link, which OBS_SECPKG_001 and OBS_COLLATERAL_001 call for. OBS_SECASSET_001 records the kind of asset and gates only the insurance test, OBS_SECASSET_010. Any answer to OBS_SECASSET_002 calls for an `owns` link to the owner. OBS_SECASSET_004 gives the forced-sale figure that OBS_SECPKG_006 adds up in [CAS_SECURITY_PACKAGE_001](../claims/CAS_SECURITY_PACKAGE_001.md). A yes to OBS_SECASSET_006 leads to [CAS_OTHER_LENDERS_001](../claims/CAS_OTHER_LENDERS_001.md). Registration (OBS_SECASSET_009) is due by the legal stage and insurance by disbursement. After a new valuation, registry extract or insurance policy, the tool says to look at the claim again.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md). Title, charges and registration are observed. The forced-sale value is modelled, under an assumed discount and time of sale. At stake is the lender's recovery on the second way out. OBS_SECASSET_001 and OBS_SECASSET_004 are [discovery](../concepts/discovery.md). OBS_SECASSET_002 and OBS_SECASSET_007 are [claim tests](../concepts/claim-test.md). OBS_SECASSET_003, OBS_SECASSET_005, OBS_SECASSET_006, OBS_SECASSET_008 and OBS_SECASSET_009 are [risk signals](../concepts/risk-signal.md): no fresh valuation, no comparable sales, another claim on the asset, the need for a court, or security that is not at first rank each leaves the claim possibly true. A no to OBS_SECASSET_009 on its other part, security that does not hold against other creditors, would contradict it. OBS_SECASSET_010 is a [mitigant](../concepts/mitigant.md) test: insurance transfers the loss (paper, section 4). Today an adverse answer to any of the eight tests marks the claim challenged.

**What its tests can and cannot establish.** A yes to OBS_SECASSET_003 shows that a valuation exists, not that its figure is right. The figure in OBS_SECASSET_004 holds only for the sale time assumed. A no to OBS_SECASSET_006 counts only for the registers and courts searched (paper, Annex A.3). Title is shown at one date, and a pool of receivables or stock changes its members.

**History.** Since version 4, a dropped check of version 3 is asked in OBS_SECASSET_006 and OBS_SECPKG_007 (CHANGES.md, version 4.0.1).

## Assumptions and open points

- Proposal: split OBS_SECASSET_009 into a claim test on whether the security holds against other creditors, and a risk signal on rank.
- Proposal: treat OBS_SECASSET_006 as a signal settled by OBS_SECPKG_006, which counts value after the claims that rank ahead. `tested_by` allows only a test of the same indicator.
- By its note, land held under a lease or concession is answered no to OBS_SECASSET_002. To confirm: whether a charge over such a right should count.

## Sources

- Paper, section 4, Annex A.3.
- CHANGES.md, version 4.0.1.
