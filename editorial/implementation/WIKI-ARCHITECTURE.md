# Investment wiki: evolving knowledge, investigations and financing alternatives

## Purpose

An investment investigation can change the proposed transaction. A company can prepare for financing without knowing the eventual investor, product or borrower. Several structures can be investigated concurrently. Keep the knowledge about the underlying business separate from the alternatives under consideration, without splitting the evidence into multiple transaction records. The architecture is a proposal for the pilot, not a statement of current functionality.

Inspired by Karpathy's LLM Wiki pattern (https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f): preserve original sources; incrementally maintain interlinked synthesis; use concise instructions, a navigable index and an activity log. Bankability adds a structured record, conditional tests, evidence limitations, scoped financing alternatives, and accountable decisions. Do not copy generic wiki architecture blindly. The current record tool already has stable IDs, citations, revision history and generated navigation; preserve these.

## Model the investment independently of its financing

| Object | Purpose |
| --- | --- |
| Investment workspace | Confidential boundary for the investigation; shared objectives, sources and knowledge. Can begin without defined terms. |
| Entity | Identifiable company, person, project, asset, contract, group or financing facility. Display its actual type. |
| Relationship | Typed, directed connection between entities, with evidence, effective period, status and terms as needed. |
| Financing alternative | One proposed structure, possibly including several facilities, borrowers, guarantees, sponsors and sources of repayment. It is not a copy of the workspace. |
| Investigation | An evolving inquiry into a question, risk, explanation or opportunity; can span entities, checks and alternatives. |
| Recorded information | Source-linked observations, reported information and inferences; retain provenance and limitations. |
| Assessment | Result of applying a topic/check to an explicit target and relevant scope. Not a decision. |
| Decision | Accountable human decision, with reason, basis, date and scope. |

A company remains one entity when its role changes. The same importer can be a proposed borrower in alternative A, a supplier in alternative B, or a borrower in a joint structure C. Never use a global borrower flag to infer roles for every alternative. A facility can have multiple borrowers; record their legal obligations separately (joint/several, guarantee, etc. only where evidenced). A proposed financing relationship is not an existing contractual obligation. Keep documented business relationships independent from proposed financing relationships.

## Minimal structured extension

Introduce stable alternative IDs and investigation IDs, with explicit membership/references, using existing ID and validation conventions. Do not adopt a graph database or vector store just to support crosslinks. The following is illustrative, not a fully validated input payload:

```json
{
  "financing_alternatives": [
    {"id":"ALT-001","title":"Finance the importer","status":"under_consideration","facility_ids":["L-001"],"objectives":["Repayment"],"relationship_ids":["R-010"]},
    {"id":"ALT-002","title":"Finance the trader","status":"under_consideration","facility_ids":["L-002"],"objectives":["Repayment"],"relationship_ids":["R-011"]}
  ],
  "investigations": [
    {"id":"INV-001","title":"Financing of the distributor network","question":"What drives the growth in receivables?","entity_ids":["P-001","P-002"],"alternative_ids":["ALT-001","ALT-002"],"assessment_topic_ids":["CAS_WORKING_CAP_001"],"information_ids":["F-008"],"status":"open"}
  ]
}
```

IDs above are examples only, not a new ID generator. An investigation may initially exist just as a wiki page with stable references; introduce a structured index when it is needed for assessment scope, navigation or actions. Avoid modelling every paragraph. For alternatives, persist lifecycle and scoped roles from the beginning. Prefer statuses draft, under_consideration, preferred, no_longer_considered, approved where relevant. Preference/approval requires an accountable decision, not an AI inference; one preferred alternative is not mandatory. A revised version can supersede an earlier proposal without erasing it. Date/version material changes. Record the active alternative or comparison selection as a view preference, not the global truth. No implied approval by selecting a view.

## Scope and reuse of findings

- Scope each check result to its actual target (entity, relationship, facility, population, or workspace), and to alternative/version when its meaning depends on financing terms, roles, structure or scenario. Keep time, assumptions, currency, evidence and coverage visible. An annual revenue observation is shareable, but a debt service stress result using proposed EUR debt is not automatically reusable for a KES facility.
- Evaluate applicability in the relevant alternative; role and conditional discovery must not leak across structures. Distinguish shared information from results derived under a particular structure. An unresolved proposed borrower is not an exclusion and not an error.
- When an alternative changes, recalculate affected results and show why review is required. Do not mark unrelated findings outdated. Preserve historical results, original assumptions and approval basis. Show common findings once; compare alternative-specific implications by reference.
- Never infer that a finding applies to a different legal entity because it belongs to the same group. Verify access to cash and actual legal obligations. Common risk drivers may affect multiple parties without creating a contractual relationship.
- Allow new checks and hypotheses to emerge during investigations, without modifying the public base framework automatically. Record which institution/workspace/alternative adjustment supplied them. An applicable requirement may trigger a check even before a risk is observed.

