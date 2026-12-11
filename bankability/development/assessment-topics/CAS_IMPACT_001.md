---
title: Impact and additionality
about: CAS_IMPACT_001
---

# Impact and additionality

<!-- build:begin description -->
Development lenders are expected to finance what commercial money would not, and to show a benefit that can be measured. The topic asks who gains and how, what the lender adds besides money, whether commercial banks or investors would fund the same purpose, and whether each impact claimed has a baseline, a target and a data source. It also covers Paris alignment, climate finance and the participation of women.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Condition:** The loan makes possible something that would not happen without the lender, the impact claimed for it can be measured, and nothing it finances runs against the lender's climate commitment.
- **Assessment area:** Environmental, social and impact. **Asked of:** deal. **Ideally by:** Concept note.
- **Statement type:** necessary condition, observed.
- **Applies only when:** OBS_ESG_MANDATE_001 is `dfi_impact`.
- **Matters more when:**
  - OBS_INVESTOR_ROLE_002 is yes. Where other financing is in place, the question is what this lender adds to it.
  - OBS_LIFECYCLE_001 is `established`. An established business is the most likely to have offers from commercial lenders.
  - OBS_SECTOR_001 is `financial_institution`. Money lent to a financial institution mixes with its other funds, so the impact has to be traced to the loans it then makes.
- **Looked at again when a new source arrives:**
  - Term sheet. An offer from another financier bears directly on whether the lender is needed.
- **Looked at again when another check is answered:**
  - OBS_INVESTOR_ROLE_002 is yes. Other financing that comes to light changes what the lender adds.
- **Leads to:**
  - [Development outcomes reached](CAS_OUTCOME_TARGET_001.md), when OBS_IMPACT_009 is yes. Once every impact has a baseline, a target and a date, whether each is reached by its date is tested at monitoring.
- **Checks:** 4 questions, 1 risk signal, 3 tests. Conditional: 1 of 8.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_IMPACT_006 | question | text |  | Who is better off because of what the loan finances, in what way, and about how many are they? |
| OBS_IMPACT_007 | question | text |  | What does the lender add besides money: for example higher environmental, social or governance standards, ... |
| OBS_IMPACT_008 | risk signal | yes/no |  | Has a commercial bank or investor offered the borrower financing for the same purpose with a tenor, a ... |
| OBS_IMPACT_013 | test | yes/no | OBS_IMPACT_008 goes against its assumption | Can the borrower itself obtain financing for the same purpose from commercial banks or investors, with a ... |
| OBS_IMPACT_009 | test | yes/no |  | Does every impact claimed have an indicator with a baseline figure, a target, a date and a named source of ... |
| OBS_IMPACT_010 | test | yes/no |  | Does the loan finance any activity that the lender treats as not aligned with the Paris Agreement? |
| OBS_IMPACT_011 | question | number |  | What share of the loan amount counts as climate finance, for mitigation or adaptation, under the method the ... |
| OBS_IMPACT_012 | question | yes/no |  | Are figures available for the share of women among the owners, the board and senior management, the employees ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** The topic is asked once, of the deal, and applies only where OBS_ESG_MANDATE_001 in [CAS_ES_SCREENING_001](CAS_ES_SCREENING_001.md) says the lender's mandate asks for a development impact (dfi_impact). Until that is answered its checks show as awaiting an earlier answer; an answer recorded meanwhile still counts. An institution whose mandate always asks for impact, or which holds a climate commitment whatever the mandate answer, can make the topic apply to every deal in its own adjustments, with a change that takes off `applies_when` (bankability/README.md, "Change it"; [customising the framework](../reference/customising-the-framework.md)). Two text questions open it: who is better off, and how many (OBS_IMPACT_006), and what the lender adds besides money (OBS_IMPACT_007). OBS_IMPACT_008 asks whether commercial money is on offer for the purpose, to the borrower or to comparable borrowers in its market. A yes opens OBS_IMPACT_013: can this borrower itself get financing on terms on which the investment could go ahead. Two more tests ask whether every benefit has an indicator, baseline, target and data source (OBS_IMPACT_009), and whether anything financed is out of line with the Paris Agreement by the lender's method (OBS_IMPACT_010, due at screening). OBS_IMPACT_011 and OBS_IMPACT_012 are questions. A yes to OBS_IMPACT_009 leads to [CAS_OUTCOME_TARGET_001](CAS_OUTCOME_TARGET_001.md), which tests at monitoring whether each outcome reaches its target by its date.

