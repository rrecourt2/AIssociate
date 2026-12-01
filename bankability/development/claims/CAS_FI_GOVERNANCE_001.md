---
title: Bank: supervision and governance
about: CAS_FI_GOVERNANCE_001
---

# Bank: supervision and governance

## What it is

Where the party is a bank or another lending institution, the lender relies on two things: its supervisor has no unresolved concern about it, and its risk control can stop a loan that the people who make its loans, or its owners, want. A special measure from the supervisor shows it wrong, and so does one person who can push a loan through against the credit process.

## At a glance

<!-- build:begin glance -->
- **Claim:** The supervisor has no open concern about the institution, and its own risk control is independent of the people who make the loans and of those who own it.
- **Pillar:** People and governance. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Applies only when:** OBS_SECTOR_001 is `financial_institution`.
- **Checks:** 5 tests, 1 mitigant. With a condition of their own: 1 of 6.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_FIG_001 | test | choice |  | What is the institution's standing with its prudential supervisor today? |
| OBS_FIG_002 | test | yes/no |  | In the last three years, has the supervisor (or, where there is none, the licensing authority) fined the ... |
| OBS_FIG_003 | test | yes/no |  | Do the institution's loans and guarantees to its shareholders, directors and managers, and to parties ... |
| OBS_FIG_004 | test | yes/no |  | Does a risk committee of the board meet at least once a quarter and keep minutes, and does the head of risk ... |
| OBS_FIG_006 | test | yes/no |  | Can a shareholder, a director or the chief executive approve a loan alone, or overturn a refusal by the ... |
| OBS_FIG_MIT_001 | mitigant | yes/no | OBS_FIG_001 or OBS_FIG_002 goes against its assumption | Has the supervisor confirmed in writing that the measure is lifted or the finding closed, or that the ... |
<!-- build:end -->

## What we know

**How it is tested today.** It [applies](../concepts/applicability.md) once OBS_SECTOR_001 is `financial_institution`. Three of the five options of OBS_FIG_001 go against the claim. An adverse answer to it or to OBS_FIG_002 opens OBS_FIG_MIT_001, which needs the supervisor's own confirmation. `not_supervised` is not flagged and leads to [CAS_REGULATORY_001](CAS_REGULATORY_001.md). OBS_FIG_004 (a risk committee, the head of risk's line) and OBS_FIG_006 (one person who can approve alone) ask about the second half. A yes to OBS_FIG_003, insider lending above the regulator's limit, leads to [CAS_RELATED_PARTY_001](CAS_RELATED_PARTY_001.md). These three have no mitigant.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed. The lender's repayment by the institution is at stake. Its [discovery](../concepts/discovery.md) is OBS_SECTOR_001. OBS_FIG_001 and OBS_FIG_006 are [claim tests](../concepts/claim-test.md). OBS_FIG_002 is a [risk signal](../concepts/risk-signal.md): a finding closed within the three years leaves "no open concern" true. So is OBS_FIG_003: it shows where owners may weigh on lending, not that risk control was overridden. So is OBS_FIG_004 as worded: of its conditions, only a head of risk who reports through the people who make the loans contradicts the claim. Today an adverse answer to any of them marks the claim challenged. OBS_FIG_MIT_001 is a [mitigant](../concepts/mitigant.md) test, a remedy.

**What its tests can and cannot establish.** A measure may be unpublished, and the institution not free to say so: a search that found nothing counts only within its scope (paper, Annex A.3). Without a supervisor the first half holds by default. OBS_FIG_006 is tested against practice: full coverage needs every loan of the period approved against the risk function.

**History.** By version 4.0.1 one check of the series was dropped: OBS_ACC_001 and OBS_ACC_003 in [CAS_ACCOUNTS_001](CAS_ACCOUNTS_001.md) ask it in a better place (CHANGES.md, version 4.0.1).

## Assumptions and open points

- Proposal: let OBS_FIG_002 open OBS_FIG_MIT_001 without marking the claim challenged, and challenge only when it fails.
- Proposal: a mitigant for OBS_FIG_003, insider lending brought within the limit and retested at a new date (paper, Annex A.1, rule 7).
- Proposal: split OBS_FIG_004, so that the line of the head of risk is a test and the committee's meetings a risk signal.
- To confirm: whether [CAS_REGULATORY_001](CAS_REGULATORY_001.md) is enough without a supervisor, the guide of a tenth of capital, and the three-year window of OBS_FIG_002.

## Sources

- Paper, sections 5 and 6, Annex A.1 (rule 7), Annex A.3.
- CHANGES.md, version 4.0.1.

