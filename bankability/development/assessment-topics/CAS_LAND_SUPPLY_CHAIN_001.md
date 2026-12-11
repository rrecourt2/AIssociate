---
title: Land and supply chain
about: CAS_LAND_SUPPLY_CHAIN_001
---

# Land and supply chain

<!-- build:begin description -->
Land held without a secure right, or taken unfairly from people who lived on it or made their living from it, can be lost or contested. Title, disputed claims and the consultation and compensation of those displaced come first. The main raw materials are then traced to where they are produced, to see whether forest was cleared or forced or child labour used, and how suppliers are certified and monitored.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Condition:** The land the party uses is held securely and was acquired fairly, and neither that land nor the supply of the party's main raw materials and goods involves the clearing of natural forest or forced or child labour.
- **Assessment area:** Environmental, social and impact. **Asked of:** borrower, repayment_source, financed_project. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Matters more when:**
  - OBS_SECTOR_002 is `agribusiness`. Farm land and farm supply are where land conflict, forest clearing and child labour are most common.
  - OBS_LIFECYCLE_001 is `greenfield`. New land is being taken now, and those who lose it are still there to object.
  - OBS_COLLATERAL_001 is `single_asset`. Where the land is the security, a flaw in the right to it is a flaw in the secondary source of repayment.
- **Looked at again when a new source arrives:**
  - Lease agreement. A new or renewed lease changes how long, and on what terms, the land is held.
  - Legal opinion. A review of title can find a competing right or a defect in how the land was acquired.
  - Adverse media screen. Press and civil society reports are often the first sign of a land conflict or of abuse among suppliers.
- **Leads to:**
  - [Asset given as security](CAS_SECURITY_ASSET_001.md), when OBS_LAND_001 is no. Land that the party does not hold securely cannot be given as good security.
  - [Litigation and disputes](CAS_LITIGATION_001.md), when OBS_LAND_003 is yes. A claim to the land is a dispute whose cost and outcome are examined there.
