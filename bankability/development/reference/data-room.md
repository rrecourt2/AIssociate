---
title: Data room
about: reference
---

# Data room

The data room is an index that says where a document of the client belongs, by folder, sub-folder and slot. It is not a tree of folders on disk. [Adapting the framework to an institution](../explanations/adapting-the-framework.md) explains this with an example.

## Rules

- **In the methodology paper.** The evidence index builds on the ten-folder data-room index of DDQ v4.4.0, for the company and the reviewer: business, corporate and governance, financials, financing, assets, contracts, regulatory and E&S, legal, tax and insurance, fund materials, and monitoring (paper, Annex A.4). The DDQ is the paper's name for the framework. A data-room index locates evidence and decides no check (paper, section 5).
- **Slots.** Each slot has an `id`, a `title`, `holds` and `expected`: `always` for 12 slots and `sometimes` for 52. The ten folders match the ten the paper names, one to one.
- **Three things point at a slot.**
  - **A kind of source.** 77 of the 82 kinds in `bankability/ontology/source-kinds.yaml` name a `slot`. The other five (call, analyst note, internal memo, public source, press article) have none, and `file` puts them in `Internal/sources`. `file` records a client document's slot in the manifest.
  - **A check.** `look_in` names the slots where its answer is usually found. 639 of the 643 checks have one. OBS_FX_008 looks in `04.03.a`, `04.01.b` and `03.01.a`.
  - **What is missing.** `next_list` lists each slot that holds no current source and no filed document, and is either always expected or named in the `look_in` of a check still to answer or strengthen. `status` prints it as "Documents not in the folder".
- **The client folder.** `Client folder/index.md` lists documents by folder and names only the empty always-expected slots.
- **One client folder.** Every document of the client sits in one client folder: the first version made the ten folders in every deal, which was overwhelming (`docs/design.md`, section 4).

## Where it is implemented

- `bankability/indexes/dataroom.yaml` has 10 folders, 32 sub-folders and 64 slots.
- `aissociate/assess.py`: `next_list`, which lists the slots that hold no document (conditions under Rules).
- `aissociate/pages.py`: `documents`, which writes `Client folder/index.md`.
- Cedar Foods: "Documents not in the folder" has 52 slots after the README's "Try it" commands, and 51 once the example's adjustment sets the checks on insurance aside.

## Open points

- The data room has no version of its own, which the paper asks of an index. See [Index and mapping](index-and-mapping.md).
- Nine slots are named by no check's `look_in`: all six slots of folder 09, fund materials, and 01.01.e, 02.02.h and 03.01.j.
- Folder 08 has no tax slot, only a legal opinion that may cover tax: tax clearance is `02.06.c` and tax returns `03.01.d`.
- Proposal: for one deal, count how many entries of "Documents not in the folder" the analyst would ask for, to see whether `sometimes` slots named by one open check are noise.

## Sources

- Paper, section 5 and Annex A.4
- `bankability/indexes/dataroom.yaml`, `bankability/ontology/source-kinds.yaml`, `bankability/README.md`
- `docs/design.md`, section 4
- `aissociate/assess.py` (`next_list`), `aissociate/pages.py` (`documents`), `aissociate/__main__.py`
