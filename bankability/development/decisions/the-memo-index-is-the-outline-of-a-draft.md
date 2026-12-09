---
title: The memo index shows a deal by the parts of a memo
about: decision
status: decided
date: 2026-12-01
---

# The memo index shows a deal by the parts of a memo

## What it is

The list comes with an index that maps every claim to a part of a credit memo. The tool prints a deal by those parts, so that what the deal knows can be read as a memo asks for it. Where the institution has no template, the guide takes the parts as the outline of a draft.

## What we know

**Built in standard 5.1.0 and tool 0.13.0, on the owner's word of 1 December 2026 that a good credit case must be pulled from a deal.** For him to confirm in its details.

**Why.** The paper proposes a memo index among its indexes: claims mapped to the parts of a memo, adapted to the institution's template (paper, Annex A.4). A trial showed the need. An AI assistant that had only the guide and the tool drafted a concept note on a real company. Two independent readers scored it 26 of 40 on what a credit committee needs. They traced most of what was missing to two causes. The guide gave a concept note no shape of its own, so the note walked the nine pillars in the tool's words. And nothing brought the material of the case together: the claims with the facts for and against them, the risks the decision turns on, the questions that are open, and the figures by date.

**What it is for.** An index is a way into the record (paper, Annex A.4). This one serves first whoever asks whether a deal knows what a memo needs, and then whoever drafts one: [the knowledge is the product, and a draft tests it](a-draft-tests-the-knowledge.md). The view printed three records that were made before the index existed: see [what four trials show](../research/four-trials-side-by-side.md).

**How.** `bankability/indexes/memo.yaml` holds nine parts: the transaction, business and market, financials, structure and security, integrity and governance, environmental and social, impact and additionality, risks and mitigants, and the decision. The first seven name their claims, each claim once. The last two draw together what the others hold: the claims that are challenged, contested or under a risk signal with the checks marked as what matters, and the challenged necessary conditions, agreed actions, open structure and open questions. Each part says in `holds` what it is to say. `show <deal> memo` prints the parts in that order. Under a claim it prints where the claim stands, how many of its tests are answered, each answer for it and against it with the facts it rests on, the mitigants, the decisions and the tests still open. Claims that are not tested and hold nothing are named in one line. Last come the values the record holds under a label, by date: the material of a financial table.

**What it does not do.** It decides nothing. Which claims apply is for the list, and where a claim stands is for its tests: the view prints what `show <deal> claims` and the page of checks already hold, in another order. It writes no text: the draft is the AI assistant's, and the analyst's. It works out no ratio.

**The institution's template comes first.** An institution gives the parts of its own memo in its layer, or changes one part. A claim that its parts leave out is printed under "In no part of the memo".

**Rejected.** A page of the deal wiki that the tool writes for the case: the wiki of a deal stays as it is, and a draft is not part of it. A view of ratios that the tool works out, such as cover or leverage: the tool does not know which labelled value is which, and a figure that is worked out stays an inference of whoever worked it out, with its assumption. Separate commands for the financial table and for the debt: one view, with the values by date at its end, costs fewer lines and fewer words.

## Assumptions and open points

- The nine parts follow the paper's list. Whether "what the loan pays for" should be a part of its own is open: the project's claims are under business and market, and its cost and funding under the transaction.
- A part's `holds` is an instruction as well as a description: see [Index and mapping](../reference/index-and-mapping.md).
- The view names a challenged necessary condition under the decision. Whether every claim of that type should read as stopping the deal is for a credit reader: see [What a trial on a listed company taught](../research/a-trial-on-a-listed-company.md).

## Sources

- Paper, Annex A.4 and section 7
- `bankability/indexes/memo.yaml`, `aissociate/__main__.py` (`show_memo`), `skill/aissociate/references/drafting.md`
- [What a trial on a listed company taught](../research/a-trial-on-a-listed-company.md)
