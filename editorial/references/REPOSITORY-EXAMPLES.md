# Editing examples from AIssociate

The quoted fragments below were reviewed on the `main` branch during the earlier repository review in this conversation. They are genuine examples from that review, not a new audit of the latest checkout. Cedar Foods is fictional. Rewrites illustrate editorial taste; they are not patches or newly verified product functionality.

## Familiar financial language

Source: [Cedar Foods company page](https://github.com/rrecourt2/AIssociate/blob/main/examples/cedar-foods/wiki/parties/cedar-foods-ltd.md).

Before: “The milk comes with the rain.”

Prefer: **Seasonal milk supply.** Cedar receives about one-third less milk during the dry season (January to March) [F-016]. Its proposed expansion would double processing capacity, but would not itself increase milk supply. Can the cooperatives supply enough milk to support the expansion during the dry season?

Why: the heading is natural and searchable. The explanation reveals a meaningful dependency and a useful investigative question. Preserve the underlying record references and add any needed citation for the capacity figure in the real wiki. Do not label the expansion infeasible on this evidence alone.

## Natural credit terminology

Source: [Cedar Foods overview](https://github.com/rrecourt2/AIssociate/blob/main/examples/cedar-foods/wiki/opportunity/opportunity.md).

Before: “The second way out is the guarantee, and no company stands behind it yet [F-006].”

Prefer: A group guarantee is proposed as an additional source of repayment or recovery. The guarantor has not yet been identified [F-006].

Why: distinguish proposed support from an established repayment source. A lender already knows what a guarantee is; the simpler-sounding euphemism adds no clarity.

## A concept page that teaches something

Source: [Claim](https://github.com/rrecourt2/AIssociate/blob/main/bankability/development/concepts/claim.md).

Before: “A claim is the one statement an indicator makes about a deal, written so that evidence can show it to be false.”

Prefer (public explanation): **What needs to be true?** A loan depends on the borrower having legal capacity and sufficient cash flow to meet its obligations. These are different kinds of statements: one concerns legal status; the other depends on financial assumptions. We can examine both, but a failed downside scenario is not an observed payment default.

Prefer (technical reference): A testable statement defines a condition, assumption or target that evidence or a specified model can challenge. State the relevant objective, scope and period.

Why: separate the formal naming contract from explanatory language. Preserve the existing one-statement-per-topic rule in documentation of the legacy implementation; don't present the proposed wording as an implemented schema change.

## A status that explains its basis

Source: [Own word](https://github.com/rrecourt2/AIssociate/blob/main/bankability/development/concepts/own-word.md), [Headline state](https://github.com/rrecourt2/AIssociate/blob/main/bankability/development/concepts/headline-state.md).

Instead of “Own word” or “Stands so far”, report the actual reason when known: “Management reports that customers pay within 45 days. Subsequent receipts have not yet been examined.” If the available metadata only establishes that supporting evidence is insufficient, say “Supporting evidence needed”. Do not infer the source is management. Do not infer that a topic is verified merely because predefined checks were answered.

## Specialist language, illustrative rewrites

| Context | Avoid | Prefer |
| --- | --- | --- |
| E&S | Safety claim challenged. | One inspected machine lacked the required guard. The other machines have not all been inspected. |
| Legal | The facility stands. | Counsel's opinion covers the proposed borrower and draft agreement dated 8 December. It does not cover the alternative borrower. |
| TA or grant | Intervention validated. | Training was delivered. Whether procurement errors decreased afterwards has not yet been assessed. |
| Capital raising | Your business failed bankability. | The proposed loan is in a different currency from your earnings. It would be useful to compare the cost and availability of local-currency financing. |

These are constructed examples. Do not treat them as findings, approved legal opinions or commitments. The underlying writing technique is the same: identify the actual subject, evidence, scope and consequence. Avoid introducing internal workflow vocabulary when a natural sentence suffices.
