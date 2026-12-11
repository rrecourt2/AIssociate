---
title: The guarantor's capacity
about: CAS_GUARANTOR_CAPACITY_001
---

# The guarantor's capacity

<!-- build:begin description -->
Behind every guarantee stands a balance sheet or personal fortune that must turn into cash when called. The topic measures the guarantor's net worth without its stake in the borrower, the guarantees it has already given, and the assets it holds free and in its own name. It also asks how it behaved when called before, and whether it could still pay if the borrower's trouble cut its own income.
<!-- build:end -->

## Where a guarantor's money really is

A guarantor's net worth is the starting point, not the answer. What matters is what would still be there, and could be turned into cash, on the day the borrower stops paying. Three things usually stand between the two figures.

The first is the stake in the borrower. A parent or a founder often holds much of its wealth in the very company it guarantees: shares, loans to it, receivables from it. These are worth least when the guarantee is called, so they are set aside before anything else is counted. The second is what has already been promised to others. Guarantees for other companies or for the owners, and capital promised and not yet paid in, draw on the same means. The third is how the remaining wealth is held. Land, unlisted shares and a share in a family business can be worth the amount and still not produce it within weeks. Assets pledged to other lenders are theirs first. A holding company owns shares in subsidiaries, whose lenders rank ahead of it, and a person's house in a spouse's name or assets in a family trust may be only partly within reach.

## When the guarantor depends on the borrower

The harder question is whether the guarantor would fail for the same reason as the borrower. A guarantor whose income comes largely from the borrower, in dividends, management fees or sales to it, is called at the moment that income stops. So is a guarantor in the same business and the same market, even where the two have no dealings with each other. Such dependence is common in family groups and is not a finding in itself. It calls for a forecast of the guarantor's own cash in the case in which the borrower misses a payment.

Take a family holding company that guarantees a loan of EUR 10 million to its packaging subsidiary. Its accounts show net worth of EUR 60 million, of which EUR 35 million is its stake in the subsidiary and loans to it. What remains, EUR 25 million, still exceeds the EUR 22 million of guarantees it has given, this one included. It has EUR 2 million in cash, listed shares worth EUR 8 million that are pledged to no one, and an undrawn committed line of EUR 3 million: EUR 13 million that it could raise within a quarter, or EUR 11.5 million after its own debt service and taxes for the year. That is before any call on its other guarantees, of EUR 12 million. On those figures it could pay, if none of them were called at the same time. But most of its income is the subsidiary's dividend, and the loan stops dividends once a payment is missed. A subsidiary in difficulty usually asks its parent for money before any call, and the bank behind the credit line may cancel it on a default or a material adverse change. Each of these, like a call on another guarantee, draws on the same EUR 13 million, and whether the margin of EUR 1.5 million survives depends on the forecast, not on the balance sheet.

The guarantor's record matters too. One that has disputed a call before, or let a company it backed fail when it was short of money, has shown how it reads its promises. One that has never been called has shown nothing either way.

Where the means fall short, the usual answers are cash collateral or a standby letter of credit from a bank, a smaller guaranteed amount, or a second guarantor whose fortunes do not move with the borrower's. For a bank or an insurer, a credit rating says more than its balance sheet, and each lender sets the minimum it accepts.

## How the framework examines it

What is tested is an assumption: that the guarantor would pay when called, even under the trouble that made the borrower fail. Six of the ten checks are tests, and each can count against it on its own: cash within 90 days, guarantees against net worth, free assets, title, past conduct, and cash in the case in which the borrower fails. That last test is asked only after the risk signal on dependence on the borrower has gone against the assumption, and it rests on a modelled case. Free assets and title are asked according to the kind of guarantor. There is no mitigation check in this topic.

