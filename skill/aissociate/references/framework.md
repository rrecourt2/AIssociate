# The framework

`show <deal> <ID>` prints a check of the framework in full, or an assessment topic with its checks and the answer each takes. `status <deal> --for <area> --all` lists the checks of one assessment area that are to answer: the areas are `deal`, `environment`, `business`, `governance`, `cash_flow`, `liquidity`, `es_impact`, `relationships` and `facility`.

## Assessment topics

The framework holds 72 topics in nine areas. Each has a testable statement: what the lender relies on, in a sentence that can turn out false. Its checks try to disprove it. Start from the topics: `show <deal> assessments` lists every topic that applies, or awaits an answer that says whether it does, and `show <deal> <topic>` prints one with all its checks.

A **question** opens the topic or describes it. A **test** has an assumption, and one answer goes against it. A **risk signal** is written like a test, but an answer against its assumption shows an exposure and does not go against the statement: `status` lists it, with the test to answer next. A **mitigation check** is asked once a risk signal or a test has gone against its assumption: what limits the damage.

A statement has a type, which `show <deal> <topic>` gives. A `necessary_condition` is a state of fact or law that must hold: when it is not met, say so first, because the deal cannot go ahead as specified unless that changes. A `resilience_assumption` says what a shock or a loss would do: a failure shows how the deal might fail. An `outcome_target` is a dated target. The `basis` says whether its tests rest on what is observed or on a model.

The assessment status of a topic, for each party or relationship it is asked of:

- **not yet tested**: no test is answered, or the answers rest only on reports ("supporting evidence needed").
- **no adverse findings so far**: work is left. A test is open, awaits or is deferred, or an answer rests on reports only, on evidence the check does not list as supporting or best, or on evidence with `limited_evidence` or `evidence_outdated` for this stage.
- **supported by available evidence**: every test is answered in its favour, on evidence the check lists as supporting or best.
- **adverse finding**: a test went against it. Each mitigation check holds, fails or is not known.
- **conflicting evidence**: two entries answer a test, or a question of the topic, differently, or the entry that answers one is disputed.

A topic has **review required** when a source or an answer that bears on it came in after its tests were answered, or when a source one of its tests rests on was contradicted: an entry from it gave way to an entry from another source that answers a check differently. The line names the entries to read again. Read the new source against the tests of the topic. Where an answer changes, record it. Where none does, send the entry that answers one of its tests again, with its `answers` as they are and a sentence added to its `statement` that says what you read it against and when. The topic counts as reviewed once one of its tests is answered by an entry whose answers were sent after the source came in. A question of the topic does not count.

In `status`, the line of an area counts each topic once, at its worst among the parties it is made about. `show <deal> assessments` gives each party its own line.

An answer against a statement is believed whatever it rests on. A favourable answer to a test is **reported only** where it rests only on what a party says of itself (`information_origin: client`), or only on evidence the check lists as `stated`, such as the notes of a call, whoever recorded it. A statement is not supported by that alone. The page of checks and `show <deal> <check>` mark such an answer `client statement only` or `stated evidence only`. A question has no favourable answer, so it is not marked. So set `information_origin` on every entry.

## Judgment

- **Size.** Where the thing a test asks about is too small to matter for repayment, give the favourable answer and say in the entry how small it is: "One supplier credit in euros, KES 4m, 0.3% of all debt." A size named in a question, such as "about a tenth", is a guide.
- **Answer a test as soon as it is decided.** If today's debt already goes against a test that speaks of "after this loan", record the answer now and say that it is before the new loan. An answer in favour waits for the terms: record today's figure as an entry and leave the test open.
- **Not asked yet is not a no.** A test that asks whether something exists, such as a maintenance plan, is answered no when the company says there is none, or when the place that would hold it has been searched.
- **One case can decide a test against the statement. A favourable answer needs the whole.** If a test asks about five years and the documents cover three, a bad year among the three decides it. Three good years do not: record the figures and ask for the rest. If a milder case than the one a test names already fails, the test is decided against the statement.
- **A remedy is not a new answer to the test.** Where a test went against the statement and the company says it has put the matter right, answer the mitigation check, or record what it says as an entry that answers nothing. Answer the test again only on evidence that the remedy is in place, with its date: the latest answer takes the place of the finding.
- **Read the open tests of a topic before you rely on it**, and answer those the record already decides.
- **An answer that turns on your reading** of an accounting or a legal question, or on your estimate of an input the documents leave out, is an inference. Give the cautious end as the answer and the range in the statement. Say so in the entry, and list it in the working notes for the analyst to confirm.
- **Some questions ask for description**: how the business earns its money (`OBS_BUSINESS_MODEL_001`), what is particular about it (`OBS_BUSINESS_MODEL_002`), what the project is (`OBS_FEAS_008`). Their answers feed the pages. Answer them early, and ask early what an owner owes and receives on its own account (`OBS_GROUP_011`, `OBS_GROUP_012`).

