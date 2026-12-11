---
title: Management
about: CAS_SUCCESSION_001
---

# Management

<!-- build:begin description -->
Managers decide how a business comes through a bad year. The topic asks whether they have taken a business of this kind and size through a downturn, whether the chief executive or head of finance has recently changed, and whether any has led a business into default. It also asks whether the business could do without any one person, through a second line of managers, a succession plan or insurance.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Assumption:** The people who run the party have run a business like this before, and it would survive the loss of any one of them.
- **Assessment area:** People and governance. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, observed.
- **Matters more when:**
  - OBS_LIFECYCLE_001 is `greenfield`. A new business has no record of its own: the only record is that of its managers.
  - OBS_LIFECYCLE_001 is `distressed`. A turnaround asks more of management than the years that led to it.
- **Looked at again when a new source arrives:**
  - Organizational chart. A new chart can show that a key person has left or that a function has changed hands.
  - Registry extract. A new extract can show a change of directors.
- **Leads to:**
  - [The accounts](CAS_ACCOUNTS_001.md), when OBS_MGMT_002 is `unplanned_departure`. An unplanned change at the top often comes before bad news in the accounts.
  - [The accounts](CAS_ACCOUNTS_001.md), when OBS_MGMT_002 is `dismissal_or_dispute`. A dismissal or a dispute at the top often comes before bad news in the accounts.
  - [Insurance](CAS_COVERAGE_001.md), when OBS_SUCC_003 is yes. Whether the policy is in force and the insurer would pay is tested there.
- **Checks:** 4 tests, 3 mitigation checks. Conditional: 3 of 7.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_MGMT_001 | test | yes/no |  | Has the present management run this business, or one of the same kind and at least the same size, through a ... |
| OBS_MGMT_002 | test | choice |  | Has the chief executive or the head of finance changed in the last two years, and if so, how? |
| OBS_MGMT_003 | test | yes/no |  | In the last ten years, has the chief executive, the head of finance or the controlling owner led a business ... |
| OBS_SUCC_001 | test | yes/no |  | Does the business depend on one or two people for something nobody else at the party could take over within ... |
| OBS_SUCC_004 | mitigation check | yes/no | OBS_SUCC_001 goes against its assumption | Is there a second line of managers who already run finance, operations and sales day to day, without the key ... |
| OBS_SUCC_002 | mitigation check | yes/no | OBS_SUCC_001 goes against its assumption | Is there a written succession plan, approved by the board or the owners, that names who would take over from ... |
| OBS_SUCC_003 | mitigation check | yes/no | OBS_SUCC_001 goes against its assumption | Is the life and the ability to work of each key person insured, with the party or the lender as beneficiary? |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** Nothing opens the topic. Four tests are asked of every party. Three look at the record of those in charge: OBS_MGMT_001, a bad year handled in a business of this kind and size, the reason naming whose record it is; OBS_MGMT_002, how the chief executive or head of finance changed in two years, which also leads to CAS_ACCOUNTS_001 on an unplanned change, a dismissal or a dispute; OBS_MGMT_003, an insolvency or default led in ten, with the search to make. OBS_SUCC_001 asks whether one or two people hold something nobody could take over within about six months; its note defines the people to look at. A yes opens three mitigation checks: a second line of managers (OBS_SUCC_004) and a succession plan (OBS_SUCC_002), both remedies after which OBS_SUCC_001 is answered again on a new date, and insurance on key people (OBS_SUCC_003), a transfer that leads to CAS_COVERAGE_001.

**In the paper's terms.** The framework holds a [resilience assumption](../reference/testable-statement.md), observed: its second half is about what the loss of a person relied on would do, and its first half, a record, is not a necessary condition, since a lender may still lend to managers new to such a business. All four tests rest on documents, registers and searches (paper, section 5). OBS_MGMT_001, OBS_MGMT_002, OBS_MGMT_003 and OBS_SUCC_001 are [tests](../reference/test.md). This page once read the last three as [risk signals](../reference/risk-signal.md). They stay tests because no test that a lender can answer would show the exposure harmless to this topic: a new person at the top is judged by OBS_MGMT_001, which is asked of every party anyway; a past default is a finding about those relied on; and how much business would follow one person cannot be modelled with any confidence. OBS_SUCC_004, OBS_SUCC_002 and OBS_SUCC_003 are [mitigation checks](../reference/mitigation-measure.md) (paper, section 4).

**What its tests can and cannot establish.** "Any one of them" is a set: a no to OBS_SUCC_001 needs the executive directors, the chief executive, the head of finance, the controlling owner, anyone named on the main contracts, licences, guarantees or bank mandates, and anyone who alone holds the main know-how looked at, and one such person decides a yes ([test coverage](../reference/test-coverage.md); paper, section 6). OBS_MGMT_002 names two posts and OBS_MGMT_003 three people, so their favourable answers cover only those. A no to OBS_MGMT_003 counts only as far as the search it records could have found a default; a default settled privately may not show. A no_change to OBS_MGMT_002 counts only as far as the registry and the annual reports of the two years show who held the two posts. A yes to OBS_MGMT_003 is believed as an admission (FRAMEWORK.md, section 8). OBS_MGMT_001 asks for a bad year, more than "run a business like this", so a no can give the topic an adverse finding where the managers ran such a business only in good years. A no to OBS_SUCC_001 does not show the debt serviced while someone is found; key-person insurance pays nothing when a person leaves.

**History.** The topic was given its statement type and basis; the four tests said what not knowing means; OBS_MGMT_001, OBS_MGMT_003 and OBS_SUCC_001 said whose record or which people the reason must name; OBS_MGMT_002 said how to find a change nobody mentions; the mitigation checks said what follows once they hold; and OBS_MGMT_002 and OBS_SUCC_003 gained links to CAS_ACCOUNTS_001 and CAS_COVERAGE_001 (CHANGES.md, version 5.0.0).

**Open points.**

- Proposal: split the topic into the managers' record and the loss of one person. Not built: a split needs a new topic, which is decided for the whole framework.
- Proposal: a test of the second half: would cash flow cover debt service for six months without the key person. Not built: what would follow one person (customers, licences, bank lines) is too uncertain to model, and OBS_SUCC_001 already decides that half.
- Proposal: word the first half "through a bad year", so that OBS_MGMT_001 tests it exactly. Not built: it adds a clause to fit a check; the owner can decide.
- To confirm: OBS_MGMT_002, OBS_MGMT_003 and OBS_SUCC_001 as tests rather than risk signals.
- To confirm: the statement type resilience assumption for a record of a bad year already handled, which is observed rather than a stated shock.
- To confirm: OBS_MGMT_002 goes against its assumption on a reason not known, as on an unplanned departure.
- To confirm: the six months of OBS_SUCC_001 and the ten years of OBS_MGMT_003 are guides.
- To confirm: the people a no to OBS_SUCC_001 must look at, as its note now names them.

**Sources.**

- Paper, section 4, and Annex A.1.
- FRAMEWORK.md, section 8.

