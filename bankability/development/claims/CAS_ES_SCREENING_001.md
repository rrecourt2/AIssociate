---
title: E&S screening
about: CAS_ES_SCREENING_001
---

# E&S screening

## What it is

The lender relies on the deal holding no activity that an exclusion list binding on it forbids, and on its environmental and social risk being one the lender may take on. One excluded activity anywhere in the business shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** No activity of the business is on an exclusion list that applies to the deal, and the environmental and social risk of the deal is of a kind the lender can assess and take on.
- **Pillar:** Environmental, social and impact. **Asked of:** deal. **Ideally by:** Screening.
- **Checks:** 3 questions, 4 tests, 1 mitigant. With a condition of their own: 2 of 8.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_ESG_MANDATE_001 | question | choice |  | What does the lender's own mandate require on environmental, social and impact matters: nothing beyond the ... |
| OBS_ESG_MANDATE_003 | question | text |  | Which exclusion lists apply to the deal: the lender's own, and any list of those who fund the lender, of ... |
| OBS_ES_001 | test | yes/no |  | Does the business that the loan finances, including the companies the borrower controls, carry on any ... |
| OBS_ES_002 | question | choice |  | Which environmental and social topics arise from what the business does and from where it does it? |
| OBS_ES_003 | test | yes/no |  | Is any site of the business, or the source of any of its main raw materials, in an area of armed conflict, in ... |
| OBS_ES_004 | test | choice |  | Which environmental and social risk category does the lender give the deal: A, B, C or FI? |
| OBS_ES_006 | test | yes/no | OBS_ES_004 is `FI` | Does the financial intermediary screen the loans it makes against an exclusion list and for environmental and ... |
| OBS_ES_005 | mitigant | yes/no | OBS_ES_003 or OBS_ES_004 goes against its assumption | Has a specialist who is independent of the borrower assessed the deal against the environmental and social ... |
<!-- build:end -->

## What we know

**How it is tested today.** The indicator is asked once, of the deal, by screening. Two questions about the lender open it: its mandate (OBS_ESG_MANDATE_001) and the exclusion lists that apply (OBS_ESG_MANDATE_003). OBS_ES_001 goes through those lists against the business. OBS_ES_002 names the topics that arise. A yes to OBS_ES_003, on the setting, or category A in OBS_ES_004 goes against the claim and asks OBS_ES_005, an independent assessment. Category FI asks OBS_ES_006, on the intermediary's own screening.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed. At stake are the lender's obligations under its mandate and its funders' lists. This is the paper's [baseline screening](../concepts/baseline-screening.md), opened by a [requirement](../concepts/requirement.md) before any exposure is known (paper, section 3). OBS_ESG_MANDATE_001, OBS_ESG_MANDATE_003 and OBS_ES_002 are [discovery](../concepts/discovery.md). OBS_ES_001 is the [claim test](../concepts/claim-test.md). OBS_ES_003, OBS_ES_004 and OBS_ES_006 are [risk signals](../concepts/risk-signal.md): a flagged setting, a category A deal or an intermediary that does not screen each leaves the claim possibly true. Today each marks it challenged. OBS_ES_005 is listed as a [mitigant](../concepts/mitigant.md), yet it is further investigation.

**What its tests can and cannot establish.** The claim speaks of a finite set: each activity of the business and the companies it controls, against each item of each applicable list. A no to OBS_ES_001 verifies it only when every list named in OBS_ESG_MANDATE_003 was gone through against revenue, licences and products, with the search recorded ([coverage](../concepts/coverage.md); paper, section 6, "What a test can establish"). A list not named is not checked. A yes or no hides the share of revenue, which decides the answer where a list sets a limit.

**History.** A separate indicator on the lender's mandate was dropped and its checks moved here. OBS_ESG_MANDATE_003 became a text answer, and a review added OBS_ES_006 for loans to banks (CHANGES.md, version 4.0.1).

## Assumptions and open points

- Proposal: let OBS_ES_001 wait for OBS_ESG_MANDATE_003, against whose lists its note says it is answered.
- OBS_ESG_MANDATE_001 says how deep the pillar goes, but opens no check. [CAS_IMPACT_001](CAS_IMPACT_001.md) is asked whatever its answer.
- Proposal: let OBS_ES_003, OBS_ES_004 and OBS_ES_006 call for OBS_ES_005 without marking the claim challenged.
- Of the seven topics in OBS_ES_002, cultural heritage has no check in the list, and biodiversity only OBS_SUPPLYCHAIN_002, which waits for an agribusiness or a flag in OBS_ES_003.
- A practitioner should confirm whether the lender's own category, in OBS_ES_004, belongs in a test of the deal.

## Sources

- Paper, sections 3, 5 and 6 ("What a test can establish").
- CHANGES.md, version 4.0.1.

