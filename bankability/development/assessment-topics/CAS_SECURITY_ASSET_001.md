---
title: Asset given as security
about: CAS_SECURITY_ASSET_001
---

# Asset given as security

<!-- build:begin description -->
Ownership, value and freedom to sell make an asset good security. The topic asks whether the giver owns it, what a forced sale would fetch on independent valuation and recent sales, and what claims, rules or consents stand in the way. It asks whether the lender can sell out of court, what a court sale would cost in time and money, and whether the charge is registered at first rank.
<!-- build:end -->

## Whose asset, and what else sits on it

The first point is plain and often missed: the one who gives the security has to own the asset. Plants stand on land held by a sister company, equipment is still part-owned by its seller, and a site described as owned turns out to be held under a lease, a concession or a right of use. A charge over such a right can still have value, but it is not the same as a charge over the land. For a pool of receivables or stock, ownership is shown for the pool as listed on a date and reconciled to the books, because its members change every day.

A search of the register that belongs to the kind of asset, and of the courts, shows what else sits on it: an earlier charge, a lien, a lease, an attachment, a seller who kept title until paid. Not every such claim hurts. What matters is whether it ranks ahead of the lender, passes to a buyer, or can stop the sale. A charge that is to be released before the first drawing can be treated as gone, provided its release is made a condition of drawing and the register is searched again afterwards.

## A value that a buyer will pay

The figure that counts is what the asset would fetch in a forced sale, after the costs of the sale and after any claim that ranks ahead. Market value and book value are both higher, and neither is what a lender receives. That figure should rest on a valuation by someone independent of the borrower and the giver, made within about a year; stock, receivables and listed shares need a fresher one.

A valuation is still only an opinion. The better evidence is whether assets of this kind have in fact been sold in the country to buyers outside the business that used them, and at what prices. A plant built for one purpose or in a remote place, stock that only this business can use, receivables that customers stop paying once supply ends, and shares in the borrower itself often find no such buyer.

## Getting to the sale

Value is of no use if the lender cannot reach it. A rule may stop a foreign lender or its agent from holding a charge over land, a licence or concession may not pass to a buyer, or a consent may not yet have been given. In many jurisdictions a lender can sell out of court under a power of sale; in others it must first obtain a judgment, and a sale through the courts can take years, with auctions whose reserve price falls at each round.

Take a warehouse with a market value of 5 million. A valuer who assumes a private sale within six months might give a forced-sale value of 4 million. If counsel expects the lender to need a court, and auctions in that country typically clear at about 70 percent of market value, the sale brings 3.5 million, and court and sale costs of 10 percent leave about 3.15 million, a fifth below the figure the cover was built on.

Two practical steps complete the picture. The charge has to be registered, or otherwise made effective against other creditors, at first rank: a filing receipt shows that registration was asked for, and only the extract shows that it was made. And a physical asset has to be insured for its replacement value, with the lender named as loss payee on the policy itself, or a fire can leave it with neither the asset nor the money.

## How the framework examines it

The topic holds a condition, asked of each asset given as security. Eight of its twelve checks are tests, and any one can contradict it on its own. Six read ownership, an independent valuation, recent sales to outside buyers, a rule or contract in the way, registration at first rank, and insurance, which is asked only for land and buildings, equipment and stock. Two risk signals, another claim on the asset and the need for a court, each open one of the other two tests: whether the claim leaves the sale and the value intact, and whether the value allows for a court sale. Two questions record the kind of asset and the forced-sale value. That value is an estimate under an assumed discount and time of sale, and several answers rest on counsel's judgment.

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

The forced-sale values of all the assets are added up, and set against the most the lender can be owed, under [Security package](CAS_SECURITY_PACKAGE_001.md). Obstacles that hold for every kind of security in the country, and what lenders there have been able to enforce, are examined under [Security in law](CAS_SECURITY_LEGAL_001.md). Where a claim on the asset is held by another lender, its rights are taken up under [Other lenders](CAS_OTHER_LENDERS_001.md), and where the asset is not properly insured, the party's insurance as a whole is examined under [Insurance](CAS_COVERAGE_001.md).

