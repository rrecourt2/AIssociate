# Working in this repository

For an AI assistant, or a person, who develops Bankability or AIssociate here. This page says how to work: the order, the rules and the limits.

## Two parts

- **Bankability**, in [`bankability/`](bankability/README.md): what to investigate on a deal, how what is learned is represented, and how each testable statement is tested. It holds the due diligence framework, the ontology, its indexes, and [the wiki of its own development](bankability/development/index.md).
- **AIssociate**: one implementation of it. The tool is in `aissociate/`, the guide for the AI assistant in `skill/aissociate/`, and the invented deals in `examples/`.

`tests/` holds all the tests. `docs/` holds the design and the note for a security reviewer. [`editorial/`](editorial/README.md) holds the owner's editorial guide.

## Three sources, each right about one thing

- **The methodology paper** says where Bankability is heading. It leads: where a page here and the paper disagree about the design, the paper is right. It is in the wiki, in Markdown and word for word: [`bankability/development/methodology.md`](bankability/development/methodology.md), version 79. Most pages of the wiki still cite version 76, to which that page links. The owner writes it, so ask him for the latest version, and do not edit it unless he asks.
- **The repository** says what exists. Where a page and the repository disagree about a fact, the repository is right.
- **The development wiki** says what is understood, and holds the decisions with their reasons. Its [README](bankability/development/README.md) says how its pages are written.

Tell the owner where they disagree. A difference between the framework and the paper is work to consider, one idea at a time. It is not a defect to fix at once.

## The loop

1. **Start from a real question** on a deal: an invented deal in `examples/`, or a trial that the owner hands over.
2. **Find the limitation.** Read the page of the assessment topic or the concept in the development wiki first. Say what the framework, the tool or the guide could not say, or got wrong.
3. **Propose a small change.** One idea, with a case. Say what it costs in lines of code and in words that an AI assistant has to read.
4. **Try to disprove it against earlier cases.** The tests. The README's "Try it" commands, which end with "No problems found." The wiki pages of the Cedar Foods example, before and after. The counts that `status` prints on the private trials, which the owner replays.
5. **Keep what holds.** Bring the pages of the wiki up to date, add an entry to `bankability/CHANGES.md`, and raise the version of what changed.
6. **Give feedback on the paper**, in [`bankability/development/paper-feedback.md`](bankability/development/paper-feedback.md): what held up, what was unclear or hard to apply, and what the paper could say differently. The owner writes the paper. It is not edited here unless he asks.

## Rules

