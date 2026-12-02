# Bankability

Bankability says what to investigate on a deal, how what is learned is represented, and how claims are tested. This folder holds it. AIssociate, in the rest of the repository, is one implementation of it.

Its list of checks is the Bankability DDQ, an adjustable list of due diligence checks. The tool, the guide and the files here call it the standard. It says what a deal folder holds and what must be known about a deal. It is data only: lists, a data-room structure and checks. No meaning lives in code.

Version 5.1.0 holds 72 indicators with 643 checks in nine pillars, a data room of 10 folders with 64 slots, an index of a credit memo in nine parts, and 82 kinds of source.

- [FRAMEWORK.md](FRAMEWORK.md) explains how the standard is organised, and why. Read it first.
- [CHANGES.md](CHANGES.md) lists what changed: after trials on four real companies, and from the first Bankability's standard.

## The files

```text
bankability/
├── FRAMEWORK.md            the thinking behind the standard
├── CHANGES.md              what changed, in the standard and in the tool
├── standard.yaml           name and version
├── ontology/               what a deal is made of
│   ├── subject-kinds.yaml  party, person, facility, contract, asset, project, group
│   ├── link-types.yaml     how subjects are linked, and the role a link gives
│   └── source-kinds.yaml   kinds of document, call and note, each with its slot in the data room
├── ddq/                    the checks
│   ├── stages.yaml         the stages of a deal, and the evidence that is ideal at each
│   ├── pillars.yaml        the nine pillars, each in one layer
│   └── indicators/         one file per indicator, in a folder per pillar
├── indexes/                ways into the same claims and checks from somewhere else
│   ├── dataroom.yaml       folders, sub-folders and slots: an index of where a document belongs
│   └── memo.yaml           the parts of a credit memo, and the claims that belong in each
├── development/            the wiki of the development: the methodology paper, a page for every claim and concept, and the decisions
└── build.py                checks the standard, builds it, and keeps the wiki in step with it
```

## The lists

A few fields in the lists decide who is asked what. AIssociate's tool only applies them.

| List | Field | Meaning |
|---|---|---|
| `pillars.yaml` | `asked_of` | `perimeter`: the pillar is asked once, of the party or group whose cash repays the loan, and not again of a member of a group that is asked the same check. `entity`: it is asked of each legal entity, and never of a group. |
| `subject-kinds.yaml` | `prefix` | The letter that the IDs of such subjects start with. |
| | `asked_only` | The only indicators a subject of this kind is asked. Set for `person`. |
| | `shown_as` | Words the tool adds when it shows such a subject. A facility is shown as the loan under review. |
| `link-types.yaml` | `role_from`, `role_to` | The role the link gives to the subject at that end. |
| | `counts_for` | The kinds of subject the link must point at to give its role and to be asked its checks. `borrows`, `guarantees`, `supports` and `secures` count for a facility only. `owns` counts for a party or a group. |
| `source-kinds.yaml` | `slot` | The slot of the data room where such a document belongs. A kind without a slot is internal. |

The data room is an index. A deal folder keeps every document of the client in one folder, and lists them by these folders and slots.

## The memo

`indexes/memo.yaml` is an index too: the parts of a credit memo, and the claims that belong in each (paper, Annex A.4). It has a version of its own. It decides nothing: which claims apply to a deal is for the list, and where a claim stands is for its tests. AIssociate's tool prints a deal by these parts with `show <deal> memo`, and its guide takes them as the outline of a draft.

| Field | Meaning |
|---|---|
| `id`, `title` | The part. The ID names it in an adjustment: `part:financials`. |
| `holds` | What the part says, in a few sentences. The tool prints it above the part, so it is also the instruction to whoever drafts it. |
| `claims` | The indicators whose claims belong in the part, in the order they are read. A claim has one place. The build refuses an indicator that no part names. |
| `draws` | What the part brings together instead of claims of its own: `risks`, the claims that are challenged, contested or under a risk signal, with the checks marked as what matters; or `decision`, the challenged necessary conditions, the actions agreed, the structure that is open and the questions without an answer. |

An institution gives the parts of its own memo as `memo` in its layer, in the same form, or changes one part with an adjustment such as `{"do": "change", "target": "part:financials", "set": {"title": "Financial analysis"}}`. A claim that its parts leave out stays visible: the tool prints it under "In no part of the memo".

