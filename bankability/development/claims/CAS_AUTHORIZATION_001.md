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

**How it is tested today.** No question opens the topic. The indicator is asked of each borrower and guarantor, and all six checks are tests. OBS_AUTH_001 asks for the board's resolution, OBS_AUTH_004 whether the articles cap what the directors may commit, OBS_AUTH_008 for the shareholders' approval and OBS_AUTH_007 for an authority's approval or registration. OBS_AUTH_006 matches the signers to their power. Only OBS_AUTH_002, counsel's opinion, has a condition: it waits for a yes to OBS_AUTH_001. There is no mitigant. A new board or shareholders' resolution, new articles or a legal opinion makes the tool look at the claim again. OBS_AUTH_007 is due by disbursement, the rest by legal documentation.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed (paper, section 5). At stake is the lender's power to hold the party to what it signs, on which repayment and recovery rest. OBS_AUTH_001, OBS_AUTH_004, OBS_AUTH_008, OBS_AUTH_007 and OBS_AUTH_006 are [claim tests](../concepts/claim-test.md). OBS_AUTH_002 is in the paper's terms a [risk signal](../concepts/risk-signal.md), and is closer to [evidence quality](../concepts/evidence-quality.md): without an opinion every approval can still be in place. Today its no marks the claim challenged. No check is [discovery](../concepts/discovery.md), though the approvals that apply are a [requirement](../concepts/requirement.md) to be found (paper, Annex A.1, rule 4).

**What its tests can and cannot establish.** The claim speaks of a set: every approval the party needs, from three kinds of body, and every person who signs. Full coverage needs the list of what is required, which counsel draws from the articles, any shareholders' agreement and the law of the party's country. The notes of OBS_AUTH_008 and OBS_AUTH_007 ask that an answer of not_required rest on that advice. Taken on the party's word, it leaves the set undefined. A yes to OBS_AUTH_001 says nothing unless the resolution was compared with this lender, this amount and these documents, as its note asks. An opinion that assumes the resolutions are valid has not confirmed them (paper, section 6, "What a test can establish").

**History.** The check whether the articles permit the transaction was asked only when the deal was within signing limits; as OBS_AUTH_004 it is now always asked (CHANGES.md, version 3.0.1). Two earlier checks on authorisation were dropped because nothing used their answers (CHANGES.md, version 4.0.1).

## Assumptions and open points

- Before the board meets, a no to OBS_AUTH_001 means "not yet", and today it marks the claim challenged. Proposal: record a planned resolution as an agreed action with a date, the way the list records a condition precedent (FRAMEWORK.md, section 9).
- The note of OBS_AUTH_001 speaks of a natural person, but a person is not asked this indicator. A person who guarantees is not tested here.
- A public body does not fit every check here (CHANGES.md, version 4.0.1, known gaps).
- Proposal: a discovery check that lists the approvals required and who determined each, so that the set is recorded before it is tested (paper, Annex A.1, rule 2).
- Proposal: count OBS_AUTH_002 as evidence for the other five tests, not as a test of its own.

## Sources

- Paper, section 5 (claim types), section 6 ("What a test can establish"), Annex A.1 (rules 2 and 4).
- FRAMEWORK.md, section 9 (an agreed action).
- CHANGES.md, versions 3.0.1 and 4.0.1.

