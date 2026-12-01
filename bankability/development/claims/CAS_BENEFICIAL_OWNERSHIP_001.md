---
title: Owners and control
about: CAS_BENEFICIAL_OWNERSHIP_001
---

# Owners and control

## What it is

The lender relies on knowing the natural persons who ultimately own and control the party, through every step of the chain above it. A person or a step that the disclosed chain leaves out shows it wrong, and so does a holder the lender cannot see through.

## At a glance

<!-- build:begin glance -->
- **Claim:** The people who ultimately own and control the party are known, up to natural persons, and no one stands behind them unseen.
- **Pillar:** People and governance. **Asked of:** borrower, repayment_source, guarantor, sponsor, shareholder, controller. **Ideally by:** Due diligence.
- **Checks:** 1 question, 5 tests, 1 mitigant. With a condition of their own: 1 of 7.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_BO_006 | question | choice |  | Who holds the party's shares directly? |
| OBS_BO_001 | test | yes/no |  | Has the party given the lender its whole chain of ownership in writing, step by step and with the share held ... |
| OBS_BO_002 | test | yes/no |  | Has every natural person who ultimately owns or controls the party above the lender's threshold been ... |
| OBS_BO_005 | test | yes/no |  | Is any step in the chain between the party and its ultimate owners held through a nominee, a trustee, a ... |
| OBS_BO_004 | test | yes/no |  | Can the party give a business, legal or tax reason for every company and every country in the chain between ... |
| OBS_BO_007 | test | yes/no |  | Does anyone who is not on the shareholder register direct the party's decisions in practice: a relative of ... |
| OBS_BO_008 | mitigant | yes/no | OBS_BO_005 goes against its assumption | Is the person behind each nominee, trust or foundation named, and is the arrangement shown by its own ... |
<!-- build:end -->

## What we know

**How it is tested today.** OBS_BO_006 opens the chain. Four kinds of holder call for a link from the holder: `owns`, or for a trust, a foundation or a nominee `owns` or `controls`. A holder that is not a natural person is then asked OBS_BO_006 and OBS_BO_002 in turn (FRAMEWORK.md, section 7). A holder recorded as a person is not: that kind of subject is asked only six other indicators. The other five checks are asked only of the borrower and the repayment source. A no to OBS_BO_004 leads to [CAS_TAX_STRUCTURE_001](CAS_TAX_STRUCTURE_001.md). A yes to OBS_BO_007 calls for a `controls` link and makes the claim looked at again.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed. At stake is the lender's duty to know whom it lends to. OBS_BO_006 is [discovery](../concepts/discovery.md). OBS_BO_002 and OBS_BO_008 are [claim tests](../concepts/claim-test.md). OBS_BO_008 is no remedy: a nominee whose principal is not named leaves someone behind unseen. OBS_BO_001, OBS_BO_004, OBS_BO_005 and OBS_BO_007 are [risk signals](../concepts/risk-signal.md): the owners can still be known, and a controller that OBS_BO_007 finds is seen once found.

**What its tests can and cannot establish.** OBS_BO_002 speaks of a finite set, the natural persons above the lender's threshold: verifying it needs every step reconciled to a register and every identity checked (paper, Annex A.1, rules 2 and 6). The set that OBS_BO_007 searches has no boundary: a no counts only with what was searched, where and when (paper, section 6; FRAMEWORK.md, section 8).

**History.** Version 4.0.1 dropped a check that repeated a neighbour, and one on owners whose question OBS_BO_002 now asks (CHANGES.md, version 4.0.1).

## Assumptions and open points

- Proposal: treat OBS_BO_001, OBS_BO_004, OBS_BO_005 and OBS_BO_007 as risk signals that do not mark the claim challenged.
- Proposal: mark OBS_BO_008 as a test, not a mitigant. After a yes to OBS_BO_007, OBS_BO_002 asked of the controller is the test.
- Proposal: record each step with its share, date and source, after the Beneficial Ownership Data Standard (paper, Annex B), so that coverage of the chain can be counted.
- To settle: the notes of OBS_BO_006 and OBS_BO_002 speak of a party that is a natural person, a kind never asked this indicator (`ontology/subject-kinds.yaml`).
- To confirm: a quarter as the guide threshold, and extracts no older than about twelve months.

## Sources

- Paper, sections 5 and 6, Annex A.1 (rules 2 and 6), Annex B.
- FRAMEWORK.md, sections 7 and 8. `ontology/subject-kinds.yaml`.
- CHANGES.md, version 4.0.1.

