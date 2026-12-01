---
title: The request
about: CAS_DISCOVERY_INVESTOR_ROLE_001
---

# The request

## What it is

The lender relies on a request it is allowed to meet, on uses it can check that pay out nobody already in the business, and on a fully funded plan. A request outside the lender's limits, a purpose with no list of items, a payout to an owner or a lender, or a funding gap shows the claim wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The lender can provide what is asked for, the money goes to a use that can be checked and not to someone who is already in the business, and with the other sources it pays for the whole plan.
- **Pillar:** The opportunity. **Asked of:** deal. **Ideally by:** Screening.
- **Checks:** 5 questions, 5 tests, 1 mitigant. With a condition of their own: 3 of 11.

| Check | Job | Answer | Asked when | Question |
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
| OBS_USE_MIT_001 | mitigant | yes/no | OBS_USE_002 goes against its assumption | Is everything that is paid out owed to a lender that is neither a shareholder nor a related party, on a loan ... |
<!-- build:end -->

## What we know

**How it is tested today.** OBS_REQUEST_001 opens the topic and puts the facility into the structure. OBS_REQUEST_003 links it to what it pays for, OBS_INVESTOR_ROLE_001 records its rank, and a yes to OBS_INVESTOR_ROLE_002 calls for the other lenders and opens OBS_INVESTOR_ROLE_003. Four tests carry no condition: OBS_REQUEST_002, OBS_USE_001, OBS_USE_002 and OBS_USE_003. OBS_USE_004 is asked only where OBS_CAPEX_PLAN_001 is yes or OBS_LIFECYCLE_001 is `greenfield`. A yes to OBS_USE_002 opens the one mitigant, OBS_USE_MIT_001.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed, made of four conditions. The objective at stake is the lender's repayment, and in OBS_REQUEST_002 the lender's own policy. The five questions are [discovery](../concepts/discovery.md). OBS_REQUEST_002, OBS_USE_001, OBS_USE_002 and OBS_USE_003 are [claim tests](../concepts/claim-test.md) as the claim is worded. OBS_USE_004 is a [risk signal](../concepts/risk-signal.md): the claim says nothing of the owners' share. Today its adverse answer marks the claim challenged. OBS_USE_MIT_001 is a [mitigant](../concepts/mitigant.md) test of none of the paper's three kinds: it does not remedy, buffer or transfer, it narrows what the payout means.

**What its tests can and cannot establish.** A yes to OBS_USE_003 sets committed sources against the cost of the plan as given. It does not test the cost estimate or the allowance for overruns. A yes to OBS_USE_001 shows a list, not that the money will follow it. A yes to OBS_USE_002 hides who is paid and how much, which its note asks to record.

**History.** OBS_USE_004 is new in version 4.0.1 and OBS_REQUEST_003 in version 4.1.0 (CHANGES.md). OBS_USE_003 was made to wait for OBS_USE_001, and the wait was taken back because a vague use then lost the funding test (CHANGES.md, versions 4.2.0 and 4.2.1).

## Assumptions and open points

- An ordinary refinancing goes against OBS_USE_002 by design, so that the mitigant is asked (CHANGES.md, version 4.0.1). Proposal: word the claim around a payout to an insider or a lender in difficulty, making OBS_USE_002 a risk signal and OBS_USE_MIT_001 the test.
- Proposal: make OBS_USE_004 a question, or name the owners' share in the claim.
- OBS_REQUEST_002 is a policy requirement inside a claim about the deal. The paper keeps policy apart from the test result (paper, section 5).
- Someone who does credit work should confirm the guides in OBS_USE_004 (about a third) and OBS_USE_MIT_001 (twelve months).

## Sources

- Paper, sections 4 and 5, section 6 ("What a test can establish").
- CHANGES.md, versions 4.0.1, 4.1.0, 4.2.0 and 4.2.1.
