---
title: Completion support
about: CAS_COMPLETION_SUPPORT_001
---

# Completion support

## What it is

The lender relies on a sponsor or another giver who has promised to pay or to act if the project runs late or over budget, until the project is proved complete. A trigger the giver can argue about, a cap below a plausible overrun, a release on the word of the supported party, or a promise the lender cannot enforce shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The giver of the support is bound to pay or to act until the project is proved complete, for an amount that covers a plausible overrun.
- **Pillar:** Links. **Asked of:** completion_support. **Ideally by:** Due diligence.
- **Checks:** 5 tests. With a condition of their own: 0 of 5.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_COMPSUPPORT_002 | test | choice |  | Which events oblige the giver of the support to pay or to act? |
| OBS_COMPSUPPORT_006 | test | yes/no |  | Is the support unlimited in amount, or capped at no less than the cost overrun in the independent engineer's ... |
| OBS_COMPSUPPORT_003 | test | choice |  | Which events end the support? |
| OBS_COMPSUPPORT_004 | test | choice |  | What proof does the undertaking require before the support is released? |
| OBS_COMPSUPPORT_005 | test | yes/no |  | Could the lender itself enforce the undertaking against its giver (it is signed, the lender is a party to it ... |
<!-- build:end -->

## What we know

**How it is tested today.** The claim is asked of each `completion_support` link. A yes to OBS_ECON_008 in CAS_ENERGY_CONSTRUCTION_001 calls for such a link, and a yes to OBS_GROUP_002 calls for it or for a guarantee or support link. All five checks are tests, with no condition and no mitigant. "Unclear" goes against the claim for the triggers (OBS_COMPSUPPORT_002) and for the end (OBS_COMPSUPPORT_003). A release that needs neither an independent engineer's certificate nor the lender's approval goes against it in OBS_COMPSUPPORT_004. OBS_COMPSUPPORT_006 sets the cap against the engineer's downside case. A yes to OBS_COMPSUPPORT_005 leads to CAS_GUARANTOR_CAPACITY_001.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed for the terms and modelled for the overrun. The lender's repayment before completion is at stake. OBS_COMPSUPPORT_005 and OBS_COMPSUPPORT_006 are [claim tests](../concepts/claim-test.md), and OBS_COMPSUPPORT_004 is one if "proved complete" means proved to someone other than the supported party. OBS_COMPSUPPORT_002 and OBS_COMPSUPPORT_003 are [discovery](../concepts/discovery.md) with a [risk signal](../concepts/risk-signal.md): an unclear trigger or end leaves the giver bound, but open to argument. Today both mark the claim challenged.

**What its tests can and cannot establish.** None asks whether the giver can pay: CAS_GUARANTOR_CAPACITY_001 does. OBS_COMPSUPPORT_006 holds against one engineer's downside case, or the budget's contingency where there is none, a severity the paper leaves to the institution (paper, Annex A.1 rule 3). A choice of many hides whether the proofs in OBS_COMPSUPPORT_004 are all required or alternatives. A no to OBS_COMPSUPPORT_005 hides which of its three conditions failed.

**History.** A check of version 3 was dropped in version 4.0.1, because the kind of link says what it asked. Since 4.1.0 the link gives its role, and is asked these checks, only where it points at a facility or a project (CHANGES.md, versions 4.0.1 and 4.1.0).

## Assumptions and open points

- Proposal: let OBS_COMPSUPPORT_003 go against the claim on release at the start of commercial operation, which its own note says is too early.
- Proposal: record alternative proofs in OBS_COMPSUPPORT_004 as the weakest of them.
- Several sponsors that each support a share: the cap of one link is set against the whole overrun. To confirm how this is answered.
- To confirm: the engineer's downside case as the measure of a plausible overrun.

## Sources

- Paper, sections 5 and 6, and Annex A.1.
- CHANGES.md, versions 4.0.1 and 4.1.0.
