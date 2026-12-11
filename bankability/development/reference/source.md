---
title: Source
about: reference
---

# Source

A source is a document, a call, an email or a note that recorded information comes from. Its kind decides where it is filed and how strong its evidence counts for each check. [What evidence can and cannot establish](../explanations/what-does-the-evidence-establish.md) explains what a source can and cannot show.

## Rules

- **In the methodology paper.** Citations alone do not make an analysis verifiable: a quotation can be genuine while the source is wrong. The tool rejects an entry without a source and checks quotations against the text of the source (paper, section 2).
- **The original.** The original is the source, and a text extract of it is a working aid.
- **Kinds and slots.** A kind of source has a `slot` in the [data room](data-room.md) or, if it is internal, none.
- **Kinds and evidence.** Each check lists kinds under `best`, `supporting` and `stated`. The tool gives an answer the strongest tier that holds the kind of a source behind it, or `unlisted`. An answer resting only on inferences drops from best to supporting (`answered_row`). [Evidence quality](evidence-quality.md) covers the rest.
- **One source for an entry.** An entry of the recorded information names one source. A source can name an `extract`, while `where` and the fingerprint stay the original's (`docs/design.md`, section 5.1).
- **Quotes.** An entry can carry a `quote`. The tool looks for it in the extract, and in an original that is a `.md`, `.txt` or `.html` file, after making both plain: no Markdown marks, HTML tags or table bars, one case, single spaces (`plain`, `quote_problems`).
- **In the guide.** Quote the few words that carry the entry. An inference has no quote (`skill/aissociate/references/recording.md`). An entry cites the place in the original (`FRAMEWORK.md`, section 8).

## Where it is implemented

- `bankability/ontology/source-kinds.yaml`: 82 kinds of source; 77 have a `slot` and fill all 64 slots; five are internal and have none: `call`, `analyst_note`, `internal_memo`, `public_source` and `press_article`.
- 641 of the 643 checks name a best kind.
- `aissociate/assess.py`: `answered_row` (the tier of an answer).
- `aissociate/__main__.py`: `plain`, `quote_problems` (quotations checked against the source).
- In the invented Cedar Foods deal, F-008 quotes S-002 at note 5.

## Open points

- The tool checks that the words are in the source, not that the entry says what the words say, nor that the source is right (paper, section 2; `quote_problems`).
- The paper asks to record source independence (paper, section 6). The tool does not compare the sources behind the tests of one assessment topic.
- Proposal: report a topic whose answered tests all rest on one source, tried on Cedar Foods.

## Sources

- Paper, sections 2 and 6.
- `bankability/ontology/source-kinds.yaml`.
- `docs/design.md`, section 5.1.
- `aissociate/__main__.py` (`plain`, `quote_problems`), `aissociate/assess.py` (`answered_row`).
- `bankability/FRAMEWORK.md`, section 8.
