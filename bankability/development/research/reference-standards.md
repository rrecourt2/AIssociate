---
title: Reference standards
about: research
---

# Reference standards

## What it is

The reference standards are the outside standards that the paper names as possible sources of definitions for the common model. The paper would take a definition from one of them only where it settles a concrete ambiguity or makes a useful test possible (paper, Annex B). See [the ontology stays small, in one flat folder](../decisions/ontology-one-flat-folder.md).

## What we know

**In the paper.** Possible references, not dependencies or claims of compliance. Third-party material is reused only where its rights permit (paper, Annex B). Links are those of the reference lists of Annex A.3 and Annex B.

| Standard | What it is | Possible use |
|---|---|---|
| [IFRS](https://ifrs.org/issued-standards/ifrs-taxonomy/) and [XBRL](https://xbrl.org/guidance/adopting-calc1-1/) | Accounting standards; a format for tagged reports | Reporting boundaries, comparable measures; house measures reconciled to reported subtotals |
| [REA](https://iso.org/standard/67199.html) and [Valueflows](https://valueflo.ws/specification/) | Models of economic exchange | Planned, promised and realised exchanges kept apart; each party's view kept |
| [FIBO](https://spec.edmcouncil.org/fibo/), [GLEIF](https://gleif.org) and [BODS](https://standard.openownership.org) | A financial ontology; legal entity identifiers; beneficial ownership data | Identifiers, consolidation, ownership and control; patterns borrowed, not whole models |
| [AnaCredit](https://ecb.europa.eu/stats/ecb_statistics/anacredit/), [ACTUS](https://actusfrf.org/methodology) and [FINOS CDM](https://cdm.finos.org) | Loan-level credit reporting; contract cash flows; capital-market products | Loans, instruments, counterparties and protection kept apart; contractual cash flows; hedges |
| [ISO 4217 and ISO 8601](https://iso.org), [SDMX](https://sdmx.org/standards-2/) and [UCUM](https://ucum.org) | Codes for currencies, dates and units; statistical series | Consistent codes; an outside series named by provider and key, not by label alone |
| [ISIC and CPC](https://unstats.un.org/unsd/classifications/Econ/) and [EU 2024/1728](https://eur-lex.europa.eu/eli/reg_del/2024/1728/oj) | Classifications of activities and products; a rule on connected clients | Activities and products indexed, not company types; connected-client criteria as prompts for dependence |
| [IFC Performance Standards](https://ifc.org/en/insights-reports/2012/ifc-performance-standards), HIPSO and Joint Impact Indicators, [GHG Protocol](https://ghgprotocol.org/standards), [MDB additionality](https://ifc.org) | E&S requirements; impact indicators; emissions accounting; additionality | Tests mapped to requirements and outcomes; targets, attribution, additionality and compliance kept apart |
| [OWL](https://w3.org/TR/owl2-primer/), [PROV-O](https://w3.org/TR/prov-o/), [SKOS](https://w3.org/TR/skos-reference/), [SHACL](https://w3.org/TR/shacl/), [Web Annotation](https://w3.org/TR/annotation-model/) | W3C standards | Definitions, derivation, indexes, validation, precise source passages |
| [GraphRAG](https://microsoft.github.io/graphrag/) | Graph-based retrieval | Discovery beside text search, not a replacement for the record |

The IFC Performance Standards can serve as a reference index: a claim is mapped to a requirement and its edition, and the mapping does not establish compliance (paper, Annex B). See [Index and mapping](../concepts/index-and-mapping.md).

**In the list and the tool today.** No standard above is adopted, and no claim is mapped to one. The notes of some checks under CAS_ES_SCREENING_001, CAS_SOCIAL_001 and CAS_LAND_SUPPLY_CHAIN_001 name the IFC Performance Standards as a reference, and a note under CAS_REVENUE_001 names IFRS 8.

## Assumptions and open points

## Sources

- Paper, Annex A.3 and Annex B, with their reference lists
- `bankability/ddq/indicators/6-es-impact/`, `bankability/ddq/indicators/2-business/CAS_REVENUE_001.yaml`
