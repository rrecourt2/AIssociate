# Pilot schema migration — implementation brief

This is a requested breaking-change refactor for AIssociate / Bankability, not just an editorial relabel. Work on a new branch. The current main repository was inspected in selected files; inventory the actual checkout before editing. The following is the target naming contract. Do not invent compatibility semantics, silently discard information or introduce broad infrastructure. Prefer a small program and declarative framework data. Do not claim completion until tests and migration checks pass.

## Naming contract

| Current name / observed usage | Target | Notes |
| --- | --- | --- |
| `standard.yaml`, `standard.json`, `ddq/`, standard terminology | `framework.yaml`, `framework.json`, `framework/`, due diligence framework | Use short `framework` in already scoped code; full name in product docs. Keep canonical full phrase, not DDF acronym. Rename standard-specific commands, references and package paths deliberately. Do not change unrelated Python standard library uses. |
| `indicators`, `indicator`, `indicator` row reference | `assessment_topics`, `assessment_topic`, `assessment_topic_id` (when ID) | Named bundle, not a signal. Retain CAS_ IDs. |
| `claim` on an indicator | `testable_statement` | Text. If an old `claims` field is a list of IDs, rename to `assessment_topic_ids`; not a list of statements. Rename `claims()` to `assess_topics()` and the CLI `show ... claims` to `show ... assessments` (or equivalent consistent design). |
| `type` on assessment topic: `necessary`, `robustness`, `outcome` | `statement_type`: `necessary_condition`, `resilience_assumption`, `outcome_target` | Do not change unrelated `type` fields by regex. Preserve observed/modelled basis; add explicit future/time scope where warranted, not assumed equivalence with modelled. |
| `pillars`, `pillar`, `layer` | `assessment_areas`, `assessment_area`, `analysis_level` | A grouping, not a risk category in all cases. Preserve logic of applies_to / asked_of. Distinguish analytical level from customisation scope. |
| `subjects`, `subject-kinds.yaml`, `subject_kinds` | `entities`, `entity-kinds.yaml`, `entity_kinds` | Broad technical entity type includes asset and project. Display actual type. Preserve IDs and identities, not just names. |
| `links`, `link-types.yaml`, `link_types` | `relationships`, `relationship-types.yaml`, `relationship_types` | Preserve relationship identity, direction, terms, state and effective dates. |
| `facts` collection | `recorded_information` | Keep `statement` field for recorded text; don't call every entry a finding or fact. Preserve F- IDs. Use `information_id` for new ID references where clear. |
| `said_by` | `information_origin` | Existing enum document/client/analyst/third_party/inference mixes source and reasoning. For migration preserve existing values as provenance/origin; add separate epistemic distinction only when evidenced. Never infer verified status from `document`. In a future extension distinguish origin/source attribution and information type explicitly. |
| `own_word` | `reported_only` | Legacy flag is favourable answer based solely on client or stated-tier evidence; the latter can include analyst notes. Name and explain this limitation; do not silently convert all evidence to verified/unverified binary. Store/display the actual reason where the existing source metadata permits: e.g. client statement only, or stated-tier evidence only. Do not call an analyst observation a client report. If the reason cannot be distinguished, use “Supporting evidence needed” in the UI. Do not introduce a second competing canonical field name during the rename. Any new evidence semantics require separate tests. |
| `perimeter` when it means repayment scope | `repayment_scope` | No global substitution for a legal or emissions boundary. |
| `mitigant` | `mitigation` | Boolean flag `is_mitigation_check` if it identifies the check type. A measure and its test are distinct. |
| `tested_by` | `follow_up_test_ids` | Risk signal leads to tests; not an automatic adverse result. |
| `disproved_by` | `contradicted_by` | Direct test outcome rule; for model scenarios interpret conditionally. Preserve old semantics. |
| `look_again_when` | `review_when` | Keep events and conditions. |
| `stands` field holding enum | `assessment_status` | Computed output, not human judgment. |
| `about`, `from`, `to`, `for`, `applies_to`, `when`, `answers`, `source`, `replaces`, `rests_on` | Retain unless a documented collision makes scope ambiguous | Add scoped fields rather than breaking all generic references gratuitously. `for` target of check must be distinct from financing alternative scope. |

