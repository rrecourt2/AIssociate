---
title: Owner and group
about: CAS_GROUP_LINK_001
---

# Owner and group

<!-- build:begin description -->
Ownership can work in either direction. A strong owner may put money in when the company is short, while an indebted holding company may need cash from the business it owns. The topic asks which way the tie runs, whether the owner can and would help, what stops cash moving up, and whether cash was taken out when the company could least afford it.
<!-- build:end -->

## Which way the tie runs

A lender looks at an owner for one of two opposite reasons. Either the owner stands behind the company, expected to put in equity or a subordinated loan when the company runs short, to cover a cost overrun or to guarantee the loan. Or the lender is owed by the owner itself, a holding company or a sponsor, which services its debt from the dividends, fees and intercompany loans the company sends up. Some deals rest on both, and most ties in a chain of owners carry nothing anyone counts on. The direction comes first because the same fact reads differently from each side: a covenant that stops the company paying dividends protects a lender to the company and starves a lender to the owner.

## Support from above

Support is worth what the owner would actually do on a bad day. Only a written commitment, a guarantee or a signed undertaking to inject funds, can usually be enforced; a comfort letter often amounts to goodwill, depending on its wording and the governing law. Beyond that, an owner needs a reason to pay: the company is a large part of its assets or revenue, its default would trigger a cross-default in the owner's own loans, or its failure would damage the owner's name or licence. A company that is small, new, in a side business or up for sale gives its owner little reason to stay. So does what it did the last time the company was short, and so do its means, read in its own accounts: consolidated accounts add the company's cash and debt to the owner's and can make a thin owner look comfortable.

The record also shows what has gone the other way. An owner that took dividends, fees or loans out of the company in a year of losses or late payments has shown whose interest comes first. A cash pool raises the same concern more quietly, because the company's balance becomes an amount due from the group, hardest to recover when the group is under strain.

## Cash from below

Where a loan is repaid from cash coming up, three things stand in the way. The company's own lenders are paid first. Rules limit what it may pay up: distributable reserves, a regulator's approval, exchange control, a minority shareholder's veto, a lock-up in its own loans. And a dividend is shared with the other shareholders and taxed before it arrives.

Take a holding company that owns 60% of a cement producer and needs 12 million a year from it, where dividends bear a 10% withholding tax. The producer must pay out about 22 million (12 divided by 0.6 and again by 0.9) for 12 million to arrive. If in its weakest recent year it had 18 million left after its own debt service, that looks ample against 12 million and falls 4 million short of what has to be paid out. Almost every company has some limit on distributions, so a limit alone says little; what matters is whether what it leaves covers both sets of lenders in a weak year.

The remedies differ by side. A lender to the company asks for limits on dividends, on loans to the group and on cash pooling, signed by the company itself. For a lender to the owner those limits hold back its own source of repayment, and the answer is a direct claim on the company: a guarantee, security over its assets, or the company as co-borrower. A pledge of the company's shares is not one. It puts the lender in the owner's place, behind every creditor of the company.

## How the framework examines it

What is tested is an assumption about how the tie behaves under strain. A first question, which way the tie is counted on, opens most of the rest, so 14 of the 16 checks are conditional; the risk signal on the owner's own debt, serviced from the company, is asked of every tie, even one counted on neither way. Where support comes down, four tests ask whether the owner is bound, has a reason, a record and the means. Where cash comes up, two further risk signals, on limits to paying up and on the company's own debt, join it, and an adverse answer to any of the three leads to one modelled test on the company's weakest of its last three years. Two further tests, on cash taken out in weak years and on pooling, are asked either way. Limits on dividends, signed by the company, are asked after cash taken out, pooling, the owner's need or a failed modelled test; a direct claim on the company after a limit on paying up, the company's own debt or a failed modelled test. A payment that needs an approval counts only on the analyst's judgment.

<!-- build:begin glance -->
- **Assumption:** The tie works as the lender counts on: the owner puts money in when the company is short, cash that the owner's debt depends on can come up, and none is taken up at the lender's cost.
- **Assessment area:** Relationships. **Asked of:** owns, sponsors. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, observed.
- **Matters more when:**
  - OBS_BORROWER_001 is `holding_company`. A holding company repays from what the companies it owns send up.
  - OBS_BORROWER_001 is `spv`. A special-purpose borrower has only what its sponsor puts in.
  - OBS_LIFECYCLE_001 is `distressed`. In distress an owner decides whether to put money in or to take it out.
- **Looked at again when a new source arrives:**
  - Shareholder agreement. A new or changed shareholder agreement can change who must put money in and who can block a dividend.
  - Audited financial statements. New accounts show dividends, loans to the owner and the owner's own means at a new date.
