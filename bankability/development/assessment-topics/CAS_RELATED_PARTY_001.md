---
title: Related parties
about: CAS_RELATED_PARTY_001
---

# Related parties

<!-- build:begin description -->
Shareholders, directors and the companies they control often trade with, lend to or borrow from the business they own. Such dealings are normal, and they are also a common route for value to leave a company. The topic looks at their size, terms, approval and disclosure, at whether what related parties owe can be recovered, and at businesses moved in or out at a price the owners set.
<!-- build:end -->

## How value leaves

Each kind of dealing has its own route. A sale to the chairman's distribution company below the market price moves margin out of the business; a purchase above it does the same from the other side. A management fee for services nobody can describe, a lease of the owner's building at a rent above the going rate, a salary or advance to a family member beyond what the work is worth, a loan to a sister company that is never repaid, a guarantee given for an associate's debt that one day is called: each takes cash or value from the company its lenders look to. The movement can also run the other way and still mislead. A related supplier that charges less than the market flatters the margin, and the margin falls the day the arrangement ends.

None of this makes dealings with related parties suspect in themselves. In family-owned and group businesses they are often the ordinary way of working, and some help the company: an owner who guarantees its debt or pledges assets for it takes nothing out, though it shows how far the company's borrowing rests on its owners. What separates a sound case from a weak one is the size of the dealings against revenue, whether their prices and terms match what unrelated parties get, whether directors or shareholders with no interest in a dealing approve it, and whether what related parties owe can actually be recovered. Analysts commonly take balances owed by related parties off equity, because a company seldom presses its owners to pay, and a loan with nothing in writing is hard to call, so lenders often treat it as capital given away.

## What the accounts show, and what they do not

The note on related parties in the audited accounts is the starting point, and it is only as complete as what the company told its auditor. Reconciling it with the shareholder register, the list of directors, the organisation chart and the bank statements is how undisclosed parties are usually found. Even then a search covers only what it looked at.

A year-end balance can also mislead. Suppose a flour mill with tangible equity of 50 million lends to a trading company owned by its chairman. At the year-end the loan stands at 2 million, 4% of equity. During the year it peaked at 9 million, 18% of equity, and was repaid just before the balance-sheet date and drawn again after it. The year-end figure looks modest; the company's capital was in fact being used by its owner for much of the year. Monthly balances, or a disclosed peak, show it.

A transfer of a business, a subsidiary or a plant between the company and its owners deserves the same care. The owners set the price on both sides, so a plant sold out cheaply, or a subsidiary bought in dear, moves value as surely as a mispriced invoice. It also breaks the trend: the accounts before and after describe different businesses. A valuation made at the time by someone independent of both sides, or an offer from an unrelated buyer, is the usual evidence that the price was fair. Book value is not.

Where a weakness is found, practice usually answers in the loan terms: limits on dealings with related parties, a requirement that they be on arm's-length terms and approved by independent directors, and the subordination of what the company owes its owners.

## How the framework examines it

The condition is that dealings with related parties take no cash or value out of the company. A first question, whether there are any such dealings, opens most of the rest, so 9 of the 12 checks are conditional. Seven tests can each contradict the condition on their own: prices and terms, independent approval, what related parties owe against tangible equity, whether loans can be called back, the peak balance, complete disclosure, and the price of a business moved to or from a related party. Two risk signals, a peak well above the year-end balance and a business moved in or out, each open one of those tests. No mitigation check follows. Whether a valuation supports a price is a judgment.

<!-- build:begin glance -->
- **Condition:** Dealings with related parties take no cash or value out of the party that the lender counts on.
- **Assessment area:** Relationships. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_BORROWER_003 is yes. A group gives more ways to move cash and value between companies.
  - OBS_LIFECYCLE_001 is `distressed`. In distress, owners can move value out before the creditors reach it.
