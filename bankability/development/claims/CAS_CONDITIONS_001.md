---
title: Conditions and follow-up
about: CAS_CONDITIONS_001
---

# Conditions and follow-up

## What it is

The lender relies on every point left open at approval being tied to a condition, a covenant or a dated action, and on each being met before the money moves or by its date. An open point tied to nothing, a drawing made while a condition was neither met nor let go in writing, or an action past its date and not done would show this wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** Everything left open at approval is written down as a condition, a covenant or an agreed action, and each is met when it falls due, before the money moves or by its date after.
- **Pillar:** The facility. **Asked of:** facility. **Ideally by:** Disbursement.
- **Applies only when:** OBS_TS_011 is answered.
- **Checks:** 8 tests, 1 mitigant. With a condition of their own: 1 of 9.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_COND_001 | test | yes/no |  | Does every claim that is challenged or not tested at approval have against it a condition precedent, a ... |
| OBS_COND_002 | test | yes/no |  | Are the conditions precedent listed in the term sheet or the facility agreement, each worded so that a named ... |
| OBS_COND_003 | test | yes/no |  | Since approval, has anything that the decision rested on changed: the latest figures of the parties that ... |
| OBS_COND_004 | test | yes/no |  | Before each disbursement so far, was every condition for it met, or waived or deferred in writing, with the ... |
| OBS_COND_005 | test | yes/no |  | Has any condition precedent been waived, or deferred to a date after disbursement? |
| OBS_COND_006 | test | yes/no |  | Do payment records show that the money drawn so far was spent on the purposes named in the facility agreement? |
| OBS_COND_007 | test | yes/no |  | Have all accounts, compliance certificates and other reports that fell due under the facility agreement in ... |
| OBS_COND_008 | test | yes/no |  | Is every agreed action whose date has passed (a condition deferred to after disbursement, an action plan ... |
| OBS_COND_009 | mitigant | yes/no | OBS_COND_003 or OBS_COND_005 goes against its assumption | Was the waiver, the deferral or the change approved at the level that the lender's rules require for it, and ... |
<!-- build:end -->

## What we know

**How it is tested today.** The indicator is asked of the facility once OBS_TS_011 has an answer. OBS_COND_001 and OBS_COND_002 are due at approval, OBS_COND_006, OBS_COND_007 and OBS_COND_008 in monitoring, the rest by disbursement. A yes to OBS_COND_003, a change since approval, or to OBS_COND_005, a waiver or deferral, opens the mitigant OBS_COND_009.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed. At stake is the lender's objective that the loan runs on the terms it approved. OBS_COND_001, OBS_COND_004, OBS_COND_006, OBS_COND_007 and OBS_COND_008 are [claim tests](../concepts/claim-test.md). OBS_COND_002 is a [risk signal](../concepts/risk-signal.md): a vague condition is still written down. So is OBS_COND_005, since OBS_COND_004 accepts a waiver in writing. OBS_COND_003 is a [reassessment](../concepts/reassessment.md). Today a yes to OBS_COND_003 or OBS_COND_005 marks the claim challenged. OBS_COND_009 is a [mitigant](../concepts/mitigant.md) test.

**What its tests can and cannot establish.** OBS_COND_001 is only as complete as the tool's list of claims: a risk that no indicator covers is outside it. OBS_COND_004 and OBS_COND_008 speak only of what fell due so far. A no to OBS_COND_003 counts only as far as the review looked, which its note asks to record (paper, section 6, "What a test can establish").

**History.** The checks on terms, covenants and conditions were made to wait for an agreed term sheet (CHANGES.md, version 4.2.0), and then for OBS_TS_011, because "no terms yet" had made them fall away (CHANGES.md, version 4.2.1).

## Assumptions and open points

- Proposal: count a finding accepted with its reason as a yes to OBS_COND_001, since the paper lets a decision accept a finding ([assessment and decision](../concepts/assessment-and-decision.md); paper, section 6).
- Proposal: let a change under OBS_COND_003 mark the claims it touches for review, rather than challenge this one (paper, Annex A.4).
- The tool counts every test, due or not, so the three tests due by monitoring keep the claim at "stands so far" until after disbursement. A check not yet due is not a gap (FRAMEWORK.md, section 9).
- To confirm: the level of approval OBS_COND_009 asks for is set by each lender's own rules.

## Sources

- Paper, section 6 ("What a test can establish", decision status), Annex A.4.
- FRAMEWORK.md, section 9 (stages).
- CHANGES.md, versions 4.2.0 and 4.2.1.
