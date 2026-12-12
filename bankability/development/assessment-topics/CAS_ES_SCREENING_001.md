---
title: E&S screening
about: CAS_ES_SCREENING_001
---

# E&S screening

<!-- build:begin description -->
Every deal is first screened for activities its financiers will not fund and for the environmental and social risk it carries. The topic asks which exclusion lists apply and whether any activity of the business is on them, which issues arise from what it does and where, what risk category follows, and whether an independent specialist has assessed it. A bank is asked how it screens the loans it makes.
<!-- build:end -->

## Activities that no one will fund

Screening asks two different things and keeps them apart. The first is a plain yes or no: does the business do anything that those who finance the deal have agreed never to fund? Exclusion lists are short and blunt. Typical entries are weapons, certain forms of gambling, the trade in protected wildlife, thermal coal and activities that are illegal where they take place, and many lists tolerate an activity below a stated share of revenue. The list that binds a deal is not always only the lender's own. A development bank that funds the lender, a co-lender, or a guarantor or insurer of the loan may bring a list of its own, and where standards differ the borrower has to meet the strictest. An excluded activity that comes to light after signing can force a lender out of a loan it is not allowed to hold.

The main business seldom appears on a list. What appears is a side line: a subsidiary that trades tobacco, a plant that burns coal for its own power, a product sold to a buyer the list names. So each item is read against the revenue breakdown, the licences and the product list, for the borrower and for the companies it controls.

## How much risk, and where

The second question is one of degree: how much environmental and social risk the deal carries, and whether it can be assessed. It starts from what the business does and where. A food processor raises questions of effluent and of its workforce; a plantation, of land, forest and seasonal labour; a mine, of almost everything. Practice names these subjects after the IFC Performance Standards: labour, pollution, community health and safety, land and resettlement, biodiversity, indigenous peoples and cultural heritage.

The setting matters as much as the activity. A site or a main source of raw material in an area of armed conflict, in a country and sector publicly listed for child or forced labour, or where natural forest is still being cleared, does not mean that the business has done wrong. It means that documents from the office cannot show that it has not, and that someone has to look on the ground.

The lender then gives the deal a category. Category A is harm that is diverse, irreversible or without precedent; B is limited harm, mostly at the site, that known measures can deal with; C is little or none; FI is money passed on through a financial intermediary, where the risk sits in loans the lender never sees one by one. The category sets the depth of the work. Under the standards most development lenders follow, a category A deal needs a full impact assessment and an independent review before approval, and some lenders cannot take one at all. An impact assessment written for a national permit answers national law, not the lender's standard, and is seldom enough by itself. A bank that on-lends to small businesses is judged instead by whether it screens its own loans, and can show loans it refused or made subject to conditions.

In the Cedar Foods example, an invented dairy processor in Kenya, about 6,000 smallholder farmers deliver milk through three cooperatives, and the second production line is to go into the existing hall. The line needs no new land, which removes much of what a new site would raise. The milk, from thousands of small farms, places part of the labour and land questions with the suppliers. Nothing in the example yet says which lists apply or what category the deal has.

## How the framework examines it

The condition has two halves, and three of the eight checks are tests that can contradict it on their own. One goes through every applicable exclusion list against the business. One, asked only when the deal is category FI, asks whether the intermediary screens its own lending. The third, an independent assessment against the lender's standard, is asked only after one of two risk signals: a site or main supply in a flagged setting, or category A. Three questions record the lender's mandate, the lists that apply and the E&S subjects that arise. The category, and whether an assessment is adequate, are judgments of the lender's E&S specialist, and the record keeps who made them.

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

What the screening finds is examined further in [Environment](CAS_ENVIRONMENTAL_001.md) for permits, incidents and contamination, in [Labour and community](CAS_SOCIAL_001.md) for workers and neighbours, and in [Land and supply chain](CAS_LAND_SUPPLY_CHAIN_001.md) for how the land was acquired and where the raw materials come from, which a flagged setting opens. A lender with an impact mandate goes on to [Impact and additionality](CAS_IMPACT_001.md). Armed conflict near a site is also a risk to operations and repayment, taken up under [Country](CAS_COUNTRY_RISK_001.md).

## Limits and open questions