## Limits and open questions

- **A valuation exists, not that it is right.** The test of an independent valuation shows that one was made within the period. The figure is borne out, if at all, by recent sales.
- **The value holds for the time of sale assumed.** That time is checked against counsel's estimate only where a court is needed.
- **Searches and reviews have edges.** A clean search counts only for the registers and courts searched, the absence of a legal obstacle only for what counsel reviewed, and title only at the date shown.
- **Guide periods.** Twelve months for a valuation and three years for comparable sales are guides, and an institution can set its own.
- **Leases, concessions and a lower rank.** Land held under a lease or concession is answered as not owned, and security taken at a lower rank on purpose gives an adverse finding. Whether either should count differently is undecided.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic is asked of each `secures` relationship, which OBS_SECPKG_001 and OBS_COLLATERAL_001 call for. OBS_SECASSET_001 gates only OBS_SECASSET_010. Any answer to OBS_SECASSET_002 calls for an `owns` relationship to the owner. OBS_SECASSET_004 gives the figure that OBS_SECPKG_006 adds up in [CAS_SECURITY_PACKAGE_001](CAS_SECURITY_PACKAGE_001.md); it is modelled, and OBS_SECASSET_012 is the one test that rests on it. OBS_SECASSET_006 and OBS_SECASSET_008 are [risk signals](../reference/risk-signal.md): another claim, or the need for a court, leaves the condition possibly true, and OBS_SECASSET_011 or OBS_SECASSET_012 settles it. The earlier reading took three more as risk signals; they stay [tests](../reference/test.md). For OBS_SECASSET_003 the only settling test would be a new valuation, which is this check answered again. A no to OBS_SECASSET_005 is the evidence against the value itself. A no to OBS_SECASSET_009 covers security that does not hold against other creditors. OBS_SECASSET_010 is a test, not a [mitigation check](../reference/mitigation-measure.md): no risk signal shows a loss that it would answer, and without it the value is not shown to last for the life of the loan (paper, sections 4 to 6; Annex A.3).

**History.** Since version 4, a dropped check of version 3 is asked in OBS_SECASSET_006 and OBS_SECPKG_007 (`bankability/CHANGES.md`, version 4.0.1). Version 5.0.0 gave the topic its statement type and basis, made OBS_SECASSET_006 and OBS_SECASSET_008 risk signals with the new tests OBS_SECASSET_011 and OBS_SECASSET_012, and said what not knowing means for each test.

**Open points.**

- Not built: splitting OBS_SECASSET_009 into a test on whether the security holds against other creditors and a risk signal on rank. The split would need a new check beside 009 that asks its first half again; rank across the package is asked in OBS_SECPKG_007. As it stands, a lender that takes a lower rank on purpose answers 009 no and the topic has an adverse finding.
- The condition joins title and the power to sell, which are observed, with the forced-sale value, which rests on a model. Whether to split it is for the whole framework.
- By its note, land held under a lease or concession is answered no to OBS_SECASSET_002. To confirm: whether a charge over such a right should count.
- To confirm: OBS_SECASSET_011, a new test on whether the other claims found leave the sale and the value counted on intact, and its note that a claim whose release is a condition of the first drawing counts as gone.
- To confirm: OBS_SECASSET_012, a new test on whether the forced-sale value allows for the time and costs of a sale through the courts, including a lower price at a court auction.
- To confirm: OBS_SECASSET_006 and OBS_SECASSET_008 as risk signals rather than tests.
- To confirm: OBS_SECASSET_003, OBS_SECASSET_005 and OBS_SECASSET_009, which the earlier reading took as risk signals, kept as tests for the reasons above.

**Sources.** Methodology paper, sections 4 to 6, Annex A.1 and Annex A.3. `bankability/CHANGES.md`, versions 4.0.1 and 5.0.0.
