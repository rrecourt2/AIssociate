# The development wiki

This wiki explains Bankability, sets out its due diligence framework and records how both are being developed. It is written first for investment professionals, and it is also the memory of the work: a change to the framework or to the tool starts from the page of the assessment topic or the concept it touches, and ends by bringing that page up to date. This page says how the wiki is kept.

It is public and holds no deal. It is not part of the plugin either: `dist/aissociate.zip` holds the guide and the tool, and nothing from this folder.

## What it holds

The wiki has three areas and a technical reference. [The landing page](index.md) introduces them, and [Contents](contents.md) lists every page.

| Area | Holds | Where the pages are |
|---|---|---|
| [Understanding Bankability](understanding.md) | The reasoning: the problem, the method, investigation, evidence and uncertainty, what an institution adapts, and where people decide | `explanations/` |
| [Due diligence framework](framework.md) | A page for each assessment area and for each assessment topic, with two explanations of how the framework works | `framework/`, `assessment-topics/`, `explanations/` |
| [Research and development](research-and-development.md) | The methodology paper and the feedback on it, worked examples and what trials taught, open questions, the design decisions, and how the system is built | `methodology.md`, `paper-feedback.md`, `research/`, `decisions/`, `explanations/` |
| [Technical reference](reference.md) | One entry for each concept that the methodology, the framework or the tool relies on. [Vocabulary](reference/vocabulary.md) gives the words | `reference/` |

A folder says what kind of page a file is. The area and the group in which a page is read are data: `wiki.json` gives the areas and their groups, and an explanation or a research page names its group in its top lines. A page keeps its address when it moves to another group.

[methodology.md](methodology.md) is the methodology paper itself, version 76, in Markdown and word for word. Its author writes it: it is not edited here unless he asks. [paper-feedback.md](paper-feedback.md) holds the feedback on it, and grows with each change.

## Three sources, each right about one thing

- **[The methodology paper](methodology.md)** says where Bankability is heading. Where a page and the paper disagree about the design, the paper is right.
- **The framework**, in `bankability/framework/`, `bankability/ontology/` and `bankability/indexes/`, says what exists. Where a page and the framework disagree about a fact, the framework is right.
- **This wiki** says what is understood: why a statement is tested the way it is, what a trial taught, where the framework differs from the paper, and what is proposed.

A page that is found wrong is corrected, and the owner is told where the paper and the framework differ.

## Kinds of page

Each kind of page has its own shape. Only what the build writes is fixed. The owner's editorial guide gives the voice and the argument: start from `editorial/CLAUDE.md`. On language and communication the guide leads, and where this page says otherwise, follow the guide and tell the owner.

**The landing page and the overview of an area** give an orientation and chosen links, each with a reason to follow it. People write them. The overview of the framework, of the technical reference and of the decisions each hold one list that the build writes.

**An explanation** answers one question for a reader who knows lending and does not know this project, and is worth reading for someone who does not use Bankability. It opens with a lead that already explains something. It develops the argument under headings that follow the subject, with an example where one helps. What the framework and the tool do today, and what is open, come last, where there is something to say. It ends with "Read on": the pages that follow from it and the reference entries it draws on.

**The page of an assessment area** is written by the build from the framework: what the area examines, then each of its topics with its description.

**The page of an assessment topic** has two parts that the build writes and never a person: the description at the top, and the summary of the checks under "How the framework examines it". Between them the page explains the subject under headings of its own, so that it helps someone understand currency risk or a guarantee, and not only the checks. Under "How the framework examines it" a paragraph says in words how the checks work together, without identifiers. "Limits and open questions" says what the tests cannot establish and what is undecided. "Development notes" is for those who maintain the framework: the logic of the checks by their IDs, the history, the open points and the sources. A page whose explanation is not yet written has the two built parts and the development notes. Above the development notes, most pages have about 1,000 words written by hand. Fifteen have about 3,000, with [Currency risk](assessment-topics/CAS_FX_001.md) as the model: five or six headings in the explanation, one worked example with its figures, and a table of what can be done about a finding, with what each response changes and what it leaves. An example states every assumption that it adds to the documents of its deal.

**An open question** has a page of its own when it is large: the question, how it arose, the alternatives and what each would cost, and what would help. The smaller ones stand on [Open questions](explanations/open-questions.md).

**A decision** says what was decided, why, when, and what was rejected. It keeps the parts it was written with.