- **A list not named is not checked.** A finding of no excluded activity holds only for the lists named and gone through, with the search recorded. Where a list tolerates an activity below a share of revenue, the share decides, and it is kept in the reasons rather than as a figure of its own.
- **Assessed is not compliant.** An independent assessment shows that the risk has been assessed against the lender's standard, not that the business meets it. The gaps it finds are tested in the topics on environment, labour and land.
- **Policy and evidence.** Whether a lender can take on a risk is partly its own policy. A lender that does not accept category A at all fails the condition on the category alone, whatever the assessment finds, and the condition does not yet separate that decision from the evidence.
- **Two subjects without a test.** Cultural heritage has no check, and biodiversity is tested only through forest clearing in the supply chain, for an agribusiness or a flagged setting.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic is asked once, of the deal, at screening; OBS_ES_005 and OBS_ES_006 are due at diligence. It is [initial screening](../reference/initial-screening.md), opened by a [requirement](../reference/requirement.md) before any exposure is known (paper, section 3). OBS_ES_001 is answered against the lists named in OBS_ESG_MANDATE_003; their why and note tie them, not a wait. OBS_ES_003 and OBS_ES_004 are [risk signals](../reference/risk-signal.md): a flagged setting or category A leaves the condition possibly true, and both open OBS_ES_005, the test of its second half. OBS_ES_005 was a mitigation check until version 5.0.0; it neither removes, absorbs nor shifts the risk but assesses it. Since then a flagged setting needs a visit to each flagged site of the business, and supply from a flagged region is traced in [CAS_LAND_SUPPLY_CHAIN_001](CAS_LAND_SUPPLY_CHAIN_001.md). OBS_ES_006 stays a test, though the page once read it as a risk signal: no further test could show that unscreened lending is assessed. A no to OBS_ES_001 verifies the first half only when every listed item was gone through ([test coverage](../reference/test-coverage.md); paper, section 6, "What a test can establish").

**History.** Version 4.0.1 dropped the topic on the lender's mandate and moved its checks here, except one whose answer nothing used; OBS_ESG_MANDATE_003 became a text answer, and a review added OBS_ES_006 for a financial intermediary (`bankability/CHANGES.md`, version 4.0.1). Version 5.0.0 gave the topic its statement type and basis, made OBS_ES_003 and OBS_ES_004 risk signals tested by OBS_ES_005, turned OBS_ES_005 from a mitigation check into a test, and gave the tests what not knowing means (`bankability/CHANGES.md`, version 5.0.0).

**Open points.**

- Proposal, not built: let OBS_ES_001 wait for OBS_ESG_MANDATE_003. Both are asked of every deal, so the wait is no condition, and the paper does not prescribe the order of checks; the why of OBS_ESG_MANDATE_003 and the note of OBS_ES_001 already tie them.
- Not built: a number question for the share of revenue of an excluded activity beside OBS_ES_001. Nothing narrows it to the deals where a listed activity is found under a list's limit; the note of OBS_ES_001 records the share.
- OBS_ESG_MANDATE_001 says how deep the assessment area goes, but opens no check. [CAS_IMPACT_001](CAS_IMPACT_001.md) is asked whatever its answer.
- The condition joins two statements: no excluded activity, and an E&S risk the lender can assess and take on. Whether to split it is decided for the whole framework.
- Of the E&S topics in OBS_ES_002, cultural heritage has no check, and biodiversity only OBS_SUPPLYCHAIN_002, which waits for an agribusiness or a flag in OBS_ES_003.
- A practitioner should confirm whether the lender's own category, in OBS_ES_004, belongs in a test of the deal.
- To confirm: OBS_ES_005 as the test that OBS_ES_003 and OBS_ES_004 open: that an independent assessment covering each flagged site and supply region, with a visit to each flagged site of the business, shows that such a setting, or category A, does not put the risk beyond what the lender can assess.
- To confirm: OBS_ES_003 and OBS_ES_004 as risk signals. For a lender whose own policy does not allow category A at all, an A fails the condition whatever OBS_ES_005 finds; the note of OBS_ES_004 asks to say so in the reason.
- To confirm: OBS_ES_006 kept as a test, though this page read it as a risk signal.
- To confirm: that a visit to each flagged site is what an independent assessment of OBS_ES_005 needs where OBS_ES_003 flags the setting. Before the rebuild, a review from documents covering every E&S topic could have been answered yes.

**Sources.** Methodology paper, sections 3, 5 and 6 ("What a test can establish"). `bankability/CHANGES.md`, versions 4.0.1 and 5.0.0.
