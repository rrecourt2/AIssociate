---
title: E&S screening
about: CAS_ES_SCREENING_001
---

# E&S screening

<!-- build:begin description -->
Every deal is first screened for activities its financiers will not fund and for the environmental and social risk it carries. The topic asks which exclusion lists apply and whether any activity of the business is on them, which issues arise from what it does and where, what risk category follows, and whether an independent specialist has assessed it. A bank is asked how it screens the loans it makes.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Condition:** No activity of the business is on an exclusion list that applies to the deal, and the environmental and social risk of the deal is of a kind the lender can assess and take on.
- **Assessment area:** Environmental, social and impact. **Asked of:** deal. **Ideally by:** Screening.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_LIFECYCLE_001 is `greenfield`. A new site brings land, construction and permits that an operating business has behind it.
  - OBS_SECTOR_002 is `agribusiness`. Land conflict, forest clearing and child labour are most common in farming and in its supply.
  - OBS_SECTOR_001 is `financial_institution`. The risk sits in the loans the borrower itself makes, which the lender does not see one by one.
- **Looked at again when a new source arrives:**
  - ESIA report. An impact assessment can show effects that change the category.
  - Adverse media screen. Press reports can show an activity or a setting that was not mentioned.
- **Looked at again when another check is answered:**
  - OBS_CAPEX_PLAN_001 is yes. An expansion can bring new land, new effects and a higher category.
- **Leads to:**
  - [Impact and additionality](CAS_IMPACT_001.md), when OBS_ESG_MANDATE_001 is `dfi_impact`. A lender with an impact mandate has to show that it is needed and what the loan achieves.
  - [Environment](CAS_ENVIRONMENTAL_001.md), when OBS_ES_002 is `pollution`. Permits, incidents and contamination are tested there for each party.
  - [Labour and community](CAS_SOCIAL_001.md), when OBS_ES_002 is `community_health_and_safety`. Complaints from neighbours and the conduct of guards are tested there.
  - [Land and supply chain](CAS_LAND_SUPPLY_CHAIN_001.md), when OBS_ES_002 is `land_and_resettlement`. How the land was acquired, and from whom, is tested there.
  - [Land and supply chain](CAS_LAND_SUPPLY_CHAIN_001.md), when OBS_ES_003 is yes. Forest clearing and child or forced labour are tested there, site by site and supplier by supplier.
  - [Country](CAS_COUNTRY_RISK_001.md), when OBS_ES_003 is yes. Armed conflict is also a risk to the operations and to repayment.
- **Checks:** 3 questions, 3 tests, 2 risk signals. Conditional: 2 of 8.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_ESG_MANDATE_001 | question | choice |  | What does the lender's own mandate require on environmental, social and impact matters: nothing beyond the ... |
| OBS_ESG_MANDATE_003 | question | text |  | Which exclusion lists apply to the deal: the lender's own, and any list of those who fund the lender, of ... |
| OBS_ES_001 | test | yes/no |  | Does the business that the loan finances, including the companies the borrower controls, carry on any ... |
| OBS_ES_002 | question | choice |  | Which environmental and social topics arise from what the business does and from where it does it? |
| OBS_ES_003 | risk signal | yes/no |  | Is any site of the business, or the source of any of its main raw materials, in an area of armed conflict, in ... |
| OBS_ES_004 | risk signal | choice |  | Which environmental and social risk category does the lender give the deal: A, B, C or FI? |
| OBS_ES_006 | test | yes/no | OBS_ES_004 is `FI` | Does the financial intermediary screen the loans it makes against an exclusion list and for environmental and ... |
| OBS_ES_005 | test | yes/no | OBS_ES_003 or OBS_ES_004 goes against its assumption | Has a specialist who is independent of the borrower assessed the deal against the environmental and social ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** The topic is asked once, of the deal, ideally by screening, and OBS_ES_005 and OBS_ES_006 by due diligence. Two questions ask the lender's mandate (OBS_ESG_MANDATE_001) and the exclusion lists that apply (OBS_ESG_MANDATE_003). OBS_ES_001 goes through those lists against the business. OBS_ES_002 names the E&S topics that arise. A yes to OBS_ES_003, on the setting, or category A in OBS_ES_004 is a risk signal and asks OBS_ES_005: has a specialist independent of the borrower assessed the deal against the lender's standard, covering every E&S topic and each flagged site and supply region, with a visit to each flagged site of the business? The supply from a flagged region is traced in [CAS_LAND_SUPPLY_CHAIN_001](CAS_LAND_SUPPLY_CHAIN_001.md). Category FI asks OBS_ES_006, on the intermediary's own screening.

