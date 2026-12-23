# Bankability

Bankability says what to investigate on a deal, how what is learned is represented, and how testable statements are tested. This folder holds it. AIssociate, in the rest of the repository, is one implementation of it.

Its core is the Bankability due diligence framework, an adjustable set of due diligence checks. The tool, the guide and the files here call it the framework. It says what a deal folder holds and what needs to be known about a deal. It is data only: lists, a data-room structure and checks. No meaning lives in code.

Version 6.1.1 holds 72 assessment topics with 643 checks in nine assessment areas, a data room of 10 folders with 64 slots, an index of a credit memo in nine parts, and 82 kinds of source. An assessment topic is a named subject of inquiry, such as currency risk or the guarantee. It has a description, which says what is examined and why, and a testable statement, which is what is tested: a condition, an assumption or a target, in one sentence that evidence can show to be false. An assessment area groups the topics on one part of a credit analysis, such as the business or the facility.

- [FRAMEWORK.md](FRAMEWORK.md) explains how the framework is organised, and why. Read it first.
- [CHANGES.md](CHANGES.md) lists what changed: after trials on four real companies, and from the first Bankability.

## The files

```text
bankability/
├── FRAMEWORK.md                 the thinking behind the framework
├── CHANGES.md                   what changed, in the framework and in the tool
├── framework.yaml               name, version and description
├── ontology/                    what a deal is made of
│   ├── entity-kinds.yaml        party, person, facility, contract, asset, project, group
│   ├── relationship-types.yaml  how entities are related, and the role a relationship gives
│   └── source-kinds.yaml        kinds of document, call and note, each with its slot in the data room
├── framework/                   the assessment topics and their checks
│   ├── stages.yaml              the stages of a deal, and the evidence that is ideal at each
│   ├── assessment-areas.yaml    the nine assessment areas, each at one analysis level
│   └── assessment-topics/       one file per assessment topic, in a folder per assessment area
├── indexes/                     ways into the same assessment topics and checks from somewhere else
│   ├── dataroom.yaml            folders, sub-folders and slots: an index of where a document belongs
│   └── memo.yaml                the parts of a credit memo, and the assessment topics that belong in each
├── development/                 the development wiki: the methodology paper, a page for every assessment topic and concept, and the decisions
└── build.py                     checks the framework, builds it, and keeps the development wiki in step with it
```

## The lists

A few fields in the lists decide who is asked what. AIssociate's tool only applies them.

| List | Field | Meaning |
|---|---|---|
| `assessment-areas.yaml` | `analysis_level` | The analysis level of the area: what its topics are asked about. `deal`: the deal as a whole. `party`: each party on its own. `relationship`: each relationship between entities. `facility`: the loan under review. The levels are examined apart. |
| | `asked_of` | `repayment_scope`: the area is asked once, of the repayment scope, the party or group whose cash repays the loan, and not again of a member of a group that is asked the same check. `legal_entity`: it is asked of each legal entity, and never of a group. |
| `entity-kinds.yaml` | `prefix` | The letter that the IDs of such entities start with. |
| | `asked_only` | The only assessment topics an entity of this kind is asked. Set for `person`. |
| | `shown_as` | Words the tool adds when it shows such an entity. A facility is shown as the loan under review. |
| `relationship-types.yaml` | `role_from`, `role_to` | The role the relationship gives to the entity at that end. |
| | `counts_for` | The kinds of entity the relationship must point at to give its role and to be asked its checks. `borrows`, `guarantees`, `supports` and `secures` count for a facility only, `completion_support` for a facility or a project, and `owns` for a party or a group. |
| `source-kinds.yaml` | `slot` | The slot of the data room where such a document belongs. A kind without a slot is not a document of the client's. |

The data room is an index, not folders on disk. The kind of a document gives its slot, and `status` uses the slots to say which documents are still to ask for.

## The memo

