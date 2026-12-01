# Drafting the scan, the CIP and the FP

**A draft is written when the analyst asks for one.** You write it from the wiki and the record. It is the analyst's document, saved in `Internal/outputs`, and it is not part of the wiki.

**The institution's own template and style come first.** Ask the analyst for them. Where the institution's layer gives the parts of its memo, `show <deal> memo` prints those. Use the outline below only where the institution has none.

## Before you draft

1. Run `status`, `show <deal> claims` and `check`. Repair what `check` reports until only what you cannot repair is left: in a copy of the folder, the line that files were not checked, and any note on the standard, which you tell the analyst about.
2. Run `show <deal> memo`: the deal by the parts of a memo, each with what it holds and its claims with the facts for and against them, then the risks, what is asked and agreed, and every labelled value by date. It is your material, not your text.
3. For each claim the document leans on, read its open tests with `show <deal> <indicator>`, and answer those the record already decides. Search every text for what a lender needs, wherever it stands: `show <deal> text all covenant`, then consent, guarantee, pledge and default. Where a table would have an empty cell that a document in the folder can fill, record that fact first.
4. Read the contents page and the page of the opportunity, then the pages the document covers.
5. Look up the facts you will lean on: `show <deal> facts <ID>`.

## What each document is

- **A scan** says what the opportunity is and whether it fits. It may rest on what the client said. Say so.
- **A CIP**, the concept note, asks whether the opportunity is worth the work of due diligence, and on which terms to explore it. It always asks for that decision: go on, go on with other terms, or stop. A term that is missing is a term to explore, not a reason to ask for nothing.
- **An FP**, the financial proposal, concludes. It holds what is material for the decision, and leaves the wider context to the wiki. For each claim that matters it says what tested it, how strong the evidence is, for a challenged claim what mitigates it or which action is agreed, and for an exposure the test it calls for.

## The outline

The parts of `show <deal> memo` are the outline, and each says what it holds. A scan takes the transaction and the business in a page or two, the fatal flaws (exclusion list, sanctions, country) and what to do next. A CIP takes every part in short, in about five pages. An FP takes every part in full. Each starts with a summary:

1. **What is asked**, of the lender and of the reader: the decision, and the terms that are known, assumed and open.
2. **The case in a few sentences.** Where the money to repay comes from, in figures, and what that rests on. What the lender falls back on if it fails: what is or could be offered, what it is worth and who else ranks on it.
3. **The three to five points the decision turns on**, each with what is known for it and against it.
4. **The view**, or the recommendation, and what would change it.

Lead each part with its conclusion, then the two or three facts it rests on. Give each thing a part says it holds, or say in a line that the record does not have it.

## Making the case

- **Put the loan on top of the business**, in one table: debt and net debt, debt service and its cover, before the loan and with it. State the loan in the currency of the cash flow that repays it. Give the central case first and a stress case after it.
- **A figure you worked out carries its assumption in the same sentence**, and a range where the assumption could go either way. Where the borrower reports the same ratio, give its figure beside yours and say why they differ. A reference point is a number, and the reader is told whose it is: "against the 1.2 times of the lender's list of checks", not "with room to spare".
- **Take the rows of a table from the values by date**, and explain each large movement.
- **Name only the risks that matter.** The other claims are the work that is left: group them by who can do it (the lender itself, the company, a search, counsel or a specialist), in the order to do it, and say for each group what it would settle and which answer would stop the deal.
- **Keep to where the tool says a claim stands.** Do not call a claim sound that it gives as not tested. Name a challenged necessary condition first. Say it in words the reader knows: "Currency risk has not been tested. The loan is in euros and all sales are in shillings [F-007, F-010]. Whether the cash flow carries a fall of the shilling is open, and no hedge is in place [D-002]."
- **Where the lender's mandate asks for it**, propose the environmental and social category with its reasons, for the specialist to confirm, and say who would be better off and what the lender adds. A proposal answers no check.

## When no terms exist

If the amount, the currency, the tenor, the security or the borrower is not yet known, an FP cannot ask for the credit decision.

- Write a **preliminary view**, and say on the first page which terms are missing. Recommend no loan.
- **A preliminary view still concludes.** Say what holds whatever the company answers, what the decision turns on and what would change it. A test that speaks of "after this loan" can go against the claim on today's debt alone.
- End with **the list of what is missing**, in the order in which it should be obtained.

## Rules

- **Take every number from a fact**, and cite it: `[F-008]`. Do not retype a number from what you remember.
- **A figure you work out**, such as a ratio or a change, is recorded as a fact marked `inference` and cited: see [recording](recording.md).
- **Say who said what.** "The CFO said" is not "the accounts show". State what is not known.
- **Write for a reader who has never seen the tool.** The citations stay. The IDs of checks, the word pillar and the tool's labels go: say what is asked and where it stands. An estimate is the team's, not the assistant's.
- **Do not quote the tool's counts** of claims or checks: they change with the next answer. Name the claims that matter and say where each stands. What an FP calls material and what the page of checks lists under "What matters most" are the same list. Before you finish, read the two side by side: every point the FP calls material has a marked check, and every marked check appears in the FP.
- **Read the summary against the record last.** Each sentence says what the fact it cites says, and no more: "most" is not "all but one".
- **Tell the analyst what the saved draft says.** Quote its lines. Do not write them again from what you remember.
- **Save the draft as Markdown in `Internal/outputs`**, named for the document, the borrower and the version: `FP Cedar Foods v2 draft.md`. Put the title, the date, the version and the revision of the record in top lines between two `---`, as on a page. `check` reads the draft as it reads the pages: the rules under "Citing" and "Writing" in [pages](pages.md) hold for a draft, and it reports a check that a draft names by its ID. A link from it to a page is a path from the draft: `../wiki/parties/cedar-foods-ltd.md`. Make the Word file with your own tools once `check` reports nothing you can repair. Take the citations out only if the analyst asks.
- **Before a draft goes out, run `show <deal> sample`.** It prints ten facts that are not inferences, spread over the record, each whole with its quote. Compare each with the page of the source it names, and correct what differs: the fact first, then the pages and the draft. The sample moves on a little with every revision, so compare the facts you have not compared yet. Compare in the same way each fact that `status` lists under "Quotations to compare with the page".
- **Move a draft that was sent**, or that a newer version replaced, to a sub-folder such as `Internal/outputs/sent`. `check` reads only the drafts directly in `Internal/outputs`.