- **Checks:** 5 tests, 2 risk signals, 1 question, 2 mitigation checks. Conditional: 6 of 10.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_LAND_001 | test | yes/no |  | Does the party hold every site that its operations need under a title or a lease that is registered in its ... |
| OBS_LAND_002 | risk signal | yes/no |  | In the last ten years, was any land that the party now uses, or that the loan would pay for, acquired from ... |
| OBS_LAND_003 | test | yes/no |  | Does anyone contest the party's right to any of its sites, in a court, before a land authority, or through a ... |
| OBS_LAND_004 | risk signal | yes/no |  | Do indigenous peoples, or people who farm, graze, fish or gather by custom without a registered right, live ... |
| OBS_LAND_005 | test | yes/no | OBS_LAND_002 or OBS_LAND_004 goes against its assumption | Were the people concerned consulted and compensated under a written plan or agreement (at replacement cost ... |
| OBS_SUPPLYCHAIN_001 | question | number | OBS_SECTOR_002 is `agribusiness`; or OBS_ACTIVITY_001 is `farm_produce`; or OBS_ES_003 is yes | What share of the party's main raw materials, by volume, can be traced to the farm, the forest or the mine ... |
| OBS_SUPPLYCHAIN_002 | test | yes/no | OBS_SECTOR_002 is `agribusiness`; or OBS_ACTIVITY_001 is `farm_produce`; or OBS_ES_003 is yes | Has natural forest, or another habitat that is protected or of high conservation value, been cleared after ... |
| OBS_SUPPLYCHAIN_003 | test | yes/no | OBS_SECTOR_002 is `agribusiness`; or OBS_ACTIVITY_001 is `farm_produce`; or OBS_ES_003 is yes | In the last three years, has an audit, an authority, a customer, a civil society group or the press found ... |
| OBS_SUPPLYCHAIN_004 | mitigation check | yes/no | OBS_SUPPLYCHAIN_002 or OBS_SUPPLYCHAIN_003 goes against its assumption | Are the raw materials concerned covered by a certification scheme that sets rules on forest clearing and on ... |
| OBS_SUPPLYCHAIN_005 | mitigation check | yes/no | OBS_SUPPLYCHAIN_002 or OBS_SUPPLYCHAIN_003 goes against its assumption | Does the party run a system that maps the suppliers concerned down to the place of production, checks them at ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** The topic applies when OBS_SECTOR_001 says corporate or project. Four land checks are asked: the right to each site (OBS_LAND_001), displacement (OBS_LAND_002), a contest of the right (OBS_LAND_003) and customary or indigenous users (OBS_LAND_004). Displacement or such users open OBS_LAND_005, whether those people were consulted and compensated under a written plan that someone independent confirms was carried out. The supply chain opens only for an agribusiness, for a business of another sector where OBS_ACTIVITY_001 records `farm_produce`, or where OBS_ES_003 flags the setting: OBS_SUPPLYCHAIN_001 asks the traced share, and OBS_SUPPLYCHAIN_002 and OBS_SUPPLYCHAIN_003 test for clearing and labour abuse. Either finding asks the two supply mitigation checks, whose notes say to answer the finding again on a new date once they hold. A financed project is asked only the land checks. The notes of OBS_LAND_001, OBS_LAND_003 and OBS_LAND_005 define the set a favourable answer must cover. Those of OBS_LAND_001 and OBS_LAND_005 say who judges.

**In the paper's terms.** The framework holds it as a [necessary condition](../reference/testable-statement.md), observed: every test rests on registers, title documents, impact assessments, audits or searches. At stake are repayment, recovery where the land is security, and in their own right those who lost land or labour and the forest (paper, section 3). OBS_SUPPLYCHAIN_001 is [discovery](../reference/discovery.md). OBS_LAND_001, OBS_LAND_003, OBS_LAND_005, OBS_SUPPLYCHAIN_002 and OBS_SUPPLYCHAIN_003 are [tests](../reference/test.md). OBS_LAND_002 and OBS_LAND_004 are [risk signals](../reference/risk-signal.md): people moved off the land, or customary users on it, leave "acquired fairly" possibly true, and OBS_LAND_005 settles it for the same people. An earlier reading took OBS_LAND_003 for a risk signal too. It stays a test: a live claim to a site is, for the lender, a site not held securely, and its merits are weighed in [CAS_LITIGATION_001](CAS_LITIGATION_001.md), not here. OBS_LAND_005, once a mitigation check, is now the test of "acquired fairly": how the people were treated is what makes the acquisition fair, not a limit on damage done after it. OBS_SUPPLYCHAIN_004 and OBS_SUPPLYCHAIN_005 are [mitigation checks](../reference/mitigation-measure.md) of a remedy.

**What its tests can and cannot establish.** The statement now speaks of the supply of main raw materials and goods, as the checks do. A no to OBS_SUPPLYCHAIN_002 or OBS_SUPPLYCHAIN_003 covers no more than the share traced in OBS_SUPPLYCHAIN_001. Their notes treat untraced supply as not known, but the tool does not join them: a no counts as favourable whatever the share ([test coverage](../reference/test-coverage.md); paper, section 6, "What a test can establish"). A no to OBS_LAND_003 or OBS_LAND_004 shows something only with the search recorded, as their notes ask. A yes to OBS_LAND_005 is a judgment of an environmental and social specialist, and verifies the statement only for every group found under OBS_LAND_002 and OBS_LAND_004. A mitigation check that holds does not undo a finding of clearing or abuse: it leads to a new answer on a new date.

**History.** Version 4.1.1 took the five supply checks off the financed project. Since version 4.2.0 the three traceability checks wait for an agribusiness or a flag in OBS_ES_003, after a recycler was asked them (CHANGES.md, versions 4.1.1 and 4.2.0). The rebuild narrowed the statement to the main supplies the checks test, gave it its type and basis, made OBS_LAND_002 and OBS_LAND_004 risk signals that open OBS_LAND_005, made OBS_LAND_005 a test, and added to the notes the set of sites, who judges, what not knowing means and what follows once a mitigation check holds (CHANGES.md, version 5.0.0). For the whole framework, OBS_SUPPLYCHAIN_001, OBS_SUPPLYCHAIN_002 and OBS_SUPPLYCHAIN_003 also open where OBS_ACTIVITY_001 finds farm produce bought or grown by a business of another sector (CHANGES.md, version 5.0.0).

**Open points.**

- A manufacturer that buys a farm or forest commodity from an unflagged setting (CHANGES.md, version 4.2.1) is now asked the traceability checks where OBS_ACTIVITY_001 records `farm_produce`, which counts crops, livestock, fish and timber above about a tenth of the cost of inputs. A commodity bought below that guide, or one that is not farm or forest produce, still opens them only through OBS_ES_003. To confirm by a practitioner.
- Not built: counting a favourable answer to OBS_SUPPLYCHAIN_002 or OBS_SUPPLYCHAIN_003 as partial coverage while OBS_SUPPLYCHAIN_001 is below 100. It needs a change to the tool, not to the checks; their notes already say untraced supply is not known.
- Not built for OBS_LAND_003: OBS_LAND_005 asks about people who lost land, and cannot show that a competing title, an unpaid seller or an overlapping concession leaves the right secure.
- The statement joins four statements: a secure right to land, its fair acquisition, no forest clearing and no forced or child labour. Whether to split it is for the whole framework.
- The framework has no kind of source for a land title or a scheme's certificate (CHANGES.md, version 4.0.1).
- To confirm: OBS_LAND_005 as the test of "acquired fairly", and that a plan not yet carried out, or not confirmed by someone independent, should contradict the statement.
- To confirm: OBS_LAND_002 and OBS_LAND_004 as risk signals, so that displacement or customary users found do not by themselves give the topic an adverse finding.
- To confirm: OBS_LAND_003 as a test, so that any live claim to a site, however weak counsel thinks it, gives the topic an adverse finding.
- To confirm: the narrower statement, which speaks of main raw materials and goods rather than the whole supply chain.

**Sources.**

- Paper, sections 3, 4, 5 and 6 ("What a test can establish"); Example B; Annex A.1, rules 1, 5 and 7.
- CHANGES.md, versions 4.0.1, 4.1.1, 4.2.0, 4.2.1 and 5.0.0.

