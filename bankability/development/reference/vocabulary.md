---
title: Vocabulary
about: reference
---

# Vocabulary

The words that the framework, the tool, the guide and this wiki use, each with its meaning, its name in the files and the earlier word it replaced. [How Bankability works](../explanations/how-bankability-works.md) shows them in use.

## The words

### What is assessed

| Word | Meaning | In the files | Earlier word |
|---|---|---|---|
| Framework | The Bankability due diligence framework: the assessment topics, their checks, the ontology and the indexes. The base framework is the public one, before any adjustment. | `bankability/framework.yaml`, `aissociate/framework.json` | the list, the standard, the DDQ |
| Assessment topic | A named subject of inquiry, such as currency risk or the guarantee, with its description, what is tested and the checks under it. "Topic" after the first use. | `assessment_topics` | indicator, claim |
| Description | What a topic investigates and why, in the language of practice. It takes no side and need not be falsifiable. | `description` | |
| Testable statement | The technical name for what a topic tests: a sentence worded so that evidence can show it to be false. In prose the specific word is used: a condition, an assumption or a target. | `testable_statement` | claim |
| Condition | Something that must hold: the licence is valid, the guarantee can be claimed. | `statement_type: necessary_condition` | necessary claim |
| Assumption | What is taken to hold under stress, and tested on a case: a fall in the currency, the loss of a customer. | `statement_type: resilience_assumption` | robustness claim |
| Target | A measurable outcome to be reached by a date. | `statement_type: outcome_target` | outcome claim |
| Hypothesis | A tentative explanation that an investigation is testing, such as "the drought explains the fall in margin". Used in prose. It is not an object in the record. | | |
| Statement type | Necessary condition, resilience assumption or outcome target. | `statement_type` | necessary, robustness, outcome |
| Assessment area | One of the nine groups of topics, such as the business or the facility. | `assessment_areas` | pillar |
| Analysis level | What an area's topics are asked about: the deal, a party, a relationship or the facility. | `analysis_level` | layer |
| Check | One question under a topic. Its type is question, risk signal, test or mitigation check. | `checks` | job, kind of check |
| Conditional check | A check that is asked only when the kind of investment or an earlier answer calls for it. A check is "asked when" something holds. | `when`, and `applies_when` on its topic | check with a condition |
| Adverse answer | An answer that goes against what a check expects. | `contradicted_by` | answer against its assumption |
| Threshold | The level at which an answer counts against a condition or an assumption, such as "above 20". It is indicative, and an institution sets its own. | `flag_when` | reference point |
| Risk signal | A check whose answer shows an exposure and calls for a test. It does not count against the condition or the assumption. | `follow_up_test_ids` | signal |
| Test | A check whose answer can contradict the condition, the assumption or the target. | `assumption`, `contradicted_by`, `flag_when` | claim test |
| Mitigation check | A check that is asked once a risk signal or a test has had an adverse answer. | `is_mitigation_check` | mitigant |
| Mitigation measure | What limits a loss: a hedge, a covenant, a guarantee. | | mitigant |
| Risk driver | The variable whose shock a resilience assumption is about, such as a currency or an input price. | | driver |
| Adjustments | What an institution or a deal adds to the base framework, changes in it or excludes from it. | `Internal/record/institution.json`, `deal.json` | layer |
| Initial screening | The checks asked of every deal before anything else is known. | | baseline screening |

### What is recorded

| Word | Meaning | In the files | Earlier word |
|---|---|---|---|
| Recorded information | What the sources say, kept in the record with the source of each piece. It is not thereby established. | `recorded_information` | facts |
| Entry | One row of recorded information. "Fact" stays for something established. | | fact |
| Origin | Who says it: a document, the client, the analyst, a third party, or an inference. | `information_origin` | said by |
| Entity | A party, person, facility, contract, asset, project or group. | `entities`, `entity_kinds` | subject |
| Relationship | How two entities relate, such as `borrows` or `guarantees`. A hyperlink is still a link. | `relationships`, `relationship_types` | link |
| Primary and secondary source of repayment | What repays the loan, and what the lender falls back on. | | first and second way out |
| Dependencies | What repayment depends on, followed wherever it points. | | reliance |
| Repayment scope | The party or group whose cash flow repays the loan. It is one use of the analysis scope. | `repayment_scope` | perimeter |
| Investment wiki | The pages an AI assistant writes on one deal from the record. | `Internal/wiki/` | wiki of a deal |