**A technical reference entry** is short and formal: a definition, then "Rules", "Where it is implemented", "Open points" and "Sources". The vocabulary page holds its words in tables, under "The words".

**A research page** is a piece of research in our own words, with links to its sources, or a record of what was done on a date. A record keeps the words of its date and says so.

### Top lines

Every page but the landing page and this one opens with top lines. `title` gives its title and `about` says what it is: the ID of its assessment topic, or `explanation`, `reference`, `decision`, `research`, `paper`, `overview` or `assessment-area`. An explanation and a research page also give their `group`, one of those in `wiki.json`, and their `order` within it. A decision gives its `status`, `decided` or `proposed`, and its `date`.

### Open points

An open point is one idea, small enough to try on a case. On the page of a topic it stands in the list under "Open points" in the development notes, and on a reference entry under "Open points". A point that awaits something opens with a label: "To confirm:" for what someone who does credit work should confirm, "Not built:" for what the methodology asks and the framework does not do, "Proposed:" for a proposal. A reading of ours that the framework does not carry is marked as a reading.

## Rules

- **The repository is public.** Name no institution as a user, and no real company, person or deal as a subject of investigation. An example is an invented one, such as Cedar Foods in `examples/`, or one of the paper's worked examples. What a trial on a real company taught is written in general form.
- **Third-party text in our own words, with a link.** Published work, standards and products may be named.
- **Cite, do not copy.** A page does not repeat the text of a check. The framework has it, and the summary of the checks shows it.
- **One subject per page, and each thing said once.** Link to the page that says it. An open question has one home: its own page, or [Open questions](explanations/open-questions.md). Any other page states the point in a sentence and links there.
- **The words.** Use the words of [the vocabulary page](reference/vocabulary.md). Give the paper's word once where it helps to find the passage.
- **Links.** A page links to pages of this wiki. Another file of the repository is cited by its path in backticks, with a heading in quotation marks where one is meant. Two links lead outside: the landing page links to the repository, and the page of an open question links to the repository's issues, where a contribution can be raised.
- **An invitation to contribute stands where the question is**: on the page of an open question and on [Open questions](explanations/open-questions.md), and on no other page. It says that confidential material should not be posted.
- **A proposal is not a decision.** A decision page says who decided. Until then the idea stays among the open points of its page, or on a decision page with the status `proposed`.
- **A decision keeps the words of its date.** It is not rewritten. A later decision that changes it says what it supersedes, and the earlier page gets one line that points to the later one. A decision is cited by its own title. A research page that records what was done on a date keeps its words too, and says so.
- **Describe what exists.** Something planned or proposed is called that.
- **No filler.** State a relationship exactly. Say what a finding changes, or leave it out. No summary at the end of a section or a page. Natural, precise professional British English, in the familiar language of investment practice: "analyst", "AI assistant", "the framework".
- **Nothing is written when there is nothing to say.** A page with nothing open has no heading for it.

## Keeping it in step

```bash
python3 bankability/build.py
```

The build writes, between markers that name each part, the description and the summary of the checks on the page of every topic, the page of every assessment area, the lists on the overviews of the framework, of the technical reference and of the decisions, and [Contents](contents.md). It makes a page for a topic that has none. Never edit what stands between `<!-- build:begin ... -->` and `<!-- build:end -->`: change the framework and run the build.

It reports a page that names a topic or a check the framework does not hold, a link to a page that is not there or to a heading that its page does not have, a page whose top lines say nothing the wiki knows or name a group that `wiki.json` does not have, and a page that does not stand on the contents page exactly once. A test fails when the wiki is out of step with the framework.

`wiki.json` is read by the build, and can be read by anything that publishes the wiki. Under `areas` it gives each area in order, with its overview page, the sentence that the contents page says of it, and its groups. A group holds the pages it names, then the pages of its folder, then the pages whose top lines name it. Under `topic_order` it gives the order in which the topics of an assessment area are read. Under `renamed` it gives each folder and page that has moved, by the path it had, with the path it has now, both from this folder. A folder ends in `/`, a page's own entry comes before its folder's, and each earlier path leads to today's in one step. When a page or a folder moves, add its earlier path there. The build reports an earlier path that is still there, and a new one that is not. The website builds its menu from the contents page.

Before a change, read the pages it touches. After it, bring them up to date, and add to [paper-feedback.md](paper-feedback.md) what the change taught about the paper: what held up, what was unclear or hard to apply, and what the paper could say differently. The owner writes the paper. The feedback goes to him, and the paper is not edited here unless he asks.
