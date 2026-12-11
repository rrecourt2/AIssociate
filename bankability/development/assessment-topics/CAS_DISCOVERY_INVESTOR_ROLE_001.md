---
title: The request
about: CAS_DISCOVERY_INVESTOR_ROLE_001
---

# The request

<!-- build:begin description -->
A financing request has an amount, a currency, a tenor and a purpose. The first questions are whether it fits the lender's limits, whether the money pays for a named project or asset, how its use is itemised, and where the loan ranks beside existing financing. It also covers what the owners pay in cash, whether money goes to shareholders or existing lenders, and whether the plan is fully funded.
<!-- build:end -->

## How the framework examines it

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

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** OBS_REQUEST_001 opens the topic and puts the facility into the structure. OBS_REQUEST_003 links it to what it pays for, OBS_INVESTOR_ROLE_001 records its rank, and a yes to OBS_INVESTOR_ROLE_002 calls for the other lenders and opens OBS_INVESTOR_ROLE_003. Four tests carry no condition: OBS_REQUEST_002, OBS_USE_001, OBS_USE_002 and OBS_USE_003. OBS_USE_004 is asked only where OBS_CAPEX_PLAN_001 is yes or OBS_LIFECYCLE_001 is `greenfield`. A yes to OBS_USE_002 opens the one mitigation check, OBS_USE_MIT_001.

**In the paper's terms.** The framework holds the statement as a [necessary condition](../reference/testable-statement.md), observed: the tests read documents, the accounts and the lender's own limits. OBS_USE_003 takes the cost of the plan, the allowance for overruns and the working capital need as the plan or the model gives them, and does not model them. It joins four conditions. The objective at stake is the lender's repayment, and in OBS_REQUEST_002 the lender's own policy. The five questions are [discovery](../reference/discovery.md). OBS_REQUEST_002, OBS_USE_001, OBS_USE_002 and OBS_USE_003 are [tests](../reference/test.md): a wrong answer makes the statement false as worded. OBS_USE_004 stays a test, though the statement does not name the owners' share: no test in the topic is opened by it and could show that a thin cash share leaves the plan sound, so it cannot be a [risk signal](../reference/risk-signal.md), and a thin share stays a finding against the statement. OBS_USE_MIT_001 is a [mitigation check](../reference/mitigation-measure.md) of none of the paper's three kinds (paper, section 4): it does not remedy, buffer or transfer, it narrows what the payout means, and its note says so.

**What its tests can and cannot establish.** A yes to OBS_USE_003 sets committed sources against the cost of the plan as given. It does not test the cost estimate or the allowance for overruns. A yes to OBS_USE_001 shows a list, not that the money will follow it. A no to OBS_USE_002 counts only where each use was set against the existing debt, the owners and the related parties named in the accounts, as its note says. A yes to OBS_USE_002 hides who is paid and how much, which its note asks to record. OBS_USE_004 records the owners' cash share beside its yes or no.

**History.** OBS_USE_004 is new in version 4.0.1 and OBS_REQUEST_003 in version 4.1.0 (CHANGES.md). OBS_USE_003 was made to wait for OBS_USE_001, and the wait was taken back because a vague use then lost the funding test (CHANGES.md, versions 4.2.0 and 4.2.1). The rebuild gave the topic its statement type and basis, gave OBS_REQUEST_002, OBS_USE_001, OBS_USE_002 and OBS_USE_004 what not knowing means, named the search behind a no to OBS_USE_002, asked OBS_USE_004 to record the owners' share, and said in OBS_USE_MIT_001 what follows once it holds (CHANGES.md, version 5.0.0).

**Open points.**

- An ordinary refinancing goes against OBS_USE_002 by design, so that the mitigation check is asked (CHANGES.md, version 4.0.1). Proposal: word the statement around a payout to an insider or a lender in difficulty, making OBS_USE_002 a risk signal and OBS_USE_MIT_001 the test. Not built: it rewords the statement so that an answer which contradicts it no longer does, which is for the owner to decide.
- Proposal: make OBS_USE_004 a question, or name the owners' share in the statement. Not built: a question would hide a thin owners' share, and naming it would add a clause to fit a check. Whether the owners' share belongs to this topic is for the owner.
- The statement joins four conditions, and OBS_REQUEST_002 is a policy requirement inside a statement about the deal. The paper keeps policy apart from the test result (paper, section 5). Whether to split the topic is decided for the whole framework.
- OBS_USE_MIT_001 is of none of the paper's three kinds of mitigation check. Whether it should stay a mitigation check is for the owner.

**To confirm.** Someone who does credit work should confirm the guides in OBS_USE_004 (about a third) and OBS_USE_MIT_001 (twelve months), that the search named in the note of OBS_USE_002 is one a lender can do by screening, and that OBS_USE_004 should stay a test, which this page read as a risk signal, though a thin owners' share does not contradict the statement as worded.

**Sources.**

- Paper, sections 4 and 5, section 6 ("What a test can establish"), Annex A.1.
- CHANGES.md, versions 4.0.1, 4.1.0, 4.2.0, 4.2.1 and 5.0.0.