<!-- build:begin glance -->
- **Assumption:** The guarantor can pay the guaranteed amount when it is called, and would not fail for the same reason as the borrower.
- **Assessment area:** Relationships. **Asked of:** guarantor. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, observed.
- **Matters more when:**
  - OBS_COLLATERAL_001 is `unsecured`. Without security the guarantor's means are the only secondary source of repayment.
  - OBS_BORROWER_001 is `spv`. A special-purpose borrower has nothing of its own to fall back on, so the guarantor carries the credit.
  - OBS_LIFECYCLE_001 is `greenfield`. Before the business earns anything, a call on the guarantee is more likely.
- **Looked at again when a new source arrives:**
  - Audited financial statements. New accounts of the guarantor show its net worth, its debt and its guarantees at a new date.
  - Guarantee agreement. A new draft can change the amount the guarantor must be able to pay.
  - Financial model. A new downside case of the borrower changes what the guarantor would receive from it when the guarantee is called.
- **Leads to:**
  - [The guarantee](CAS_GUARANTEE_001.md), when OBS_GTOR_003 is no. Backing the lender can reach directly, such as cash collateral or a standby letter of credit, is asked there (OBS_GUARANTEE_MIT_001).
  - [How the loan is repaid](CAS_REPAYMENT_THESIS_001.md), when OBS_GTOR_010 is no. A guarantor that would fail together with the borrower is not a secondary source of repayment.
