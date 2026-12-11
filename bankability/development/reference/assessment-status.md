---
title: Assessment status
about: reference
---

# Assessment status

An assessment status says where an assessment topic stands for one entity, on the answers recorded so far. [From findings to decisions](../explanations/from-findings-to-decisions.md) explains what each status means and what it does not.

## Rules

- **In the methodology paper.** The paper keeps nine dimensions apart: applicability, test coverage, basis and outcome, evidence quality, human review, materiality, the status of a mitigation measure, its effect, and the status of the decision (paper, section 6). One summary state for each check is enough: it reflects the evidence, shows adverse results and the limits of coverage, and keeps the details within reach (paper, Annex A.1). The paper calls it the headline state.
- **State of a check.** A check has a state of its own, which says whether it can be answered now and whether it has been. The tool gives each check, for each entity or relationship it is asked of, one of nine states: `open`, `answered`, `conflicting_evidence`, `not_applicable`, `awaiting_applicability` (shown as "awaiting an earlier answer"), `awaiting_entity` (shown as "awaiting a named entity"), `deferred`, `excluded` and `closed_by_decision`.
- **Status of a topic.** The tool gives each topic, for each entity, one of five statuses, worst first: adverse finding, conflicting evidence, not yet tested, no adverse findings so far, supported by available evidence (`FRAMEWORK.md`, section 6).
- **Kinds of adverse finding.** An adverse finding says which kind it is, by the statement type and its basis: a condition not met, a downside test failed under its stated assumptions, an assumption contradicted, or a target not met.
- **Reports only.** A topic whose only favourable answers rest on reports stays not yet tested, and is shown as "supporting evidence needed".
- **Risk signal.** A risk signal against its assumption gives no adverse finding, and `status` prints a line "Risk signal".
- **The nine dimensions.** The table gives what the tool has today for each dimension of the paper.

| Dimension | What the tool has today |
|---|---|
| Applicability | `awaiting_applicability`, `awaiting_entity`, `not_applicable`, `deferred`, `excluded`: [Applicability](applicability.md) |
| Test coverage | `open` and the two awaiting states; "tests answered n of m" in `show <deal> assessments`: [Test coverage](test-coverage.md) |
| Basis and outcome | against the assumption or not, or a risk signal; the topic's `basis`, `observed` or `modelled`; the kind of adverse finding: [Test](test.md) |
| Evidence quality | the tier, limited evidence, evidence outdated, reported only, `conflicting_evidence`: [Evidence quality](evidence-quality.md) |
| Human review | the log names who made each change: [Human review](human-review.md) |
| Materiality | the `matters` mark: [Materiality](materiality.md) |
| Status of a mitigation measure | a decision with an owner or a date |
| Effect of a mitigation measure | holds, fails or not known, beside the topic's status |
| Decision status | an agreed action, or `closed_by_decision` |

## Where it is implemented

- `aissociate/assess.py`: `assess` gives each check its state, and `assess_topics` gives each topic its status.
- `aissociate/pages.py`: `shown_state` and `status_of` give the words in which a state and a status are shown.
- In the invented Cedar Foods deal, Profitability has an adverse finding, shown as "assumption contradicted" (OBS_COST_004), and Currency risk is not yet tested, under the risk signal OBS_FX_008.

## Open points

- Until version 6.0.0 one state, `waiting`, mixed several causes. It is now two states: an earlier answer is missing, or the entity that would be asked is not named. Where both hold, the tool shows the second. A mitigation check that nothing has called for yet still counts as awaiting an earlier answer, and the count line says how many of those there are.
- An answer against the statement has the state `answered`. Only its mark "an adverse finding" on the page of checks, and the status of the topic, show the adverse result.
- Proposal: make the state `answered, against` for such an answer. Try it on OBS_COST_004, which gives Profitability an adverse finding in Cedar Foods.
- Undecided: whether partial coverage becomes a state of a check or of a topic.

## Sources

- Paper, section 6 and Annex A.1
- `bankability/FRAMEWORK.md`, section 6
- `aissociate/assess.py` and `aissociate/pages.py`
- `bankability/CHANGES.md`, versions 4.5.0, 5.0.0 and 6.0.0
- `skill/aissociate/references/framework.md`