Use consistent singular/plural forms. For all other symbols use the canonical vocabulary, prefer names that reveal semantic type (e.g. `_id`, `_ids`, `_date`) and avoid unrelated churn. Existing `OBS_`, `CAS_`, F-/P-/R-/L- etc. identifiers are opaque stable identifiers; never regenerate or reuse them merely for style. Public filenames can be renamed; maintain redirects/link rewrites. Historical signed-off papers and decision records are dated evidence: preserve original quotations and record superseding decisions rather than rewriting history. Update the active methodology draft with author approval; don't silently modify a historical verbatim copy.

## Assessment status and evidence

Rename the old computed status enum and display carefully. `stands` never means proven true. `not tested` can currently include answers based only on reports; show that qualifier. The following are the semantic targets, not a promise the current implementation computes all dimensions.

| Old aggregate status | Target enum | Display / meaning |
| --- | --- | --- |
| not tested | `not_yet_tested` | Not yet tested if no tests were answered; where answers exist but do not meet evidence requirements, display “Supporting evidence needed” and the reason. |
| stands so far | `no_adverse_findings_so_far` | No adverse findings in the tests with sufficient evidence; investigation incomplete. Display unanswered tests and coverage limits. Never imply absence of material risks. |
| stands | `supported_by_available_evidence` | Supported by available evidence; all applicable predefined tests favourable under current rules, not necessarily complete population coverage. |
| challenged | `adverse_finding` | Adverse finding; show condition not met, downside test failed under stated assumptions, or target not met as applicable. |
| contested | `conflicting_evidence` | Conflicting evidence; preserve the competing sources. |

For check-level `open`, `waiting`, `not relevant`, `answered`, `contested`, `parked`, `off`, preserve semantics in migration. Prefer `open`, `awaiting_applicability` (only when that is the actual cause), `not_applicable`, `answered`, `conflicting_evidence`, `deferred`. `waiting` and `off` mix different causes today: migrate conservatively with original state/reason if ambiguity remains, then split exclusion, closure by decision, absence of relevant role, and awaiting evidence/condition as distinct reason codes. Do not manufacture evidence or a decision. Use evidence flags `limited_evidence` and `evidence_outdated` instead of `thin` / `old`; `review_required` instead of “look at again”.

Prefer displaying the actual finding and scope: “Debt service falls below 1.0x under the stated FX scenario” or “Legal capacity has not been established.” Distinguish failure from unknown. Keep adverse finding visible despite mitigation, deferral or acceptance. A reported admission can be adverse evidence; do not assume every adverse report is conclusive or every favourable independent document is true. Preserve source-quality asymmetry where already intended and review the reasoning separately from the rename.

## Migration plan

