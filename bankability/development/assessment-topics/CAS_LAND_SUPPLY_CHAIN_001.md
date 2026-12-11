---
title: Land and supply chain
about: CAS_LAND_SUPPLY_CHAIN_001
---

# Land and supply chain

<!-- build:begin description -->
Land held without a secure right, or taken unfairly from people who lived on it or made their living from it, can be lost or contested. Title, disputed claims and the consultation and compensation of those displaced come first. The main raw materials are then traced to where they are produced, to see whether forest was cleared or forced or child labour used, and how suppliers are certified and monitored.
<!-- build:end -->

## A right to the land, and how it was obtained

A business needs to hold every site it depends on under a right that outlasts the loan: a title or a lease registered in its own name, or a concession or a right of use granted by the state. A site held by a shareholder, a sister company or a director is not held by the business, however settled the arrangement feels. Where the country keeps no register for that kind of right, the signed document and a legal opinion have to serve. A right can be valid and still contested: by a competing title, an unpaid seller, heirs, a holder of an overlapping concession, or a claim for restitution. Such a claim can take a site away or stop its use as security, even where counsel thinks it weak.

Whether the land was obtained fairly is a separate matter, and a clean title does not answer it. The question is whether anyone had to leave a home or lose a living for it, in the last ten years or longer where a grievance is still alive, including land that the state or a previous owner cleared of people. Farmers, herders and fishers who use land and water by custom often hold no registered right, and indigenous peoples may have rights that no register shows. Their presence does not make an acquisition unfair. How they were treated does: whether they were consulted and compensated at replacement cost under a written plan, with the consent of indigenous peoples where the lender's standard asks for it, and whether someone independent has confirmed that the plan was carried out. IFC Performance Standards 5 and 7 are the usual reference. Money paid to a chief or an official is not compensation paid to those who lost the land.

## Following the raw materials back

For a business that grows or buys farm, forest or mined produce, the questions move down the supply chain: was natural forest or another protected habitat cleared to produce it after a cut-off date, and has child or forced labour been found among the suppliers? A cut-off date comes from the lender's policy, a certification scheme or the rules of the market where the goods are sold, and is recorded with its source.

Neither question can be answered for supply that cannot be traced. A share traced to the farm, the forest or the mine is evidence; a share traced only as far as the first buyer, such as a collection point, a cooperative or a mill, is weaker; the rest is not known, which is different from clean. Where something is found, two responses limit it. A certification scheme with rules on clearing and labour helps only for the volume it covers, with a certificate in force and a third-party audit within the year. A system that maps suppliers to the place of production, checks them every year and stops buying from those that fail is credible only if it has stopped buying from someone.

The Cedar Foods example, an invented dairy processor in Kenya, shows why tracing comes first. Its milk comes from about 6,000 smallholder farmers who deliver through three cooperatives. The cooperatives are the first buyers. Until Cedar or the cooperatives can say how much of the milk is traced to individual farms, any answer on the farms' land or labour covers only that share. The work of finding out is also useful to the business: the same records would show which farms supply in the dry months, a question the example raises about whether the second line can be kept supplied.

## How the framework examines it

Five of the ten checks are tests, each able to contradict the condition on its own. Two are asked of every borrower: a secure right to each site, and no contest of that right. Displacement and customary or indigenous users are risk signals; either opens the test of fair acquisition, which asks how those people were consulted and compensated. The supply checks are asked only of an agribusiness, a business that buys farm produce, or one in a flagged setting: a question on the share traced, and tests for forest clearing and for child or forced labour. Either finding asks two mitigation checks, on certification and on monitoring suppliers. Whether a right is valid, and whether a plan meets the standard, are judgments of counsel and of an E&S specialist.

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

Land that the business does not hold securely cannot be good security, which [Asset given as security](CAS_SECURITY_ASSET_001.md) takes up. The cost and likely outcome of a contest of the land are weighed under [Litigation and disputes](CAS_LITIGATION_001.md). The flagged setting that opens the supply checks is found in [E&S screening](CAS_ES_SCREENING_001.md), and the business's own workers and neighbours are examined under [Labour and community](CAS_SOCIAL_001.md).

## Limits and open questions

