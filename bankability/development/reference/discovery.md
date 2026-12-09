---
title: Discovery
about: reference
area: investigating
---

# Discovery

## What it is

A discovery check finds out what is in the deal and which checks apply to it. It tests no testable statement: its answer opens or closes other checks, calls for an entity or a relationship, or describes the business. [How investigations develop](../explanations/how-investigations-develop.md) explains this with an example.

## What we know

**In the paper.** A check applies because of what is discovered, or because a [requirement](requirement.md) calls for it. While it is not known whether a check applies, it stays open, and an exclusion needs evidence of its own. Discovery goes on for the whole investment (paper, section 3).

**In the framework and the tool today.** A check has one of four types: question, risk signal, test or mitigation check (`bankability/README.md`, "A check"). In our reading, a discovery check is a question, a check without an `assumption`: 147 of 643. A discovery answer acts through three fields. `applies_when` is on 30 assessment topics, 24 of them on the kind of credit (OBS_SECTOR_001) or the sector (OBS_SECTOR_002), and 5 on what the business also does (OBS_ACTIVITY_001, asked of every deal; `CHANGES.md`, version 5.0.0). `when` is on 285 checks, 121 with a condition on a question, and `calls_for` on 47, 21 of them questions. While the answer is missing, `holds` in `assess.py` gives no result and the check is awaiting an earlier answer. An answer recorded to such a check still counts. A condition goes by the latest-dated answer to the check it names (`CHANGES.md`, version 0.11.0 of the tool). Once every condition is answered and none holds, the check is not applicable. Once every `applies_when` fails, the topic is not asked. `called_for` lists answers that call for a relationship or an entity the structure lacks, unless a decision covers the check. In Cedar Foods, the answers to OBS_INPUT_001 and OBS_DEBT_001 call for a `supplies_to` and a `lends_to` relationship that are not there. Text questions such as OBS_BUSINESS_MODEL_001, OBS_BUSINESS_MODEL_002 and OBS_FEAS_008 ask for description (`FRAMEWORK.md`, section 7).

**In the guide.** Called-for structure is added, or a decision with no owner or date says why none is needed (`references/framework.md`).

## Assumptions and open points

- What was decided on it on 1 December 2026, and what was rejected: [a check opens on what is discovered, not on the kind of credit](../decisions/activation-by-feature.md).
- Tests do discovery work too: 52 checks other than mitigation checks open on a test's answer, such as OBS_AUTH_002 on OBS_AUTH_001, and 26 checks with an assumption call for structure. Each of the 89 [risk signals](risk-signal.md) opens a test, such as OBS_FX_009 on OBS_FX_008. See [Types of check](types-of-check.md).
- An exclusion records no criteria or scope: see [Applicability](applicability.md).
- `FRAMEWORK.md` (section 7) says a discovery answer that rests on what someone said is marked until a document confirms it. The tool flags it `limited_evidence` only where the stage expects more than `stated`.
- No condition can name a requirement yet: see [Most checks are conditional](../decisions/most-checks-are-conditional.md).
- Proposal: `status` lists each check made not applicable by an answer on stated evidence only: these exclusions are provisional.

## Sources

- Paper, section 3
- `bankability/FRAMEWORK.md`, section 7; `bankability/README.md`
- `aissociate/assess.py`: `holds`, `assess`, `called_for`
- `skill/aissociate/references/framework.md`; Cedar Foods, `status`