## Wiki page types and navigation

Do not equate folders with the user's mental model. Keep Markdown files and typed metadata. Suggested physical collections: `overview/`, `entities/` (or existing parties/assets/people split), `business/` or `topics/`, `financing/`, `investigations/`, `work/`. Choose minimal changes to existing folders after inspecting code; links and generated indexes matter more than directory aesthetics. Entity and topic pages explain the business, alternative pages describe proposed terms and dependencies, investigation pages develop questions and explanations. Pages may belong to more than one navigational view. Do not force a full set of pages for every small deal. No arbitrary page count or one-page-per-check rule.

Suggested human navigation:

- Overview: financing request if known; business and objectives; material matters; alternatives; next steps.
- Business: companies and ownership, operations/assets, markets, customers/suppliers, financials; generated links by relevance and relationships.
- Financing: proposed structures, comparisons, facilities, borrowers, guarantees and legal terms. Hide empty groups.
- Investigations: active inquiries, risks, findings and open questions; cross-cutting investigation pages only when useful.
- Assessment: a generated structured review organised by the institution’s assessment areas, applicable requirements and relevant alternatives; include evidence gaps and exclusions with reasons. This is a view into the same record, not another wiki to maintain.
- Sources and record: source index, checks, decisions, activity history. These are inspection views, not duplicate prose.

On an alternative page, aggregate relevant business pages, assessments, shared investigations, specific open questions and decisions. On an entity page, show relationships, active investigations, and alternatives where the entity has a role. On an investigation page, link evidence, entities, related topics and relevant alternatives. Show backlinks and concise one-line summaries. Prefer simple generated indexes and filters over elaborate graph visualisations. A relationship diagram may be helpful when a structure is complex, but should be derived from recorded relationships and distinguish proposed from confirmed links. Never require graph navigation to find important adverse results.

Metadata may include `title`, stable page ID, `page_type`, `entity_ids`, `alternative_ids`, `investigation_ids`, `assessment_topic_ids`, dates and references. Use existing `about` where possible; distinguish relationship targets and scope. Generated indexes use explicit references, not guesses from titles. Keep stable links on page rename; fix or redirect stale links. Only create metadata fields that enable a real use. Do not replicate source facts in front matter.

## Relationship between wiki, record and source documents

Sources are retained with versions and access controls. The record tool validates structured writes and provides stable citations; the AI develops wiki synthesis and suggests investigations. The program can generate indexes, tables, backlinks, comparison views and checks from the record. The wiki can explore hypotheses without recording them as established findings. A meaningful result of an investigation can be integrated into existing pages or become a new page; a transient answer need not become permanent. Preserve original evidence rather than cite a generated summary as independent confirmation. A memo is an output from the record and wiki, not a source of new verified facts.

On ingest: read relevant sources; add/update source-linked records; identify affected entities, alternatives, investigations and pages; revise the existing synthesis where needed; record contradictions, missing scope and further questions; regenerate indexes and record the activity. This is a set of responsibilities, not a fixed sequence or compulsory review of the entire wiki. Load a short index and relevant pages first; follow links and original sources when necessary. Use periodic local integrity checks for broken links, duplicate concepts, stale citations, conflicting results, omitted adverse findings and unscoped alternative-specific assessments. Do not conceal significant findings to save context.

Confidentiality: shared knowledge means shared inside the authorised workspace. Public methodology/design wiki, institution policy material and private investment wikis are distinct. Never publish private cases, cross-client information or investor-only reasoning to a capital raiser. A company-facing view is a permissioned projection, not a copy of the internal wiki. No network calls from the record tool.

## Worked scenario and acceptance tests

1. Importer is initially proposed as borrower; record trader, importer, customers, sources and commercial links once. An investigation into receivables spans importer and trader.
2. Add trader financing as a second alternative. Existing revenue and ownership information remain available; borrower-specific legal capacity and cash flow assessments are scoped separately. Missing evidence is visible, not inherited from the importer.
3. Add a joint financing alternative with two facilities and two borrowers. Evaluate relevant roles per facility and alternative. An importer guarantee of trader debt remains proposed until evidenced.
4. Change the preferred structure to trader financing, retain earlier proposal and reason for change. A new FX stress result for the trader does not overwrite the importer result. Shared adverse findings remain visible wherever relevant.
5. A new receivables report contradicts earlier information. Update source-linked records and relevant pages; mark only affected assessments for review. Keep earlier historical statements inspectable.
6. Generate comparison: primary repayment source, exposure, security, material adverse findings, unresolved questions and mitigations by alternative, citing common evidence once. Generate next steps without selecting an investment automatically.
7. Check that deferred/abandoned alternatives do not disappear from history; they do not crowd active navigation. Confirm permissions, stable references, no duplicated information records, and no new universal mandatory workflow. Verify that configured institutional requirements remain effective.

