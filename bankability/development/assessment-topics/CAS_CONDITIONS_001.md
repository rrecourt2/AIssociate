---
title: Conditions and follow-up
about: CAS_CONDITIONS_001
---

# Conditions and follow-up

<!-- build:begin description -->
Few deals are approved with every question settled. The topic asks whether each open point is tied to a condition precedent, a covenant or an agreed action with an owner and a date. It then follows the deal: what has changed since approval, whether conditions were met or waived in writing before each drawing, whether the money went where agreed, and whether reports and actions came on time.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Condition:** Everything left open at approval is written down as a condition, a covenant or an agreed action, and each is met when it falls due, before the money moves or by its date after.
- **Assessment area:** The facility. **Asked of:** facility. **Ideally by:** Disbursement.
- **Statement type:** necessary condition, observed.
- **Applies only when:** OBS_TS_011 is answered.
- **Matters more when:**
  - OBS_LIFECYCLE_001 is `greenfield`. The money is drawn in stages while the project is built, and each drawing has conditions of its own.
  - OBS_LIFECYCLE_001 is `distressed`. A business in distress changes fast between approval and disbursement.
- **Looked at again when a new source arrives:**
  - Conditions precedent checklist. A new checklist shows which conditions are met, waived or still open.
  - Facility agreement. The signed agreement fixes the conditions and the undertakings, and may differ from what was approved.
- **Looked at again when another check is answered:**
  - OBS_COND_005 is yes. A waived or deferred condition has to be followed until it is met.
  - OBS_COND_003 is yes. A change since approval may leave open a point that no condition, covenant or agreed action covers.