`indexes/memo.yaml` is an index too: the parts of a credit memo, and the assessment topics that belong in each (paper, version 76, Annex A.4). It has a version of its own, 2.0.0. It decides nothing: which topics apply to a deal is for the framework, and the assessment status of a topic is for its tests. AIssociate's tool prints a deal by these parts with `show <deal> memo`, and its guide takes them as the outline of a draft.

| Field | Meaning |
|---|---|
| `id`, `title` | The part. The ID names it in an adjustment: `part:financials`. |
| `holds` | What the part says, in a few sentences. The tool prints it above the part, so it is also the instruction to whoever drafts it. |
| `assessment_topic_ids` | The assessment topics that belong in the part, in the order they are read. A topic has one place. The build refuses a topic that no part names. |
| `draws` | What the part brings together instead of topics of its own: `risks`, the topics with an adverse finding, conflicting evidence or a risk signal, with the checks marked as what matters; or `decision`, the necessary conditions with an adverse finding, the actions agreed, the structure that is open and the questions without an answer. |

An institution gives the parts of its own memo as `memo` in its adjustments, in the same form, or changes one part with an adjustment such as `{"do": "change", "target": "part:financials", "set": {"title": "Financial analysis"}}`. A topic that its parts leave out stays visible: the tool prints it under "In no part of the memo".

## An assessment topic

An assessment topic is one subject of inquiry with one testable statement: a condition, an assumption or a target, in a sentence that can turn out false. Its description says what is examined and why. It holds the checks that try to show that the statement is false.

| Field | Meaning |
|---|---|
| `id`, `title` | The ID never changes and is never used again for something else. |
| `description` | What the topic examines and why, in 40 to 70 words, in the language of practice. It need not be falsifiable. See "Writing a description". |
| `assessment_area` | The assessment area it belongs to. |
| `testable_statement` | What is tested: a condition that must hold, an assumption about how the business withstands stress, or a target, in one sentence of at most about 40 words. |
| `statement_type`, `basis` | The statement type: `necessary_condition`, a state of fact or law that must hold; `resilience_assumption`, what a shock, a price, a forecast or the loss of something relied on would do; or `outcome_target`, a dated target that can be measured. And what its tests rest on: `observed`, or `modelled` under assumptions. Every testable statement has both since version 5.0.0. |
| `due_by` | The stage its checks are ideally answered by. A target, not a gate. |
| `applies_to` | Who or what it is asked about: `deal`, a role such as `borrower` or `financed_project`, a kind of entity such as `facility`, or a type of relationship such as `guarantees`. |
| `applies_when` | Optional. It applies only when discovery has given one of these answers. Until that is known its checks show as awaiting an earlier answer. An answer recorded meanwhile still counts. |
| `matters_more_when`, `matters_less_when` | Optional. Answers that raise or lower its importance, each with the reason. |
| `review_when` | Optional. A new source of a kind, or an answer to a check, that calls for a review of the topic, each with the reason. |
| `checks` | The checks. |

## A check

A check is of one of four types.

- A **question** opens the topic or describes it. It tests nothing.
- A **risk signal** shows an exposure: a reason to look more closely. It is written like a test, and names in `follow_up_test_ids` the test that settles what it shows. That test opens on the risk signal: its `when` names the signal. An answer against the signal's assumption calls for that test. It does not go against the testable statement.
- A **test** can show that the testable statement is false. It has an `assumption`, and `contradicted_by` or `flag_when`.
- A **mitigation check** is asked once a risk signal or a test that it names has gone against its assumption. It asks about a mitigation measure, such as a hedge, a covenant or a guarantee. It has `is_mitigation_check: true`.

A check is a risk signal only where three things hold. With the wrong answer, the testable statement can still be true. The topic holds a test that the signal opens, and whose favourable answer shows that this very exposure does not break the statement. And a lender can answer that test: from figures the framework asks for, from documents, or from a model that the borrower or the lender usually has by then. Where one of these fails, the check stays a test of the statement: an exposure that nobody can test further is, for the lender, an adverse finding. Version 6.0.0 holds 89 risk signals. `OBS_FX_008` with `OBS_FX_009` is the model: debt in a currency the party does not earn calls for the test of a fall of that currency.

