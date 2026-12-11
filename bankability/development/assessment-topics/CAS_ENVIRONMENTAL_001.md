---
title: Environment
about: CAS_ENVIRONMENTAL_001
---

# Environment

<!-- build:begin description -->
Emissions, effluent, waste and contaminated land can close a site or leave a clean-up bill that nobody has funded, and harm to the environment matters in its own right. The topic looks at assessments and permits, the monitoring record and recent incidents, contamination and the provision made to clean it up, how these matters are managed, exposure to flood, drought and heat, and whether greenhouse gas emissions are measured.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Condition:** No environmental harm done by the party's operations, now or in the past, is left unremedied, could close a site, could cost more than the party has set aside, or could come back on the lender.
- **Assessment area:** Environmental, social and impact. **Asked of:** borrower, repayment_source, financed_project. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_LIFECYCLE_001 is `greenfield`. A new site needs its assessment and its permits before work starts, and has no record to be judged by.
  - OBS_SECTOR_002 is `manufacturing`. Process industry brings emissions, effluent, waste and, on old sites, contamination.
  - OBS_SECTOR_002 is `agribusiness`. Processing farm produce brings effluent and waste, and growing it the use of water and chemicals.
  - OBS_COLLATERAL_001 is `single_asset`. A site that is the only security loses its value, and may bring a clean-up cost, if it is contaminated.
- **Looked at again when a new source arrives:**
  - ESIA report. A new assessment can show harm, or a missing permit, that was not known.
  - Regulatory document. A notice, a fine or an order from an environmental authority bears directly on the statement.
- **Looked at again when another check is answered:**
  - OBS_CAPEX_PLAN_001 is yes. An expansion can need a new assessment and new permits.
- **Leads to:**
  - [Licences and regulation](CAS_REGULATORY_001.md), when OBS_ENV_003 is no. A missing environmental permit can also mean the party may not operate at all.
  - [Asset given as security](CAS_SECURITY_ASSET_001.md), when OBS_ENV_002 is yes. A contaminated site is worth less as security, and whoever takes it over may be asked to pay for the clean-up.
  - [Insurance](CAS_COVERAGE_001.md), when OBS_ENV_005 is yes. The hazards found should be set against the insurance cover.
