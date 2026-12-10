---
title: Vocabulary
about: reference
area: how-it-works
---

# Vocabulary

## What it is

The words that the framework, the tool, the guide and this wiki use, each with its meaning, its name in the files and the earlier word it replaced. [How Bankability works](../explanations/how-bankability-works.md) shows them in use.

## What we know

**In the paper.** The methodology paper, version 76, was written before these words were fixed. It says claim, robustness claim and mitigant, among others. A page of this wiki gives the paper's content in today's words, and names the paper's word once where that helps to find the passage.

**In the framework and the tool today.** Framework 6.0.0, tool 0.14.0 and record format 2 use the words below in their files, keys, states, commands and messages (`bankability/CHANGES.md`, 6.0.0). An identifier keeps the letters it had: `CAS_` for an assessment topic, `OBS_` for a check, `F-` for an entry.

### What is assessed

| Word | Meaning | In the files | Earlier word |
|---|---|---|---|
| Framework | The Bankability due diligence framework: the assessment topics, their checks, the ontology and the indexes. The base framework is the public one, before any adjustment. | `bankability/framework.yaml`, `aissociate/framework.json` | the list, the standard, the DDQ |
| Assessment topic | One thing the lender relies on, with its testable statement and the checks under it. "Topic" after the first use. | `assessment_topics` | indicator, claim |
| Testable statement | The sentence of a topic: what has to be true, worded so that evidence can show it to be false. "Statement" after the first use. | `testable_statement` | claim |
| Statement type | Necessary condition, resilience assumption or outcome target. | `statement_type` | necessary, robustness, outcome |
| Assessment area | One of the nine groups of topics, such as the business or the facility. | `assessment_areas` | pillar |
| Analysis level | What an area's topics are asked about: the deal, a party, a relationship or the facility. | `analysis_level` | layer |
| Check | One question under a topic. Its type is question, risk signal, test or mitigation check. | `checks` | job, kind of check |
| Risk signal | A check whose answer shows an exposure and calls for a test. It does not count against the statement. | `follow_up_test_ids` | signal |
| Test | A check whose answer can contradict the statement. | `assumption`, `contradicted_by`, `flag_when` | claim test |
| Mitigation check | A check that is asked once a risk signal or a test has gone against its assumption. | `is_mitigation_check` | mitigant |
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

**Words that keep their ordinary meaning.** A legal, insurance or tax claim is still a claim. A standard of others, such as the IFC Performance Standards, is still a standard. An impact indicator or a financial indicator is still an indicator.

**Pages in the words of their date.** The decisions, the paper, the entries of `bankability/CHANGES.md` before 6.0.0 and three research pages keep the words they were written in. The column "Earlier word" reads them.

## Assumptions and open points

- On the page of a topic and inside the framework's checks, the sentence is called "the statement" and the unit "the topic", also where the statement type would allow "the condition" or "the assumption". Those two words already name parts of a check: the condition under which it is asked, and the answer it assumes. The owner's editorial guide asks for the specific word in prose (`editorial/guidance/TERMINOLOGY.md`, "Language of investment practice"). This was put to him as a reading of ours. On 10 December 2026 he left it to our recommendation, so the two words stand.
- The paper keeps its earlier words until its author writes a new version. The feedback on the paper lists the words that changed.
- The actions of an adjustment keep their earlier names in the files: `switch_off` with the strength `not_now` or `not_for_this_deal`, and `switch_on`. The states they lead to are "deferred" and "excluded".

## Sources

- `editorial/guidance/TERMINOLOGY.md`, in the owner's editorial guide of 9 December 2026, version 0.6
- `bankability/CHANGES.md`, 6.0.0
- `bankability/README.md`, "An assessment topic" and "A check"
- `aissociate/store.py` and `aissociate/assess.py`, for the tables, the states and the statuses
- [One vocabulary for the framework, the tool and the wiki](../decisions/one-vocabulary.md)
- [Feedback on the methodology paper](../paper-feedback.md)