| Field | Meaning |
|---|---|
| `id`, `question` | |
| `answer` | `yes_no`, `number`, `choice` or `text`. A `choice` has `options`, and `many: true` if several may apply. A `number` has a `unit`. |
| `assumption` | On a test or a mitigation check: the statement the check tests. It is good news when it holds. |
| `contradicted_by` | On a yes/no check: the answer that contradicts the assumption, `yes` or `no`. |
| `flag_when` | On a number or a choice: the threshold, such as `above 20`, `is merchant` or `is poor or end_of_life`. An answer that meets it goes against the assumption. |
| `why` | Why the question is asked. With `flag_when`: why the threshold is where it is. |
| `follow_up_test_ids` | On a risk signal: a list of the tests of the same topic that settle what it shows, and that open on it. |
| `is_mitigation_check` | `true` on a mitigation check. |
| `due_by` | Only if it differs from the topic's. |
| `applies_to` | Only if it differs from the topic's. |
| `when` | Asked only when one of these conditions holds. Until that is known the check shows as awaiting an earlier answer. That is not a block: an answer recorded meanwhile still counts. |
| `after` | Waits until these checks have an answer. The base framework does not use it, because no check waits merely for another check. The adjustments of an institution or of a deal can. |
| `calls_for` | Answers that mean a relationship or an entity must be in the structure. |
| `look_in` | The data-room slots where the answer is usually found. |
| `evidence` | Kinds of source by strength: `best`, `supporting`, and `stated` for what someone reported. |
| `ask` | How to put the question to the client. |
| `if_unknown` | What not knowing means. |
| `note` | A caution for whoever answers. |
| `leads_to` | An assessment topic to look at, named in `assessment_topic_id`, when the answer is as given, with the reason. |

A condition names a check and what its answer must be: `{check: OBS_REV_001, is: true}`, `{check: OBS_REV_001, answered: true}`, or `{check: OBS_DEBT_008, against: true}` for an answer that goes against that check's own assumption. Several conditions mean any of them.

A condition is looked up for the same party or relationship the check is asked about, and then for the deal. It never looks at another party. Where entries of recorded information of different dates answer the check it names, the latest counts.

`calls_for` is a list: `{is: true, relationship: [guarantees, supports]}` means that a yes calls for a relationship of one of these types, and `{is: greenfield, entity_kind: project}` for an entity of that kind. `end: to` or `end: from` says which end of the relationship the party asked about must be: an owner is called for with `{is: company, relationship: [owns], end: to}`.

## Build it

```bash
python3 bankability/build.py
```

This checks the framework and writes `aissociate/framework.json`, the one file the tool reads. It needs PyYAML. The tool does not.

It also keeps [the development wiki](development/README.md) in step. It makes a page for an assessment topic that has none, and writes on each topic's page its description and what the framework holds on it. It writes the framework's figures and its assessment areas on the page that says how the framework is organised, the lists of the technical reference and of the decisions, and the complete index. It reports a page that names an assessment topic or a check the framework does not hold, and a description that breaks its rule.

It refuses a framework in which an ID is used twice, a reference points at nothing, an assumption has no answer that can go against it, a threshold has no reason, a risk signal names no test of its own topic or a test that does not open on it, a statement type comes without a basis, a topic with a statement type has no test of the statement, a mitigation check has no `when`, a condition names an answer the check cannot have, a type of relationship counts for a kind of entity that does not exist, or a kind of entity is asked only a topic that does not exist.

```bash
python3 bankability/build.py --site site
```

This also writes one Markdown page per assessment topic and per data-room folder, an index and the lists. A site generator can publish that folder as it is.

## Writing a description

