---
title: Source of the owners' funds
about: CAS_SOURCE_OF_FUNDS_001
---

# Source of the owners' funds

<!-- build:begin description -->
When owners put equity or a shareholder loan into a business, the money should be their own and come from a lawful source. That calls for a named source, records showing that they could have earned or saved the amount, and bank statements that trace the money to the business by a direct route. The topic also asks whether the money was borrowed or can be claimed back.
<!-- build:end -->

## Why the origin of equity matters

Equity is the money that takes the first loss, and the owners' willingness to put it in is one of the better signs that they believe in the business. Both depend on where it came from. Money that turns out to be the proceeds of crime, corruption or tax evasion can be frozen or seized, taking the equity cushion with it and drawing everyone who handled it into the matter. Money the owner borrowed is not a cushion in the same sense: it has to be serviced, usually from the dividends the business pays, and whoever lent it may end up as the owner. A put option or a promised return has much the same effect, because someone can call the money back.

## Tracing the money

The work moves from what the owner says to what others can show. It starts with a named source in writing, such as the profits of a named business, the sale of an asset, an inheritance or a loan, and the account the money will come from. The amount is then set against what that source could have produced: several years of profit after tax, or the price in a sale agreement. A source that accounts for a tenth of the amount leaves nine tenths unexplained, and only the part it explains can be counted as the owner's own money from a known source. Documents from third parties, a bank's statements, the sale agreement or a notary's deed, show whether the money really sits in the owner's own account and came from where the owner says.

The route matters as well. Money that arrives from a third party's account, passes through several accounts or countries without a business reason, or comes in cash is often how another person's money is hidden. It does not prove that, and plenty of owners pay through their own holding company or a notary's escrow account. What settles it is a statement for each step, showing that every account the money passed through held it for the owner. Cash breaks the trail, and then the records of where the cash came from are needed.

Documents can show that a source is named, large enough and real. They cannot show that it is lawful. That rests on the institution's own screening of each named source, the business whose profits are cited, the buyer in a sale, the lender of borrowed money, in its own databases, the press, court records and the registers of the countries where the money was earned. Whether a source is unlawful is a judgment for an integrity or compliance specialist, with counsel where another country's law decides it, and a conviction is not needed for the judgment to go against it.

## What tracing can turn up

Suppose an owner is to put 5 million of equity into a new plant and names as the source the sale of a logistics business two years ago. The sale agreement shows a price of 6 million, and the bank statement shows 3.5 million reaching the owner's account after the business's debts and taxes were paid. The source explains 3.5 million. Asked about the remaining 1.5 million, the owner explains that it is a loan from a business associate, repayable from dividends. The investigation has found something useful: part of the equity is debt, its servicing will compete with the loan for the plant's cash, and the associate has become a creditor of the owner. The response may be to subordinate that loan, to require more equity of the owner's own, or simply to count only 3.5 million as equity in the financing plan.

## How the framework examines it

The condition has three parts: the money is from a known source, the source is lawful, and the money is the owner's own. A question first asks whether the owner puts money or assets in, and seven of the nine checks wait on it, directly or through another. Six of the nine checks are tests, and any one can contradict the condition on its own: a source not named, an amount it could not have produced, documents that show otherwise, a source shown unlawful, a route not traced, or a stake that was borrowed. The last is asked of every owner. A roundabout route is a risk signal that opens the tracing test. Lawfulness rests on a specialist's judgment. There is no mitigation check.

<!-- build:begin glance -->
- **Condition:** The money the party puts into the business comes from a source that is known and lawful, and it is the party's own.
- **Assessment area:** People and governance. **Asked of:** sponsor, shareholder. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_LIFECYCLE_001 is `greenfield`. A new project is paid for with fresh equity, so its source has to be shown before it is counted.
  - OBS_CAPEX_PLAN_001 is yes. A large investment programme usually needs new money from the owners.
- **Looked at again when a new source arrives:**
  - Bank statement. A statement from the time of payment shows where the money in fact came from.
  - Investment plan. A new financing plan can change how much the owners put in, and who.
- **Leads to:**
  - [Owner and group](CAS_GROUP_LINK_001.md), when OBS_SOF_005 is yes. An owner with debt of its own needs cash from the business to service it.
