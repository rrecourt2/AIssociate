---
title: Board
about: CAS_BOARD_001
---

# Board

<!-- build:begin description -->
A board separate from management is the main check on the people who run a business and on its largest shareholder. The topic asks whether such a body exists and has an independent member, how often it meets and sees the figures, and whether minutes record decisions and dissent. It also asks whether borrowing, large investments and dealings with owners need its approval, and whether it has ever said no.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Condition:** The party's large decisions (borrowing, large investments, dealings with its owners) need the approval of a body that has at least one member independent of management and of the main shareholder, and that body sees the party's figures at least every quarter.
- **Assessment area:** People and governance. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_BORROWER_001 is `operating_entity`. In an operating business the board is the main check on the people who run it.
  - OBS_INVESTOR_ROLE_001 is `common_equity`. A shareholder has no covenants: the board is where it is heard.
- **Matters less when:**
  - OBS_BORROWER_001 is `spv`. A special-purpose company often has no working board: the sponsor and the project agreements do the overseeing.
- **Looked at again when a new source arrives:**
  - Board minutes. New minutes show what the board was asked and what it decided.
  - Board composition. A change of directors can remove the one who was independent.
- **Checks:** 2 questions, 5 tests, 1 risk signal. Conditional: 6 of 8.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_BOARD_001 | question | yes/no |  | Does the party have a board of directors, or a supervisory board, that meets as a body of its own and is not ... |
| OBS_BOARD_003 | test | yes/no | OBS_BOARD_001 is yes | Does the board have at least one member who is not an employee of the party, is not a significant shareholder ... |
| OBS_BOARD_004 | risk signal | yes/no | OBS_BOARD_001 is yes | Did the board meet at least four times in each of the last two financial years? |
| OBS_BOARD_008 | test | yes/no | OBS_BOARD_004 goes against its assumption | In each quarter of the last financial year, were the party's figures (management accounts, or a report on its ... |
| OBS_BOARD_005 | test | yes/no | OBS_BOARD_001 is yes | Are minutes kept of every board meeting, signed by the chair, and do they record what was decided and who ... |
| OBS_BOARD_007 | question | yes/no |  | In the last three years, has the board, or the body that oversees management in its place, turned down, sent ... |
| OBS_BOARD_006 | test | yes/no | OBS_BOARD_001 is no | Does another body oversee management in the board's place: a supervisory or advisory committee, a partners' ... |
| OBS_BOARD_009 | test | yes/no | OBS_BOARD_001 or OBS_BOARD_006 is yes | Do the articles, a shareholders' agreement or a written delegation of authority require the approval of the ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** With a board (OBS_BOARD_001), three tests follow: an independent member (OBS_BOARD_003), signed minutes with decisions and dissent (OBS_BOARD_005), and whether the articles, a shareholders' agreement or a delegation of authority reserve borrowing, large investments and dealings with the owners to the body (OBS_BOARD_009). OBS_BOARD_004 asks whether the board met four times in each of two years; a no opens OBS_BOARD_008, which asks whether the figures reached the board in every quarter of the last year, at a meeting or in writing. Without a board, which includes a sole director, OBS_BOARD_006 asks whether another body oversees management, which may be a parent's board, and OBS_BOARD_009 is asked of that body too. OBS_BOARD_007, on either route, asks whether the body turned a proposal down in three years. No check is a mitigation check. A parent recorded as a member of the group the loan relies on is asked these checks itself (FRAMEWORK.md, section 5; CHANGES.md, version 4.2.2).

**In the paper's terms.** A [necessary condition](../reference/testable-statement.md), observed: every test rests on the articles, the board's composition and its minutes. The lender's repayment is at stake. OBS_BOARD_001 is [discovery](../reference/discovery.md). OBS_BOARD_003, OBS_BOARD_006, OBS_BOARD_008 and OBS_BOARD_009 are [tests](../reference/test.md). OBS_BOARD_004 is a [risk signal](../reference/risk-signal.md): the statement asks for figures seen each quarter, which a board can do between meetings, and OBS_BOARD_008 settles it. OBS_BOARD_005 stays a test, although this page read it as a risk signal: no test opens on it that would show missing minutes do no harm. OBS_BOARD_009 is asked anyway and shows the rule on paper, not what the body decided, and OBS_BOARD_008 rests on the same minutes. OBS_BOARD_007 stays a question: a board that never said no does not contradict the statement (CHANGES.md, version 4.0.1), and no test a lender can answer would show whether its approval is real.

**What its tests can and cannot establish.** OBS_BOARD_009 shows that the large decisions are reserved to the body on paper, not that they were in fact put to it. Full coverage would reconcile a period's borrowing, large investments and dealings with owners to the body's resolutions (paper, Annex A.1, rule 2). Where the board met four times a year, nothing asks whether it saw the figures at those meetings. Where the parent's board stands in, OBS_BOARD_006 asks only for a member who does not report to the manager overseen; nothing tests the independence of that body from the main shareholder, the parent itself, nor whether it sees the figures each quarter, unless the parent is asked these checks as a member of the group.

**History.** Version 4.0.1 rewrote the statement and made OBS_BOARD_007 a question, because a board that never said no gave an adverse finding on almost every sound deal (CHANGES.md, version 4.0.1). After a trial on a company overseen by its parent's board, 4.2.2 said that one office-holder is no board, set when a parent's board counts, and narrowed OBS_BOARD_003 to significant shareholders (CHANGES.md, version 4.2.2). The rebuild gave the topic its statement type and basis, made OBS_BOARD_004 a risk signal settled by a new test of quarterly figures (OBS_BOARD_008), and added a test that the large decisions are reserved to the body (OBS_BOARD_009) (CHANGES.md, version 5.0.0).

**Open points.**

- Not built: a check that reconciles a period's large decisions to the body's resolutions. It would need a list of every such decision, which the lender rarely has by due diligence; OBS_BOARD_009 tests the reservation on paper instead.
- Open since version 4.2.2: whether a body counts when most, and not all, of its members manage the party. Nothing tests it today.
- Open since version 4.2.2: whether OBS_BOARD_007 should be a test. Kept a question, for the reason above, until someone who does credit work decides.
- Open: the body that oversees in the board's place (OBS_BOARD_006) is not asked for a member independent of the main shareholder, nor for quarterly figures. For the owner to decide whether those tests should be asked of it.
- To confirm: OBS_BOARD_008, figures before the board in every quarter of the last year, at a meeting or in writing, as the test of the statement's second half.
- To confirm: OBS_BOARD_009, borrowing, large investments and dealings with the owners reserved to the body, with a threshold set so high that the usual large decisions fall below it counting as no reservation.
- To confirm: OBS_BOARD_004 as a risk signal, with fewer than four meetings a year no longer giving the topic an adverse finding by itself.
- To confirm: OBS_BOARD_005 kept as a test, so that a board without signed minutes gives the topic an adverse finding.
- To confirm: about a twentieth of the votes as the guide to a significant shareholder in OBS_BOARD_003, where the statement says "the main shareholder".

**Sources.**

- Paper, sections 5 and 6, Annex A.1 (rules 1, 2 and 5).
- FRAMEWORK.md, section 5 (assessment area 3 asked of each legal entity).
- CHANGES.md, versions 4.0.1, 4.2.2 and 5.0.0.