## An indicator

An indicator is one claim: what the lender relies on, in a sentence that can turn out false. It holds the checks that try to disprove it.

| Field | Meaning |
|---|---|
| `id`, `title` | The ID never changes and is never used again for something else. |
| `pillar` | The pillar it belongs to. |
| `claim` | What the lender relies on, in one sentence of at most about 40 words. |
| `type`, `basis` | The type of the claim: `necessary`, a state of fact or law that must hold; `robustness`, what a shock, a price, a forecast or the loss of something relied on would do; or `outcome`, a dated target that can be measured. And what its tests rest on: `observed`, or `modelled` under assumptions. Every claim in version 5.0.0 has both. |
| `due_by` | The stage its checks are ideally answered by. A target, not a gate. |
| `applies_to` | Who or what it is asked about: `deal`, a role such as `borrower` or `financed_project`, a kind of subject such as `facility`, or a kind of link such as `guarantees`. |
| `applies_when` | Optional. It applies only when discovery has given one of these answers. Until that is known its checks show as waiting. An answer recorded meanwhile still counts. |
| `matters_more_when`, `matters_less_when` | Optional. Answers that raise or lower its importance, each with the reason. |
| `look_again_when` | Optional. A new source of a kind, or an answer, that should make someone look at the claim again. |
| `checks` | The checks. |

## A check

A check has one of four jobs.

- A **question** opens the topic or describes it. It tests nothing.
- A **signal** shows an exposure: a reason to look more closely. It is written like a test, and names in `tested_by` the test that settles what it shows. That test opens on the signal: its `when` names the signal. An answer against the signal's assumption calls for that test. It does not go against the claim.
- A **test** can disprove the claim. It has an `assumption`, and `disproved_by` or `flag_when`.
- A **mitigant** is asked once a signal or a test that it names has gone against its assumption. It has `mitigant: true`.

A check is a signal only where three things hold. With the wrong answer, the claim can still be true. The indicator holds a test that the signal opens, and whose favourable answer shows that this very exposure does not break the claim. And a lender can answer that test: from figures the list asks for, from documents, or from a model that the borrower or the lender usually has by then. Where one of these fails, the check stays a test of the claim: an exposure that nobody can test further is, for the lender, a finding against the claim. Version 5.0.0 holds 88 signals. `OBS_FX_008` with `OBS_FX_009` is the model: debt in a currency the party does not earn calls for the test of a fall of that currency.

| Field | Meaning |
|---|---|
| `id`, `question` | |
| `answer` | `yes_no`, `number`, `choice` or `text`. A `choice` has `options`, and `many: true` if several may apply. A `number` has a `unit`. |
| `assumption` | On a test or a mitigant: the statement the check tests. It is good news when it stands. |
| `disproved_by` | On a yes/no check: the answer that disproves the assumption, `yes` or `no`. |
| `flag_when` | On a number or a choice: the reference point, such as `above 20`, `is merchant` or `is poor or end_of_life`. An answer that meets it goes against the assumption. |
| `why` | Why the question is asked. With `flag_when`: why the reference point is where it is. |
| `tested_by` | On a signal: the test of the same indicator that settles what it shows, and that opens on it. |
| `mitigant` | `true` on a mitigant. |
| `due_by` | Only if it differs from the indicator's. |
| `applies_to` | Only if it differs from the indicator's. |
| `when` | Asked only when one of these conditions holds. Until that is known the check shows as waiting. That is not a block: an answer recorded meanwhile still counts. |
| `after` | Waits until these checks have an answer. The common list does not use it, because no check waits merely for another check. A layer of an institution or of a deal can. |
| `calls_for` | Answers that mean a link or a subject must be in the structure. |
| `look_in` | The data-room slots where the answer is usually found. |
| `evidence` | Kinds of source by strength: `best`, `supporting`, and `stated` for what someone said. |
| `ask` | How to put the question to the client. |
| `if_unknown` | What not knowing means. |
| `note` | A caution for whoever answers. |
| `leads_to` | An indicator to look at when the answer is as given, with the reason. |

