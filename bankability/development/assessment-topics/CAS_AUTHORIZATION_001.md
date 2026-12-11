---
title: Authorisation
about: CAS_AUTHORIZATION_001
---

# Authorisation

<!-- build:begin description -->
A company with the power to borrow must still use it properly. The topic asks whether the board has approved the deal and its documents, whether the deal exceeds a cap in the articles, and whether any approval needed from shareholders or an authority is in place. It also asks whether those who sign can bind the company, and whether counsel has confirmed this in a legal opinion.
<!-- build:end -->

## The approvals inside the company

A company acts through people, and it is bound by a document only if the right people approved it in the right way. In most companies the board approves a financing by a resolution that names the lender, the amount, the documents and the persons who will sign them. A general resolution "to raise finance", or one for a different amount, does not approve this transaction. A party without a board, such as many public bodies, has some other approval that takes its place, and the first task is to find out what it is.

The board's own authority is often limited. Articles or a shareholders' agreement may cap what the directors can borrow, guarantee or pledge without going to the shareholders, and company law in many jurisdictions reserves some transactions to them: those that are large against the company's assets, or a guarantee or security given for a shareholder or a related party. Groups are where such approvals are most often missed. A subsidiary asked to guarantee its parent's debt, or to pledge its assets for it, may need its own shareholders' consent. A transaction that needed that consent and went ahead without it can be challenged by a shareholder, or by a liquidator, at the moment it is relied on.

Suppose a manufacturer's articles allow its directors to borrow up to twice the company's capital and reserves without asking the shareholders. The latest accounts show capital and reserves of 40 million, so the cap is 80 million. The company already owes 55 million and asks for a loan of 30 million. Together they come to 85 million, so the board's resolution is not enough: the shareholders have to approve the loan or lift the cap. The arithmetic counts all of the company's borrowings, not only the new loan.

## Approvals from outside

Some approvals come from an authority. A loan from abroad may have to be approved by, or registered with, the central bank or an exchange-control or investment authority. Without that, the borrower may be unable to buy and send the currency to repay, and the lender may be unable to enforce. A supervised financial institution may need its supervisor's consent to borrow or to guarantee. Such approvals can take months and may have to be in place before the first drawing, so the question is best put early to counsel in the party's country. That no approval is required is a conclusion for counsel, not for the client.

## Who signs, and who confirms it

The last link is the signature. Each person who signs has to be authorised, by the resolution or by a power of attorney still in force that covers this transaction, and within the party's signing rules: its limits, its requirement for joint signatures, its list of signatories. One signer without the power can leave a document that does not bind the party.

Counsel's opinion on authorisation brings these points together, and its worth lies in what it assumes. An opinion that assumes the resolutions were validly passed has not confirmed them. It is usually given at signing or as a condition of the first drawing, so before then its absence is a step still to come rather than a defect.

## How the framework examines it

The condition has to hold for each borrower and each guarantor that is a company or a public body. All six checks are tests, and any one of them can contradict the condition on its own; there is no risk signal and no mitigation check. Two tests are answered by a choice: the approval of the shareholders, and that of an authority, may be not required, given, or required and missing, and only the last counts against the condition. An answer of not required should rest on counsel's advice. Counsel's opinion is asked once the board has approved. Before the board has met, or before the opinion is due, the check is left open with an agreed action rather than answered no.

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

Whether the party has the power to borrow, guarantee or give security at all is asked under [Legal standing](CAS_LEGAL_CAPACITY_001.md). Licences to run the business are examined under [Licences and regulation](CAS_REGULATORY_001.md), and a person's capacity to guarantee under [The guarantor's capacity](CAS_GUARANTOR_CAPACITY_001.md). An approval still outstanding when the loan is approved has to be tied to a condition precedent or an agreed action, as asked under [Conditions and follow-up](CAS_CONDITIONS_001.md).

## Limits and open questions

- **Every approval and every signer.** A favourable answer covers the whole set: every approval the party needs and every person who signs. One signer without the power is enough for an adverse answer.
- **"Not required" needs counsel.** An answer that the shareholders or an authority need not approve rests on counsel's reading of the articles, any shareholders' agreement and the law, not on the party's word.
- **The cap as a yes or a no.** How much of a cap the transaction uses is asked of the client but not recorded as a figure, so the headroom left for later borrowing is not shown here.
- **The missing opinion.** Whether a missing opinion on authorisation should give the topic an adverse finding, or leave it undetermined, awaits confirmation. A guarantor who is a person is not asked this topic.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** OBS_AUTH_002 waits for a yes to OBS_AUTH_001. OBS_AUTH_004 is due by due diligence, OBS_AUTH_007 by disbursement, the rest by legal documentation. OBS_AUTH_002 was once read as a [risk signal](../reference/risk-signal.md), closer to [evidence quality](../reference/evidence-quality.md): without an opinion every approval can still be in place. It stays a [test](../reference/test.md) because no test could open on it: the tests it would point to are asked of every deal anyway. Its no therefore gives the topic an adverse finding, as a finding that no counsel on whom the lender may rely has confirmed the authorisation. The notes of OBS_AUTH_008, OBS_AUTH_007 and OBS_AUTH_006 name each set, say that a favourable answer covers all of it, and ask the reason to name what was examined (paper, section 6 and Annex A.1, rule 2). The notes of OBS_AUTH_001 and OBS_AUTH_002 ask that, before the board meets or the opinion is due, the check be left open or recorded as an agreed action rather than answered no.

**History.** OBS_AUTH_004 was asked only when the deal was within signing limits, and is always asked since version 3.0.1 (`bankability/CHANGES.md`). Two earlier checks were dropped because nothing used their answers (`bankability/CHANGES.md`, version 4.0.1). Version 5.0.0 gave the topic its statement type and basis, gave each test what not knowing means, named the set in the notes of OBS_AUTH_008, OBS_AUTH_007 and OBS_AUTH_006, told OBS_AUTH_001 to stay open with an agreed action until the board has met and OBS_AUTH_002 until the opinion is due, and took the natural person out of the note of OBS_AUTH_001 (`bankability/CHANGES.md`, version 5.0.0).

**Open points.**

- A person who guarantees is not asked this topic (`bankability/ontology/entity-kinds.yaml`); a person's capacity to guarantee is tested under CAS_GUARANTOR_CAPACITY_001.
- Proposal not built: a [discovery](../reference/discovery.md) check that lists the approvals required. The notes of the tests now define each set instead, because a list of the set belongs in the structure of the deal, not in a question.
- Proposal not built: count OBS_AUTH_002 as evidence for the other five tests, not as a test of its own. It would drop the finding that no counsel has confirmed the authorisation; whether that finding belongs here or in the conditions precedent is for the owner.
- To confirm: that a missing legal opinion on authorisation (OBS_AUTH_002) should give the topic an adverse finding rather than leave it undetermined.
- To confirm: that OBS_AUTH_001 is left open, with the date of the board meeting as an agreed action, rather than answered no before the board meets, and OBS_AUTH_002 likewise before the opinion is due (FRAMEWORK.md, section 9).
- To confirm: the sets named in the notes of OBS_AUTH_007 (every approval or registration that any law applying to the party or to the financing requires) and OBS_AUTH_006 (every person who signs a finance document for the party).

**Sources.** Methodology paper, sections 5 and 6, and Annex A.1 (rules 1, 2 and 4). FRAMEWORK.md, section 9 (an agreed action). `bankability/CHANGES.md`, versions 3.0.1, 4.0.1 and 5.0.0.
