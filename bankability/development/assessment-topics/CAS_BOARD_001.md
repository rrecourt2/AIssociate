---
title: Board
about: CAS_BOARD_001
---

# Board

<!-- build:begin description -->
A board separate from management is the main check on the people who run a business and on its largest shareholder. The topic asks whether such a body exists and has an independent member, how often it meets and sees the figures, and whether minutes record decisions and dissent. It also asks whether borrowing, large investments and dealings with owners need its approval, and whether it has ever said no.
<!-- build:end -->

## What a board is for

In a company run by its founder, or controlled by one shareholder, the people who decide are also the people whose decisions most need checking. A board that meets on its own, sees the figures and must approve the large commitments is the place where someone can ask why a new loan is needed, why an investment is sized as it is, or why the company is buying from a business the owner also controls. It does not need to be large. What matters is that at least one member owes nothing to management or to the main shareholder, and that the board has the power and the information to say no.

The decisions that a lender cares about are few and specific: new borrowing, which changes the risk of the loan already made; large investments, which commit the cash that should service it; and dealings with the owners, which can move value out of the company. Where the articles, a shareholders' agreement or a delegation of authority reserve these to the board, a managing director cannot take them alone. Where they do not, or the threshold for approval is set so high that nothing ordinary reaches it, an independent and well-informed board checks very little.

## Reading a board from its papers

A list of names says less than it seems. Independence is a matter of ties: a director who is a relative of the owner, sits for a holding company of his, or is paid by the company for other work cannot easily stand against him. Take a family logistics business with three directors: the founder, who owns it, his daughter as chief executive, and a lawyer who has advised the family for twenty years and whose firm acts for the company. On paper two of the three are not executives. In practice none is independent, because the lawyer's firm earns fees from the business he is meant to oversee. A director nominated by another lender, or by a minority investor without control, usually counts if there is no other tie.

The minutes show whether the board works. Signed minutes that record what was decided, and who voted against, show what the board was asked and what it did. Figures put before it each quarter, at a meeting or in writing, show whether it follows the business between year-ends. A board that has approved every proposal as tabled for three years may simply have had good proposals, but a single example of a plan sent back or changed says more about its approval than any charter.

## When there is no working board

Many smaller companies have a sole director, and many subsidiaries are overseen by their parent's board. Neither is a defect in itself. The question is whether some body, a supervisory committee, a partners' meeting or the parent's board, can refuse what management proposes, and whether it includes someone who does not report to the manager it oversees. A parent's board made up entirely of the subsidiary's own managers oversees nothing. Where governance is weak, lenders often ask for an independent director as a condition of the loan, for a reserved list of matters in the articles, or for quarterly reporting to the board as a covenant. The investigation itself often shows how decisions in the business are really taken, which is worth knowing before lending to it.

## How the framework examines it

The condition has to hold in full, and any of its five tests can contradict it on its own: an independent member, signed minutes recording decisions and dissent, and the large decisions reserved to the body, all asked once a board exists; where there is none, whether another body oversees management, with the reservation asked of that body too; and whether the figures reached the board in every quarter, asked only when a risk signal shows fewer than four meetings a year. A question asks whether the board has said no in three years: it informs the reading but cannot contradict the condition. There is no mitigation check. The reading of the reservation may rest on counsel's judgment.

<!-- build:begin glance -->
- **Condition:** The party's large decisions (borrowing, large investments, dealings with its owners) need the approval of a body that has at least one member independent of management and of the main shareholder, and that body sees the party's figures at least every quarter.
- **Assessment area:** People and governance. **Asked of:** borrower, repayment source. **Ideally by:** Due diligence.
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

Whether those with an interest may vote on a dealing with an owner is asked under [Related parties](CAS_RELATED_PARTY_001.md). The written rules on who may commit the business, and up to what amount, are examined under [Internal controls](CAS_INTERNAL_CONTROLS_001.md). Whether this loan needed the shareholders' approval is asked under [Authorisation](CAS_AUTHORIZATION_001.md), and who stands behind the main shareholder under [Shareholders](CAS_OWNERSHIP_001.md).