- **Checks:** 7 tests, 1 question, 1 mitigation check. Conditional: 1 of 9.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_COND_001 | test | yes/no |  | Does every assessment topic that has an adverse finding or is not yet tested at approval have against it a ... |
| OBS_COND_002 | test | yes/no |  | Are the conditions precedent listed in the term sheet or the facility agreement, each worded so that a named ... |
| OBS_COND_003 | question | yes/no |  | Since approval, has anything that the decision rested on changed: the latest figures of the parties that ... |
| OBS_COND_004 | test | yes/no |  | Before each disbursement so far, was every condition for it met, or waived or deferred in writing, with the ... |
| OBS_COND_005 | test | yes/no |  | Has any condition precedent been waived, or deferred to a date after disbursement? |
| OBS_COND_006 | test | yes/no |  | Do payment records show that the money drawn so far was spent on the purposes named in the facility agreement? |
| OBS_COND_007 | test | yes/no |  | Have all accounts, compliance certificates and other reports that fell due under the facility agreement in ... |
| OBS_COND_008 | test | yes/no |  | Is every agreed action whose date has passed (a condition deferred to after disbursement, an action plan ... |
| OBS_COND_009 | mitigation check | yes/no | OBS_COND_003 is yes; or OBS_COND_005 goes against its assumption | Was the waiver, the deferral or the change approved at the level that the lender's rules require for it, and ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** The topic is asked of the facility once OBS_TS_011 has an answer. OBS_COND_001 and OBS_COND_002 are due at approval, OBS_COND_006, OBS_COND_007 and OBS_COND_008 in monitoring, the rest by disbursement. A yes to OBS_COND_003, a change since approval, or to OBS_COND_005, a waiver or deferral, opens the mitigation check OBS_COND_009. A yes to OBS_COND_003 also reopens the topic (`review_when`), so that OBS_COND_001 is answered again for what the change leaves open; it no longer gives the topic an adverse finding. OBS_COND_001 is answered again against the signed agreement, where a condition the approval required and the signed terms dropped counts as a no, unless what it was there to secure was delivered before signing. The notes of OBS_COND_001, OBS_COND_004, OBS_COND_005 and OBS_COND_008 say what set must be examined for a favourable answer, and every test says what not knowing means.

**In the paper's terms.** The framework holds it as a [necessary condition](../reference/testable-statement.md) (`statement_type: necessary_condition`), observed (`basis: observed`): every test rests on documents and records. At stake is the lender's objective that the loan runs on the terms it approved. OBS_COND_001, OBS_COND_002, OBS_COND_004, OBS_COND_005, OBS_COND_006, OBS_COND_007 and OBS_COND_008 are [tests](../reference/test.md). An earlier reading took OBS_COND_002 and OBS_COND_005 for [risk signals](../reference/risk-signal.md). They stay tests. The only test that could settle either is OBS_COND_004 or OBS_COND_008, which are asked of every deal anyway; and a condition that no document can show met cannot be shown to be met, while a waived condition is, as the statement is worded, a condition not met. A deferral met by its new date would not contradict the statement, but only OBS_COND_008 could show that, and it is not opened by OBS_COND_005. OBS_COND_003 is a question that serves as a [reassessment](../reference/reassessment.md): a change since approval does not make the statement false, so it reopens the topic rather than give it an adverse finding (paper, Annex A.4). OBS_COND_009 is a [mitigation check](../reference/mitigation-measure.md), a remedy: once it holds, what was let go is followed as an agreed action under OBS_COND_008, and the yes to OBS_COND_005 is kept.

**What its tests can and cannot establish.** OBS_COND_001 is only as complete as the tool's list of topics: a risk that no topic covers is outside it. OBS_COND_004 and OBS_COND_008 speak only of what fell due so far. A no to OBS_COND_003 counts only as far as the review looked, which its note asks to record (paper, section 6, "What a test can establish"). A no to OBS_COND_005 counts only where the checklist has been reconciled to every condition of the signed agreement. Whether a condition's wording can be checked (OBS_COND_002) is a judgment of the analyst or of counsel.

**History.** The checks on terms, covenants and conditions were made to wait for an agreed term sheet (CHANGES.md, version 4.2.0), and then for OBS_TS_011, because "no terms yet" had made them fall away (CHANGES.md, version 4.2.1). The rebuild gave the topic its statement type and basis, made OBS_COND_003 a question that reopens the topic instead of giving it an adverse finding, and added to the tests what not knowing means and what set a favourable answer must cover (CHANGES.md, version 5.0.0).

**Open points.**

- Proposal: count a finding accepted with its reason as a yes to OBS_COND_001, since the paper lets a decision accept a finding ([assessment and decision](../reference/assessment-and-decision.md); paper, section 6). Not built: it would change what a no to an existing question means, and the paper keeps the decision apart from what the evidence shows (section 5), so an accepted finding belongs in the decision status, not in the answer. It is for the owner.
- A change under OBS_COND_003 can reopen only this topic from here. Other topics that rested on what changed are marked for review by the analyst, since a condition here cannot name another topic's entity.
- The tool counts every test, due or not, so the three tests due by monitoring keep the topic at "no adverse findings so far" until after disbursement. A check not yet due is not a gap (FRAMEWORK.md, section 9).
- To confirm: the level of approval OBS_COND_009 asks for is set by each lender's own rules.
- To confirm: that a change since approval (OBS_COND_003) should reopen this topic rather than give it an adverse finding.
- To confirm: that OBS_COND_002 and OBS_COND_005 stay tests, and that a waiver in writing goes against the statement under OBS_COND_005 while it passes OBS_COND_004. A condition deferred with approval and met by its new date still gives the topic an adverse finding.
- To confirm: OBS_COND_009 is now opened by a question as well as by a test. Where only OBS_COND_003 opened it, a no to it shows as an answer against the statement on the deal's list of checks, but not in the statement's own line.

**Sources.**

- Paper, section 5 (assessment and decision), section 6 ("What a test can establish", decision status), Annex A.4.
- FRAMEWORK.md, section 9 (stages).
- CHANGES.md, versions 4.2.0 and 4.2.1.
