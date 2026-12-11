---
title: Source of the owners' funds
about: CAS_SOURCE_OF_FUNDS_001
---

# Source of the owners' funds

<!-- build:begin description -->
When owners put equity or a shareholder loan into a business, the money should be their own and come from a lawful source. That calls for a named source, records showing that they could have earned or saved the amount, and bank statements that trace the money to the business by a direct route. The topic also asks whether the money was borrowed or can be claimed back.
<!-- build:end -->

## How the framework examines it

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

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** OBS_SOF_006 asks whether the party puts money or assets in. A yes opens OBS_SOF_001, the source named in writing, and OBS_SOF_003, money that arrives by a roundabout way. A yes to OBS_SOF_001 opens OBS_SOF_002, the amount against the party's wealth, OBS_SOF_004, documents from others that trace it, and OBS_SOF_008, a search showing the named source to be unlawful. A no to OBS_SOF_002 opens OBS_SOF_007, the amount the source does not explain. A yes to OBS_SOF_003 opens OBS_SOF_009, the route traced at each step from the party's own account to the business. OBS_SOF_005, a borrowed stake or a right to have it repaid, is asked of every owner. A yes calls for a `lends_to` relationship to the owner and leads to [CAS_GROUP_LINK_001](CAS_GROUP_LINK_001.md). OBS_PEP_001, OBS_OWN_008 and OBS_USE_004 point here. A bank statement from the time of payment reopens the topic (`review_when`). There is no mitigation check.

**In the paper's terms.** A [necessary condition](../reference/testable-statement.md), observed (paper, section 5): the lender relies on knowing where the money in the deal comes from, and on equity that is not someone else's debt (note of OBS_SOF_005). OBS_SOF_006 is [discovery](../reference/discovery.md). OBS_SOF_001, OBS_SOF_002, OBS_SOF_004, OBS_SOF_005 and OBS_SOF_008 are [tests](../reference/test.md): a source not named is not known, an amount the source could not produce came partly from elsewhere, documents that show another source or holder contradict it, borrowed money is not the party's own, and a source that is the proceeds of crime is not lawful. OBS_SOF_007 records how much of the money the source does not explain, beside OBS_SOF_002 (paper, Annex A.1, rule 6). OBS_SOF_003 is a [risk signal](../reference/risk-signal.md): cash or a detour can still carry the party's own lawful money, so a yes no longer gives the topic an adverse finding and opens OBS_SOF_009, the test that traces that route. OBS_SOF_008 is a judgment, made by the lender's integrity or compliance specialist (paper, section 5).

**What its tests can and cannot establish.** The statement speaks of all the money put in, and the note of OBS_SOF_006 counts payments over the last two years to prepare the financing. Full [test coverage](../reference/test-coverage.md) traces each payment to its source in a third party's document (paper, section 6); the notes of OBS_SOF_008 and OBS_SOF_009 ask for every named source and every step of the route. OBS_SOF_008 finds an unlawful source only as far as the search reaches: a search that finds nothing establishes no contradiction within its scope, which it records. Documents not given leave OBS_SOF_004 and OBS_SOF_009 unknown, not contradicted; a step the party says it cannot document makes OBS_SOF_009 no. No check values assets put in instead of money.

**History.** A natural person, an entity of its own since version 4.1.0, is asked this topic (CHANGES.md, version 4.1.0). The rebuild gave the topic its statement type and basis, made OBS_SOF_003 a risk signal with its test OBS_SOF_009, added OBS_SOF_008 on a lawful source and OBS_SOF_007 for the amount not explained, and said that documents not given leave OBS_SOF_004 unknown (CHANGES.md, version 5.0.0).

**Open points.**

- OBS_SOF_005 counts a disclosed loan to the owner, served from its other income, against the statement. To confirm.
- Reassessment of OBS_SOF_003 and OBS_SOF_004 once the money is paid in: not built as checks, because the `review_when` trigger on a bank statement already reopens the topic then.
- No check asks how the owner acquired or valued assets it puts in. Not built: valuing a contribution in kind is a question for another topic. To confirm whether one is needed.
- To confirm: OBS_SOF_008, a new test, and whether the lender's screening and the public registers can reach the named source on an ordinary deal.
- To confirm: OBS_SOF_003 as a risk signal, and OBS_SOF_009, the new test it opens, including that an account held by a notary, an escrow agent or the party's own company counts as held for the party.
- To confirm: OBS_SOF_007, a new figure, asked only when OBS_SOF_002 is no.
- To confirm: OBS_SOF_004 read as unknown where the documents have not been given; earlier answers of no may have meant that.

**Sources.**

- Paper, sections 5 and 6, Annex A.1.
- CHANGES.md, versions 4.1.0 and 5.0.0.

