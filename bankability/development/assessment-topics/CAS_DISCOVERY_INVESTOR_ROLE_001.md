---
title: The request
about: CAS_DISCOVERY_INVESTOR_ROLE_001
---

# The request

<!-- build:begin description -->
A financing request has an amount, a currency, a tenor and a purpose. The first questions are whether it fits the lender's limits, whether the money pays for a named project or asset, how its use is itemised, and where the loan ranks beside existing financing. It also covers what the owners pay in cash, whether money goes to shareholders or existing lenders, and whether the plan is fully funded.
<!-- build:end -->

## What the terms of the request decide

Most of the investigation is read against the amount, currency, tenor and purpose. The currency decides whether the business will owe money in a currency it does not earn. The tenor decides for how many years the business has to keep performing, and whether the loan can be repaid from what the asset earns or will need a refinancing. The rank, whether the loan is senior and secured, unsecured, subordinated or a form of equity, decides who is paid before the lender when there is not enough for everyone. Where the business already has loans, bonds, leases or shareholder loans, its whole financing has to be listed, each item with its provider, amount, security and final maturity, before anyone can say what stands ahead of the new loan or falls due before it.

A plainer question comes first: whether the institution can provide what is asked at all. Its limits for the country, the sector and the client, and the products it offers, can rule out a request before much work has been spent on it.

## Where the money goes

A purpose such as "expansion", "working capital" or "general corporate purposes" says little. A list of uses, item by item with an amount for each, can later be set against invoices, contracts and payments. It also shows whether the money pays for an asset that can be named, such as a plant or a production line, which is then examined in its own right.

Part of the money may go to people who are already in the business: an existing lender that is repaid, a shareholder loan that is settled, a dividend, or shares bought from an owner. A refinancing is often sound. The point is to know who leaves and why now: a bank that has granted waivers or a rescheduling may be leaving because it knows something, and an owner who takes money out reduces what stays in the business.

The plan also has to be fully funded. Sources and uses often balance on paper while some of the sources are still intentions: equity the sponsor means to put in, or a loan that is still in another lender's approval process. Committed means signed or paid in. The cost has to include an allowance for overruns and the working capital needed until the plan pays for itself. Both are often missing from a first summary. A plan that runs out of money half way leaves a partly built asset that earns nothing.

Where the money pays for a capital programme or a new business, the owners' own cash matters. Equity paid in cash, before the loan or alongside it, is the first money lost if the plan fails, and it keeps the owners' interest close to the lender's. A contribution in kind, a revaluation of land, or equity that the owners have themselves borrowed carries less of that weight. Lenders often look for about a third of the cost in cash.

In the Cedar Foods example, the request is a senior loan of EUR 12 million over seven years for a second UHT line. The line costs EUR 14 million, and Cedar is to pay the remaining EUR 2 million from its own cash. Three things are still open. The supplier has not been chosen, so there is no list of uses beyond the one figure. Nothing yet says whether the cost includes an allowance for overruns or working capital for the start-up. And Cedar's own share is about a seventh of the cost, well below a third. Its accounts show KES 1,300 million of borrowings from Kenyan banks, so the new loan would stand beside existing lenders whose rank and security have to be known.

## How the framework examines it

The condition has to hold in full, so this topic has no sequence of signal and downside test. Five of its eleven checks are tests, and any one of them can contradict the condition on its own: whether the request is within the lender's limits, whether the use is itemised, whether money goes to shareholders, related parties or existing lenders, whether committed sources fund the whole plan and, only for a capital programme or a new business, whether the owners pay about a third in cash. Five questions record the request, what it pays for, its rank and the existing financing. The mitigation check is asked after a payout to those already in the business. The limits test rests on the institution's own policy.

<!-- build:begin glance -->
- **Condition:** The lender can provide what is asked for, the money goes to a use that can be checked and not to someone who is already in the business, and with the other sources it pays for the whole plan.
- **Assessment area:** The opportunity. **Asked of:** deal. **Ideally by:** Screening.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_LIFECYCLE_001 is `distressed`. In a business in distress, new money is often wanted to pay out those who are already in it.
  - OBS_LIFECYCLE_001 is `greenfield`. A new business that runs out of money before it is finished earns nothing to repay with.
