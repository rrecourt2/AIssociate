---
title: Other lenders
about: CAS_OTHER_LENDERS_001
---

# Other lenders

<!-- build:begin description -->
Few borrowers owe money to one lender only, and the terms of another loan can decide what is left for this one. The topic looks at where the other loan ranks, what it is secured on, whether it can be called at will or falls due early, and whether its covenants would be breached first. It also asks what the lenders have agreed on standstill, voting and subordination.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Condition:** The other lender cannot take the party's cash or assets ahead of the lender, or call its loan and bring the party down, without the lender having a say.
- **Assessment area:** Relationships. **Asked of:** lends_to, ranks_behind. **Ideally by:** Due diligence.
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

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** The topic is asked of each `lends_to` and `ranks_behind` relationship. Six checks have no condition. Three are risk signals, each showing a way the other lender could act against the party: security or control (OBS_LENDER_002), a call at will (OBS_LENDER_005, also leading to [liquidity](CAS_LIQUIDITY_001.md)) and tighter covenants (OBS_LENDER_006, also leading to [covenant design](CAS_COVENANT_DESIGN_001.md)). Each names OBS_LENDER_MIT_001, which asks whether the lenders have agreed a standstill and a vote for the lender; it opens on any of them or on a "behind" to OBS_LENDER_001, and its no contradicts the statement. Three are tests: ranking in an insolvency (OBS_LENDER_001), a promise to the other lender that the new loan breaks (OBS_LENDER_003), and a lump sum due that cash flow cannot meet (OBS_LENDER_004, leading to [debt service](CAS_DEBT_SERVICE_001.md)). Subordination of payment (OBS_LENDER_MIT_002) is a mitigation check, asked after OBS_LENDER_004, OBS_LENDER_005 or OBS_LENDER_MIT_001 goes the wrong way.

**In the paper's terms.** A [necessary condition](../reference/testable-statement.md), observed, on the lender's repayment and recovery: every test reads the loan documents, the accounts or a registry. The words "without the lender having a say" make an agreement between the lenders part of the statement. So OBS_LENDER_002, OBS_LENDER_005 and OBS_LENDER_006 are [risk signals](../reference/risk-signal.md): with their wrong answer the statement still holds if the lender has a say over enforcing that security or calling that loan, and OBS_LENDER_MIT_001 is the [test](../reference/test.md) they open, answered from the agreement between the lenders. OBS_LENDER_001 stays a test, although an earlier reading took it as a risk signal: it asks who is paid first in an insolvency, and a standstill and a vote do not change that order, so OBS_LENDER_MIT_001 cannot settle it. OBS_LENDER_003 stays a test: a loan the party is not free to take is a permission that is missing, and no agreement between the lenders is asked after it. OBS_LENDER_004 stays a test, although an earlier reading took it as a risk signal: the other lender can refuse to refinance a loan that has fallen due, so a standstill and a vote do not answer it, and the only answer, OBS_LENDER_MIT_002, changes the other loan's terms rather than give the lender a say. OBS_LENDER_MIT_002 is a [mitigation check](../reference/mitigation-measure.md) and a remedy: once signed, OBS_LENDER_004 is answered again on its date.

**What its tests can and cannot establish.** Each relationship is tested alone. Saying it of every other lender needs a debt schedule that reconciles to reported debt (paper, section 5) and a registry search with its scope ([test coverage](../reference/test-coverage.md)). A no to OBS_LENDER_002 is bounded by that search. A yes to OBS_LENDER_MIT_001 counts only for the rights the agreement reaches, and whether it binds the other lender is a legal reading for counsel. A vote the other lender can always outvote is not a yes, and the lender's share is kept only in the reason. A standstill does not change the order of payment in an insolvency, so a yes to OBS_LENDER_MIT_001 leaves a "behind" to OBS_LENDER_001 standing. On a `ranks_behind` relationship that answer is "behind" by the nature of the relationship.

**History.** OBS_LENDER_004 was reworded because it gave an adverse finding on almost every sound deal (CHANGES.md, version 4.0.1). A check asked once per other lender moved to the facility; the rest stay on every lender relationship on purpose (CHANGES.md, version 4.2.0). Lines renewed in the same year are taken together in OBS_LENDER_004 (CHANGES.md, version 4.3.1). The topic was given its statement type and basis; three tests became risk signals that open OBS_LENDER_MIT_001, now the test, while ranking stays a test; OBS_LENDER_MIT_002 also answers it and says what follows once signed (CHANGES.md, version 5.0.0).

**Open points.**

- Not built: an opening question on whether the other loan is large enough to matter. Only a lender that matters is given a relationship (CHANGES.md, version 4.2.0), and it would add a check asked of every relationship.
- Not built: rewording the statement without "having a say" and keeping OBS_LENDER_MIT_001 as a mitigation check. The page names no defect in the statement as worded, and the say is what the three risk signals leave open.
- A `lends_to` relationship also stands for a loan the party gave, which the note of OBS_LENDER_001 sends to [related parties](CAS_RELATED_PARTY_001.md); no condition stops the checks (CHANGES.md, "Known gaps").
- To confirm: OBS_LENDER_MIT_001 as the test, and the three risk signals that open it. In particular, whether a standstill limited to a fixed period gives the lender a say over a line the other lender can withdraw at will (OBS_LENDER_005), and whether set-off over accounts is reached by a standstill on enforcing security (OBS_LENDER_002).
- To confirm: OBS_LENDER_001 kept as a test rather than a risk signal, so that every `ranks_behind` relationship is contradicted on it. The page had read it as a risk signal; a standstill and a vote do not change who is paid first in an insolvency.
- To confirm: OBS_LENDER_004 kept as a test rather than a risk signal.

**Sources.**

- Paper, sections 4, 5 and 6, and Annex A.1.
- CHANGES.md, versions 4.0.1, 4.2.0, 4.3.1 and 5.0.0, and "Known gaps".

