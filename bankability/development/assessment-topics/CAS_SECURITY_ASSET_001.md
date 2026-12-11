---
title: Asset given as security
about: CAS_SECURITY_ASSET_001
---

# Asset given as security

<!-- build:begin description -->
Ownership, value and freedom to sell make an asset good security. The topic asks whether the giver owns it, what a forced sale would fetch on independent valuation and recent sales, and what claims, rules or consents stand in the way. It asks whether the lender can sell out of court, what a court sale would cost in time and money, and whether the charge is registered at first rank.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Condition:** The asset belongs to the one who gives it as security, would fetch the value counted on in a forced sale, and can be taken and sold by the lender.
- **Assessment area:** The facility. **Asked of:** secures. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_COLLATERAL_001 is `single_asset`. The whole secondary source of repayment rests on this one asset.
  - OBS_LIFECYCLE_001 is `distressed`. The asset may have to be taken and sold soon.
- **Looked at again when a new source arrives:**
  - Valuation report. A new valuation changes the value counted on.
  - Registry extract. A new search can show a charge that was not there before.
  - Insurance policy. Cover is renewed each year and can lapse or change.
- **Leads to:**
  - [Other lenders](CAS_OTHER_LENDERS_001.md), when OBS_SECASSET_006 is yes. Where the holder of the claim is another lender, its rights are examined there.
  - [Insurance](CAS_COVERAGE_001.md), when OBS_SECASSET_010 is no. The party's insurance as a whole is examined there.
