# Public design and methodology wiki

Keep the development wiki as the project's accumulated design knowledge. Change its reader-facing structure from an alphabetic dictionary of implementation terms to meaningful explanations. The underlying per-topic reference and design history remain useful for agents. Rename public terminology and active schema now; preserve dated historical decisions and old paper versions verbatim.

## Reader navigation

| Area | Purpose and example pages |
| --- | --- |
| The problem | What investment memoranda preserve and what they omit; why AI makes this important |
| How Bankability works | Sharing information, the framework, record, wiki, suggested next steps, human decisions |
| Investigating investments | What needs to be true?; how investigations develop; what evidence establishes; absence of evidence; testing explanations |
| Understanding investments | Entities, business relationships, cash flows, financing alternatives, scope and shared risk drivers |
| Due diligence framework | Assessment topics, checks, requirements, applicability, mitigation, institutional adjustments |
| Knowledge and collaboration | Traceability, human review, evolving wikis, confidentiality and distinct access rights |
| System design | Schema, record integrity, generated views, validation, context budget, packaging |
| Research and development | Trials, open questions, design decisions, limitations, roadmap for the product |

Keep a separate reference index: canonical vocabulary; assessment topic library (rename current claims folder appropriately); formal schema; technical reference; methodology paper and prior versions; decision history. Existing concepts can be consolidated as explanatory pages and retained in concise technical reference where useful. Do not discard implementation gaps or research findings during consolidation.

## Consolidate meaning, not just filenames

- What needs to be true? — objective, testable statement, test, necessary condition, resilience assumption, target, falsification.
- How investigations develop — discovery, risk signals, tests, reassessment, new hypotheses and explanations.
- What does the evidence establish? — coverage, source quality, reported information, inference, conflicting evidence, independence and limitations.
- Understanding the investment — entities, relationships, repayment scope, risk drivers, financing alternatives.
- When is a check relevant? — applicability, requirements, dependencies, mandatory checks and initial screening.
- Addressing risks — materiality, measurement, remediation, buffer, transfer, mitigation effectiveness.
- From findings to decisions — assessment status, review, human decisions, adverse results.
- How knowledge accumulates — record, wiki, navigation, history, context and limits of inference.
- Adapting the framework — assessment areas, taxonomies, mappings, base/institution/workspace/alternative adjustments.
- What to investigate next — roadmap, suggested next steps, stage targets, review.

Use a short lead with an actual explanation. Develop the argument and include an example where helpful. Separate intended methodology, present implementation and open questions without requiring all pages to contain identical headings or duplicating the paper. Keep implementation references linked and dated; generated per-topic pages should derive metadata from the canonical framework. Review whether old concepts describe obsolete version counts. Do not silently rewrite the historical record of an earlier decision; add a superseding decision and link it.

## Show how wikis relate

Public design & methodology wiki explains how Bankability is built and why. The versioned due diligence framework contains reusable definitions, checks and applicability logic. Institution-specific policies and adjustments may be private. A private investment wiki develops understanding of one investment from sources, investigations and the record. Its outputs inform decisions or authorised financing preparation. These are not one shared public knowledge base. An improvement learned in a private case may become a general methodology proposal only after appropriate authorisation and abstraction, without exporting private content. Do not automatically learn across clients.

The public wiki and private wiki share an editorial discipline (linked, evolving, source-aware knowledge), not data or mandatory page templates. Show this distinction on the design wiki overview. Use links to relevant technical references, and a modest invitation to contribute on specific unresolved methodology issues. No generic community language.

## Entry points for new readers

Do not make the reader enter through an alphabetic glossary or technical architecture. Provide a short problem-first explanation, one example of an ordinary interaction, and clear paths to the methodology, framework reference and research. A useful page should offer something to understand or examine, not just a definition. A technical reference may remain short and formal. See [executive and discovery benchmarks](../guidance/EXECUTIVE-AND-DISCOVERY.md).

## Specialist applicability

Within existing methodology navigation, explain how objectives and obligations can extend beyond repayment. Use a worked example spanning investment, E&S and legal investigations and link to [professional perspectives](../guidance/PROFESSIONAL-PERSPECTIVES.md) in this kit for editorial direction. Do not introduce a separate public site section for every profession or imply that adjacent modules exist. Document known limits and any domain-specific adjustments that are actually available.
