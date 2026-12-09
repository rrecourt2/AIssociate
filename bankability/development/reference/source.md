---
title: Source
about: reference
area: investigating
---

# Source

## What it is

A source is a document, a call, an email or a note that recorded information comes from. Its kind decides where it is filed and how strong its evidence counts for each check. The original is the source, and a text extract of it is a working aid. [What does the evidence establish?](../explanations/what-does-the-evidence-establish.md) explains what a source can and cannot show.

## What we know

**In the paper.** Citations alone do not make an analysis verifiable: a quotation can be genuine while the source is wrong. The tool rejects an entry without a source and checks quotations against the text of the source (paper, section 2).

**In the framework and the tool today.** `bankability/ontology/source-kinds.yaml` holds 82 kinds of source. 77 have a `slot` in the [data room](data-room.md) and fill all 64 slots. Five are internal and have none: `call`, `analyst_note`, `internal_memo`, `public_source` and `press_article`.

Each check lists kinds under `best`, `supporting` and `stated`, and 641 of the 643 checks name a best kind. The tool gives an answer the strongest tier that holds the kind of a source behind it, or `unlisted`. An answer resting only on inferences drops from best to supporting (`aissociate/assess.py`, `answered_row`). [Evidence quality](evidence-quality.md) covers the rest.

An entry of the recorded information names one source. A source can name an `extract`, while `where` and the fingerprint stay the original's (`docs/design.md`, section 5.1).

An entry can carry a `quote`. The tool looks for it in the extract, and in an original that is a `.md`, `.txt` or `.html` file, after making both plain: no Markdown marks, HTML tags or table bars, one case, single spaces (`aissociate/__main__.py`, `plain`, `quote_problems`). In the invented Cedar Foods deal, F-008 quotes S-002 at note 5.

**In the guide.** Quote the few words that carry the entry. An inference has no quote (`skill/aissociate/references/recording.md`). An entry cites the place in the original (`FRAMEWORK.md`, section 8).

## Assumptions and open points

- The tool checks that the words are in the source, not that the entry says what the words say, nor that the source is right (paper, section 2; `quote_problems`).
- The paper asks to record source independence (paper, section 6). The tool does not compare the sources behind the tests of one assessment topic.
- Proposal: report a topic whose answered tests all rest on one source, tried on Cedar Foods.

## Sources

- Paper, sections 2 and 6.
- `bankability/ontology/source-kinds.yaml`.
- `docs/design.md`, section 5.1.
- `aissociate/__main__.py` (`plain`, `quote_problems`), `aissociate/assess.py` (`answered_row`).
- `bankability/FRAMEWORK.md`, section 8.