1. Inventory schema fields and enums, YAML sources, compiled JSON, generated docs, CLI commands/outputs, Python functions, HTML view, examples, tests, package scripts, instructions, mapping indexes, institutional/transaction adjustments and all link references. Inspect build.py, standard.py, store.py, assess.py, pages.py, files.py, __main__.py, wiki.html, skill/aissociate, bankability/FRAMEWORK.md, development wiki and docs/design.md. Record baseline tests and tool outputs. The inspected README reports framework 5.1.0, 72 topics/643 checks; some wiki pages describe 5.0.0, so derive actual counts from the checkout rather than propagating stale counts.
2. Define target schema/version and deterministic migration mapping. Build migration from legacy fixtures and record files into a separate copy. Explicitly map nested reference paths, adjustments, conditional expressions and memo/index mappings; reject unknown ambiguous fields with a readable error. Keep backup and audit trail, stable record IDs, source versions, references, original record history and author/dates. If hash/revision chains would be invalidated, preserve original chain as read-only and record a migration event referencing original digest and mapping. No silent rewriting. User authorised a breaking pilot change, not loss of existing investigations.
3. Rename source schema and code together, rebuild generated outputs from authoritative sources; update CLI/help, package manifests, prompts, examples, tests and docs. Ensure new agent examples generate only canonical fields. Legacy reader/import support may be a small one-time migration path, not two permanent vocabularies. Do not let generated files become the source of truth.
4. Review semantics with representative topics: FX exposure vs stress, legal capacity, E&S screening, impact target, reported management explanations, disputed sources, checks covering a population, applicability and mitigation. Preserve equivalent behaviour where only renaming; document and test intentional semantic changes separately. Do not implement all proposed architecture by renaming fields.
5. Implement the minimal alternative/investigation model in WIKI-ARCHITECTURE.md after baseline naming migration, with new fixtures and scoped tests. Keep additions incremental, not a rewrite for its own sake.
6. Rebuild the development and investment wiki instructions/navigation. Apply terminology and selective controlled English. Run full tests, build, package, link/citation validation, compare pre/post outputs, smoke-test migration and example flows. Review context budgets and offline/no-network record tool constraints. Keep tests that protect epistemic and confidentiality behaviour.

## Acceptance criteria

- New writes and generated user-facing outputs use canonical terminology; legacy terms remain only in migration, historical evidence, legitimate ordinary usage or documented compatibility.
- Every existing topic/check survives with same stable ID, applicability, condition, evidence rule, answer, and mapping unless a specific semantic correction is documented. No dropped adverse findings. Verify fixture counts and record referential integrity; test adjusted institutional frameworks too.
- Running migration twice is safe (no duplicate records or changes); a failed migration leaves original intact. Citation links and prior approval snapshots remain inspectable. Do not publish confidential trials.
- Tests distinguish signals from test failures, incomplete evidence from contradiction, conditional downside from actual default, reported information from established facts, and human decisions from test results.
- Verify exact paths, version, tests and unimplemented items in handoff report. Do not claim success simply because names look better.

## Naming is not the user experience

Use one canonical spelling for each schema concept and distinguish a record's formal type from its human-facing label. Do not show `testable_statement`, `assessment_topic_id` or raw status keys as user-facing copy. A user should see “Currency risk”, the actual finding and its evidence or uncertainty. Do not introduce new objects merely to accommodate editorial examples. See [the experience benchmark](../guidance/EXECUTIVE-AND-DISCOVERY.md).

## Preserve institutional control during the migration

Carry forward the existing base/institution/investment adjustment mechanism, locked checks, applicability rules, evidence expectations, stage targets, and memo/data-room mappings. Do not weaken institutional controls as a side effect of renaming or flexible navigation. Where policy scope requires additional checks, use the existing adjustment model first; introduce new fields only when necessary to represent requirement provenance, authority, scope or a real review distinction. A check may be required by policy even when no exposure has yet been observed. Keep applicability, requirement status, coverage, evidence quality, finding and decision distinct. If a requirement cannot be enforced by the current program, show that limitation and distinguish visibility from enforcement. Test the institutional adjustment and borrower-switch scenario in WIKI-ARCHITECTURE.md. No universal approval gate, automatic risk acceptance, or claim of completeness from favourable check counts.

## Avoid credit-only assumptions in shared primitives

Maintain the bank-focused default framework, but do not hard-code repayment as the sole objective in shared validation, assessment, citations or wiki generation. A finding can concern an applicable obligation, adverse impact, eligibility or an outcome target. Do not require a facility, borrower or alternative ID for entity-, project-, programme- or workspace-level checks. Use existing scoped references and optional links before adding types. A grant or TA intervention must not be modelled as debt to satisfy validation. Keep credit-specific roles and checks in the framework; add specialist requirements through the existing adjustments and only model new roles/types when a worked case justifies them. Preserve the difference between specialist advice, verified information and accountable decisions. Do not introduce a general-purpose workflow, mandate or permissions engine in this pilot. See [professional perspectives](../guidance/PROFESSIONAL-PERSPECTIVES.md).
