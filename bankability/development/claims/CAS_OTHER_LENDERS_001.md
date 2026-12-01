---
title: Other lenders
about: CAS_OTHER_LENDERS_001
---

# Other lenders

## What it is

The lender relies on no other creditor of a party it counts on being able to take that party's cash or assets first, or force it into default, without the lender having a voice. A loan that ranks ahead or can be called, with no agreement holding its lender back, shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The other lender cannot take the party's cash or assets ahead of the lender, or call its loan and bring the party down, without the lender having a say.
- **Pillar:** Links. **Asked of:** lends_to, ranks_behind. **Ideally by:** Due diligence.
- **Checks:** 6 tests, 2 mitigants. With a condition of their own: 2 of 8.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_LENDER_001 | test | choice |  | Security aside, would the lender's claim be paid ahead of, beside or behind the other loan if the party ... |
| OBS_LENDER_002 | test | yes/no |  | Does the other lender hold security over, or control of, anything the lender counts on: the assets offered to ... |
| OBS_LENDER_003 | test | yes/no |  | Is the party free under the other loan agreement to take the lender's loan and to give the lender's security, ... |
| OBS_LENDER_004 | test | yes/no |  | Does the other loan fall due in a single payment, or come up for renewal, before the lender's loan is repaid, ... |
| OBS_LENDER_005 | test | yes/no |  | Can the other lender cancel its loan or demand repayment at any time without a default (an uncommitted line, ... |
| OBS_LENDER_006 | test | yes/no |  | Are the other loan's covenants tighter than the lender's own, so that they would be breached first (tighter ... |
| OBS_LENDER_MIT_001 | mitigant | yes/no | OBS_LENDER_001 or OBS_LENDER_002 or OBS_LENDER_005 or OBS_LENDER_006 goes against its assumption | Have the lenders agreed in writing that the other lender will not call its loan or enforce its security for a ... |
| OBS_LENDER_MIT_002 | mitigant | yes/no | OBS_LENDER_004 or OBS_LENDER_005 goes against its assumption | Has the other lender agreed in writing that no principal is repaid on its loan before the lender's loan is ... |
<!-- build:end -->

## What we know

**How it is tested today.** The claim is asked of each `lends_to` and `ranks_behind` link. All six tests are asked at once, with no opening question: ranking (OBS_LENDER_001, the worst of agreement, law and place in the group), security or control (OBS_LENDER_002), a promise the new loan breaks (OBS_LENDER_003), and three ways the other loan can end: a lump sum (OBS_LENDER_004, leading to [debt service](../claims/CAS_DEBT_SERVICE_001.md)), a call at will (OBS_LENDER_005, leading to [liquidity](../claims/CAS_LIQUIDITY_001.md)) and tighter covenants (OBS_LENDER_006, leading to [covenant design](../claims/CAS_COVENANT_DESIGN_001.md)). A standstill and a vote (OBS_LENDER_MIT_001) follow an adverse answer to any but OBS_LENDER_003 and OBS_LENDER_004; subordination of payment (OBS_LENDER_MIT_002) follows a lump sum or a call.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed, on the lender's repayment and recovery. The words "without the lender having a say" make an agreement between the lenders part of the claim. So the six tests are [risk signals](../concepts/risk-signal.md): each shows a power the claim allows where the lender has a say over its use. OBS_LENDER_MIT_001 is in effect the [claim test](../concepts/claim-test.md). OBS_LENDER_MIT_002 is a [mitigant](../concepts/mitigant.md) test. Today any adverse answer marks the claim challenged.

**What its tests can and cannot establish.** Each link is tested alone. Saying it of every other lender needs a debt schedule that reconciles to reported debt (paper, section 5) and a registry search with its scope ([coverage](../concepts/coverage.md)). A no to OBS_LENDER_002 is bounded by that search. A yes to OBS_LENDER_MIT_001 hides the lender's share of the vote. OBS_LENDER_006 needs the lender's own terms.

**History.** OBS_LENDER_004 was reworded because it challenged almost every sound deal (CHANGES.md, version 4.0.1). A check asked once per other lender moved to the facility; the rest stay on every lender link on purpose (CHANGES.md, version 4.2.0). Lines renewed in the same year are taken together in OBS_LENDER_004 (CHANGES.md, version 4.3.1).

## Assumptions and open points

- Proposal: an opening question on whether the other loan is large enough to matter. CHANGES.md, version 4.2.0, leaves this to recording only lenders that matter.
- Proposal: reword the claim without "having a say", and keep OBS_LENDER_MIT_001 as a mitigant test.
- A `lends_to` link also stands for a loan the party gave, which the note of OBS_LENDER_001 sends to [related parties](../claims/CAS_RELATED_PARTY_001.md); no condition stops the checks.
- To confirm: a bank seldom agrees to OBS_LENDER_MIT_002, as its note says.

## Sources

- Paper, sections 5 and 6.
- CHANGES.md, versions 4.0.1, 4.2.0 and 4.3.1.

