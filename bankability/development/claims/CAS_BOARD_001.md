---
title: Board
about: CAS_BOARD_001
---

# Board

## What it is

The lender relies on a body other than management that must approve the party's borrowing, large investments and dealings with its owners, has at least one independent member and sees the figures each quarter. Large decisions taken without such a body show it wrong, and so does a body with no independent member.

## At a glance

<!-- build:begin glance -->
- **Claim:** The party's large decisions (borrowing, large investments, dealings with its owners) need the approval of a body that has at least one member independent of management and of the main shareholder, and that body sees the party's figures at least every quarter.
- **Pillar:** People and governance. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Checks:** 2 questions, 4 tests. With a condition of their own: 4 of 6.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_BOARD_001 | question | yes/no |  | Does the party have a board of directors, or a supervisory board, that meets as a body of its own and is not ... |
| OBS_BOARD_003 | test | yes/no | OBS_BOARD_001 is yes | Does the board have at least one member who is not an employee of the party, is not a significant shareholder ... |
| OBS_BOARD_004 | test | yes/no | OBS_BOARD_001 is yes | Did the board meet at least four times in each of the last two financial years? |
| OBS_BOARD_005 | test | yes/no | OBS_BOARD_001 is yes | Are minutes kept of every board meeting, signed by the chair, and do they record what was decided and who ... |
| OBS_BOARD_007 | question | yes/no |  | In the last three years, has the board, or the body that oversees management in its place, turned down, sent ... |
| OBS_BOARD_006 | test | yes/no | OBS_BOARD_001 is no | Does another body oversee management in the board's place: a supervisory or advisory committee, a partners' ... |
<!-- build:end -->

## What we know

**How it is tested today.** With a board (OBS_BOARD_001), three tests follow: an independent member (OBS_BOARD_003), four meetings in each of two years (OBS_BOARD_004) and signed minutes with decisions and dissent (OBS_BOARD_005). Without one, which includes a sole director, OBS_BOARD_006 asks whether another body oversees management, which may be a parent's board. OBS_BOARD_007, on either route, asks whether the body turned a proposal down in three years. No check is a mitigant. A parent recorded as a member of the group the loan relies on is asked these checks itself (FRAMEWORK.md, section 5; CHANGES.md, version 4.2.2).

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed. The lender's repayment is at stake. OBS_BOARD_001 is [discovery](../concepts/discovery.md). OBS_BOARD_003 and OBS_BOARD_006 are [claim tests](../concepts/claim-test.md). OBS_BOARD_004 and OBS_BOARD_005 are [risk signals](../concepts/risk-signal.md): the claim asks for figures seen each quarter, not for meetings or minutes. Today a no marks the claim challenged. OBS_BOARD_007 is a risk signal that marks nothing.

**What its tests can and cannot establish.** No check asks whether borrowing, large investments and dealings with owners need the body's approval. Full coverage would reconcile a period's large decisions to its resolutions (paper, Annex A.1, rule 2). Where the parent's board stands in, OBS_BOARD_006 asks only for a member who does not report to the manager overseen, and nothing tests independence of the main shareholder, the parent itself.

**History.** Version 4.0.1 rewrote the claim and made OBS_BOARD_007 a question, because a board that never said no challenged almost every sound deal (CHANGES.md, version 4.0.1). After a trial on a company overseen by its parent's board, 4.2.2 said that one office-holder is no board, set when a parent's board counts, and narrowed OBS_BOARD_003 to significant shareholders (CHANGES.md, version 4.2.2).

## Assumptions and open points

- Proposal: a test that the articles reserve borrowing, large investments and dealings with owners to the body.
- Proposal: reword OBS_BOARD_004 to ask whether the figures were put before the body each quarter.
- Open since version 4.2.2: whether a body counts when most of its members manage the party, and whether OBS_BOARD_007 should be a test.
- To confirm: about a twentieth of the votes as the guide to a significant shareholder in OBS_BOARD_003, where the claim says "the main shareholder".

## Sources

- Paper, sections 5 and 6, Annex A.1 (rule 2).
- FRAMEWORK.md, section 5 (pillar 3 asked of each legal entity).
- CHANGES.md, versions 4.0.1 and 4.2.2.

