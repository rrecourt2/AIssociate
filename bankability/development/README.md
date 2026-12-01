# The development wiki

This wiki is the memory of the work on Bankability. The AI assistants that develop Bankability keep it, the way an AI assistant keeps the wiki of a deal, and people can read it. A change to the list or to the tool starts from the page of the claim or the concept it touches, and ends by bringing that page up to date.

It is not part of the plugin. `dist/aissociate.zip` holds the guide and the tool, and nothing from this folder.

## What it holds

| Folder | One page per |
|---|---|
| [`claims/`](index.md#claims) | indicator of the Bankability DDQ: what the claim means, how its checks test it, what they cannot establish, and what is open |
| [`concepts/`](index.md#concepts) | concept that the methodology, the list or the tool relies on: what it means, how it is represented today, and where the two differ |
| [`decisions/`](index.md#decisions) | decision: what was decided, why, when, and what was rejected |
| `research/` | piece of research, in our own words, with links to its sources. A page is added when a change or a decision draws on it |

[methodology.md](methodology.md) is the methodology paper itself, version 76, in Markdown and word for word. Its author writes it: it is not edited here unless he asks, and it does not have the parts of a page. [paper-feedback.md](paper-feedback.md) holds the feedback on it, and grows with each change. [index.md](index.md) is the contents page: one line for every page.

## Three sources, each right about one thing

- **[The methodology paper](methodology.md)** says where Bankability is heading. Where a page and the paper disagree about the design, the paper is right.
- **The list**, in `ddq/`, `ontology/` and `indexes/`, says what exists. Where a page and the list disagree about a fact, the list is right.
- **This wiki** says what is understood: why a claim is tested the way it is, what a trial taught, where the list differs from the paper, and what is proposed.

A page that is found wrong is corrected, and the owner is told where the paper and the list differ.

## A page

Every page has the same parts.

1. **What it is.** One to three plain sentences. The first can stand alone, and is the page's line on the contents page.
2. **At a glance.** On the page of a claim only. The build writes it from the list, between its two markers: the claim, who is asked, and each check with its job, its answer and its condition. Never edit it.
3. **What we know.** The description. Each statement names what it rests on: an indicator or a check by its ID, the paper by its section, `CHANGES.md` by its version, `FRAMEWORK.md` by its section, an outside source by a link.
4. **Assumptions and open points.** What differs from the paper, what is proposed, and what someone who does credit work should confirm. A reading of ours that the list does not carry is marked as a reading. A proposal is one idea, small enough to try on a case.
5. **Sources.** What the page draws on.

The top lines of a page give its `title` and say what it is `about`: the ID of the indicator, or `concept`, `decision` or `research`. A decision also gives its `status`, `decided` or `proposed`, and its `date`.

## Rules

- **The repository is public.** Name no institution as a user, and no real company, person or deal as a subject of investigation. An example is an invented one, such as Cedar Foods in `examples/`, or one of the paper's worked examples. What a trial on a real company taught is written in general form.
- **Third-party text in our own words, with a link.** Published work, standards and products may be named.
- **Cite, do not copy.** A page does not repeat the text of a check. The list has it, and the glance shows it.
- **One subject per page, and each thing said once.** Link to the page that says it.
- **A proposal is not a decision.** A decision page says who decided. Until then the idea stays under "Assumptions and open points", or on a decision page with the status `proposed`.
- **No filler.** State a relationship exactly. Say what a fact changes, or leave it out. No summary at the end of a section or a page. Use "is" and "has". Plain English: "analyst", "AI assistant", "the list".
- **Nothing is written when there is nothing to say.** A part with nothing in it stays empty.

## Keeping it in step

```bash
python3 bankability/build.py
```

The build writes the glance of every claim and the contents page, and makes a page for an indicator that has none. It reports a page that names an indicator or a check the list does not hold, and a link to a page that is not there. A test fails when the wiki is out of step with the list.

Before a change, read the pages it touches. After it, bring them up to date, and add to [paper-feedback.md](paper-feedback.md) what the change taught about the paper: what held up, what was unclear or hard to apply, and what the paper could say differently. The owner writes the paper. The feedback goes to him, and the paper is not edited here unless he asks.