**In the paper's terms.** A [necessary condition](../reference/testable-statement.md), observed (`statement_type: necessary_condition`, `basis: observed`). At stake are the lender's obligations under its mandate and its funders' lists. This is [initial screening](../reference/initial-screening.md) (the paper's baseline screening), opened by a [requirement](../reference/requirement.md) before any exposure is known (paper, section 3). OBS_ESG_MANDATE_001, OBS_ESG_MANDATE_003 and OBS_ES_002 are [discovery](../reference/discovery.md). OBS_ES_001 is the [test](../reference/test.md) of the first half, on excluded activities. OBS_ES_003 and OBS_ES_004 are [risk signals](../reference/risk-signal.md): a flagged setting or category A leaves the statement possibly true, and both open OBS_ES_005, the test of the second half, which an ordinary deal answers from the independent E&S review by due diligence. OBS_ES_005 is no longer a [mitigation check](../reference/mitigation-measure.md): it neither removes, absorbs nor shifts the risk, it assesses it. OBS_ES_006 stays a test, though this page read it as a risk signal: an intermediary that does not screen its own lending leaves the lender unable to assess the risk in loans it does not see, and the framework holds no further test that could show otherwise.

**What its tests can and cannot establish.** The statement speaks of a finite set: each activity of the business and the companies it controls, against each item of each applicable list. A no to OBS_ES_001 verifies it only when every list named in OBS_ESG_MANDATE_003 was gone through, with the search recorded ([test coverage](../reference/test-coverage.md); paper, section 6, "What a test can establish"). A list not named is not checked. Where a list sets a limit on the share of revenue, the share decides the answer and is recorded only in the entry. A yes to OBS_ES_005 establishes that the risk was assessed against the lender's standard, not that the business meets it: the gaps the assessment finds are tested in [CAS_ENVIRONMENTAL_001](CAS_ENVIRONMENTAL_001.md), [CAS_SOCIAL_001](CAS_SOCIAL_001.md) and [CAS_LAND_SUPPLY_CHAIN_001](CAS_LAND_SUPPLY_CHAIN_001.md). Whether the lender may "take on" the risk is in part its own policy, which the statement does not separate from the evidence (paper, section 5, "Keep the assessment separate from the decision").

**History.** Version 4.0.1 dropped the topic on the lender's mandate and moved its checks here, but for one whose answer nothing used. OBS_ESG_MANDATE_003 became a text answer, and a review added OBS_ES_006 for a financial intermediary (CHANGES.md, version 4.0.1). The rebuild gave the topic its statement type and basis, made OBS_ES_003 and OBS_ES_004 risk signals tested by OBS_ES_005, turned OBS_ES_005 from a mitigation check into a test, and gave the tests what not knowing means (CHANGES.md, version 5.0.0).

**Open points.**

- Proposal, not built: let OBS_ES_001 wait for OBS_ESG_MANDATE_003. Both are asked of every deal, so the wait is no condition, and the paper does not prescribe the order of checks; the why of OBS_ESG_MANDATE_003 and the note of OBS_ES_001 already tie them.
- Not built: a number question for the share of revenue of an excluded activity beside OBS_ES_001. Nothing narrows it to the deals where a listed activity is found under a list's limit; the note of OBS_ES_001 records the share.
- OBS_ESG_MANDATE_001 says how deep the assessment area goes, but opens no check. [CAS_IMPACT_001](CAS_IMPACT_001.md) is asked whatever its answer.
- The statement joins two statements: no excluded activity, and an E&S risk the lender can assess and take on. Whether to split it is decided for the whole framework.
- Of the E&S topics in OBS_ES_002, cultural heritage has no check, and biodiversity only OBS_SUPPLYCHAIN_002, which waits for an agribusiness or a flag in OBS_ES_003.
- A practitioner should confirm whether the lender's own category, in OBS_ES_004, belongs in a test of the deal.

**To confirm.**

- OBS_ES_005 as the test that OBS_ES_003 and OBS_ES_004 open: that an independent assessment covering each flagged site and supply region, with a visit to each flagged site of the business, shows that such a setting, or category A, does not put the risk beyond what the lender can assess.
- OBS_ES_003 and OBS_ES_004 as risk signals. For a lender whose own policy does not allow category A at all, an A fails the statement whatever OBS_ES_005 finds; the note of OBS_ES_004 asks to say so in the reason.
- OBS_ES_006 kept as a test, though this page read it as a risk signal.
- That a visit to each flagged site is what an independent assessment of OBS_ES_005 needs where OBS_ES_003 flags the setting. Before the rebuild, a review from documents covering every E&S topic could have been answered yes.

**Sources.**

- Paper, sections 3, 5 and 6 ("What a test can establish").
- CHANGES.md, versions 4.0.1 and 5.0.0.