- **Looked at again when a new source arrives:**
  - Audited financial statements. New accounts carry a new note on related parties and new balances.
  - Scheme of arrangement. A restructuring moves businesses or assets between related parties.
- **Leads to:**
  - [Existing debt](CAS_DEBT_001.md), when OBS_RP_006 is `guarantees_given`. A guarantee for a related party is a debt that the balance sheet may not show.
  - [Changes that need a cause](CAS_CHANGES_001.md), when OBS_RP_PERIMETER_001 is yes. Changes in the figures across the transfer need restated accounts before they are read as a trend.
- **Checks:** 3 questions, 7 tests, 2 risk signals. Conditional: 9 of 12.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_RP_001 | question | yes/no |  | Does the party buy from, sell to, lend to, borrow from, guarantee for or share costs with related parties ... |
| OBS_RP_006 | question | choice | OBS_RP_001 is yes | What kinds of dealings does the party have with related parties? |
| OBS_RP_002 | question | number | OBS_RP_001 is yes | What is the total yearly value of the party's dealings with related parties (sales, purchases, fees, rents ... |
| OBS_RP_003 | test | yes/no | OBS_RP_001 is yes | Are the prices and terms of the party's dealings with related parties the same as it gets, or would get, from ... |
| OBS_RP_004 | test | yes/no | OBS_RP_001 is yes | Must each dealing with a related party be approved by directors or shareholders who have no interest in it, ... |
| OBS_RP_EXPOSURE_001 | test | number | OBS_RP_001 is yes | What do related parties owe the party (loans, advances and trade receivables), as a percentage of its ... |
| OBS_RP_PEAK_001 | risk signal | number | OBS_RP_006 is `loans_given` | What was the highest balance of loans and advances that related parties owed the party during the last ... |
| OBS_RP_PEAK_002 | test | number | OBS_RP_PEAK_001 goes against its assumption | At its highest during the last financial year, what did related parties owe the party in loans and advances, ... |
| OBS_RP_DEMAND_001 | test | choice | OBS_RP_006 is `loans_given` | Can the party call back what it has lent to related parties, and could they pay? |
| OBS_RP_005 | test | yes/no |  | Does the note on related parties in the audited accounts name every related party, dealing and balance that ... |
| OBS_RP_PERIMETER_001 | risk signal | yes/no |  | In the last 24 months, has a business, a subsidiary or a plant been moved into or out of the party (through a ... |
| OBS_RP_PERIMETER_002 | test | yes/no | OBS_RP_PERIMETER_001 goes against its assumption | Was each business, subsidiary or plant moved between the party and a related party in the last 24 months ... |
<!-- build:end -->

A guarantee given for a related party is a debt the balance sheet may not show, and is counted under [Existing debt](CAS_DEBT_001.md). Where a business was moved in or out, [Changes that need a cause](CAS_CHANGES_001.md) asks for restated accounts before the figures are read as a trend. Cash that an owner takes out of a company it controls is examined from the side of the tie under [Owner and group](CAS_GROUP_LINK_001.md), and the people behind the related parties under [Owners and control](CAS_BENEFICIAL_OWNERSHIP_001.md).

## Limits and open questions

- **The condition covers a set.** It speaks of every dealing with every related party. A favourable answer on prices needs each kind of dealing compared, the largest first, and each transfer set against a valuation. One counterexample is enough for an adverse answer.
- **Hidden parties.** Disclosure is tested by reconciling the accounts with the register, the directors, the organisation chart, the bank statements and the institution's own screening. A search cannot rule out a related party beyond what it looked at.
- **What the peak test counts.** It counts loans and advances, not trade receivables at the peak.
- **Terms that favour the company** also give an adverse answer on prices, although they take no value out. Whether that should stand is undecided.
- **Thresholds are indicative.** A tenth of tangible equity for what related parties owe, and a peak one and a half times the year-end balance, come from credit practice. An institution sets its own.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** It is asked of the borrower and the repayment source, and follows the [repayment scope](../reference/analysis-scope.md) (FRAMEWORK.md, section 5). A yes to OBS_RP_001 calls for a relationship to each related party. `loans_given` in OBS_RP_006 opens OBS_RP_DEMAND_001 and OBS_RP_PEAK_001. After a no to OBS_RP_001 the eight checks that hang on it are not applicable, and the condition rests on OBS_RP_005 and, where a business was moved, OBS_RP_PERIMETER_002. OBS_RP_PEAK_001 and OBS_RP_PERIMETER_001 are [risk signals](../reference/risk-signal.md): a peak above the year-end balance, or a business moved, can leave the condition true. This page once read OBS_RP_004, OBS_RP_EXPOSURE_001 and OBS_RP_005 as risk signals too. They stay [tests](../reference/test.md). The only test OBS_RP_004 could open is OBS_RP_003, already asked on the same condition. OBS_RP_EXPOSURE_001 counts receivables that no test can show will be collected, and credit practice takes them off equity. OBS_RP_005 finds a dealing the accounts leave out, and the paper's Example C treats one undisclosed dealing as contradicting a statement of disclosure. Full [test coverage](../reference/test-coverage.md) needs the reconciliation in OBS_RP_005's note.

**History.** Since version 3.0.1 OBS_RP_005 is asked always, not only when dealings were off arm's length (CHANGES.md, version 3.0.1). A trial found no option in OBS_RP_006 for the owners' guarantees and security for the party's debt; version 4.1.0 added it, with pay and advances to insiders, and set the topic to follow the repayment scope (CHANGES.md, version 4.1.0). Version 5.0.0 gave the topic its statement type and basis, made OBS_RP_PEAK_001 and OBS_RP_PERIMETER_001 risk signals opening the new tests OBS_RP_PEAK_002 and OBS_RP_PERIMETER_002, said what not knowing means for each test, and said for OBS_RP_003 and OBS_RP_005 what set a favourable answer must cover and what the reason names (CHANGES.md, version 5.0.0).

**Open points.**

- Proposal: OBS_RP_004 and OBS_RP_EXPOSURE_001 do not by themselves give the topic an adverse finding. Not built: neither has a test of its own to open (see above). Built for OBS_RP_PEAK_001 and OBS_RP_PERIMETER_001.
- Proposal: in OBS_RP_DEMAND_001, only a related party that could not pay goes against the condition. Not built: a check has one type, and a loan with nothing in writing is hard to call, so credit practice treats it as capital given away.
- Complete disclosure (OBS_RP_005) may need a topic of its own, as in the paper's Example C. Not built: a new topic is decided for the whole framework.
- To confirm: OBS_RP_PEAK_002, the peak balance against a tenth of tangible equity, as a new test.
- To confirm: OBS_RP_PERIMETER_002, an independent valuation made at the time, or an unrelated offer, as the evidence of a fair price for a transfer, and a transfer without either as a no.
- To confirm: OBS_RP_PEAK_001 and OBS_RP_PERIMETER_001 as risk signals.
- To confirm: OBS_RP_004, OBS_RP_EXPOSURE_001 and OBS_RP_005 as tests rather than risk signals.
- To confirm: a no to OBS_RP_003 also covers terms that favour the party, which take no value out.
- To confirm: a tenth of tangible equity (OBS_RP_EXPOSURE_001, OBS_RP_PEAK_002) and 1.5 times the year-end balance (OBS_RP_PEAK_001) as guides.
- To confirm: a written loan with a repayment date (`term_loan` in OBS_RP_DEMAND_001) does not go against the condition, whether or not the related party could repay it when due, although the question asks whether it could pay.

**Sources.** Methodology paper, sections 4 to 6, Example C and Annex A.1. FRAMEWORK.md, section 5. CHANGES.md, versions 3.0.1, 4.1.0 and 5.0.0.