- **Leads to:**
  - [Other lenders](CAS_OTHER_LENDERS_001.md), when OBS_GROUP_007 is yes. The company's lenders are paid before the owner, and so before a lender to the owner.
  - [Related parties](CAS_RELATED_PARTY_001.md), when OBS_GROUP_008 is yes. Cash taken out by the owner is a dealing with a related party, and there may be more.
  - [Covenants](CAS_COVENANT_DESIGN_001.md), when OBS_GROUP_MIT_001 is no. Limits on dividends and on loans to the group belong in the covenants.
- **Checks:** 4 questions, 7 tests, 3 risk signals, 2 mitigation checks. Conditional: 14 of 16.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_GROUP_001 | question | choice |  | Which way does the lender rely on the tie between this owner and the company it owns or sponsors: on money ... |
| OBS_GROUP_011 | question | number | OBS_GROUP_001 is `support_from_owner`; or OBS_GROUP_001 is `cash_from_owned`; or OBS_GROUP_001 is `both` | How much debt does the owner owe on its own account (loans, bonds and leases in its own name), at the latest ... |
| OBS_GROUP_012 | question | number | OBS_GROUP_001 is `cash_from_owned`; or OBS_GROUP_001 is `both` | How much cash did the owner receive from the company in the last financial year (dividends, fees, interest, ... |
| OBS_GROUP_002 | test | yes/no | OBS_GROUP_001 is `support_from_owner`; or OBS_GROUP_001 is `both` | Has the owner bound itself in writing to support the company: by a guarantee of the loan, or by a signed ... |
| OBS_GROUP_003 | test | yes/no | OBS_GROUP_001 is `support_from_owner`; or OBS_GROUP_001 is `both` | Would the company's failure hurt the owner itself: would the owner lose about a fifth or more of its own ... |
| OBS_GROUP_004 | test | choice | OBS_GROUP_001 is `support_from_owner`; or OBS_GROUP_001 is `both` | When the company was last short of money (a loss, a cost overrun, a covenant breach, a payment it could not ... |
| OBS_GROUP_005 | test | yes/no | OBS_GROUP_001 is `support_from_owner`; or OBS_GROUP_001 is `both` | Could the owner, from its own cash and unused committed credit lines and after paying its own debt due in the ... |
| OBS_GROUP_006 | risk signal | yes/no | OBS_GROUP_001 is `cash_from_owned`; or OBS_GROUP_001 is `both` | Can anything stop or limit the company from paying dividends or lending to the owner: a rule on reserves that ... |
| OBS_GROUP_007 | risk signal | yes/no | OBS_GROUP_001 is `cash_from_owned`; or OBS_GROUP_001 is `both` | Does the company owe debt of its own (loans, bonds, leases, guarantees it has given) that is paid from its ... |
| OBS_GROUP_008 | test | yes/no | OBS_GROUP_001 is `support_from_owner`; or OBS_GROUP_001 is `cash_from_owned`; or OBS_GROUP_001 is `both` | In the last five years, did the owner take cash out of the company (dividends, loans to itself, fees, or ... |
| OBS_GROUP_009 | test | yes/no | OBS_GROUP_001 is `support_from_owner`; or OBS_GROUP_001 is `cash_from_owned`; or OBS_GROUP_001 is `both` | Is the company's cash swept into, or mixed with, the cash of the owner or the group (a cash pool, a common ... |
| OBS_GROUP_010 | risk signal | yes/no |  | Does the owner, or a holding company between the owner and the company, owe debt that it can service only ... |
| OBS_GROUP_013 | test | yes/no | OBS_GROUP_006 or OBS_GROUP_007 or OBS_GROUP_010 goes against its assumption | If the company's cash flow fell to that of its weakest of the last three financial years, would it still ... |
| OBS_GROUP_014 | question | number | OBS_GROUP_013 is answered | In the case of OBS_GROUP_013, by how much does the company's cash left after its own debt service exceed what ... |
| OBS_GROUP_MIT_001 | mitigation check | yes/no | OBS_GROUP_008 or OBS_GROUP_009 or OBS_GROUP_010 or OBS_GROUP_013 goes against its assumption | Do the lender's loan terms bind the company itself to limits on dividends, on loans and guarantees to the ... |
| OBS_GROUP_MIT_002 | mitigation check | yes/no | OBS_GROUP_006 or OBS_GROUP_007 or OBS_GROUP_013 goes against its assumption | Does the lender hold a direct claim on the company: a guarantee from it, security over its assets, or the ... |
<!-- build:end -->

Where the company has lenders of its own, their rights are examined under [Other lenders](CAS_OTHER_LENDERS_001.md). Cash taken out by the owner is a dealing with a related party, and [Related parties](CAS_RELATED_PARTY_001.md) looks for others. Limits on dividends and on loans to the group are written into [Covenants](CAS_COVENANT_DESIGN_001.md). Where the owner guarantees the loan, the promise is read under [The guarantee](CAS_GUARANTEE_001.md) and its means are tested in full under [The guarantor's capacity](CAS_GUARANTOR_CAPACITY_001.md).

## Limits and open questions

- **Owning shares is not access to cash.** Control of a company does not show that its cash can be moved up, and a strong group does not show that the owner will put money in.
- **A company that has never been short** shows nothing about its owner's conduct. That answer is recorded and does not count against the assumption.
- **The weak case is one past year.** The test takes the company's weakest of its last three years and counts only what the limits on distributions let it pay up and send abroad that year. A payment that needs an approval or another shareholder's consent rests on the analyst's judgment of why it would be given. The test settles the figures, not that judgment.
- **Thresholds are indicative.** "About a fifth" of the owner's assets or revenue, and one year of the company's debt service as the size of support, are guides that an institution can replace.
- **Three parts in one assumption.** Support coming down, cash coming up and no drain on the company are tested as one assumption. Whether to split them is undecided.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic is asked of each `owns` relationship to a party or a group and each `sponsors` relationship (FRAMEWORK.md, section 4; CHANGES.md, version 4.1.1). OBS_GROUP_001 opens the rest; OBS_GROUP_010 alone is asked of every tie, including `neither`. A yes to OBS_GROUP_006, OBS_GROUP_007 or OBS_GROUP_010 opens OBS_GROUP_013, and OBS_GROUP_014 records its headroom or shortfall. Those three are [risk signals](../reference/risk-signal.md) because a limit, the company's own lenders or an owner's need can still leave the tie working; OBS_GROUP_013 asks whether the cash that may be paid up covers both. The page had read OBS_GROUP_002, OBS_GROUP_003, OBS_GROUP_005 and OBS_GROUP_009 as risk signals. They stay [tests](../reference/test.md): no test a lender can answer shows that an unbound owner, or one with little to lose, will pay all the same; an owner without the means cannot put money in; and a pooled balance bites when the company or the owner is weak, so a test in normal times would not settle it. OBS_GROUP_008 speaks of a set, and a no needs each weak year of the last five named. OBS_GROUP_MIT_001 is a remedy for a lender to the company. OBS_GROUP_MIT_002 is a transfer, and where the loan is to the company it does not answer a shortfall under OBS_GROUP_013. See also [inferences that must not be drawn](../reference/limits-of-inference.md).

**History.** OBS_GROUP_010 was new in version 4.0.1, OBS_GROUP_011 and OBS_GROUP_012 in 4.1.0, and since 4.1.1 OBS_GROUP_011 is asked in either direction (CHANGES.md, versions 4.0.1 to 4.1.1). The rebuild gave the topic its statement type and basis, made OBS_GROUP_007 and OBS_GROUP_010 risk signals tested by the new OBS_GROUP_013, added OBS_GROUP_014, and gave each test a meaning for unknown and, where a no could mean nobody looked, the search behind it. Its final review made OBS_GROUP_006 a risk signal too: almost every company has some limit on what it may pay up, so a yes had given an adverse finding on nearly every deal relying on cash coming up. OBS_GROUP_013 now counts what the limits leave (CHANGES.md, version 5.0.0).

**Open points.**

- The assumption joins three parts: support coming down, cash coming up, and no drain. A split into a topic of its own on cash coming up was built in the rebuild and taken back after its final review: a shortfall then read, for a lender to the company, as the failure of an assumption that lender does not rely on. Whether to split is for the owner and someone who does credit work.
- Not built: marking OBS_GROUP_002, OBS_GROUP_003, OBS_GROUP_005 and OBS_GROUP_009 as risk signals, for the reasons given above
- To confirm: OBS_GROUP_002, OBS_GROUP_003, OBS_GROUP_005 and OBS_GROUP_009 as tests, which the page had read as risk signals.
- To confirm: OBS_GROUP_013, a new test, and its case: the weakest of the company's last three years, cash from operations less the capital spending needed to keep the business running, against twelve months of debt service, the weakest year of the lender's base case where there is no history, only what the limits of OBS_GROUP_006 allow counted, a limit that follows a default or a broken ratio counted where that year's figures would bring it about, an approval or a consent counted only where the reason shows why it would be given, and a dividend grossed up for the share of other shareholders and for tax withheld.
- To confirm: OBS_GROUP_006, OBS_GROUP_007 and OBS_GROUP_010 as risk signals. A yes no longer gives the topic an adverse finding; OBS_GROUP_013 does if it fails.
- To confirm: "about a fifth" in OBS_GROUP_003 and one year of debt service in OBS_GROUP_005 as guides.

**Sources.** Methodology paper, sections 4 to 6, and Annexes A.1 and A.3. FRAMEWORK.md, section 4. CHANGES.md, versions 4.0.1, 4.1.0, 4.1.1, 4.5.0 and 5.0.0.