- **The repository is public.** Name no institution as a user of the tool, and no real company, person or deal as a subject of investigation. Published work, standards and products may be named. A real company as an example on a research page needs the owner's yes.
- **The trials are never committed.** Keep them outside the repository, and their names out of commits, tests and the wiki. What a trial taught may be written down in general form.
- **Third-party text.** Write in your own words and link the source. Copy nothing whose licence does not allow it to be published here.
- **Change the framework from the page of the assessment topic**, one idea at a time, by the rules in [`bankability/README.md`](bankability/README.md) ("Writing a description" and "Writing a testable statement and its checks"). Version 5.0.0 rebuilt every topic from its page, on the owner's word, version 6.0.0 gave the framework the names it has today, and version 6.1.0 gave every topic a description. No check is removed, and no question changes its meaning: its wording often carries what a trial showed.
- **Earlier deal folders keep working.** A folder made by an earlier version must still open, through `upgrade` where needed.
- **One folder for each client, and three in it**: `Sources`, `Wiki` and `Output`, as the owner decided on 23 December 2026 ([decision](bankability/development/decisions/one-folder-for-each-client.md)). The tool makes no other. The sections of a page, the parts the tool writes and the guide's rules for writing them stay as they are unless a trial shows a problem or the owner agrees.
- **The ontology grows from use.** A definition is added when a check, an investigation or a consistency rule needs it.
- **The wiki is changed at its source.** Its landing page and its explanations are written by hand. The build writes the complete index and the marked parts of other pages, from the framework and from `bankability/development/wiki.json`: change those there, not in the text the build wrote. The wiki's [README](bankability/development/README.md) gives the shape of each kind of page.
- **A decision keeps the words of its date.** A page under `bankability/development/decisions/` is not rewritten. A later decision supersedes it and links to it.
- **Pushing.** The owner also edits the README on GitHub. Fetch and merge before every push, and never force. No pull request unless he asks.
- **Commits.** Do not commit under the owner's email address.
- **Writing.** Natural, precise professional British English, in the familiar language of investment practice, that reads generic and not specific to one institution: "analyst", "AI assistant". State the problem before the answer to it. Describe only what exists and was checked, and call a planned thing planned. Use the framework's words as [the vocabulary page](bankability/development/reference/vocabulary.md) gives them, and the specific word where one is meant: a condition, an assumption, a target, a hypothesis. Show the changed text. Prefer a small edit to a rewrite.
- **The editorial guide.** On language and communication the owner's editorial guide leads, as he said on 10 December 2026: where a page here, the wiki's README or the website's brief says otherwise, follow the guide, and tell the owner. For an assignment about writing, read [`editorial/CLAUDE.md`](editorial/CLAUDE.md) first, and then only the parts of the guide that it names. Apply it with judgment, not line by line: where you see it differently, say so to the owner. It is his, so do not edit it unless he asks. Version 0.6, of 9 December 2026, is the guide that framework 6.0.0 followed. It keeps the words of that date: it calls the new names proposed and links to pages as they were, and its model of financing alternatives and investigations is [a proposal](bankability/development/decisions/financing-alternatives-and-investigations.md), not built.
- **Editing a public page.** The methodology paper, the editorial guide and the design kit are sources of understanding, not text to publish: a page says a thing once, in its own words, where its reader needs it. One writing skill is the primary one, [Better Writing](https://github.com/forjd/better-writing), in its ordinary pass, and no second editing skill runs beside it. [`editorial/VOICE.md`](editorial/VOICE.md) holds passages that the owner wrote himself, and they outweigh a description of a tone. A substantial public page goes to an editor with a fresh context, who is given the draft, its readers, the facts that must not change, those passages and the skill, and not the discussion that produced the draft. Check the facts against the repository afterwards, and read the pages of an area together: a paragraph can be good and still be said elsewhere.

## Limits

| What | Limit | Held in |
|---|---|---|
| The tool | 2,900 lines of Python, of which about 2,840 are used today. The owner said on 10 December 2026 that this can go to 3,000. Never more than 3,000 without his word. Seven files. 100 lines in a function. | `tests/test_audit.py` |
| The framework | 1,200 checks in 100 assessment topics. An institution's own checks and a deal's own do not count. | `tests/test_framework.py` |
| Checks without a condition | 220, so that the framework grows by conditional checks. Proposed, for the owner to confirm. | `tests/test_framework.py` |
| What an AI assistant reads | `status` on the Cedar Foods example: 1,600 words. `SKILL.md`: 2,500 words. The whole guide, with its references: 14,400 words. All three proposed, for the owner to confirm. | `tests/test_tool.py`, `tests/test_audit.py` |

Raise a number only in the commit that needs the room, and tell the owner.

## Saving the AI assistant's context

What an AI assistant has to read depends on what the deal needs now, not on how large the framework or the record has grown. Most checks are conditional: a check is not put in front of the AI assistant until something calls for it. Conditional does not mean blocked: an entry can be recorded in any order.

Do not save context by hiding what speaks against the deal, or by thinning the investment wiki.

## Kinds of assignment

An AI assistant can be given one of these here. They are assignments, not standing roles.

- **Research**: a question about practice, a standard or published work, answered on a page under `bankability/development/research/`, in our own words, with links.
- **Design of a check**: one assessment topic or one check, from its page in the wiki, with a case.
- **Review of the ontology**: whether a kind of entity, a type of relationship or a kind of source says what the checks need it to say.
- **Adversarial review**: try to show that a change, a page or a testable statement is wrong.
- **A practical investigation**: run a deal with the guide and the tool, and report what was missing or misleading.
- **A check that the tool still works**: the commands below.

## Before you say it is done

```bash
python3 bankability/build.py                # the framework is sound, and the wiki is in step with it
python3 -m unittest discover -s tests       # the tests of the framework need PyYAML
python3 skill/package.py                    # packs the guide and the tool: 16 files
```

Run the README's "Try it" commands as well. They end with "No problems found."