The pilot does not need a sophisticated graph engine, automated investment recommendations or exhaustive ontology. Start with a useful flexible knowledge structure and verify it against this case.

## Discovery and progressive use

Start with the least structure that is useful: a business description, relevant sources and questions, and financing details if known. An investment workspace must be useful before any borrower or alternative is defined. Let an investigation grow from conversation or a newly observed relationship; create a durable page only when it improves future work. Allow competing explanations and favourable findings alongside risks. A changed proposal is a normal event, not an exceptional reset.

Prioritise navigation that helps a reader follow a substantive question. Show concise links and summaries, not a forest of badges or empty folders. Where useful, surface what has materially changed and why; derive it from evidence and prior versions where possible, rather than maintaining another manual summary. Do not insist on a novelty feed, elaborate graph or progress score. The AI should answer an unanticipated question without requiring the user to select a topic or create an investigation first. The program still validates actual structured writes and preserves access boundaries. See [executive and discovery benchmarks](../guidance/EXECUTIVE-AND-DISCOVERY.md) for the qualitative walkthrough, including starting with no defined financing, redirecting a question and resuming a colleague's work.

## Semi-structured investigation and institutional review

The flexible wiki is not the entirety of the due diligence framework. Keep a complementary, generated assessment view with the bank’s assessment areas, checks, requirements, applicability, evidence quality, test results, coverage limitations and accountable decisions. The narrative wiki explains the investment and its investigations; this view supports systematic review. They share the record and references. Allow the bank to configure its grouping, relevant policies, required checks, evidence expectations, stage targets and document/memo mappings, using existing adjustment mechanisms wherever possible. Distinguish a requirement from a suggested line of inquiry and a stage target from a hard institutional approval gate. Do not invent a universal gate or silently weaken a bank’s actual policy.

Structure can increase as the transaction develops: an informal question can become a scoped investigation, gain specific checks, or require a specialist review. The analyst can start with a structured review by assessment area if preferred, or enter from a company, source or emerging risk. Neither path bypasses applicable requirements. Show unknown applicability, untested matters, evidence limitations and exclusions with reasons, without treating all gaps as equally urgent. Review both coverage of relevant predefined checks and questions raised by the investigation; do not treat this as proof that all material risks have been discovered. Institution-required checks may be deferred, waived or altered only as permitted by the institution’s governance, with reasons and accountable authority; a record of acceptance is not evidence that a condition was satisfied. Required checks must not disappear when an alternative is changed or an agent follows a different line of inquiry; recompute their applicability in the new scope. Preserve the history of earlier alternatives and decisions.

Acceptance: configure a small institutional adjustment (one required check, an additional topic and an evidence expectation), ingest evidence in arbitrary order, investigate an unexpected dependency, switch borrower, and review the new structure by assessment area. Confirm that shared evidence is reused but scoped assessments are not inherited incorrectly, required gaps remain visible, favourable findings are shown, and unauthorised exclusions cannot be treated as compliance. If policy enforcement or population coverage is not implemented, state that explicitly rather than claiming that the view enforces it. Implement only the minimum additional machinery needed for the pilot; do not build a workflow engine.

## Specialist investigations and adjacent work

A wiki may contain a standalone E&S, legal or operational investigation, including before a financing alternative is defined. Group and crosslink by actual scope, objective, applicable requirement and entity/project as appropriate. A specialist may add a substantial investigation page, an assessment topic or a specific check; do not require a new page or record type for every contribution. Existing generated assessment views can filter by relevant assessment areas, scope and specialist responsibilities where those are actually recorded. Show unresolved requirements in the appropriate review view. The default navigation remains investment-oriented, with specialist pages discoverable from the business, risk, investigation and relevant alternative. Do not create six parallel wikis or universal specialist folders. An E&S action plan, TA programme or grant assessment can have a page when it warrants one; preserve action ownership, dates, evidence of delivery and effectiveness separately. Do not equate grants with facilities or programmes with financing alternatives.

Shared knowledge means authorised sharing, not unrestricted visibility. Legal advice may be confidential or privileged; E&S investigations may include sensitive worker or community information. Keep restricted material in a genuinely restricted workspace/source boundary when record-level access controls do not exist; link or provide an approved summary only when authorised. Generated views, indexes, logs, citations and AI context must not reveal restricted content. A redacted summary is not independent evidence. The system must not claim to enforce permission boundaries it has not implemented. See [professional perspectives](../guidance/PROFESSIONAL-PERSPECTIVES.md).