- **Checks:** 2 questions, 6 tests, 1 risk signal. Conditional: 7 of 9.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_SOF_006 | question | yes/no |  | Is the party to put money or assets into the business as part of this financing: equity, a shareholder loan, ... |
| OBS_SOF_001 | test | yes/no | OBS_SOF_006 is yes | Has the party stated in writing where that money comes from (which business, sale, inheritance or loan) and ... |
| OBS_SOF_002 | test | yes/no | OBS_SOF_001 is yes | Do the party's accounts, tax returns or other records of its wealth show that it could have earned or saved ... |
| OBS_SOF_007 | question | number | OBS_SOF_002 goes against its assumption | How much of the money the party puts in is not explained by the source it names? |
| OBS_SOF_004 | test | yes/no | OBS_SOF_001 is yes | Do documents from someone other than the party (a bank's statement, a sale agreement, a notary's deed) show ... |
| OBS_SOF_008 | test | yes/no | OBS_SOF_001 is yes | Does the lender's screening, or any document it holds, show that the source the party names is unlawful: the ... |
| OBS_SOF_003 | risk signal | yes/no | OBS_SOF_006 is yes | Does the money reach the business by a roundabout way: from a third party's account, through several accounts ... |
| OBS_SOF_009 | test | yes/no | OBS_SOF_003 goes against its assumption | Do bank statements and the documents behind them trace the money at each step of its route, from the party's ... |
| OBS_SOF_005 | test | yes/no |  | Has the party borrowed the money for its stake in the business, or does anyone have a right to get that money ... |
<!-- build:end -->

The owner's own record, as distinct from the money's, is examined under [Integrity record](CAS_KYC_AML_001.md). Where an owner holds public office, the wealth behind the stake is examined under [Political exposure](CAS_PEP_001.md), which leads here for money put into the financing. A stake that was borrowed leads to [Owner and group](CAS_GROUP_LINK_001.md), since an owner with debt of its own needs cash from the business, and a pledge over the shares found under [Shareholders](CAS_OWNERSHIP_001.md) is often the first sign of it.

## Limits and open questions

- **A search finds only what it reaches.** That a source is lawful is shown only within the scope of the screening, which is recorded. A search that finds nothing establishes no more than that.
- **Documents not given.** Missing statements or agreements leave the answer unknown rather than adverse. A step that the owner says cannot be documented is adverse.
- **Assets instead of money.** How an owner acquired or valued land, equipment or shares put into the business is not examined here.
- **The period covered.** Money paid in during the last two years to prepare the financing counts. Earlier contributions are not traced.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** OBS_SOF_006 is [discovery](../reference/discovery.md). A yes opens OBS_SOF_001 and OBS_SOF_003. A yes to OBS_SOF_001 opens OBS_SOF_002, OBS_SOF_004 and OBS_SOF_008; a no to OBS_SOF_002 opens OBS_SOF_007, the amount not explained (paper, Annex A.1, rule 6). A yes to OBS_SOF_003 opens OBS_SOF_009. OBS_SOF_005 is asked of every owner; a yes calls for a `lends_to` relationship to the owner. OBS_PEP_001, OBS_OWN_008 and OBS_USE_004 point here, and a bank statement from the time of payment reopens the topic. OBS_SOF_003 is a [risk signal](../reference/risk-signal.md) because cash or a detour can still carry the party's own lawful money, so a yes no longer gives the topic an adverse finding. OBS_SOF_008 is a judgment of the lender's integrity or compliance specialist (paper, section 5). Full [test coverage](../reference/test-coverage.md) traces each payment to a third party's document (paper, section 6), and the notes of OBS_SOF_008 and OBS_SOF_009 ask for every named source and every step of the route.

**History.** A natural person, an entity of its own since version 4.1.0, is asked this topic (`bankability/CHANGES.md`, version 4.1.0). The rebuild gave the topic its statement type and basis, made OBS_SOF_003 a risk signal with its test OBS_SOF_009, added OBS_SOF_008 on a lawful source and OBS_SOF_007 for the amount not explained, and said that documents not given leave OBS_SOF_004 unknown (version 5.0.0).

**Open points.**

- OBS_SOF_005 counts a disclosed loan to the owner, served from its other income, against the condition. To confirm.
- Reassessment of OBS_SOF_003 and OBS_SOF_004 once the money is paid in: not built as checks, because the `review_when` trigger on a bank statement already reopens the topic then.
- No check asks how the owner acquired or valued assets it puts in. Not built: valuing a contribution in kind is a question for another topic. To confirm whether one is needed.
- To confirm: OBS_SOF_008, a new test, and whether the lender's screening and the public registers can reach the named source on an ordinary deal.
- To confirm: OBS_SOF_003 as a risk signal, and OBS_SOF_009, the new test it opens, including that an account held by a notary, an escrow agent or the party's own company counts as held for the party.
- To confirm: OBS_SOF_007, a new figure, asked only when OBS_SOF_002 is no.
- To confirm: OBS_SOF_004 read as unknown where the documents have not been given; earlier answers of no may have meant that.

**Sources.** Methodology paper, sections 5 and 6, and Annex A.1. `bankability/CHANGES.md`, versions 4.1.0 and 5.0.0.
