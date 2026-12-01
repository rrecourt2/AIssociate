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

**How it is tested today.** The indicator is asked of the facility, and waits until OBS_TS_011 has an answer, that is until terms are on paper. No question opens it. At approval, OBS_COND_001 asks whether each claim that the tool shows as challenged or not tested has a condition, a covenant or an agreed action against it, and OBS_COND_002 whether each condition precedent can be checked against a document or a fact. Around signing and each drawing, OBS_COND_003 asks whether anything the approval rested on has changed, OBS_COND_004 whether every condition was met or let go in writing before money moved, and OBS_COND_005 whether one was waived or deferred. A change under OBS_COND_003 or a waiver under OBS_COND_005 opens the one mitigant, OBS_COND_009. After disbursement OBS_COND_006, OBS_COND_007 and OBS_COND_008 follow the use of the money, the reports and the dated actions.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed. At stake is the lender's own objective that the loan is made and run on the terms it approved. OBS_COND_001, OBS_COND_004, OBS_COND_006, OBS_COND_007 and OBS_COND_008 are [claim tests](../concepts/claim-test.md). OBS_COND_002 is a [risk signal](../concepts/risk-signal.md): a vague condition is still written down. OBS_COND_005 is one too, since OBS_COND_004 accepts a waiver in writing. OBS_COND_003 is a [reassessment](../concepts/reassessment.md). Today a yes to OBS_COND_003 or OBS_COND_005 marks the claim challenged. OBS_COND_009 is a [mitigant](../concepts/mitigant.md) test.

**What its tests can and cannot establish.** The claim speaks of two sets: the points open at approval, and the conditions, covenants and actions that answer them. OBS_COND_001 is only as complete as the tool's list of challenged and untested claims: a risk that no indicator covers is outside it. OBS_COND_004 and OBS_COND_008 speak of every drawing and every action due so far. Full coverage needs the checklist reconciled to each drawing, and a yes says nothing of what falls due later. A yes to OBS_COND_003 counts only as far as the review looked, which its note asks to record (paper, section 6, "What a test can establish"). OBS_COND_006 rests on tracing the larger payments, and leaves the rest unproven.

**History.** The checks on terms, covenants and conditions were made to wait for an agreed term sheet, because they were open before there were terms (CHANGES.md, version 4.2.0). The gate became OBS_TS_011, because the honest answer "no terms yet" had made them fall away with nothing to bring them back (CHANGES.md, version 4.2.1).

## Assumptions and open points

- OBS_COND_001 accepts a condition, a covenant or an agreed action. The paper also lets a finding be accepted with reasons ([assessment and decision](../concepts/assessment-and-decision.md); paper, section 6), and an open check is not necessarily material (paper, section 7). Proposal: count a recorded acceptance with its reason as a yes.
- Proposal: word the claim as "met, or let go in writing at the level required", so that a waiver approved under OBS_COND_009 does not challenge it.
- Proposal: let a change under OBS_COND_003 reopen the claims it touches, rather than challenge this one (paper, Annex A.4).
- The tool counts every test when it decides whether a claim stands, so the three tests due by monitoring keep the claim at "stands so far" until after disbursement. FRAMEWORK.md, section 9 says a check not yet due is not a gap.
- To confirm: the level of approval OBS_COND_009 asks for is set by each lender's own rules, in its own layer.

## Sources

- Paper, section 6 ("What a test can establish", decision status), section 7, Annex A.4.
- FRAMEWORK.md, section 9 (stages and agreed actions).
- CHANGES.md, versions 4.2.0 and 4.2.1.

