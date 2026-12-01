---
title: Feasibility
about: CAS_FEASIBILITY_001
---

# Feasibility

## What it is

The lender relies on the project it pays for being built for its estimated cost and run as planned, with a technology that has already worked at that scale. A core technology that has not yet run commercially at this scale shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The project can be built on its site for the estimated cost and run as planned, with technology that already works at this scale.
- **Pillar:** Business. **Asked of:** financed_project. **Ideally by:** Due diligence.
- **Checks:** 1 question, 6 tests, 1 mitigant. With a condition of their own: 2 of 8.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_FEAS_008 | question | text |  | What is the project: what is built or bought, where, for how much, by when, who pays for it, and what does it ... |
| OBS_FEAS_001 | test | yes/no |  | Is there a written feasibility study for the project that covers its design, its site, its cost and its ... |
| OBS_FEAS_002 | test | yes/no |  | Is the project's core technology in commercial operation elsewhere, at about the scale of this project and ... |
| OBS_FEAS_005 | test | yes/no |  | Does the project hold the rights of way and the connections it needs (the way in to the site, and the ... |
| OBS_FEAS_006 | test | yes/no |  | Does the cost estimate rest on signed contracts or binding bids for the larger part of the cost, and carry a ... |
| OBS_FEAS_003 | test | yes/no |  | Has a technical expert who is independent of the sponsor, the builder and the equipment suppliers reviewed ... |
| OBS_FEAS_004 | test | yes/no | OBS_FEAS_001 or OBS_FEAS_003 is yes | Does the feasibility study or the independent expert's review name a technical risk that is still open, with ... |
| OBS_FEAS_007 | mitigant | yes/no | OBS_FEAS_002 goes against its assumption | Does the supplier of the technology warrant the plant's output and availability for at least two years after ... |
<!-- build:end -->

## What we know

**How it is tested today.** OBS_FEAS_008 describes the project and tests nothing. OBS_FEAS_001 asks for a written study and OBS_FEAS_003 for an independent expert who confirms it. A yes to either opens OBS_FEAS_004, on a technical risk left open. Only a no to OBS_FEAS_002, on proven technology, opens a mitigant: the supplier's performance warranty (OBS_FEAS_007). A no to OBS_FEAS_006, on fixed cost, leads to [CAS_ENERGY_CONSTRUCTION_001](CAS_ENERGY_CONSTRUCTION_001.md), and a no to OBS_FEAS_005, on access and connections, to [CAS_LAND_SUPPLY_CHAIN_001](CAS_LAND_SUPPLY_CHAIN_001.md).

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed. The lender's repayment is at stake. OBS_FEAS_008 is [discovery](../concepts/discovery.md). OBS_FEAS_002 is the one [claim test](../concepts/claim-test.md). The other five tests are [risk signals](../concepts/risk-signal.md): a project can still be built for its cost without a study, a review, fixed prices or rights signed today, and with a risk left open. Today each of them marks the claim challenged. OBS_FEAS_007 is a [mitigant](../concepts/mitigant.md) test, a transfer to the supplier.

**What its tests can and cannot establish.** Of the claim's three parts, only the technology has a claim test. Cost and operation are tested through the evidence behind the plan. A study and its review rest on the same design and cost data, so two yeses are not independent confirmations (paper, section 6). No open risk in OBS_FEAS_004 counts only if the study could have found one. OBS_FEAS_005 speaks of a set, every right of way and connection needed, and full coverage needs a list of them. The yes/no of OBS_FEAS_006 hides the share fixed. Its note asks to record only the contingency.

**History.** OBS_FEAS_003 has been asked of every project since version 3.0.1, and before only when technical risks were found (CHANGES.md, version 3.0.1). OBS_FEAS_002 took over the question of a dropped power check (CHANGES.md, version 4.0.1). Since 4.1.0 the indicator is asked of the financed project, and OBS_FEAS_008 is new (CHANGES.md, version 4.1.0).

## Assumptions and open points

- A cost that is not fixed, or a right not signed, opens no mitigant here.
- Proposal: count OBS_FEAS_001 and OBS_FEAS_003 as evidence behind the other tests, not as tests that mark the claim challenged.
- "Run as planned" has no test of its own beyond the technology. Our reading: [CAS_OPERATIONS_001](CAS_OPERATIONS_001.md) is asked of the borrower, not of the project.
- To confirm: two years of operation at several plants as the guide for proven technology (OBS_FEAS_002).

## Sources

- Paper, section 5 (claim types), section 6 ("What a test can establish").
- CHANGES.md, versions 3.0.1, 4.0.1 and 4.1.0.

