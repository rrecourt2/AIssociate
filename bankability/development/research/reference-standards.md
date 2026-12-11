---
title: Reference standards
about: research
group: paper
order: 3
---

# Reference standards

## What it is

The reference standards are the outside standards that the paper names as possible sources of definitions for the common model. The paper would take a definition from one of them only where it settles a concrete ambiguity or makes a useful test possible (paper, Annex B). See [The ontology stays small, in one flat folder](../decisions/ontology-one-flat-folder.md).

## What we know

**In the paper.** Possible references, not dependencies or claims of compliance. Third-party material is reused only where its rights permit (paper, Annex B). Links are those of the reference lists of Annex A.3 and Annex B.

The standards and foundations it names, in the order of the alphabet, each with what it is:

- [ACTUS](https://actusfrf.org/methodology): a standard that describes financial contracts by the cash flows they give rise to.
- [AnaCredit](https://ecb.europa.eu/stats/ecb_statistics/anacredit/): the loan-by-loan credit data that the central banks of the euro area collect.
- [BODS](https://standard.openownership.org): a data standard for who owns and controls a company.
- [EU Delegated Regulation 2024/1728](https://eur-lex.europa.eu/eli/reg_del/2024/1728/oj): criteria for when clients count as connected.
- [FIBO](https://spec.edmcouncil.org/fibo/): an ontology of financial and legal concepts.
- [FINOS CDM](https://cdm.finos.org): a common model of traded products and their events.
- [GHG Protocol](https://ghgprotocol.org/standards): standards for counting greenhouse gas emissions.
- [GLEIF](https://gleif.org): the legal entity identifier, with data on who owns whom.
- [GraphRAG](https://microsoft.github.io/graphrag/): retrieval over a graph that is built from text.
- HIPSO and the Joint Impact Indicators: harmonised indicators for reporting impact.
- [IFC Performance Standards](https://ifc.org/en/insights-reports/2012/ifc-performance-standards): requirements on environmental and social sustainability, in the edition of 2012.
- [IFRS](https://ifrs.org/issued-standards/ifrs-taxonomy/): accounting standards, with their taxonomy.
- [ISIC and CPC](https://unstats.un.org/unsd/classifications/Econ/): the classifications of activities and of products of the United Nations.
- ISO 4217 and ISO 8601, from [ISO](https://iso.org): codes for currencies, and the way to write a date.
- The MDB Harmonized Framework for Additionality: how development banks describe what their financing adds.
- [REA](https://iso.org/standard/67199.html): an ontology of economic exchange, in resources, events and agents.
- [SDMX](https://sdmx.org/standards-2/): a standard for exchanging statistical series.
- [UCUM](https://ucum.org): codes for units of measure.
- [Valueflows](https://valueflo.ws/specification/): a vocabulary for economic flows between parties.
- The W3C standards [OWL](https://w3.org/TR/owl2-primer/), [PROV-O](https://w3.org/TR/prov-o/), [SKOS](https://w3.org/TR/skos-reference/), [SHACL](https://w3.org/TR/shacl/) and [Web Annotation](https://w3.org/TR/annotation-model/): for definitions, provenance, vocabularies, validation and notes on a passage.
- [XBRL](https://xbrl.org/guidance/adopting-calc1-1/): a format for tagged business reports.

The paper gives a possible use for each group of them (paper, Annex B). The nearest case for the framework is a code or a boundary that a check already needs: the tool writes its dates in the ISO form, and the Cedar Foods example gives its currencies by their ISO codes.

The IFC Performance Standards can serve as a reference index: an assessment topic is mapped to a requirement and its edition, and the mapping does not establish compliance (paper, Annex B). See [Index and mapping](../reference/index-and-mapping.md).

**In the framework and the tool today.** No standard above is adopted, and no assessment topic is mapped to one. The notes of some checks under CAS_ES_SCREENING_001, CAS_SOCIAL_001 and CAS_LAND_SUPPLY_CHAIN_001 name the IFC Performance Standards as a reference, and a note under CAS_REVENUE_001 names IFRS 8.

## Assumptions and open points

## Sources

- Paper, Annex A.3 and Annex B, with their reference lists
- `bankability/framework/assessment-topics/6-es-impact/`, `bankability/framework/assessment-topics/2-business/CAS_REVENUE_001.yaml`
