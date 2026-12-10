# Drafting the scan, the CIP and the FP

**A draft is written when the analyst asks for one.** You write it from the wiki and the record. It is the analyst's document, saved in `Internal/outputs`, and it is not part of the wiki.

**A draft shows whether the folder knows enough.** What you work out while drafting, such as what a finding means for the structure or what would stop the deal, goes onto a page of the wiki first. The view stays in the draft.

**The institution's own template and style come first.** Ask the analyst for them. Where the institution's adjustments give the parts of its memo, `show <deal> memo` prints those. Use the outline below only where the institution has none.

## Before you draft

1. Run `status`, `show <deal> assessments` and `check`. Repair what `check` reports until only what you cannot repair is left: in a copy of the folder, the line that files were not checked, and any note on the framework, which you tell the analyst about.
2. Run `show <deal> memo`. It is your material, not your text.
3. For each topic the document leans on, read its open tests with `show <deal> <topic>`, and answer those the record already decides. Search every text for what a lender needs, wherever it stands: `show <deal> text all covenant`, then consent, guarantee, pledge and default. Where a table would have an empty cell that a document in the folder can fill, record that entry first.
4. Read the contents page and the page of the opportunity, then the pages the document covers.
5. Look up the entries you will lean on: `show <deal> information <ID>`.

## What each document is

- **A scan** says what the opportunity is and whether it fits. It may rest on what the client said. Say so.
- **A CIP**, the concept note, describes the opportunity and lists what still needs testing, so that its reader can decide whether to go on to due diligence, and on which terms. A missing term is a term to explore, not a reason to conclude nothing.
- **An FP**, the financial proposal, concludes. It holds what is material for the decision, and leaves the wider context to the wiki. For each assessment topic that matters it says what tested it, how strong the evidence is, for an adverse finding what mitigates it or which action is agreed, and for a risk signal the test it calls for.

## The outline

The parts of `show <deal> memo` are the outline, and each says what it holds. A scan takes the transaction and the business in a page or two, the fatal flaws (exclusion list, sanctions, country) and what to do next. A CIP takes every part that applies in short. An FP takes every part in full. Each starts with a summary of at most a page, which says each point in a sentence or two:

1. **What the reader is asked to decide**, and the loan that is asked for: the terms that are known, assumed and open.
2. **The case in a few sentences.** Where the money to repay comes from, in figures, and what that rests on. What the lender falls back on if it fails: what is or could be offered, what it is worth and who else ranks on it.
3. **The three to five points the decision turns on**, each with what is known for it and against it.
4. **The view**, or the recommendation, and what would change it.

The parts give the evidence, and say nothing twice: a part that would only repeat the summary is a line. Lead each part with its conclusion, then the two or three entries it rests on. Where the record lacks what a part holds, put it in the work that is left, with the question that asks for it.

## Making the case

- **Show the business with the loan added**, in one table: debt and net debt, debt service and its cover, before the loan and with it. State the loan in the currency of the cash flow that repays it. Give the central case first and a stress case after it.
- **A figure you worked out carries its assumption in the same sentence**, and a range where the assumption could go either way. Where the borrower reports the same ratio, give its figure beside yours and say why they differ. A reference point is a number, cited to its check: "against 1.2 times, the guide figure of the framework [OBS_DS_003]", not "with room to spare". Say so where the institution has set its own.
- **Take the rows of a table from the values by date**, and explain each large movement.
- **Name only the risks that matter.** The other topics are the work that is left: group them by who can do it (the lender itself, the company, a search, counsel or a specialist), in the order to do it, and say for each group what it would settle and which answer would stop the deal.
- **Keep to the assessment status the tool gives.** Do not call a topic sound that it gives as not yet tested. Name a necessary condition not met first. Say it in words the reader knows: "Currency risk has not been tested. The loan is in euros and all sales are in shillings [F-007, F-010]. Whether the cash flow carries a fall of the shilling is open, and no hedge is in place [D-002]."
- **Propose the environmental and social category** with its reasons, for the specialist to confirm, and put it in a note on its check: a proposal answers no check. Where the mandate asks for impact, say who would be better off and what the lender adds.

## When no terms exist

If the amount, the currency, the tenor, the security or the borrower is not yet known, an FP cannot ask for the credit decision.

- Write a **preliminary view**, and say on the first page which terms are missing. Recommend no loan.
- **A preliminary view still concludes.** Say what holds whatever the company answers, what the decision turns on and what would change it. A test that speaks of "after this loan" can go against the statement on today's debt alone.
- End with **the list of what is missing**, in the order in which it should be obtained.

## Rules

- **Take every number from an entry**, and cite it: `[F-008]`. Do not retype a number from what you remember.
- **A figure you work out**, such as a ratio or a change, is recorded as an entry marked `inference` and cited: see [recording](recording.md).
- **Say who said what.** "The CFO said" is not "the accounts show". State what is not known.
- **Write for a reader who has never seen the tool.** The citations stay. The IDs of checks and topics, the term "assessment area" and the tool's labels go: say what is asked and where it stands. Present an estimate as the team's, not as yours.
- **Do not quote the tool's counts** of topics or checks: they change with the next answer. Name the topics that matter and say where each stands. What an FP calls material and what the page of checks lists under "What matters most" are the same list. Before you finish, read the two side by side: every point the FP calls material has a marked check, and every marked check appears in the FP.
- **Read the summary against the record last.** Each sentence says what the entry it cites says, and no more: "most" is not "all but one".
- **Tell the analyst what the saved draft says.** Quote its lines. Do not write them again from what you remember.
- **Save the draft as Markdown in `Internal/outputs`**, named for the document, the borrower and the version: `FP Cedar Foods v2 draft.md`. Put the title, the date, the version and the revision of the record in top lines between two `---`, as on a page. `check` reads the draft as it reads the pages: the rules under "Citing" and "Writing" in [pages](pages.md) hold for a draft, and it reports a check or a topic that a draft names by its ID outside a citation. A link from it to a page is a path from the draft: `../wiki/parties/cedar-foods-ltd.md`. Make the Word file with your own tools once `check` reports nothing you can repair. Take the citations out only if the analyst asks.
- **Before a draft goes out, run `show <deal> sample`.** It prints ten entries that are not inferences, spread over the record, each whole with its quote. Compare each with the page of the source it names, and correct what differs: the entry first, then the pages and the draft. The sample moves on a little with every revision, so compare the entries not yet compared. Compare in the same way each entry that `status` lists under "Quotations to compare with the page". The sample holds no inference, and most errors sit there: read each inference the draft cites against the entries it names (`show <deal> information inference` lists them).
- **Move a draft that was sent**, or that a newer version replaced, to a sub-folder such as `Internal/outputs/sent`. `check` reads only the drafts directly in `Internal/outputs`.
