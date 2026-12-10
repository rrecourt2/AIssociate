# Clear technical English, selectively applied

ASD-STE100 Simplified Technical English is a controlled language for technical documentation, originally developed for maintenance documentation. It combines writing rules with a controlled dictionary. See https://www.asd-ste100.org/about.html and https://www.asd-ste100.org/STE_faq.html. Karpathy's suggestion of moving partway towards STE is a useful editing heuristic (https://x.com/karpathy/status/2105819303471976479), not a measurable compliance level. Bankability adopts selected principles rather than the standard as a whole; retain natural British English and the canonical vocabulary. Do not claim STE compliance or apply a dictionary you have not checked.

## Choose the profile for the content

| Content | Recommended profile |
| --- | --- |
| Schema definitions, check specifications, conditional rules, procedures, tool help, validation errors | Strong technical clarity: explicit actors, conditions, units, scope and outcomes. Short sentences; one instruction per step when it is a procedure. |
| Agent instructions, client information requests, evidence recording | Strong clarity, precise terminology, concrete verbs, explicit references. A client question should sound like a competent banker, not a maintenance manual. |
| Investment wiki, investigation notes, assessment summaries | Moderate: clear attribution, chronological/causal relationships, natural professional vocabulary. Keep meaningful compound sentences where they connect evidence and inference. |
| Design wiki and methodology paper | Moderate for definitions and rules; natural explanatory prose for reasoning, objections and philosophical discussion. |
| Executive memorandum, website, presentation | Light touch: clear subject and verbs, concrete language, no unnecessary nominalisations. Preserve narrative, nuance and rhythm. |
| Video narration, essays, public collaboration | Natural spoken or authored English. Read aloud. Apply precision, not mechanical sentence limits. |
| Legal terms and source quotations | Preserve exact legal meaning and source wording; explain separately in plain language. |

## Use these principles

1. Use a term consistently for the same concept. Use a different term when the meaning differs. Refer to a specific company or financing alternative rather than ambiguous 'it' or 'the party'.
2. Prefer direct verbs and explicit actors when they clarify responsibility. Passive voice is appropriate when the actor is unknown or immaterial. Do not invent an actor.
3. Keep conditions next to the conclusions they qualify. Distinguish 'if', 'when', 'must', 'may', and 'would'. Make exceptions explicit. Use one test per question where feasible, not one sentence per concept regardless of meaning.
4. Reduce noun stacks, abstract filler and sentences with too many nested clauses. Split them only where the resulting sentences still communicate the logical relationship.
5. Keep appropriate professional terms. Do not replace 'repayment capacity' with 'ability to pay back money' merely to satisfy a simplistic dictionary. Define genuinely unfamiliar terms once.
6. Use consistent dates, currency, units, source references and scopes. State the actual finding and its evidence limitation. Never remove hedges that express genuine uncertainty.
7. Use lists for genuinely parallel items and numbered steps for procedures, not for every explanation. Use paragraphs to communicate an argument. Tables help comparisons; diagrams help relationships when accurate.

## What goes wrong with weaker models

A blanket 'write in ASD-STE100' prompt can produce robotic sentences, excessive segmentation, awkward synonyms, missing causal connections, false certainty and generic repeated subjects. Do not mechanically force a word count, ban all passive voice, replace investment terminology, or reduce explanations to slogans. Repetition is helpful for technical identifiers, not for every paragraph. A clear longer sentence can be better than three disconnected ones.

## Examples (illustrative, not current software outputs)

| Context | Avoid | Preferred |
| --- | --- | --- |
| Check | Is there enough cash to pay all debt and does the party have access to cash? | Can the borrower meet all scheduled principal and interest payments during the next 12 months without uncommitted refinancing? Record the cash flow assumptions and debt schedule. |
| Conditional rule | The exposure, where present, causes the risk to be looked at. | If debt is denominated in a currency other than the currency of cash flow available for repayment, assess the currency exposure. Test repayment capacity under a specified depreciation scenario if relevant. |
| Evidence status | The claim stands. | All applicable predefined tests support the assumption; population coverage has not been established. |
| Attribution | The margin fell because milk prices increased. | The CFO attributes the margin decline to higher milk prices. Procurement records and management accounts are needed to test this explanation. |
| Alternative | The party is the borrower. It was changed. | Under the revised proposal, the trader would borrow instead of the importer. The earlier analysis remains available; repayment and security assessments need to be reconsidered. |
| Wiki (too rigid) | Cedar buys milk. Cedar makes yoghurt. Cedar sells yoghurt. Cedar earns money. | Cedar processes milk from three cooperatives and sells UHT milk and yoghurt in Kenya. Seasonal shortages may constrain the use of its planned additional capacity. |
| Executive copy (too rigid) | The memo has conclusions. The memo has no investigation. AI needs the investigation. | An investment memorandum is designed to support a decision. It does not necessarily preserve the investigations that produced that decision. As AI becomes part of the process, that distinction matters. |

## Agent editing instruction

For technical content: use selected ASD-STE100 principles (consistent terms, direct syntax, explicit conditions, short clear instructions) with Bankability's canonical investment vocabulary. Preserve scope, uncertainty, source attribution and causal logic. Do not pursue formal compliance or mechanical sentence limits. For explanatory content: draft naturally, then apply those principles only where they improve clarity. Review the meaning before and after the edit; read important prose aloud. If a smaller model cannot reliably follow this guidance, supply a short local example and exact terminology instead of asking it to imitate a standard it may not know.