A condition names a check and what its answer must be: `{check: OBS_REV_001, is: true}`, `{check: OBS_REV_001, answered: true}`, or `{check: OBS_DEBT_008, against: true}` for an answer that goes against that check's own assumption. Several conditions mean any of them.

A condition is looked up for the same party or link the check is asked about, and then for the deal. It never looks at another party. Where facts of different dates answer the check it names, the latest counts.

`calls_for` is a list: `{is: true, link: [guarantees, supports]}` means that a yes calls for a link of one of these kinds, and `{is: greenfield, kind: project}` for a subject of that kind. `end: to` or `end: from` says which end of the link the party asked about must be: an owner is called for with `{is: company, link: [owns], end: to}`.

## Build it

```bash
python3 bankability/build.py
```

This checks the standard and writes `aissociate/standard.json`, the one file the tool reads. It needs PyYAML. The tool does not.

It also keeps [the development wiki](development/README.md) in step: it makes a page for an indicator that has none, writes on each such page what the standard holds, writes the contents page, and reports a page that names an indicator or a check the standard does not hold.

It refuses a standard in which an ID is used twice, a reference points at nothing, an assumption has no answer that can go against it, a reference point has no reason, a signal names no test of its own indicator or a test that does not open on it, a type comes without a basis, a claim with a type has no test of the claim, a condition names an answer the check cannot have, a link counts for a kind of subject that does not exist, or a kind of subject is asked only an indicator that does not exist.

```bash
python3 bankability/build.py --site site
```

This also writes one Markdown page per indicator and per data-room folder, an index and the lists. A site generator can publish that folder as it is.

## Writing a claim and its checks

Version 5.0.0 rebuilt every claim by these rules, from its page in [the development wiki](development/index.md). They hold for every later change.

- **A claim** is one sentence of at most about 40 words that can turn out false, with a type and a basis. It is reworded only to repair a defect, never to make a check fit.
- **The job of a check** follows from one question: if the answer goes the wrong way, is the claim false as worded? If so, the check is a test of the claim. Observed harm to people or to the environment, a breach of law, and a right or a permission that is missing are tests of the claim.
- **A signal** meets the three conditions above. Several signals on one driver share one test, which opens on any of them.
- **A test of a robustness claim** names the driver, the shock, the horizon and what is assumed. Its severity is a guide, and an institution can set its own. Its note asks to record the case, its inputs, the model with its version, and the date.
- **A test of a claim about every member of a set** is decided by one counterexample. Its note says what the set is, and that a favourable answer needs the whole set examined.
- **"Not found" is not "no".** Where a favourable answer could mean that nobody looked, the note names a search that a lender can do by the stage of the check.
- **A margin** is a number question beside a test, asked when the test is answered. It is added where the model or the document that answers the test gives that number anyway.
- **A mitigant** names in its `when` the signals it answers and the test those signals call for. Its note says what follows once it holds: after a remedy, the test is answered again on a new date; with a buffer, the case of the test is run again; after a transfer, whoever now carries the risk is looked at.
- **Every test of a claim says in `if_unknown`** what not knowing means for the claim.
- **A new check is asked only when something calls for it.** It has a `when`. No check is added for symmetry or for completeness.
- **No check is removed, and no question changes its meaning.** Earlier deal folders hold answers to it. A check may move to another indicator with its ID.

## Change it

Edit the YAML and build. Give a new check or indicator a new ID. An ID is never used again, and a check whose meaning changes gets a new one. Raise the version in `standard.yaml`.

A deal folder holds a copy of the standard it started with. The tool's `upgrade` command puts the newer standard into it, names the recorded answers whose check is gone, and lists the checks that are new, gone or changed.

An institution or a deal does not edit these files. It adjusts the standard in its own layer, which the tool applies on top: it can add checks, change a reference point, and switch a check off with a reason.

## Limits

The common list holds at most 1,200 checks in at most 100 claims. It holds 643 in 72 today. An institution's own checks and a deal's own checks do not count.

It grows by conditional checks: at most 220 checks carry no condition, and 199 do today. A check is conditional when it has a `when` or its indicator has an `applies_when`. The limit of 220 is proposed, and not yet confirmed.

`tests/test_standard.py` fails when the list passes a limit.

## Licence

Under discussion. The MIT licence is proposed. See [LICENSE](../LICENSE).