**In the paper's terms.** A [necessary condition](../reference/testable-statement.md), observed, in three parts. At stake is the lender's development and climate mandate, not repayment (paper, section 3). OBS_IMPACT_006, OBS_IMPACT_007, OBS_IMPACT_011 and OBS_IMPACT_012 are [discovery](../reference/discovery.md). OBS_IMPACT_008 is a [risk signal](../reference/risk-signal.md): loans to comparable borrowers leave the statement possibly true, and its test OBS_IMPACT_013 settles it for this borrower. An offer to this borrower, which OBS_IMPACT_008 also catches, answers OBS_IMPACT_013 yes at once. OBS_IMPACT_013, OBS_IMPACT_009 and OBS_IMPACT_010 are [tests](../reference/test.md). An earlier reading made OBS_IMPACT_009 a risk signal. It stays a test: a benefit without an indicator or a baseline cannot be measured as claimed, and setting them before the loan is a remedy, answered by OBS_IMPACT_009 again on a new date, not by another test.

**What its tests can and cannot establish.** OBS_IMPACT_008 and OBS_IMPACT_013 test only whether money is short. What OBS_IMPACT_007 records, such as higher standards, is never tested. The borrower's word that no bank would lend is [reported only](../reference/reported-only.md), and where the borrower has asked none of the banks that lend to comparable borrowers and its present banks' terms do not settle it, OBS_IMPACT_013 stays open. Whether terms would let the investment go ahead is the investment team's judgment. OBS_IMPACT_009 and OBS_IMPACT_010 speak of sets: every benefit named in OBS_IMPACT_006, and every use of the money ([test coverage](../reference/test-coverage.md)). No check here compares a reported result with its target at its date, the test the paper sets for an [outcome target](../reference/testable-statement.md) (paper, section 4; worked example D): that is CAS_OUTCOME_TARGET_001, a topic of its own. On a deal where the mandate does not ask for impact, none of these tests is asked, and OBS_IMPACT_010 with it; until the mandate is known they wait: a lender whose mandate answer is integration but which holds a climate commitment is not asked about alignment with the Paris Agreement unless its own adjustments make the topic apply. OBS_IMPACT_010 rests wholly on the lender's method, which the framework does not hold, and is a classification by the lender's specialist.

**History.** The rebuild gave the topic its statement type and basis, made OBS_IMPACT_008 a risk signal with the new test OBS_IMPACT_013 on this borrower, and gave OBS_IMPACT_009 and OBS_IMPACT_010 an answer for not knowing and a note on the set each covers (CHANGES.md, version 5.0.0). The rebuild of the whole framework then made the topic apply only where the lender's mandate asks for impact (OBS_ESG_MANDATE_001 is dfi_impact), so that a commercial lender is no longer asked about additionality, and led a yes to OBS_IMPACT_009 to the new outcome-target topic CAS_OUTCOME_TARGET_001 (CHANGES.md, version 5.0.0).

**Open points.**

- The paper keeps impact targets, attribution, additionality and compliance apart (paper, Annex B). This topic joins three parts, so one adverse answer gives the whole topic an adverse finding. A split is for the whole framework to decide.
- OBS_IMPACT_011 and OBS_IMPACT_012 serve the lender's own reporting. A practitioner should confirm whether they belong in a lender's own adjustments.
- To confirm: OBS_IMPACT_008 as a risk signal, and OBS_IMPACT_013 as its test, including what evidence about the borrower a no needs, and that the check stays open where neither the banks it asked nor its present banks' terms settle it.
- To confirm: that a missing indicator, baseline, target or data source at diligence is a finding against the statement (OBS_IMPACT_009), to be answered again once set.
- To confirm: that the topic applies only where the mandate is dfi_impact, and not also on integration, where a lender may still hold a climate commitment that OBS_IMPACT_010 tests.

**Sources.**

- Paper, sections 3, 4 and 5; worked example D; Annex B.

