---
title: Authorisation
about: CAS_AUTHORIZATION_001
---

# Authorisation

## What it is

The lender relies on the party having given every approval that its own rules and the law call for, so that what it signs binds it. A missing board or shareholder resolution, a cap in the articles that the deal exceeds, an authority's approval that is missing, or a signer without the power to sign would show this wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** Every approval the party needs for its part in this deal (from its board, its shareholders and any authority) has been given as its own rules and the law require, and those who sign have the power to bind it.
- **Pillar:** The facility. **Asked of:** borrower, guarantor. **Ideally by:** Legal documentation.
- **Checks:** 6 tests. With a condition of their own: 1 of 6.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_AUTH_001 | test | yes/no |  | Has the party's board passed a resolution that approves its part in this transaction, the documents it will ... |
| OBS_AUTH_004 | test | yes/no |  | Do the party's articles, as they stand today, allow its directors to commit it to this transaction at this ... |
| OBS_AUTH_008 | test | choice |  | Do the articles, a shareholders' agreement or company law require the shareholders to approve this ... |
| OBS_AUTH_007 | test | choice |  | Does this transaction need an approval from, or a registration with, an authority (for example the central ... |
| OBS_AUTH_006 | test | yes/no |  | Are the persons who sign the documents authorised to bind the party for this amount, by the board resolution ... |
| OBS_AUTH_002 | test | yes/no | OBS_AUTH_001 is yes | Has counsel given a legal opinion, on which the lender may rely, that the party has taken every corporate ... |
<!-- build:end -->

## What we know

**How it is tested today.** The indicator is asked of each borrower and guarantor, and has six tests, no question and no mitigant. OBS_AUTH_001, OBS_AUTH_008 and OBS_AUTH_007 ask for the approvals of the board, of the shareholders where required, and of any authority. OBS_AUTH_004 asks whether the articles let the directors commit the party at this amount, and OBS_AUTH_006 whether the signers have the power. Counsel's opinion, OBS_AUTH_002, waits for a yes to OBS_AUTH_001. OBS_AUTH_004 is due by due diligence, OBS_AUTH_007 by disbursement, the rest by legal documentation.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed (paper, section 5). At stake is the lender's repayment and recovery. OBS_AUTH_001, OBS_AUTH_004, OBS_AUTH_008, OBS_AUTH_007 and OBS_AUTH_006 are [claim tests](../concepts/claim-test.md). OBS_AUTH_002 is a [risk signal](../concepts/risk-signal.md), closer to [evidence quality](../concepts/evidence-quality.md): without an opinion every approval can still be in place. Today its no marks the claim challenged.

**What its tests can and cannot establish.** The claim speaks of a set: every approval the party needs and every person who signs. Full coverage needs the list of what is required, drawn from the articles, any shareholders' agreement and the law (paper, Annex A.1, rule 2). The notes of OBS_AUTH_008 and OBS_AUTH_007 ask that an answer of not_required rest on counsel's advice, not on the party's word. The note of OBS_AUTH_002 warns that an opinion which assumes the resolutions are valid has not confirmed them.

**History.** OBS_AUTH_004 was asked only when the deal was within signing limits, and is always asked since version 3.0.1 (CHANGES.md). Two earlier checks on authorisation were dropped because nothing used their answers (CHANGES.md, version 4.0.1).

## Assumptions and open points

- Our reading: before the board meets, OBS_AUTH_001 is better left open with an agreed action, an owner and a date (FRAMEWORK.md, section 9). A no marks the claim challenged.
- The note of OBS_AUTH_001 speaks of a natural person, but a person is not asked this indicator. A person who guarantees is not tested here.
- Proposal: a [discovery](../concepts/discovery.md) check that lists the approvals required and who determined each (paper, Annex A.1, rules 2 and 4).
- Proposal: count OBS_AUTH_002 as evidence for the other five tests, not as a test of its own.

## Sources

- Paper, section 5 (claim types), Annex A.1 (rules 2 and 4).
- FRAMEWORK.md, section 9 (an agreed action).
- CHANGES.md, versions 3.0.1 and 4.0.1.
