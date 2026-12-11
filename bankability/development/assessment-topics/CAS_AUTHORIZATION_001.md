---
title: Authorisation
about: CAS_AUTHORIZATION_001
---

# Authorisation

<!-- build:begin description -->
A company with the power to borrow must still use it properly. The topic asks whether the board has approved the deal and its documents, whether the deal exceeds a cap in the articles, and whether any approval needed from shareholders or an authority is in place. It also asks whether those who sign can bind the company, and whether counsel has confirmed this in a legal opinion.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Condition:** Every approval the party needs for its part in this deal (from its board, its shareholders and any authority) has been given as its own rules and the law require, and those who sign have the power to bind it.
- **Assessment area:** The facility. **Asked of:** borrower, guarantor. **Ideally by:** Legal documentation.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_BORROWER_003 is yes. In a group, a guarantee or security for another member's debt often needs approvals beyond the board's.
  - OBS_SECTOR_003 is yes. A supervised financial institution may need its supervisor's consent to borrow or to guarantee.
- **Looked at again when a new source arrives:**
  - Board resolution. A new resolution can approve the transaction, or approve something other than what is being signed.
  - Shareholder resolution. A shareholders' resolution can give an approval that was missing.
  - Memorandum and articles. Amended articles can change who has to approve and who may sign.
  - Legal opinion. Counsel's opinion can confirm the approvals, or qualify them.
- **Checks:** 6 tests. Conditional: 1 of 6.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_AUTH_001 | test | yes/no |  | Has the party's board passed a resolution that approves its part in this transaction, the documents it will ... |
| OBS_AUTH_004 | test | yes/no |  | Do the party's articles, as they stand today, allow its directors to commit it to this transaction at this ... |
| OBS_AUTH_008 | test | choice |  | Do the articles, a shareholders' agreement or company law require the shareholders to approve this ... |
| OBS_AUTH_007 | test | choice |  | Does this transaction need an approval from, or a registration with, an authority (for example the central ... |
| OBS_AUTH_006 | test | yes/no |  | Are the persons who sign the documents authorised to bind the party for this amount, by the board resolution ... |
| OBS_AUTH_002 | test | yes/no | OBS_AUTH_001 is yes | Has counsel given a legal opinion, on which the lender may rely, that the party has taken every corporate ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** The topic is asked of each borrower and guarantor, and has six tests, no question, no risk signal and no mitigation check. OBS_AUTH_001, OBS_AUTH_008 and OBS_AUTH_007 ask for the approvals of the board, of the shareholders where required, and of any authority. OBS_AUTH_004 asks whether the articles let the directors commit the party at this amount, and OBS_AUTH_006 whether the signers have the power. Counsel's opinion, OBS_AUTH_002, waits for a yes to OBS_AUTH_001. OBS_AUTH_004 is due by due diligence, OBS_AUTH_007 by disbursement, the rest by legal documentation. Each test says in `if_unknown` what not knowing means for the topic.

**In the paper's terms.** The framework holds it as a [necessary condition](../reference/testable-statement.md), observed (paper, section 5). At stake is the lender's repayment and recovery. All six checks are [tests](../reference/test.md). OBS_AUTH_002 was read here as a [risk signal](../reference/risk-signal.md), closer to [evidence quality](../reference/evidence-quality.md): without an opinion every approval can still be in place. It stays a test because no test could open on it: the tests it would point to are asked of every deal anyway. Its no therefore gives the topic an adverse finding, as a finding that no counsel on whom the lender may rely has confirmed the authorisation. Its note asks that, before the opinion is due at signing or at the first drawing, the check be left open or recorded as an agreed action rather than answered no.

**What its tests can and cannot establish.** The statement speaks of sets: every approval the party needs and every person who signs. The notes of OBS_AUTH_008, OBS_AUTH_007 and OBS_AUTH_006 name each set, say that a favourable answer covers all of it, and ask the reason to name what was examined; one signer without the power decides OBS_AUTH_006 (paper, section 6 and Annex A.1, rule 2). The notes of OBS_AUTH_008 and OBS_AUTH_007 ask that an answer of not_required rest on counsel's advice, not on the party's word. The note of OBS_AUTH_002 warns that an opinion which assumes the resolutions are valid has not confirmed them. OBS_AUTH_004 is a yes or a no: how much of a cap is left is asked of the client but not recorded as a figure.

**History.** OBS_AUTH_004 was asked only when the deal was within signing limits, and is always asked since version 3.0.1 (CHANGES.md). Two earlier checks on authorisation were dropped because nothing used their answers (CHANGES.md, version 4.0.1). The rebuild gave the topic its statement type and basis, gave each test an `if_unknown`, named the set in the notes of OBS_AUTH_008, OBS_AUTH_007 and OBS_AUTH_006, told OBS_AUTH_001 to stay open with an agreed action until the board has met and OBS_AUTH_002 until the opinion is due, and took the natural person out of the note of OBS_AUTH_001, since a person is not asked this topic (CHANGES.md, version 5.0.0).

**Open points.**

- A person who guarantees is not asked this topic (`bankability/ontology/entity-kinds.yaml`); a person's capacity to guarantee is tested under CAS_GUARANTOR_CAPACITY_001.
- Proposal not built: a [discovery](../reference/discovery.md) check that lists the approvals required. The notes of the tests now define each set instead, because a list of the set belongs in the structure of the deal, not in a question.
- Proposal not built: count OBS_AUTH_002 as evidence for the other five tests, not as a test of its own. It would drop the finding that no counsel has confirmed the authorisation; whether that finding belongs here or in the conditions precedent is for the owner.
- To confirm: that a missing legal opinion on authorisation (OBS_AUTH_002) should give the topic an adverse finding rather than leave it undetermined.
- To confirm: that OBS_AUTH_001 is left open, with the date of the board meeting as an agreed action, rather than answered no before the board meets, and OBS_AUTH_002 likewise before the opinion is due (FRAMEWORK.md, section 9).
- To confirm: the sets named in the notes of OBS_AUTH_007 (every approval or registration that any law applying to the party or to the financing requires) and OBS_AUTH_006 (every person who signs a finance document for the party).

**Sources.**

- Paper, sections 5 and 6, Annex A.1 (rules 1, 2 and 4).
- FRAMEWORK.md, section 9 (an agreed action).
- CHANGES.md, versions 3.0.1, 4.0.1 and 5.0.0.
