---
title: One folder for each client, with sources, wiki and output
about: decision
status: decided
date: 2026-12-23
---

# One folder for each client, with sources, wiki and output

## What it is

Each client has one folder, and a new loan to that client adds to it. The folder holds three: `Sources`, `Wiki` and `Output`. The pages of the wiki stand side by side.

## What we know

**Decided by the owner.** Recorded on 23 December 2026, in the owner's words: "one wiki per client makes sense. I need to get rid of the folder structure. It needs to be much simpler. I imagine just the wiki, sources and output."

**Why.** The history of a client is a key feature of the wiki, and it can only grow if the wiki outlives the loan. The folder had grown to ten folders for three documents: a client folder with an index and a manifest, an internal folder with four more, and eight for the pages of the wiki.

**How it was built, in tool 0.15.0.** These are a reading of the decision, for the owner to confirm.

- `Sources` holds what comes in. The analyst puts a document there, in any sub-folder, and nobody changes it. The command `file`, the inbox, the manifest and the index of the client's documents are gone. `status` lists what is new.
- `Wiki` holds what is understood. The overview comes first in the list of pages, then the history, then the pages that matter most. A detail names the page it belongs to and is listed under it. The record is in `Wiki/record`.
- `Output` holds what is written from the wiki.
- `about`, in the top lines of a page, names whose page it is, and only one page names an entity first. A page such as the history leaves it empty.
- `upgrade` moves the files of an earlier folder and repoints the links and the sources.

**What it gives up.** The client's documents were kept apart, so that their folder could be handed on as it was. The whole folder is now internal, and what is shared is chosen each time.

**What it supersedes.** [The wiki of a deal stays as it is](the-deal-wiki-stays.md), for its folders and for whose wiki it is. The sections of a page, the parts the tool writes and the guide's rules for writing stay as they are.

## Assumptions and open points

- Not built: a second loan. The checks on a company and on each loan are kept apart, but 72 checks in nine topics are asked of the opportunity as a whole and are answered once for each folder. On Cedar Foods, the answer that a guarantee is asked for the first loan counted for the second. They are to be asked for each loan.
- One list of pages has been tried with nine pages. A client with several loans will have more.
- The guide and the tool still say "deal" in many places where "client" is now meant.
- The paper speaks of a wiki for each investment in its executive summary and in section 1, and of one for each client in section 9.

## Sources

- The owner, 23 December 2026
- The methodology paper, version 80, executive summary and sections 1, 7 and 9
- `docs/design.md`, section 4; `aissociate/files.py`; `aissociate/__main__.py` (`settle`)