- **A clean answer covers the traced share.** A finding of no clearing and no forced or child labour is worth no more than the share of supply that was traced. The checks say so, but the record does not yet join the two figures, so such an answer counts as favourable whatever the share.
- **A search not recorded shows nothing.** An answer that nobody contests the land, or that no customary users depend on it, counts only with what was searched, where and when.
- **Indicative thresholds.** Ten years for displacement is a guide. Farm produce opens the supply checks above about a tenth of the cost of inputs; a commodity bought below that, or one that is not farm or forest produce, is examined only from a flagged setting.
- **A plan not yet carried out.** Compensation agreed but not yet paid, or not confirmed by someone independent, counts against fair acquisition. Whether it should is awaiting confirmation.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic applies when OBS_SECTOR_001 is `corporate` or `project`; a financed project is asked only the land checks. OBS_LAND_002 and OBS_LAND_004 are [risk signals](../reference/risk-signal.md): people moved off the land, or customary users on it, leave "acquired fairly" possibly true, and OBS_LAND_005 settles it for the same people. OBS_LAND_005 was a mitigation check; it is now the test, because how the people were treated is what makes the acquisition fair, not a limit on damage done after it. An earlier reading took OBS_LAND_003 for a risk signal too. It stays a test: a live claim to a site is a site not held securely, and its merits are weighed in [CAS_LITIGATION_001](CAS_LITIGATION_001.md). OBS_SUPPLYCHAIN_001 to OBS_SUPPLYCHAIN_003 open on an agribusiness, on `farm_produce` in OBS_ACTIVITY_001, or on OBS_ES_003. A no to OBS_SUPPLYCHAIN_002 or OBS_SUPPLYCHAIN_003 covers no more than the share in OBS_SUPPLYCHAIN_001 ([test coverage](../reference/test-coverage.md); paper, section 6). OBS_SUPPLYCHAIN_004 and OBS_SUPPLYCHAIN_005 are [mitigation checks](../reference/mitigation-measure.md) of a remedy; once they hold, the finding is answered again on a new date. The notes of OBS_LAND_001, OBS_LAND_003 and OBS_LAND_005 define the set a favourable answer must cover; those of OBS_LAND_001 and OBS_LAND_005 say who judges.

**History.** Version 4.1.1 took the five supply checks off the financed project. Since version 4.2.0 the three traceability checks wait for an agribusiness or a flag in OBS_ES_003, after a recycler was asked them (`bankability/CHANGES.md`, versions 4.1.1 and 4.2.0). Version 5.0.0 narrowed the condition to the main supplies the checks test, gave it its type and basis, made OBS_LAND_002 and OBS_LAND_004 risk signals that open OBS_LAND_005, made OBS_LAND_005 a test, and added to the notes the set of sites, who judges, what not knowing means and what follows once a mitigation check holds. For the whole framework, OBS_SUPPLYCHAIN_001, OBS_SUPPLYCHAIN_002 and OBS_SUPPLYCHAIN_003 also open where OBS_ACTIVITY_001 finds farm produce bought or grown by a business of another sector (`bankability/CHANGES.md`, version 5.0.0).

**Open points.**

- A manufacturer that buys a farm or forest commodity from an unflagged setting (`bankability/CHANGES.md`, version 4.2.1) is now asked the traceability checks where OBS_ACTIVITY_001 records `farm_produce`, which counts crops, livestock, fish and timber above about a tenth of the cost of inputs. A commodity bought below that guide, or one that is not farm or forest produce, still opens them only through OBS_ES_003. To confirm by a practitioner.
- Not built: counting a favourable answer to OBS_SUPPLYCHAIN_002 or OBS_SUPPLYCHAIN_003 as partial coverage while OBS_SUPPLYCHAIN_001 is below 100. It needs a change to the tool, not to the checks; their notes already say untraced supply is not known.
- Not built for OBS_LAND_003: OBS_LAND_005 asks about people who lost land, and cannot show that a competing title, an unpaid seller or an overlapping concession leaves the right secure.
- The condition joins four statements: a secure right to land, its fair acquisition, no forest clearing and no forced or child labour. Whether to split it is for the whole framework.
- The framework has no kind of source for a land title or a scheme's certificate (`bankability/CHANGES.md`, version 4.0.1).
- To confirm: OBS_LAND_005 as the test of "acquired fairly", and that a plan not yet carried out, or not confirmed by someone independent, should contradict the condition.
- To confirm: OBS_LAND_002 and OBS_LAND_004 as risk signals, so that displacement or customary users found do not by themselves give the topic an adverse finding.
- To confirm: OBS_LAND_003 as a test, so that any live claim to a site, however weak counsel thinks it, gives the topic an adverse finding.
- To confirm: the narrower condition, which speaks of main raw materials and goods rather than the whole supply chain.

**Sources.** Methodology paper, sections 3, 4, 5 and 6 ("What a test can establish"), Example B, and Annex A.1, rules 1, 5 and 7. `bankability/CHANGES.md`, versions 4.0.1, 4.1.1, 4.2.0, 4.2.1 and 5.0.0.
