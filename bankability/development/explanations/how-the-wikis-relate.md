---
title: How the wikis relate
about: explanation
group: approach
order: 8
---

# How the wikis relate

Bankability involves four bodies of knowledge. Two are public and two are private, and nothing passes from the private ones to the public ones unless a person decides that it should.

| | What it holds | Who can read it |
|---|---|---|
| This wiki | How Bankability is designed and why: explanations, a reference page for each term, a page for every assessment topic, the decisions taken with their reasons, and research | Anyone |
| The due diligence framework | The assessment topics, their checks, the rules for when a check applies and the evidence each check expects, as versioned data | Anyone |
| An institution's adjustments | The checks an institution adds, changes, sets aside or locks, the outline of its own memorandum and the fields of its own systems | The institution |
| An investment wiki, with its record | What is understood about one investment, and the sources, recorded information, decisions and questions behind it | The people authorised for that investment |

## What is public

This wiki holds the design and methodology of Bankability, in public so that both can be examined and improved. [The methodology paper](../methodology.md) says where the design is heading. The other pages say what is understood and what exists today, and where the two differ.

The framework is data: one file for each assessment topic, under `bankability/framework/` in the repository. Each release has a version number. A change keeps the identifier of every check it touches, so that an answer recorded under one version can still be read under the next.

## What is private

An institution adapts the framework without changing the public files. It keeps its adjustments in a file of its own, and each deal folder takes a copy when it is created. The adjustments can add a check that the institution's policy requires, lock a check so that nobody sets it aside for one investment, or give the outline of the institution's own credit memorandum. [Adapting the framework to an institution](adapting-the-framework.md) describes this.

An investment wiki belongs to one investment. An AI assistant and an analyst write it from the sources they are authorised to see, and it lives in the deal folder beside the record. The tool works inside that folder and relies on the folder's own access permissions. It makes no network calls, and it sends nothing to this repository or anywhere else.

## What passes between them

The framework passes one way. A deal folder takes a copy of the framework when it is created, and a newer version when someone upgrades the folder.

Nothing passes the other way by itself. What a trial on a real investment teaches can become a proposal for the framework only in general form: a check that asked the wrong thing, a risk without a topic, an instruction that an AI assistant misread. The company, its figures and its documents stay where they are. The trials that shaped the present framework are described in this way under [research](../research/four-trials-side-by-side.md), and the rule is in the decision that [the trials stay private](../decisions/trials-stay-private.md).

Nothing is learned across clients either. The tool sees one deal folder at a time. The paper describes what connected client records might allow, and the access rules that would need to come first ([paper](../methodology.md), section 8). None of that is built.

## What the two kinds of wiki share

This wiki and an investment wiki are kept in the same way: linked pages, brought up to date as more is learned, with each statement tied to what it rests on. That is a shared discipline. The two share no data, and an investment wiki need not follow the layout of the pages here.

## Read on

- [Adapting the framework to an institution](adapting-the-framework.md) explains what an institution can add, change, set aside or lock.
- [Open questions](open-questions.md) sets out what is unresolved in the method, and where a view from practice would help. A view on method needs no confidential material.
- [How the system is built](system-design.md) describes the files behind the framework, the tool and the deal folder.
- Reference: [record and wiki](../reference/record-and-wiki.md), [customising the framework](../reference/customising-the-framework.md), [data room](../reference/data-room.md).
