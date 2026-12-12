---
title: Other lenders
about: CAS_OTHER_LENDERS_001
---

# Other lenders

<!-- build:begin description -->
Few borrowers owe money to one lender only, and the terms of another loan can decide what is left for this one. The topic looks at where the other loan ranks, what it is secured on, whether it can be called at will or falls due early, and whether its covenants would be breached first. It also asks what the lenders have agreed on standstill, voting and subordination.
<!-- build:end -->

## Where the other loan stands

Every other loan of the borrower is a claim on the same cash and the same assets, and what matters is how it stands against a new lender's. Ranking is the first question, and it can come from three places: a subordination agreed in writing, an order fixed by law, and the borrower's place in a group, since a loan to the company that holds the assets is paid from them before a loan to its owner. A lender that ranks beside another shares a loss in proportion, which is the usual place of senior lenders. One that ranks behind recovers only what is left once the other is repaid in full.

Security comes next. The question is not whether the other lender holds security in general but whether it holds a charge over the assets offered to the new lender, the assets that produce the cash, or the accounts into which revenue is paid. A right of set-off over accounts kept with the other bank has much the same effect. A search of the registry where charges are recorded shows most of this, within the limits of what that registry covers.

## How another lender can act first

A loan can bring the borrower down long before an insolvency. An overdraft or an uncommitted line can be withdrawn at will. A loan that falls due in one payment, or comes up for renewal, before the new loan is repaid, for more than a year's cash flow can meet, gives the other lender the choice of whether to refinance. Covenants that are tighter, or tested more often, hand the other lender a default first. And the existing agreement may itself forbid the new loan: a limit on further borrowing or a negative pledge, a promise not to give security to anyone else, means that the new loan could be a default under the old one unless the other lender consents in writing.

In the Cedar Foods example the dairy owes KES 1,300 million to Kenyan banks, all in shillings, and who those banks are and what security they hold is not yet known. Before the euro loan can be structured, the questions are concrete. Does any of those banks hold a charge over the plant in Nakuru, where the second line will stand? Does a negative pledge stop Cedar from giving security to a new lender? Are some of the borrowings overdrafts that can be withdrawn at will? The answers decide what security can be offered, and whether the existing banks have to be party to the new financing.

## What the lenders can agree

Where another lender can get ahead or call its loan, the usual answer is an intercreditor agreement: a standstill, under which the other lender does not call its loan or enforce its security for a fixed period without the lender's consent, and a vote on enforcement that is not always outweighed. It has to reach the specific right that caused the concern, and whether it binds the other lender as written is a legal reading. A standstill does not change who is paid first in an insolvency. For loans from shareholders and related parties the usual answer is subordination of payment: no principal repaid before the new loan, nothing at all while it is in default. A bank will seldom agree to that.

## How the framework examines it

The condition is that the other lender cannot take the borrower's cash or assets first, or call its loan and bring the borrower down, without the lender having a say. Six of the 8 checks are asked of every other lender. Three tests can each contradict the condition on their own: ranking behind, a loan the borrower is not free to take, and a lump sum due that cash flow cannot meet. Three risk signals (security or control over what the lender counts on, a loan callable at will, tighter covenants) and ranking behind open a fourth test: have the lenders agreed a standstill and a vote? Its reading is counsel's. A mitigation check on subordination of payment is asked after an adverse answer on the lump sum due, on a loan callable at will, or on the standstill and vote.

<!-- build:begin glance -->
- **Condition:** The other lender cannot take the party's cash or assets ahead of the lender, or call its loan and bring the party down, without the lender having a say.
- **Assessment area:** Relationships. **Asked of:** lends to, ranks behind. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_INVESTOR_ROLE_001 is `subordinated`. The lender has agreed to rank behind, so what the senior lender may do decides what is left.
  - OBS_COLLATERAL_001 is `unsecured`. Without security the lender stands behind every lender that holds some.
  - OBS_BORROWER_001 is `holding_company`. Lenders to the operating companies are paid from their assets before a lender to their owner.
- **Looked at again when a new source arrives:**
  - Debt schedule. A new debt schedule can show a new loan, a new maturity or new security.
  - Intercreditor agreement. A new draft can change the vote, the standstill or the order of payment.
  - Registry extract. A new search can show a charge that was not there before.
- **Leads to:**
  - [Cash flow against debt service](CAS_DEBT_SERVICE_001.md), when OBS_LENDER_004 is yes. The other loan is repaid or refinanced during the life of the lender's loan, so that payment has to be in the cash flow.
  - [Liquidity](CAS_LIQUIDITY_001.md), when OBS_LENDER_005 is yes. A line that can be withdrawn at will is not liquidity the party can count on.
  - [Covenants](CAS_COVENANT_DESIGN_001.md), when OBS_LENDER_006 is yes. The lender's covenants can be set so that they are breached no later than the other lender's.