- **Checks:** 2 questions, 8 tests, 2 risk signals. Conditional: 3 of 12.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_SECASSET_001 | question | choice |  | What kind of asset is it? |
| OBS_SECASSET_002 | test | yes/no |  | Does a title document or a public register show the one who gives the security as the owner of the asset? |
| OBS_SECASSET_003 | test | yes/no |  | Has someone independent of the borrower and of the one who gives the security valued the asset within the ... |
| OBS_SECASSET_004 | question | number |  | What would the asset fetch in a forced sale, after the costs of the sale and after any claim that ranks ahead ... |
| OBS_SECASSET_005 | test | yes/no |  | Have assets of this kind been sold in this country in the last three years to buyers outside the business ... |
| OBS_SECASSET_006 | risk signal | yes/no |  | Does the title document or a search of the registers show any charge, lien, lease, attachment or other claim ... |
| OBS_SECASSET_011 | test | yes/no | OBS_SECASSET_006 goes against its assumption | Do the other claims found on the asset leave the lender free to take and sell it, with every one that ranks ... |
| OBS_SECASSET_007 | test | yes/no |  | Does a rule or a contract stop the lender or its security agent from holding security over the asset, or from ... |
| OBS_SECASSET_008 | risk signal | yes/no |  | Can the lender take and sell the asset without first obtaining a court judgment (a private sale, taking the ... |
| OBS_SECASSET_012 | test | yes/no | OBS_SECASSET_008 goes against its assumption | Does the forced-sale value in OBS_SECASSET_004 allow for the time and the costs that counsel expects a sale ... |
| OBS_SECASSET_009 | test | yes/no |  | Is the lender's security over the asset registered, or otherwise made effective against other creditors, at ... |
| OBS_SECASSET_010 | test | yes/no | OBS_SECASSET_001 is `real_estate`; or OBS_SECASSET_001 is `equipment`; or OBS_SECASSET_001 is `inventory` | Is the asset insured against loss and damage for at least its replacement value, and is the lender named on ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** The topic is asked of each `secures` relationship, which OBS_SECPKG_001 and OBS_COLLATERAL_001 call for. OBS_SECASSET_001 records the kind of asset and gates only the insurance test, OBS_SECASSET_010. Any answer to OBS_SECASSET_002 calls for an `owns` relationship to the owner. OBS_SECASSET_004 gives the forced-sale figure that OBS_SECPKG_006 adds up in [CAS_SECURITY_PACKAGE_001](CAS_SECURITY_PACKAGE_001.md). A yes to OBS_SECASSET_006 is a risk signal: it opens OBS_SECASSET_011, which asks whether the claims found leave the lender free to sell and are deducted in the forced-sale value, and it leads to [CAS_OTHER_LENDERS_001](CAS_OTHER_LENDERS_001.md) where the holder is a lender. A no to OBS_SECASSET_008 is a risk signal: it opens OBS_SECASSET_012, which asks whether the forced-sale value allows for the time and costs of a sale through the courts. Registration (OBS_SECASSET_009) is due by the legal stage and insurance by disbursement. After a new valuation, registry extract or insurance policy, the tool says to review the topic.

**In the paper's terms.** A [necessary condition](../reference/testable-statement.md), observed: title, other claims, legal obstacles and registration are settled by documents, registers and counsel. The forced-sale value in OBS_SECASSET_004 is modelled, under an assumed discount and time of sale, and OBS_SECASSET_012, which compares that assumption with counsel's estimate, is the one test that rests on it. At stake is the lender's recovery on the secondary source of repayment. OBS_SECASSET_001 and OBS_SECASSET_004 are questions. OBS_SECASSET_002, OBS_SECASSET_003, OBS_SECASSET_005, OBS_SECASSET_007, OBS_SECASSET_009, OBS_SECASSET_010, OBS_SECASSET_011 and OBS_SECASSET_012 are [tests](../reference/test.md). OBS_SECASSET_006 and OBS_SECASSET_008 are [risk signals](../reference/risk-signal.md): another claim on the asset, or the need for a court, leaves the statement possibly true, and the test each opens settles it. The earlier reading took three more as risk signals; they stay tests. OBS_SECASSET_003: without a recent independent valuation the value counted on is not shown, and the only test that could settle it is a new valuation, which is this check answered again. OBS_SECASSET_005: no buyers outside the business, or prices below the value counted on, is the evidence against the value itself. OBS_SECASSET_009: a no covers security that does not hold against other creditors, which contradicts the statement. OBS_SECASSET_010 stays a test, not a [mitigation check](../reference/mitigation-measure.md): no risk signal in the topic shows a loss that it would answer, and without it the value counted on is not shown to last for the life of the loan.

**What its tests can and cannot establish.** A yes to OBS_SECASSET_003 shows that a valuation exists, not that its figure is right. The figure in OBS_SECASSET_004 holds only for the sale time assumed, and OBS_SECASSET_012 checks that time only where a court is needed. A no to OBS_SECASSET_006 counts only for the registers and courts searched (paper, Annex A.3), and a yes to OBS_SECASSET_011 only for the claims found. A no to OBS_SECASSET_007 rests on what counsel reviewed. Title is shown at one date, and a pool of receivables or stock changes its members: OBS_SECASSET_002 holds for the pool as listed on that date.

**History.** Since version 4, a dropped check of version 3 is asked in OBS_SECASSET_006 and OBS_SECPKG_007 (CHANGES.md, version 4.0.1). The rebuild gave the topic its statement type and basis, made OBS_SECASSET_006 and OBS_SECASSET_008 risk signals with the new tests OBS_SECASSET_011 and OBS_SECASSET_012, and said what not knowing means for each test (CHANGES.md, version 5.0.0).

**Open points.**

- Not built: splitting OBS_SECASSET_009 into a test on whether the security holds against other creditors and a risk signal on rank. The split would need a new check beside 009 that asks its first half again; rank across the package is asked in OBS_SECPKG_007. As it stands, a lender that takes a lower rank on purpose answers 009 no and the topic has an adverse finding.
- The statement joins title and the power to sell, which are observed, with the forced-sale value, which rests on a model. Whether to split it is for the whole framework.
- By its note, land held under a lease or concession is answered no to OBS_SECASSET_002. To confirm: whether a charge over such a right should count.
- To confirm: OBS_SECASSET_011, a new test on whether the other claims found leave the sale and the value counted on intact, and its note that a claim whose release is a condition of the first drawing counts as gone.
- To confirm: OBS_SECASSET_012, a new test on whether the forced-sale value allows for the time and costs of a sale through the courts, including a lower price at a court auction.
- To confirm: OBS_SECASSET_006 and OBS_SECASSET_008 as risk signals rather than tests.
- To confirm: OBS_SECASSET_003, OBS_SECASSET_005 and OBS_SECASSET_009, which the earlier reading took as risk signals, kept as tests for the reasons above.

**Sources.**

- Paper, sections 4 to 6, Annex A.1, Annex A.3.
- CHANGES.md, versions 4.0.1 and 5.0.0.
