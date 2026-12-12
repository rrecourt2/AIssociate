---
title: How the system is built
about: explanation
group: development
order: 6
---

# How the system is built

Bankability is data and a small program: a due diligence framework written as plain YAML files, built into one file that any tool can read, and AIssociate, a command-line tool and a guide that let an AI assistant keep the record and the wiki of one deal. This page is a map for an engineer or a reviewer who wants to know what each part is, where it is specified, and which limits hold it.

## The framework and its build

The framework lives in `bankability/`. Its name and version are in `bankability/framework.yaml`. Under `bankability/framework/` are the assessment areas, the stages, and one YAML file for each assessment topic, in a folder for each area. Each file holds the topic's testable statement, its statement type and basis, who it is asked of, when it applies, and its checks with their questions, conditions, evidence tiers and notes. `bankability/ontology/` holds the kinds of entity, the types of relationship and the kinds of source. `bankability/indexes/` holds the data room and the memo index.

`bankability/build.py` checks the framework and writes `aissociate/framework.json`, the one file the tool reads. The build needs PyYAML; the tool does not. It refuses a framework in which, among other faults, an identifier is used twice, a reference points at nothing, a test has no answer that could go against it, a threshold has no reason, or a risk signal does not name a test of its own topic that opens on it. It also keeps this wiki in step: it writes on each assessment topic's page the topic's description and what the framework holds on it, writes the framework's figures and its nine assessment areas on [How the framework is organised](../framework.md), the lists of the technical reference and of the decisions, and [the complete index](../contents.md), and reports a page that names a topic or a check the framework does not hold, a link that leads nowhere, and a page that the complete index does not list.

What the fields mean, how to write a topic and its checks, and how to change the framework are in `bankability/README.md`. The reasoning behind its organisation is in `bankability/FRAMEWORK.md`.

## The tool

The tool is seven Python files in `aissociate/`, using the standard library only. It has no installer, no service and no configuration file. It is run one command at a time on one deal folder: it reads files there, computes, prints, and in some commands writes files there. It opens no network connection, starts no other program and deletes no file. All access to the disk is in one module, `files.py`, which refuses any path outside the deal folder. The others record changes (`store.py`), apply the framework and its adjustments (`framework.py`), work out the state of every check and the status of every topic (`assess.py`), write the generated pages (`pages.py`), and provide the commands (`__main__.py`).

## The deal folder

Each deal has a folder in two halves. The client folder holds what the client shared, with an index by the data room, and can be passed on. The internal folder holds the record, the copy of the framework the deal uses with the institution's and the deal's adjustments beside it, the sources that are not the client's, the wiki and the drafts ([How knowledge accumulates](how-knowledge-accumulates.md) explains why the record and the wiki are separate). Everything is plain files; there is no database and no server.

## The record's integrity

Every change to the record goes through one function, which applies a whole set of changes or none. Nothing is deleted: a replaced entry stays, marked. Each change adds a log entry with a fingerprint of the record and of the entry before, so `check` can report a broken chain or a change made outside the tool. Statuses and next steps are computed on each run and never stored. A folder made by an earlier version is refused with one line that names `upgrade`, which brings it to the current format, keeps the earlier file beside the new one, and leaves the log intact.

## Generated pages and views

The tool writes the parts of the wiki that come from the record: the marked sections of each page, the contents page, the list of sources, the timeline, the page of every check with its state, and a single HTML file that shows the whole wiki in a browser without loading anything from the network. The text of the pages is written by the AI assistant.

## The guide and the package

The guide for the AI assistant is in `skill/aissociate/`: a short main file and references for recording, pages, the framework and drafting. `skill/package.py` packs the guide, the seven files, the built framework, the browser template, a launcher and the licence into one archive, and refuses to pack more than twenty files, the limit of the first host it was designed for.

## The limits, and why

| What | Limit | Why |
|---|---|---|
| The tool | Seven files, no function over 100 lines, and never more than 3,000 lines without the owner's word. The working limit is held in `tests/test_audit.py`. | A security reviewer at a bank should be able to read all of it ([a small tool](../decisions/a-small-tool.md)). |
| The framework | At most 1,200 checks in 100 assessment topics. An institution's and a deal's own checks do not count. | Growth is bounded and deliberate ([limits on the list](../decisions/limits-on-the-list.md)). |
| Checks without a condition | At most 220, proposed. | The framework should grow by checks that something calls for ([a limit on unconditional checks](../decisions/limit-on-unconditional-checks.md)). |
| What the assistant reads | `status` on the Cedar Foods example: 1,600 words. The guide's main file: 2,500 words. The whole guide: 14,400 words. All proposed. | What the assistant reads should depend on what the deal needs now ([saving the AI assistant's context](../decisions/saving-context.md)). |

`tests/test_audit.py` also fails if a module imports anything outside a short list of standard modules, uses dynamic evaluation, or touches the disk outside `files.py`. `tests/test_framework.py` holds the limits on the framework, and `tests/test_tool.py` builds the Cedar Foods deal and checks what the tool reports on it. A number in the table is raised only in the change that needs the room, and the owner is told.

## Where each part is specified

`docs/design.md` describes the tool: the deal folder, the record, the wiki, the commands and what is left for later. `docs/audit.md` is written for a security reviewer: what the tool can touch, what it does not do, how the rules are enforced and how to verify a release. Both parts live in one repository because an earlier split into separate packages failed on the work of keeping them in step ([one repository with two parts](../decisions/one-repository-two-parts.md)). The framework keeps its own version and can be read without the tool.

[Open questions](open-questions.md) lists what is designed and not built. The technical reference has entries on the [record and wiki](../reference/record-and-wiki.md), the [context budget](../reference/context-budget.md) and the [test case](../reference/test-case.md).