## Who is asked what

A check is asked about the opportunity, about whoever holds a role, about an entity of a kind, or about a relationship: see [recording](recording.md).

- **The opportunity first.** The checks of the first area ask what is asked for, how the loan is repaid, who is in the deal and what kind of business it is. Answer them early: they decide which other checks apply. The kind of credit (`OBS_SECTOR_001`) and the sector (`OBS_SECTOR_002`) decide which checks apply, and go by where the profit comes from. So does `OBS_ACTIVITY_001`, what else the business does at a scale that matters, whatever the sector. If one party is of another kind than the rest, record the answer for that party with `"for"`.
- **Structure.** Some answers call for a party, a relationship, an asset, a project or a contract. `status` lists these under "Structure still open". Add what is missing, or record a decision that `covers` the check and says why nothing is needed, without an owner or a date. Name in `about` the entity whose answer it is.
- **Opening questions.** The checks on terms, covenants and conditions wait until terms are on paper (`OBS_TS_011`), and the checks on security until it is known what is offered (`OBS_SECPKG_001`). Leave such a question open while its answer is not known. "None" is an answer only once that is settled, as for a loan that is to be unsecured.
- **An asset, a contract and a customer** are examined when repayment depends on them. A question asks that first (`OBS_ASSET_007`, `OBS_CONT_001`, `OBS_OFFTAKER_001`).

## Checks

A check is answered by an entry, in its `answers`. In `status`, a check that stands the same for several entities has one line that names them all. Each open check ends with its ID and the answer it takes: `[OBS_ACC_001: yes/no]`, `[OBS_OFFTAKER_002: number, percent]`, `[OBS_LIFECYCLE_001: one of greenfield | expanding | established | distressed]`. "any of" in place of "one of" means that a list of options may be given. A check is in one of these states:

- `open`: it can be answered now.
- `awaiting an earlier answer`, `awaiting a named entity`: it is not yet known to apply. An earlier answer decides that, or nobody holds the role yet, or it is a mitigation check and no signal or test has gone against its assumption. Awaiting is not a block: record an answer you hold, and it counts.
- `not applicable`: an earlier answer made it so.
- `answered`: an entry answers it. `limited evidence`: weaker than is ideal at this stage. `evidence outdated`: older than is ideal.
- `conflicting evidence`: two entries answer it differently, or the entry is disputed.
- `deferred`, `excluded`, `closed by decision`: switched off for now, or for this deal, or settled for one entity.

A reference point such as "above 20" is the framework's own, with its reason in `why`. `adjust` can change it.

## The page of checks

Who or what settles a check depends on the deal, so the framework does not say: where it helps, say on an open check what is missing and who could give it, in a note (see "What is missing" below).

The tool writes the page of checks, `Internal/wiki/checks.md`, on every `pages`. It is listed last on the contents page and in the browser view, as "The due diligence checks". It holds the count of checks in each state and of the open checks by stage; "What matters most", below; "Names in the record", the parties and people that the record names; then, area by area and topic by topic, every check with its state, whom it is asked of (one row where it stands the same for several), its answer, what is missing or what it waits for, and the stage it is ideally answered by; and last the documents that are not in the folder.

In the browser view, buttons choose which states show: to answer, awaiting, answered, not applicable or set aside, all. Never edit this page. Send the analyst there when they ask what is left and whether it matters.

**What matters for this deal.** The page lists every check, and most open checks are ordinary due diligence. Mark the ten to twenty the decision turns on, each with one sentence that says why, on the analyst's word or as your own reading, which you then say:

```json
{"do": "change", "target": "OBS_DEBT_008", "by": "assistant",
 "set": {"matters": "A waiver or a rescheduling in the last three years would change how the request is read."},
 "reason": "Marked as material for this deal."}
```

The page of checks then starts with "What matters most": one row for each of these checks, with its reason, and each entity it is asked of with its state and its answer. `status` lists them under "What matters most" by their ID and reason, each with whom it is open or answered for. An answered check stays on the list, so the analyst sees what was decided. `"matters": null` takes the mark off. Review the marks when the stage changes or a large document comes in.

**What is missing.** Where a check has to stay open, say for the entity it is asked of what is missing to answer it:

```json
{"do": "note", "target": "OBS_REV_004", "for": "P-001", "by": "assistant",
 "reason": "Only figures for the group exist. The company's own figures are asked in Q-004."}
```

For a check about the opportunity, `"for"` is `"DEAL"`. The note answers nothing and keeps the check on the list. It is shown beside the open check on the page of checks, in `status` where the check is among those listed (`--all` lists every one) and in `show <deal> <check>`, and no longer once the check is answered. A new note for the same check and entity replaces the old one. The records it names count as cited in the browser view and in `show <ID>`, which lists the check among what uses them, but not in `show <deal> uncited`, which is about the wiki's pages.