- **Looked at again when a new source arrives:**
  - Term sheet. A new term sheet can change the amount, the rank or the purpose.
  - Investment plan. A new plan of sources and uses can change where the money goes and whether the plan is funded.
- **Leads to:**
  - [Feasibility](CAS_FEASIBILITY_001.md), when OBS_REQUEST_003 is yes. What the loan pays for is described there, and examined for whether it can be built or bought and run as planned.
  - [Other lenders](CAS_OTHER_LENDERS_001.md), when OBS_INVESTOR_ROLE_002 or OBS_USE_002 is yes. Each lender that is already there can rank ahead, hold security or call its loan first. A lender that is repaid may know the business better than the lender that replaces it.
  - [Existing debt](CAS_DEBT_001.md), when OBS_INVESTOR_ROLE_002 is yes. What is already owed, and how it has been paid, is examined there.
  - [Related parties](CAS_RELATED_PARTY_001.md), when OBS_USE_002 is yes. Money that goes to owners or related parties leaves the business the loan is repaid from.
  - [Completion support](CAS_COMPLETION_SUPPORT_001.md), when OBS_USE_003 is no. A gap in the funding has to be closed by someone who is bound to close it.
  - [Conditions and follow-up](CAS_CONDITIONS_001.md), when OBS_USE_003 is no. Funding that is not yet committed is usually made a condition of the first drawdown.
  - [Source of the owners' funds](CAS_SOURCE_OF_FUNDS_001.md), when OBS_USE_004 is given. Where the owners' money comes from, and whether it is theirs, is examined there.
- **Checks:** 5 questions, 5 tests, 1 mitigation check. Conditional: 3 of 11.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_REQUEST_001 | question | text |  | What is the lender asked for: how much, in which currency, for how long and for what purpose? |
| OBS_REQUEST_003 | question | yes/no |  | Does the money pay for a project or an asset that can be named: something that is built, bought or expanded, ... |
| OBS_INVESTOR_ROLE_001 | question | choice |  | Where would the lender rank against the others who have put money into the business? |
| OBS_INVESTOR_ROLE_002 | question | yes/no |  | Does the business already have other financing in place (loans from banks or other lenders, bonds, leases, ... |
| OBS_INVESTOR_ROLE_003 | question | text | OBS_INVESTOR_ROLE_002 is yes | What does the financing of the business consist of: for each loan or other financing the provider, the ... |
| OBS_REQUEST_002 | test | yes/no |  | Are the amount, the currency, the tenor and the rank that are asked for all within what the lender's own ... |
| OBS_USE_001 | test | yes/no |  | Is the use of the money set out item by item, each with an amount, so that every item can later be checked ... |
| OBS_USE_002 | test | yes/no |  | Does any part of the money go to shareholders, related parties or existing lenders (to repay a loan, buy ... |
| OBS_USE_003 | test | yes/no |  | Do the committed sources of money (this loan, other loans and the owners' own money) cover the whole cost of ... |
| OBS_USE_004 | test | yes/no | OBS_CAPEX_PLAN_001 is yes; or OBS_LIFECYCLE_001 is `greenfield` | Is at least about a third of the cost of the plan paid in cash by the owners or from the business's own ... |
| OBS_USE_MIT_001 | mitigation check | yes/no | OBS_USE_002 goes against its assumption | Is everything that is paid out owed to a lender that is neither a shareholder nor a related party, on a loan ... |
<!-- build:end -->

What the loan pays for is examined under [Feasibility](CAS_FEASIBILITY_001.md). Lenders that are already there, and those that are repaid, are examined under [Other lenders](CAS_OTHER_LENDERS_001.md), and money paid to owners or companies close to them under [Related parties](CAS_RELATED_PARTY_001.md). A gap in the funding has to be closed by someone bound to close it, which [Completion support](CAS_COMPLETION_SUPPORT_001.md) examines. Where the owners' cash comes from is asked under [Source of the owners' funds](CAS_SOURCE_OF_FUNDS_001.md).

## Limits and open questions

- **A list is not a use.** An itemised list shows where the money is meant to go, not that it will go there. That money goes to no one already in the business holds only where each use has been set against the existing debt, the owners and the related parties named in the accounts.
- **The cost is taken as given.** The funding test sets committed sources against the cost, the allowance for overruns and the working capital as the plan or the model gives them. It does not test the estimate.
- **An ordinary refinancing counts against the condition.** This is by design, so that the lender asks who is repaid and why. Whether the condition should instead be worded around a payout to an owner or to a lender in difficulty is undecided.
- **The owners' share and the twelve months are indicative.** About a third in cash, and twelve months of payment as agreed before a lender is repaid, are thresholds that an institution can replace with its own. Whether the owners' share belongs to this topic at all is undecided, since the condition does not name it.
- **Policy beside facts.** Whether the request is within the institution's limits is a matter of its own policy, tested here beside facts about the deal. Whether the two should be separated is undecided.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** OBS_REQUEST_001 opens the topic and puts the facility into the structure. OBS_REQUEST_003 links it by a `finances` relationship to what it pays for, and only that project is asked the checks on a project. A yes to OBS_INVESTOR_ROLE_002 calls for the other lenders and opens OBS_INVESTOR_ROLE_003. The condition joins four parts, and OBS_REQUEST_002 brings the lender's policy into a condition about the deal (paper, section 5). OBS_USE_003 does not model the cost, the allowance for overruns or the working capital need. OBS_USE_004 stays a [test](../reference/test.md) although the condition does not name the owners' share: no test in the topic is opened by it that could show a thin cash share leaves the plan sound, so it cannot be a [risk signal](../reference/risk-signal.md). An earlier reading of this page took it for one. OBS_USE_004 records the owners' cash share beside its answer, and a yes to OBS_USE_002 records who is paid, how much and why now. OBS_USE_MIT_001 is a [mitigation check](../reference/mitigation-measure.md) of none of the paper's three kinds (paper, section 4): it does not remedy, buffer or transfer, but narrows what the payout means. Where it holds, the answer to OBS_USE_002 stands.

**History.** OBS_USE_004 is new in version 4.0.1 and OBS_REQUEST_003 in version 4.1.0. OBS_USE_003 was made to wait for OBS_USE_001, and the wait was taken back because a vague use then lost the funding test (versions 4.2.0 and 4.2.1). Version 5.0.0 gave the topic its statement type and basis, gave OBS_REQUEST_002, OBS_USE_001, OBS_USE_002 and OBS_USE_004 what not knowing means, named the search behind a no to OBS_USE_002, asked OBS_USE_004 to record the owners' share, and said in OBS_USE_MIT_001 what follows once it holds. All in `bankability/CHANGES.md`.

**Open points.**

- An ordinary refinancing goes against OBS_USE_002 by design, so that the mitigation check is asked (CHANGES.md, version 4.0.1). Proposal: word the condition around a payout to an insider or a lender in difficulty, making OBS_USE_002 a risk signal and OBS_USE_MIT_001 the test. Not built: it rewords the condition so that an answer which contradicts it no longer does, which is for the owner to decide.
- Proposal: make OBS_USE_004 a question, or name the owners' share in the condition. Not built: a question would hide a thin owners' share, and naming it would add a clause to fit a check. Whether the owners' share belongs to this topic is for the owner.
- The condition joins four parts, and OBS_REQUEST_002 is a policy requirement inside a condition about the deal. The paper keeps policy apart from the test result (paper, section 5). Whether to split the topic is decided for the whole framework.
- OBS_USE_MIT_001 is of none of the paper's three kinds of mitigation check. Whether it should stay a mitigation check is for the owner.
- To confirm: someone who does credit work should confirm the guides in OBS_USE_004 (about a third) and OBS_USE_MIT_001 (twelve months), that the search named in the note of OBS_USE_002 is one a lender can do by screening, and that OBS_USE_004 should stay a test, though a thin owners' share does not contradict the condition as worded.

**Sources.** Methodology paper, sections 4 and 5, section 6 ("What a test can establish") and Annex A.1. `bankability/CHANGES.md`, versions 4.0.1, 4.1.0, 4.2.0, 4.2.1 and 5.0.0.