- **Checks:** 6 tests, 2 questions, 2 mitigation checks. Conditional: 3 of 10.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_ENV_001 | test | yes/no |  | Has every environmental impact assessment that the law or the lender's risk category requires, for the ... |
| OBS_ENV_003 | test | yes/no |  | Does the party hold, in force, every environmental permit that its sites need (for example for emissions to ... |
| OBS_ENV_006 | test | yes/no |  | In the last three years, has the party had a spill, a release or another environmental incident that had to ... |
| OBS_ENV_002 | test | yes/no |  | Is soil or groundwater known or suspected to be contaminated at any site that the party owns, leases or used ... |
| OBS_ENV_007 | test | yes/no |  | Has the party named a person who answers to senior management for environmental and social matters, and does ... |
| OBS_ENV_005 | test | yes/no |  | Has the exposure of the party's main sites to flood, drought, heat, storm and rising sea level over the life ... |
| OBS_ENV_004 | question | yes/no |  | Does the party measure its greenhouse gas emissions every year, at least those from its own operations and ... |
| OBS_ENV_008 | mitigation check | yes/no | OBS_ENV_001 or OBS_ENV_003 or OBS_ENV_006 or OBS_ENV_002 or OBS_ENV_007 goes against its assumption | Has the party agreed with the lender a written action plan that deals with every environmental gap found, ... |
| OBS_ENV_009 | mitigation check | yes/no | OBS_ENV_002 goes against its assumption | Has a specialist who is independent of the party estimated the cost of the clean-up or restoration, and is ... |
| OBS_ENV_010 | question | number | OBS_ENV_009 is answered | By how much does what covers the clean-up or restoration cost (a provision, a funded reserve, an indemnity or ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** Six tests are asked at once: the impact assessment (OBS_ENV_001), permits and their limits (OBS_ENV_003), incidents and sanctions (OBS_ENV_006), contamination (OBS_ENV_002), the management system (OBS_ENV_007) and climate hazards (OBS_ENV_005). The notes of OBS_ENV_001, OBS_ENV_003 and OBS_ENV_002 define the set of sites that a favourable answer must cover, and say who judges which assessment or permit is required. An adverse answer to any but OBS_ENV_005 asks OBS_ENV_008, an action plan agreed with the lender. Contamination also asks OBS_ENV_009, whether an independent estimate of its cost is covered, and once that is answered OBS_ENV_010 records by how much the cover exceeds the estimate or falls short. A financed project is not asked OBS_ENV_004, OBS_ENV_006 or OBS_ENV_007.

**In the paper's terms.** The framework holds it as a [necessary condition](../reference/testable-statement.md), observed: every test rests on documents, registers, monitoring results or a site investigation. Its objectives are the environment in its own right and the lender's repayment and standing (paper, section 3). OBS_ENV_004 is [discovery](../reference/discovery.md), and OBS_ENV_010 records the margin of OBS_ENV_009. OBS_ENV_001, OBS_ENV_003, OBS_ENV_006, OBS_ENV_002, OBS_ENV_007 and OBS_ENV_005 are [tests](../reference/test.md). An earlier reading took all but OBS_ENV_003 for [risk signals](../reference/risk-signal.md). They stay tests: an assessment the law requires and has not had, a reportable incident or sanction, and contamination are a missing permission, a breach of law or observed harm, which are findings against the statement and not reasons to look closer; and no test in this topic could open on OBS_ENV_007 or OBS_ENV_005 and show that the same weakness does not contradict the statement. OBS_ENV_008 tests a remedy and OBS_ENV_009 a buffer or a transfer ([mitigation check](../reference/mitigation-measure.md)).

**What its tests can and cannot establish.** The statement speaks of every site of the party's operations, now and past. A favourable answer to OBS_ENV_001, OBS_ENV_003 or OBS_ENV_002 verifies it only when every site, and every assessment or permit each needs, has been examined; the reason must name them ([test coverage](../reference/test-coverage.md); paper, Annex A.1, rule 2). A no to OBS_ENV_002 for an untested industrial site, or to OBS_ENV_006 without a recorded search, shows little (paper, section 6, "What a test can establish"). Which assessment or permit a site needs is a judgment of counsel or a specialist, and is recorded as one. OBS_ENV_007 and OBS_ENV_005 test how the party manages and knows its risks, not harm done: an adverse answer gives the topic an adverse finding though no harm has been found. OBS_ENV_009 and OBS_ENV_010 are the only checks of "more than the party has set aside"; nothing here tests whether harm "comes back on the lender", which [CAS_SECURITY_ASSET_001](CAS_SECURITY_ASSET_001.md) takes up for a contaminated security.

**History.** Since version 3.0.1, OBS_ENV_002, OBS_ENV_004 and OBS_ENV_005 no longer wait for an impact assessment. Version 4.0.1 replaced a check on authorities in general by a check for each authority, here OBS_ENV_006. Version 4.1.1 took three checks off the financed project, and the note of OBS_ENV_004 asks for the loan's expected emissions (CHANGES.md, versions 3.0.1, 4.0.1 and 4.1.1). The rebuild reworded the statement so that unremedied harm counts in its own right, gave it its type and basis, added OBS_ENV_010 for the margin of the clean-up cover, added to the notes the set of sites, who judges what is required and what follows once a mitigation check holds, and said for five tests what not knowing means (CHANGES.md, version 5.0.0).

**Open points.**

- Not built: letting the five tests that an earlier reading took for risk signals call for the action plan without giving the topic an adverse finding. A missing assessment, an incident or sanction and contamination are findings in their own right, and no test here could settle OBS_ENV_007 or OBS_ENV_005.
- Not built: a separate test of the clean-up estimate against what covers it. OBS_ENV_009 already compares them as the mitigation check of OBS_ENV_002; OBS_ENV_010 now gives the margin.
- OBS_ENV_005 tests harm that climate hazards could do to the party's sites, not harm its operations do, and a high hazard found marks nothing here. It points to [CAS_COVERAGE_001](CAS_COVERAGE_001.md) for the insurance; whether it belongs in another topic is for the whole framework.
- OBS_ENV_007 tests a lender requirement on how risks are managed rather than the statement itself; whether it belongs in another topic is for the whole framework.
- An indemnity from a previous owner, under OBS_ENV_009, shifts the cost to that owner, whose ability to pay no topic checks yet. Insurance shifts it to an insurer, and no topic checks whether a policy covers pollution: [CAS_COVERAGE_001](CAS_COVERAGE_001.md) checks the cover of the party's assets and lost profit.
- To confirm: whether an order to stop work, joined with incidents in OBS_ENV_006, needs a test of its own.
- To confirm: the reworded statement, and that a site left contaminated, with its clean-up funded, should still contradict it.
- To confirm: that OBS_ENV_001, OBS_ENV_006, OBS_ENV_002, OBS_ENV_007 and OBS_ENV_005, which an earlier reading took for risk signals, should give the topic an adverse finding, as tests do; most of all OBS_ENV_007 and OBS_ENV_005, which find no harm.
- To confirm: that OBS_ENV_010, the cover less the independent estimate, is the margin a credit analyst would record.

**Sources.**

- Paper, sections 3, 4, 5 and 6 ("What a test can establish"); Example B; Annex A.1, rules 1, 2, 6 and 7.
- CHANGES.md, versions 3.0.1, 4.0.1, 4.1.1 and 5.0.0.