The description is the first thing a reader sees of an assessment topic: on its page, on the page of its assessment area and on a website. It says what is being investigated and why. What is tested stays in the testable statement beneath it.

- **Two to four sentences, 40 to 70 words**, in the words a practitioner would use to a colleague.
- **It says what is examined and why it matters.** It takes no side and need not be falsifiable.
- **It is written from the subject's side.** An investment officer, a chief financial officer, a credit executive and an environmental, social or legal specialist should each recognise their own question in it. It names the lender or debt service only where the topic is about the loan itself.
- **No fixed opening.** A run of descriptions that all begin the same way reads as a form.
- **No identifier, no threshold and no mention of the tool.**
- **Where a neighbouring topic takes over, it says so in a clause**, and names that topic by its title.
- **It is true to the checks.** It promises nothing that no check asks, and leaves out no large part of what they ask.

The description of an assessment area is a short lead, of at most 60 words, on what the area examines. The build refuses a description of a topic that is outside 40 to 70 words, that names an identifier, or that opens with "The lender relies".

## Writing a testable statement and its checks

Version 5.0.0 rebuilt every testable statement by these rules, from its page in [the development wiki](development/README.md). They hold for every later change.

- **A testable statement** is one sentence of at most about 40 words that can turn out false, with a statement type and a basis. It is reworded only to repair a defect, never to make a check fit.
- **The type of a check** follows from one question: if the answer goes the wrong way, is the testable statement false as worded? If so, the check is a test of the statement. Observed harm to people or to the environment, a breach of law, and a right or a permission that is missing are tests of the statement.
- **A risk signal** meets the three conditions above. Several risk signals on one risk driver share one test, which opens on any of them.
- **A test of a resilience assumption** names the risk driver, the shock, the horizon and what is assumed. Its severity is a guide, and an institution can set its own. Its note asks to record the case, its inputs, the model with its version, and the date.
- **A test of a statement about every member of a set** is decided by one counterexample. Its note says what the set is, and that a favourable answer needs the whole set examined.
- **"Not found" is not "no".** Where a favourable answer could mean that nobody looked, the note names a search that a lender can do by the stage of the check.
- **A margin** is a number question beside a test, asked when the test is answered. It is added where the model or the document that answers the test gives that number anyway.
- **A mitigation check** names in its `when` the risk signals it answers and the test those signals call for. Its note says what follows once the mitigation measure holds: after a remedy, the test is answered again on a new date; with a buffer, the case of the test is run again; after a transfer, whoever now carries the risk is looked at.
- **Every test of a testable statement says in `if_unknown`** what not knowing means for the statement.
- **A new check is asked only when something calls for it.** It has a `when`. No check is added for symmetry or for completeness.
- **No check is removed, and no question changes its meaning.** Earlier deal folders hold answers to it. A check may move to another assessment topic with its ID.

## Change it

Edit the YAML and build. Give a new check or assessment topic a new ID. An ID is never used again, and a check whose meaning changes gets a new one. Raise the version in `framework.yaml`.

A deal folder holds a copy of the framework it started with. The tool's `upgrade` command puts the newer framework into it, names the recorded answers whose check is gone, and lists the checks that are new, gone or changed. It also brings a deal folder made by an earlier version of the tool to the present format of the record.

An institution or a deal does not edit these files. It adjusts the framework in its own adjustments, which the tool applies on top of the base framework: it can add checks, change a threshold, and switch a check off with a reason.

## Limits

The base framework holds at most 1,200 checks in at most 100 assessment topics. It holds 643 in 72 today. An institution's own checks and a deal's own checks do not count.

It grows by conditional checks: at most 220 checks carry no condition, and 199 do today. A check is conditional when it has a `when` or its topic has an `applies_when`. The limit of 220 is proposed, and not yet confirmed.

`tests/test_framework.py` fails when the framework passes a limit.

## Licence

Under discussion. The MIT licence is proposed. See [LICENSE](../LICENSE).
