---
title: Builder and operator
about: CAS_BUILDER_OPERATOR_001
---

# Builder and operator

## What it is

The lender relies on the firm that builds or runs the project to have done such work before, to be bound to do it here, and to pay or be replaced if it fails. A firm without a record of comparable work, an operator free to leave before the loan is repaid, or a contract under which a failing firm cannot be removed shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The builder or operator has done this kind of work well before, is bound by contract to do it here, and can be made to pay or be replaced if it fails.
- **Pillar:** Links. **Asked of:** builds, operates. **Ideally by:** Due diligence.
- **Checks:** 6 tests, 2 mitigants. With a condition of their own: 2 of 8.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_BUILDOP_001 | test | yes/no |  | In the last five years, has the builder or operator delivered work of the same technology and of about the ... |
| OBS_BUILDOP_002 | test | yes/no |  | Is the net worth of the builder or operator, in its latest audited accounts, at least three times the most it ... |
| OBS_BUILDOP_003 | test | yes/no |  | Does the builder take on the whole of the works for a fixed price and a fixed completion date, as the one ... |
| OBS_BUILDOP_004 | test | yes/no |  | Does the operator's contract run at least until the final maturity of the loan, with no right for the ... |
| OBS_BUILDOP_005 | test | yes/no |  | If the builder or operator fails to perform, do the contract and a direct agreement with the lender allow it ... |
| OBS_BUILDOP_006 | test | yes/no |  | Is the builder or operator owned or controlled by the sponsor, the borrower or their owners? |
| OBS_BUILDOP_007 | mitigant | yes/no | OBS_BUILDOP_001 or OBS_BUILDOP_002 goes against its assumption | Is the performance of the builder or operator backed by security that can be called without its consent (a ... |
| OBS_BUILDOP_008 | mitigant | yes/no | OBS_BUILDOP_006 goes against its assumption | Are the rights under the contract, and under its bonds and guarantees, assigned to the lender, so that the ... |
<!-- build:end -->

## What we know

**How it is tested today.** The claim is asked of each `builds` and `operates` link (FRAMEWORK.md, section 4). No question opens it: the six tests are open at once, OBS_BUILDOP_003 for a builder only and OBS_BUILDOP_004 for an operator only. A no to OBS_BUILDOP_001 or OBS_BUILDOP_002 opens OBS_BUILDOP_007, on callable security, which leads to CAS_GUARANTOR_CAPACITY_001 for a parent's guarantee. A yes to OBS_BUILDOP_006, a firm in the sponsor's group, calls for the ownership link, leads to CAS_RELATED_PARTY_001 and opens OBS_BUILDOP_008. A test lost on OBS_BUILDOP_003, OBS_BUILDOP_004 or OBS_BUILDOP_005 opens no mitigant.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed. The lender's repayment is at stake, and before completion it rests on the builder. OBS_BUILDOP_001, OBS_BUILDOP_004 and OBS_BUILDOP_005 are [claim tests](../concepts/claim-test.md): each answers one part of the claim. OBS_BUILDOP_002, OBS_BUILDOP_003 and OBS_BUILDOP_006 are [risk signals](../concepts/risk-signal.md): each leaves the claim possibly true. Today each marks the claim challenged. OBS_BUILDOP_007 and OBS_BUILDOP_008 are [mitigant](../concepts/mitigant.md) tests.

**What its tests can and cannot establish.** OBS_BUILDOP_001 speaks of a set: the firm's comparable jobs in five years. One called bond or unfinished job is a no, so a yes needs every such job found. The firm's reference list is its [own word](../concepts/own-word.md) until a client, a lender or an engineer confirms it, and a search that finds nothing counts only within its scope (paper, section 6). OBS_BUILDOP_002 sets net worth against the liability cap, not against the lender's loss. A yes to OBS_BUILDOP_005 does not show that another firm could take over.

**History.** A check of version 3 is asked here, as OBS_BUILDOP_001, since version 4.0.1. In version 4.2.0 the two links were limited to a firm that works for the owner under a contract (CHANGES.md, versions 4.0.1 and 4.2.0).

## Assumptions and open points

- Proposal: treat OBS_BUILDOP_002, OBS_BUILDOP_003 and OBS_BUILDOP_006 as risk signals that open a test.
- Delay damages against debt service are asked only in CAS_ENERGY_CONSTRUCTION_001 (OBS_ECON_004).
- Disbursement against an independent engineer's certificates is not asked (CHANGES.md, version 4.0.1, known gaps).
- To confirm: five years, "about the same size" and three times the liability cap as guides.

## Sources

- Paper, sections 5 and 6.
- FRAMEWORK.md, section 4.
- CHANGES.md, versions 4.0.1 and 4.2.0.
