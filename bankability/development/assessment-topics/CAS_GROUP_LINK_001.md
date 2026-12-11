---
title: Owner and group
about: CAS_GROUP_LINK_001
---

# Owner and group

<!-- build:begin description -->
Ownership can work in either direction. A strong owner may put money in when the company is short, while an indebted holding company may need cash from the business it owns. The topic asks which way the tie runs, whether the owner can and would help, what stops cash moving up, and whether cash was taken out when the company could least afford it.
<!-- build:end -->

## How the framework examines it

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

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** It is asked of each `owns` relationship to a party or a group, and each `sponsors` relationship (FRAMEWORK.md, section 4; CHANGES.md, version 4.1.1). OBS_GROUP_001, on which way the lender relies on the tie, opens the rest. OBS_GROUP_011 and OBS_GROUP_012 record what the owner owes on its own account and what it received from the company. For support coming down, OBS_GROUP_002 to OBS_GROUP_005 ask whether the owner is bound, has a reason, a record and the means. For cash coming up, OBS_GROUP_006 and OBS_GROUP_007 ask what stands in the way. Unless the answer is neither, OBS_GROUP_008 and OBS_GROUP_009 ask whether cash has left or is pooled. OBS_GROUP_010 is asked of every tie. A yes to OBS_GROUP_006, OBS_GROUP_007 or OBS_GROUP_010 opens OBS_GROUP_013: in the company's weakest of its last three years, would its cash, as far as the limits of OBS_GROUP_006 let it be paid up, cover first its own debt service and then what the owner's debt needs from it? OBS_GROUP_014 records the headroom or shortfall in that case. OBS_GROUP_MIT_001 (the lender's terms bind the company to limits on what the owner can take) is opened by OBS_GROUP_008, OBS_GROUP_009, OBS_GROUP_010 or OBS_GROUP_013 going wrong; OBS_GROUP_MIT_002 (a direct claim on the company) by OBS_GROUP_006, OBS_GROUP_007 or OBS_GROUP_013.

**In the paper's terms.** A [resilience assumption](../reference/testable-statement.md), observed. It is about what the owner and the company will do when the company is short, which is a statement about the future; a failed test shows how repayment might fail and does not by itself rule it out. Repayment to a lender of the company or of the owner is at stake. Its tests rest on accounts, agreements and registers. OBS_GROUP_013 is modelled: a weak case calculated from past accounts, or from the lender's base case where there are none. OBS_GROUP_001, OBS_GROUP_011, OBS_GROUP_012 and OBS_GROUP_014 are [questions](../reference/discovery.md). OBS_GROUP_002 to OBS_GROUP_005, OBS_GROUP_008, OBS_GROUP_009 and OBS_GROUP_013 are [tests](../reference/test.md). OBS_GROUP_006, OBS_GROUP_007 and OBS_GROUP_010 are [risk signals](../reference/risk-signal.md), each tested by OBS_GROUP_013: a limit on what the company may pay up, a company with lenders of its own, or an owner that needs the company's cash, can still leave the tie working, and OBS_GROUP_013 asks whether the cash that may be paid up covers both. OBS_GROUP_MIT_001 is a remedy for a lender to the company and OBS_GROUP_MIT_002 a transfer, both [mitigation checks](../reference/mitigation-measure.md).

The page read OBS_GROUP_002, OBS_GROUP_003, OBS_GROUP_005, OBS_GROUP_006 and OBS_GROUP_009 as risk signals. OBS_GROUP_006 became one after the final review (see History). The others stay tests. For OBS_GROUP_002 and OBS_GROUP_003, no test a lender can answer shows that an owner who is not bound, or has little to lose, will pay all the same. An owner without the means (OBS_GROUP_005) cannot put money in. A pooled balance (OBS_GROUP_009) bites when the company or the owner is weak, which is when the cash is needed, so a test in normal times would not settle it.

**What its tests can and cannot establish.** Owning shares does not establish access to cash (paper, Annex A.3; see [inferences that must not be drawn](../reference/limits-of-inference.md)). OBS_GROUP_008 speaks of a set, the weak years of the last five, and a no needs each of them examined and named. A `never_short` answer to OBS_GROUP_004 shows nothing, yet counts as a test answered in the statement's favour. OBS_GROUP_013 takes one past year as the weak case, and counts only the cash that the limits of OBS_GROUP_006 let the company pay up and send out of its country in that year. A limit that forbids the payment leaves nothing to count. A payment that needs an approval or another shareholder's consent counts on the analyst's judgment of why it would be given, which the reason states; the test settles the figures, not that judgment. Limits on the company (OBS_GROUP_MIT_001) protect a lender to the company and hold back the cash a lender to the owner relies on. A guarantee or security from the company (OBS_GROUP_MIT_002) moves the reliance to that relationship, which is checked in its own right. Where the loan is to the company itself, it does not answer a shortfall under OBS_GROUP_013, which then comes from what the owner needs.

**History.** OBS_GROUP_010 was new in version 4.0.1, and OBS_GROUP_011 and OBS_GROUP_012 in 4.1.0. Since 4.1.1 OBS_GROUP_011 is asked in either direction (CHANGES.md, versions 4.0.1 to 4.1.1). The rebuild gave the topic its statement type and basis, made OBS_GROUP_007 and OBS_GROUP_010 risk signals tested by the new OBS_GROUP_013, added the margin OBS_GROUP_014, and gave each test a meaning for unknown and, where a no could mean nobody looked, the search behind it. The final review of the rebuild made OBS_GROUP_006 a risk signal as well: almost every company has some limit on what it may pay up, so a yes had given the topic an adverse finding on nearly every deal where the lender relies on cash coming up. OBS_GROUP_013 now counts what the limits leave (CHANGES.md, version 5.0.0).

**Open points.**

- The statement joins three: support coming down, cash coming up, and no drain. A split into a topic of its own on cash coming up was built in the rebuild and taken back after its final review: a shortfall then read, for a lender to the company, as the failure of a statement that lender does not rely on. Whether to split is for the owner and someone who does credit work.
- Not built: marking OBS_GROUP_002, OBS_GROUP_003, OBS_GROUP_005 and OBS_GROUP_009 as risk signals, for the reasons above.
- To confirm: OBS_GROUP_002, OBS_GROUP_003, OBS_GROUP_005 and OBS_GROUP_009 as tests, which the page had read as risk signals.
- To confirm: OBS_GROUP_013, a new test, and its case: the weakest of the company's last three years, cash from operations less the capital spending needed to keep the business running, against twelve months of debt service, the weakest year of the lender's base case where there is no history, only what the limits of OBS_GROUP_006 allow counted, a limit that follows a default or a broken ratio counted where that year's figures would bring it about, an approval or a consent counted only where the reason shows why it would be given, and a dividend grossed up for the share of other shareholders and for tax withheld.
- To confirm: OBS_GROUP_006, OBS_GROUP_007 and OBS_GROUP_010 as risk signals. A yes no longer gives the topic an adverse finding; OBS_GROUP_013 does if it fails.
- To confirm: "about a fifth" in OBS_GROUP_003 and one year of debt service in OBS_GROUP_005 as guides.

**Sources.**

- Paper, sections 4 to 6, and Annexes A.1 and A.3.
- FRAMEWORK.md, section 4.
- CHANGES.md, versions 4.0.1, 4.1.0, 4.1.1, 4.5.0 and 5.0.0.