- **Checks:** 3 questions, 6 tests, 1 risk signal. Conditional: 4 of 10.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_GTOR_001 | question | choice |  | What kind of guarantor is this: a company, a natural person, a bank or insurer, or a government or public ... |
| OBS_GTOR_002 | question | number |  | What is the guarantor's net worth (all it owns less all it owes), leaving out its shares in the borrower and ... |
| OBS_GTOR_003 | test | yes/no |  | Could the guarantor pay the full guaranteed amount within 90 days of a demand, from cash, committed credit ... |
| OBS_GTOR_004 | test | yes/no |  | Do the guarantees, sureties and other contingent liabilities that the guarantor has already given, added to ... |
| OBS_GTOR_005 | risk signal | yes/no |  | Leaving out everything that comes from the borrower and the companies the borrower controls (dividends, fees, ... |
| OBS_GTOR_006 | test | yes/no | OBS_GTOR_001 is `company`; or OBS_GTOR_001 is `person`; or OBS_GTOR_001 is `public_body` | Do the guarantor's latest accounts (for a person: a list of assets with the register or account that shows ... |
| OBS_GTOR_007 | test | choice |  | When a guarantee given by the guarantor was called in the past, or a company it stood behind ran short of ... |
| OBS_GTOR_008 | test | yes/no | OBS_GTOR_001 is `person` | Are the assets that the guarantor has named as its means to pay held in the guarantor's own name alone, and ... |
| OBS_GTOR_010 | test | yes/no | OBS_GTOR_005 goes against its assumption | If the borrower's cash flow fell far enough for it to miss a payment on the loan, and what the guarantor ... |
| OBS_GTOR_009 | question | choice | OBS_GTOR_001 is `bank_or_insurer` | What is the guarantor's credit rating from a rating agency? |
<!-- build:end -->

What the guarantor has promised, and the backing a lender can reach without going to court, are examined under [The guarantee](CAS_GUARANTEE_001.md). A guarantor that would fail with the borrower is taken up under [How the loan is repaid](CAS_REPAYMENT_THESIS_001.md), where it stops counting as a secondary source of repayment. The same questions are asked of the giver of a [Support undertaking](CAS_SUPPORT_UNDERTAKING_001.md) and of the sponsor behind [Completion support](CAS_COMPLETION_SUPPORT_001.md).

## Limits and open questions

- **Figures of a date.** The tests read the latest accounts, not the guarantor's position on the day of a call. The amount found and the guaranteed amount are recorded side by side, so that the margin shows.
- **A complete list of guarantees.** Whether earlier guarantees exceed net worth can be settled only on the whole list. A person's guarantees appear in no accounts, and a signed list checked against a credit bureau report is the best that can usually be had.
- **The case in which the borrower fails** is indicative, as are the 90 days and the twelve months: an institution can set its own. Where no case has been run, the answer stays open.
- **A guarantor in the borrower's market** can fail with it even where its income does not come from the borrower. The joint test can then be answered, but nothing in the topic opens it.
- **Willingness and means.** The guarantor's record when called before tests willingness to pay, which the assumption does not state. Whether that check belongs here or with the guarantee is undecided.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic is asked of each guarantor, the role that a `guarantees`, `supports` or `completion_support` relationship gives, and follows the [repayment scope](../reference/analysis-scope.md) (FRAMEWORK.md, section 5). OBS_GTOR_001 opens it and decides whether OBS_GTOR_006, OBS_GTOR_008 or OBS_GTOR_009 is asked. OBS_GTOR_001, OBS_GTOR_002 and OBS_GTOR_009 are [discovery](../reference/discovery.md). OBS_GTOR_005 is a [risk signal](../reference/risk-signal.md): dependence on the borrower is not proof of joint failure (paper, Annex A.5), so a no opens the modelled test OBS_GTOR_010, and a no there leads to CAS_REPAYMENT_THESIS_001. A no to OBS_GTOR_003 leads to CAS_GUARANTEE_001, whose OBS_GUARANTEE_MIT_001 asks about cash collateral or a standby letter of credit. An earlier reading took OBS_GTOR_004, OBS_GTOR_006, OBS_GTOR_007 and OBS_GTOR_008 as risk signals. They stay [tests](../reference/test.md): the only test that would settle them, OBS_GTOR_003, is asked of every guarantor anyway and already counts the other guarantees that could be called at once, and no test can show that a guarantor which walked away before (OBS_GTOR_007) will not do so again. A new financial model reopens the topic.

**History.** A person is an entity of its own, asked six topics, this one among them (`bankability/CHANGES.md`, version 4.1.0). A guarantee of existing debt gives no role, so nothing examines its giver (`bankability/CHANGES.md`, "Known gaps"). Version 5.0.0 gave the topic its statement type and basis, made OBS_GTOR_005 a risk signal that opens the new joint cash-flow test OBS_GTOR_010, and gave the tests what not knowing means (`bankability/CHANGES.md`, version 5.0.0).

**Open points.**

- Not built: a threshold for OBS_GTOR_009. The minimum rating a lender accepts is its own policy, which the framework keeps apart from the evidence (paper, section 5).
- Not built: making OBS_GTOR_006 and OBS_GTOR_008 risk signals with OBS_GTOR_003 in `follow_up_test_ids`. OBS_GTOR_003 is asked of every guarantor anyway, so it is not a test that they open.
- Not built: a mitigation check here, such as cash collateral. OBS_GUARANTEE_MIT_001 asks it under [the guarantee](CAS_GUARANTEE_001.md); its condition does not yet name OBS_GTOR_003 or OBS_GTOR_010.
- No check records the most the giver of a `supports` relationship can be made to pay. To confirm how "the guaranteed amount" is read then.
- Where the guarantor is the secondary source of repayment, OBS_GTOR_010 and OBS_WAYOUT_006 can rest on one case; the note of OBS_GTOR_010 lets it take the reason for failure named under OBS_WAYOUT_006. Whether the two should share one case formally is for the whole framework.
- To confirm: OBS_GTOR_010, its case (a shock that makes the borrower miss a payment, with the guarantor's income from it cut to match, and no dividends where the loan then stops payments to the owners), the 90 days and the twelve months, and that a lender can get a guarantor's cash-flow forecast by due diligence, a person's included.
- To confirm: that OBS_GTOR_005 is a risk signal, and that a no to it no longer by itself gives the topic an adverse finding.
- To confirm: that OBS_GTOR_004, OBS_GTOR_006, OBS_GTOR_007 and OBS_GTOR_008 stay tests although an earlier reading took them as risk signals, and whether OBS_GTOR_007, which tests willingness, belongs with the guarantee instead.

**Sources.** Methodology paper, sections 4, 5 and 6, Annex A.1 and Annex A.5. FRAMEWORK.md, section 5. `bankability/CHANGES.md`, versions 4.1.0 and 5.0.0, and "Known gaps".