- **Checks:** 4 tests, 3 risk signals, 1 mitigation check. Conditional: 2 of 8.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_LENDER_001 | test | choice |  | Security aside, would the lender's claim be paid ahead of, beside or behind the other loan if the party ... |
| OBS_LENDER_002 | risk signal | yes/no |  | Does the other lender hold security over, or control of, anything the lender counts on: the assets offered to ... |
| OBS_LENDER_003 | test | yes/no |  | Is the party free under the other loan agreement to take the lender's loan and to give the lender's security, ... |
| OBS_LENDER_004 | test | yes/no |  | Does the other loan fall due in a single payment, or come up for renewal, before the lender's loan is repaid, ... |
| OBS_LENDER_005 | risk signal | yes/no |  | Can the other lender cancel its loan or demand repayment at any time without a default (an uncommitted line, ... |
| OBS_LENDER_006 | risk signal | yes/no |  | Are the other loan's covenants tighter than the lender's own, so that they would be breached first (tighter ... |
| OBS_LENDER_MIT_001 | test | yes/no | OBS_LENDER_001 or OBS_LENDER_002 or OBS_LENDER_005 or OBS_LENDER_006 goes against its assumption | Have the lenders agreed in writing that the other lender will not call its loan or enforce its security for a ... |
| OBS_LENDER_MIT_002 | mitigation check | yes/no | OBS_LENDER_004 or OBS_LENDER_005 or OBS_LENDER_MIT_001 goes against its assumption | Has the other lender agreed in writing that no principal is repaid on its loan before the lender's loan is ... |
<!-- build:end -->

A lump sum due during the life of the loan has to be in the cash flow tested under [Cash flow against debt service](CAS_DEBT_SERVICE_001.md). A line that can be withdrawn at will is not counted as liquidity under [Liquidity](CAS_LIQUIDITY_001.md), and covenants that would be breached later than the other lender's are reset under [Covenants](CAS_COVENANT_DESIGN_001.md). The borrower's debt as a whole is examined under [Existing debt](CAS_DEBT_001.md), and a loan that the borrower has itself made to an owner or associate under [Related parties](CAS_RELATED_PARTY_001.md).

## Limits and open questions

- **Each other lender is taken alone.** Saying the condition holds for every other lender needs a debt schedule that reconciles to reported debt, and a registry search whose scope is recorded. That no charge was found holds only as far as the search went.
- **A standstill counts only for the rights it reaches**, and a vote the other lender can always outvote is not a say. Whether the agreement binds the other lender is for counsel.
- **Ranking behind stays adverse** even with a standstill, because a standstill does not change who is paid first in an insolvency. On a relationship that records the lender as ranking behind, that answer follows from the relationship itself.
- **Undecided:** whether a standstill for a fixed period gives a real say over a line the other lender can withdraw at will, and whether a standstill on enforcing security reaches a right of set-off over accounts.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic is asked of each `lends_to` and `ranks_behind` relationship. The words "without the lender having a say" make an agreement between the lenders part of the condition. So OBS_LENDER_002, OBS_LENDER_005 and OBS_LENDER_006 are [risk signals](../reference/risk-signal.md), and OBS_LENDER_MIT_001, though its identifier carries MIT, is the [test](../reference/test.md) they open; its no contradicts the condition. OBS_LENDER_001 stays a test, although an earlier reading took it as a risk signal: a standstill and a vote do not change the order in an insolvency, so OBS_LENDER_MIT_001 cannot settle it. OBS_LENDER_003 stays a test: a loan the party is not free to take is a missing permission, and no agreement between the lenders is asked after it. OBS_LENDER_004 stays a test, although an earlier reading took it as a risk signal: the other lender can refuse to refinance, so a standstill and a vote do not answer it, and OBS_LENDER_MIT_002 changes the other loan's terms rather than give the lender a say. OBS_LENDER_MIT_002 is a [mitigation check](../reference/mitigation-measure.md) and a remedy: once signed, OBS_LENDER_004 is answered again on its date. [Test coverage](../reference/test-coverage.md) across lenders rests on the debt schedule (paper, section 5) and the registry search.

**History.** OBS_LENDER_004 was reworded because it gave an adverse finding on almost every sound deal (CHANGES.md, version 4.0.1). A check asked once per other lender moved to the facility; the rest stay on every lender relationship on purpose (CHANGES.md, version 4.2.0). Lines renewed in the same year are taken together in OBS_LENDER_004 (CHANGES.md, version 4.3.1). Version 5.0.0 gave the topic its statement type and basis; three tests became risk signals that open OBS_LENDER_MIT_001, now the test, while ranking stays a test; OBS_LENDER_MIT_002 also answers it and says what follows once signed (CHANGES.md, version 5.0.0).

**Open points.**

- Not built: an opening question on whether the other loan is large enough to matter. Only a lender that matters is given a relationship (CHANGES.md, version 4.2.0), and it would add a check asked of every relationship.
- Not built: rewording the condition without "having a say" and keeping OBS_LENDER_MIT_001 as a mitigation check. The page names no defect in the condition as worded, and the say is what the three risk signals leave open.
- A `lends_to` relationship also stands for a loan the party gave, which the note of OBS_LENDER_001 sends to [related parties](CAS_RELATED_PARTY_001.md); no condition stops the checks (CHANGES.md, "Known gaps").
- To confirm: OBS_LENDER_MIT_001 as the test, and the three risk signals that open it. In particular, whether a standstill limited to a fixed period gives the lender a say over a line the other lender can withdraw at will (OBS_LENDER_005), and whether set-off over accounts is reached by a standstill on enforcing security (OBS_LENDER_002).
- To confirm: OBS_LENDER_001 kept as a test rather than a risk signal, so that every `ranks_behind` relationship is contradicted on it. The page had read it as a risk signal; a standstill and a vote do not change who is paid first in an insolvency.
- To confirm: OBS_LENDER_004 kept as a test rather than a risk signal.

**Sources.** Methodology paper, sections 4, 5 and 6, and Annex A.1. CHANGES.md, versions 4.0.1, 4.2.0, 4.3.1 and 5.0.0, and "Known gaps".
