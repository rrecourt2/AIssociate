# The development wiki

This wiki is the memory of the work on Bankability: how it is built, and why. The AI assistants that develop Bankability keep it, the way an AI assistant keeps the investment wiki of a deal, and people can read it. A change to the framework or to the tool starts from the page of the assessment topic or the concept it touches, and ends by bringing that page up to date.

It is public and holds no deal. It is not part of the plugin either: `dist/aissociate.zip` holds the guide and the tool, and nothing from this folder.

## What it holds

| Folder | One page per |
|---|---|
| [`explanations/`](index.md) | question that a reader brings: what the problem is, how Bankability works, how an investment is investigated and understood, how the framework is used and adjusted, how knowledge builds up, how the system is built, and what is open. The pages are written for a lender or an analyst, and stand in eight reader areas |
| [`reference/`](index.md#vocabulary-and-concepts) | concept that the methodology, the framework or the tool relies on: what it means, how it is represented today, and where the two differ. [Vocabulary](reference/vocabulary.md) gives the words |
| [`assessment-topics/`](index.md#assessment-topics) | assessment topic of the framework: what its testable statement means, how its checks test it, what they cannot establish, and what is open |
| [`decisions/`](index.md#decisions) | decision: what was decided, why, when, and what was rejected |
| `research/` | piece of research, in our own words, with links to its sources. A page is added when a change or a decision draws on it |

[methodology.md](methodology.md) is the methodology paper itself, version 76, in Markdown and word for word. Its author writes it: it is not edited here unless he asks, and it does not have the parts of a page. [paper-feedback.md](paper-feedback.md) holds the feedback on it, and grows with each change. [index.md](index.md) is the contents page: the explanatory pages by reader area, and then one line for every other page. `wiki.json` holds the wiki's own data: the reader areas of the contents page, and the earlier path of each folder and page that has moved.

## Three sources, each right about one thing

- **[The methodology paper](methodology.md)** says where Bankability is heading. Where a page and the paper disagree about the design, the paper is right.
- **The framework**, in `bankability/framework/`, `bankability/ontology/` and `bankability/indexes/`, says what exists. Where a page and the framework disagree about a fact, the framework is right.
- **This wiki** says what is understood: why a statement is tested the way it is, what a trial taught, where the framework differs from the paper, and what is proposed.

A page that is found wrong is corrected, and the owner is told where the paper and the framework differ.

## An explanatory page

An explanatory page answers one question for a reader who knows lending and does not know this project. It opens with a short lead that already explains something. It develops the argument under headings of its own, with an example where one helps. It keeps three things apart: what the methodology intends, what the framework and the tool do today, and what is open or not built. It ends with "Read on": the pages that follow from it, and the reference pages it draws on. The owner's editorial guide gives the voice and the argument of such a page: start from `editorial/START-HERE.md`.

Its top lines give its `title`, `about: explanation`, its `area` on the contents page and its `order` within that area. The areas are in `wiki.json`, in the order of the contents page: `problem`, `how-it-works`, `investigating`, `understanding`, `framework`, `knowledge`, `system` and `research`.

## Every other page

A reference page, the page of a topic, a decision and a research page have the same parts.

1. **What it is.** One to three plain sentences. The first can stand alone, and is the page's line on the contents page.
2. **At a glance.** On the page of a topic only. The build writes it from the framework, between its two markers: the testable statement, who is asked, and each check with its type, its answer and its condition. Never edit it.
3. **What we know.** The description. Each statement names what it rests on: a topic or a check by its ID, the paper by its section, `CHANGES.md` by its version, `FRAMEWORK.md` by its section, an outside source by a link. A reference page says first what the paper says, and then what the framework and the tool do today.
4. **Assumptions and open points.** What differs from the paper, what is proposed, and what someone who does credit work should confirm. A reading of ours that the framework does not carry is marked as a reading. A proposal is one idea, small enough to try on a case.
5. **Sources.** What the page draws on.

The top lines of such a page give its `title` and say what it is `about`: the ID of the topic, or `reference`, `decision` or `research`. A reference page also gives its `area`, which is that of the explanatory page that introduces it. A decision also gives its `status`, `decided` or `proposed`, and its `date`.

## Rules

- **The repository is public.** Name no institution as a user, and no real company, person or deal as a subject of investigation. An example is an invented one, such as Cedar Foods in `examples/`, or one of the paper's worked examples. What a trial on a real company taught is written in general form.
- **Third-party text in our own words, with a link.** Published work, standards and products may be named.
- **Cite, do not copy.** A page does not repeat the text of a check. The framework has it, and the glance shows it.
- **One subject per page, and each thing said once.** Link to the page that says it.
- **The words.** Use the words of [the vocabulary page](reference/vocabulary.md). Give the paper's word once where it helps to find the passage.
- **Links.** A page links only to pages of this wiki. Another file of the repository is cited by its path in backticks, with a heading in quotation marks where one is meant.
- **A proposal is not a decision.** A decision page says who decided. Until then the idea stays under "Assumptions and open points", or on a decision page with the status `proposed`.
- **A decision keeps the words of its date.** It is not rewritten. A later decision that changes it says what it supersedes, and the earlier page gets one line that points to the later one. A decision is cited by its own title. A research page that records what was done on a date keeps its words too, and says so.
- **Describe what exists.** Something planned or proposed is called that.
- **No filler.** State a relationship exactly. Say what a finding changes, or leave it out. No summary at the end of a section or a page. Use "is" and "has". Plain British English: "analyst", "AI assistant", "the framework".
- **Nothing is written when there is nothing to say.** A part with nothing in it stays empty.

## Keeping it in step

```bash
python3 bankability/build.py
```

The build writes the glance of every topic and the contents page, and makes a page for a topic that has none. It reports a page that names a topic or a check the framework does not hold, a link to a page that is not there, and an explanatory or a reference page whose top lines give it no place on the contents page. A test fails when the wiki is out of step with the framework.

`wiki.json` is read by the build, and can be read by anything that publishes the wiki. Under `areas` it gives each reader area of the contents page, in order, with its `id`, its `title` and its `purpose`. Under `renamed` it gives each folder and page that has moved, by the path it had, with the path it has now, both from this folder. A folder ends in `/`, a page's own entry comes before its folder's, and each earlier path leads to today's in one step. When a page or a folder moves, add its earlier path there. The build reports an earlier path that is still there, and a new one that is not.

Before a change, read the pages it touches. After it, bring them up to date, and add to [paper-feedback.md](paper-feedback.md) what the change taught about the paper: what held up, what was unclear or hard to apply, and what the paper could say differently. The owner writes the paper. The feedback goes to him, and the paper is not edited here unless he asks.