## Limits and open questions

- **The rule on paper.** The tests show that the large decisions are reserved to the board, not that each was in fact put to it. Reconciling a period's borrowing, investments and dealings with owners to the board's resolutions would need a list of every such decision, which is rarely available during due diligence.
- **Meetings and figures.** Where the board met four times a year, nothing asks whether it saw the figures at those meetings. Four meetings a year is an indicative threshold.
- **A parent's board in place of the company's.** It is asked only for a member who does not report to the manager overseen. Its independence from the main shareholder, which is the parent itself, and whether it sees the figures each quarter, are not tested unless the parent is examined as a member of the group.
- **A board that never says no.** It does not count against the condition, because no answer a lender can obtain shows whether the board's approval is real. Whether it should is undecided.
- **A mostly executive board.** Whether a body counts when most, though not all, of its members manage the business is undecided. A significant shareholder is taken as one with about a twentieth of the votes, as a guide.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** OBS_BOARD_001 opens the topic. Without a board, which includes a sole director, OBS_BOARD_006 asks whether another body, possibly a parent's board, oversees management, and OBS_BOARD_009 is asked of that body too. OBS_BOARD_004 is a [risk signal](../reference/risk-signal.md), not a test: the condition asks for figures seen each quarter, which a board can do between meetings, and OBS_BOARD_008 settles it. OBS_BOARD_005 stays a test, although the page once read it as a risk signal: no test opens on it that would show missing minutes do no harm, and OBS_BOARD_009 and OBS_BOARD_008 rest on the same minutes. OBS_BOARD_007, asked on either route, stays a question: a board that never said no does not contradict the condition (`bankability/CHANGES.md`, version 4.0.1). A parent recorded as a member of the group the loan relies on is asked these checks itself (FRAMEWORK.md, section 5; version 4.2.2).

**History.** Version 4.0.1 rewrote the condition and made OBS_BOARD_007 a question, because a board that never said no gave an adverse finding on almost every sound deal. After a trial on a company overseen by its parent's board, version 4.2.2 said that one office-holder is no board, set when a parent's board counts, and narrowed OBS_BOARD_003 to significant shareholders. Version 5.0.0 gave the topic its statement type and basis, made OBS_BOARD_004 a risk signal settled by a new test of quarterly figures (OBS_BOARD_008), and added a test that the large decisions are reserved to the body (OBS_BOARD_009) (`bankability/CHANGES.md`, versions 4.0.1, 4.2.2 and 5.0.0).

**Open points.**

- Not built: a check that reconciles a period's large decisions to the body's resolutions. It would need a list of every such decision, which the lender rarely has by due diligence; OBS_BOARD_009 tests the reservation on paper instead.
- Open since version 4.2.2: whether a body counts when most, and not all, of its members manage the party. Nothing tests it today.
- Open since version 4.2.2: whether OBS_BOARD_007 should be a test. Kept a question, for the reason above, until someone who does credit work decides.
- Open: the body that oversees in the board's place (OBS_BOARD_006) is not asked for a member independent of the main shareholder, nor for quarterly figures. For the owner to decide whether those tests should be asked of it.
- To confirm: OBS_BOARD_008, figures before the board in every quarter of the last year, at a meeting or in writing, as the test of the condition's second half.
- To confirm: OBS_BOARD_009, borrowing, large investments and dealings with the owners reserved to the body, with a threshold set so high that the usual large decisions fall below it counting as no reservation.
- To confirm: OBS_BOARD_004 as a risk signal, with fewer than four meetings a year no longer giving the topic an adverse finding by itself.
- To confirm: OBS_BOARD_005 kept as a test, so that a board without signed minutes gives the topic an adverse finding.
- To confirm: about a twentieth of the votes as the guide to a significant shareholder in OBS_BOARD_003, where the condition says "the main shareholder".

**Sources.** Methodology paper, sections 5 and 6, and Annex A.1 (rules 1, 2 and 5). FRAMEWORK.md, section 5 (assessment area 3 asked of each legal entity). `bankability/CHANGES.md`, versions 4.0.1, 4.2.2 and 5.0.0.