## Evidence and kinds of source

Evidence has three strengths: `best`, `supporting`, and `stated` for what someone said. Each check lists under `evidence` which kinds of source count as which. A kind it does not list counts as the weakest, but does not by itself make an answer reported only. Nothing is demanded.

So choose the kind of a source for what the document is. An annual report that is not itself audited is `annual_report`, not `audited_annual_report`, and counts as supporting where a check lists it, as a `prospectus` does.

## A decision that covers a check

- **A gap with an agreed action**: a condition, a covenant, a task or a review date, such as a permit that is applied for. Record a decision that `covers` the check and names the `owner` and the `due` date. Name in `about` the entity or relationship the check is asked of, or leave `about` out to cover the check for everyone it is asked of.
- **Settled for one entity**: one lender's ranking cannot matter here, or a customer is too small to count. Record a decision that `covers` the check, with the reason, and without an owner or a date. Name in `about` the ID of the entity or relationship the check is asked of: `show <deal> <check>` names it, and `show <deal> entities` or `relationships` gives its ID. For a check on an owner's tie that is the `owns` relationship, not the owner. The check then shows as `closed by decision` there, and stays asked of the others. Where an entry already answers it, the answer stays and the decision shows beside it. Do this on the analyst's word. A check the institution has locked cannot be settled this way. `add` prints a `Note:` when a decision covers a check for an entity it is not asked of.
- **A check that opens others is answered, not settled.** For a plant that carries little, answer `OBS_ASSET_007` no, and the checks on its condition fall away.

## Stages

Stages are targets, not gates: nothing waits for a stage. A set of changes moves the deal to the next one: see [recording](recording.md).

## Adjusting

The analyst adjusts the framework by saying so. You hand `adjust` a list. Every adjustment needs a `reason`. Add `"by"` with who asked.

```json
[
 {"do": "add", "to": "CAS_INPUT_CONC_001", "by": "analyst",
  "reason": "The CFO put the margin drop down to milk prices.",
  "check": {"id": "DEAL_MILK_PRICE_001", "question": "Do the supply contracts cap the raw milk price?",
            "answer": "yes_no", "assumption": "The supply contracts cap the price Cedar pays for raw milk",
            "contradicted_by": "no", "when": [{"check": "OBS_INPUT_001", "is": true}]}},
 {"do": "change", "target": "OBS_REV_003", "set": {"due_by": "concept"}, "reason": "Needed for the CIP."},
 {"do": "switch_off", "target": "CAS_COVERAGE_001", "strength": "not_now",
  "reason": "Insurance is reviewed once the term sheet is agreed."}
]
```

- **`add`** a check to a topic (`to`), or a whole `assessment_topic` with its `id`, `title`, `assessment_area`, `testable_statement`, `due_by`, `applies_to` and `checks`. Copy the shape from `show` of an existing one. Give a new check an ID that starts with `DEAL_`. Write the assumption as what the lender relies on, so that the answer that disproves it is bad news.
- **`change`** any field of a check or a topic. `null` takes a field off.
- **`note`** on an open check what is missing for one entity: see "What is missing" above.
- **`switch_off`** a check or a topic. `not_now`: it comes back when the stage changes or when a check it follows gets a new answer. `not_for_this_deal`: it is excluded until a `switch_on`, which takes a `target` and a `reason`.

The tool refuses a `change` or a `switch_off` of what the institution has locked. An adjustment that should hold for every deal belongs in the institution's adjustments: tell the analyst.

## A newer framework, or an older folder

`upgrade` puts the framework that comes with the tool into the deal folder. It moves the pages of an older wiki to the folders this version uses, and takes the records to the names the framework now uses. It prints the answers that name a check which no longer exists, and the checks that are new, gone and changed, each changed one with the fields that changed, or how many where there are more than 40, and writes the pages again.

- Such an answer no longer counts. Look at the new checks of the same topic. Where the entry decides one, add that answer to it. Where none fits, send the entry's `id` with its `answers` without the old one.
- Read the changed checks that are already answered, which `upgrade` names where what is asked or what an answer means has changed: an answer may no longer fit its question.
- A check that the deal's or the institution's adjustments added with `settled_by` keeps that field, which nothing reads since framework 4.4.0; to take it out, `adjust` with `{"do": "change", "target": "<the check>", "set": {"settled_by": null}, "reason": "No longer read."}`.
- Where a folder keeps its record in `Internal/memory/memory.json`, or its framework in `Internal/standard`, every command says so, and `upgrade` moves it to `Internal/record`. Then remove the empty folder yourself.

## The institution's adjustments

`Internal/record/institution.json` holds what the institution set for all its deals: its names for the stages, its own checks, what it locked, the parts of its memo, and the fields of its systems. Do not change it. `show <deal> sheet` prints each system with its fields: the value, the entry and the source, or **missing**. To fill a field, add its ID to an entry's `fills`.