### What the tool reports

| Word | Meaning | Earlier word |
|---|---|---|
| State of a check | Open, answered, conflicting evidence, not applicable, awaiting an earlier answer, awaiting a named entity, deferred, excluded or closed by decision. | waiting, contested, parked, off |
| Flags on an answer | Limited evidence, evidence outdated, and reported only: "client statement only" or "stated evidence only". | thin, old, own word |
| Assessment status of a topic | Adverse finding, conflicting evidence, not yet tested, no adverse findings so far, or supported by available evidence. | challenged, contested, not tested, stands so far, stands |
| Review required | A source or an answer has arrived that calls for a review of the topic (`review_when`). | look again |
| Next steps | What the tool lists as candidates for the work ahead. The paper's word for the advice built on it, roadmap, stays. | the next list |
| Test case | A deal against which a change is tried. | regression case |
| Limits of inference | What may not be concluded from what. | prohibited inferences |

Discovery, requirement, objective, materiality, applicability and stage keep their names.

## Rules

- **In the methodology paper.** Version 76 was written before these words were fixed. It says claim, robustness claim and mitigant, among others. A page of this wiki gives its content in today's words, and names the paper's word once where that helps to find the passage. Version 77 says testable statement, assessment topic, resilience assumption and mitigation check, and keeps DDQ for the framework.
- **Since when.** Since framework 6.0.0, tool 0.14.0 and record format 2, the files, keys, states, commands and messages use the words above (`bankability/CHANGES.md`, 6.0.0). Framework 6.1.0 added the description of a topic and the word "threshold". Framework 6.1.1 took the specific word into the texts of the checks.
- **Identifiers.** An identifier keeps the letters it had: `CAS_` for an assessment topic, `OBS_` for a check, `F-` for an entry.
- **Words that keep their ordinary meaning.** A legal, insurance or tax claim is still a claim. A standard of others, such as the IFC Performance Standards, is still a standard. An impact indicator or a financial indicator is still an indicator.
- **Pages in the words of their date.** The decisions, version 76 of the paper, the entries of `bankability/CHANGES.md` before 6.0.0 and three research pages keep the words they were written in. The column "Earlier word" reads them.

## Open points

- The specific word is used where it is meant: "the condition", "the assumption" or "the target", by the statement type of the topic, and "testable statement" where all three are meant ([The wiki in three areas, a description for every topic, and the specific word](../decisions/the-wiki-in-three-areas.md), decided by the owner on 10 December 2026). Inside a check the two words are avoided: a check is "asked when", and its answer is "adverse" or not.
- The field of a check that holds the answer it expects keeps the name `assumption`. Left as it is: renaming it would send every deal folder through `upgrade` again.
- The texts of the checks use the specific word since framework 6.1.1. One topic keeps "the statement": [Conditions and follow-up](../assessment-topics/CAS_CONDITIONS_001.md), whose subject is the conditions of the facility, so that "the condition" would be read as one of those.
- Version 77 of the paper was written after these words were fixed, and still calls the framework the DDQ. Whether this wiki should follow is for the owner to say.
- The actions of an adjustment keep their earlier names in the files: `switch_off` with the strength `not_now` or `not_for_this_deal`, and `switch_on`. The states they lead to are "deferred" and "excluded".

## Sources

- `editorial/guidance/TERMINOLOGY.md`, in the owner's editorial guide of 9 December 2026, version 0.6
- `bankability/CHANGES.md`, 6.0.0, 6.1.0 and 6.1.1
- `bankability/README.md`, "An assessment topic" and "A check"
- `aissociate/store.py` and `aissociate/assess.py`, for the tables, the states and the statuses
- [One vocabulary for the framework, the tool and the wiki](../decisions/one-vocabulary.md)
- [Feedback on the methodology paper](../paper-feedback.md)
