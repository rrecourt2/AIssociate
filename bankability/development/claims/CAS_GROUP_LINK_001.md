---
title: Owner and group
about: CAS_GROUP_LINK_001
---

# Owner and group

## What it is

The lender relies on the tie between an owner and the company it owns or sponsors to work for repayment: money comes down when the company is short, or cash comes up to an owner whose debt needs it, and none is drained. An owner that would not or could not put money in, cash that cannot come up, or cash taken out of a weak company shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The tie works as the lender counts on: the owner puts money in when the company is short, cash that the owner's debt depends on can come up, and none is taken up at the lender's cost.
- **Pillar:** Links. **Asked of:** owns, sponsors. **Ideally by:** Due diligence.
- **Checks:** 3 questions, 9 tests, 2 mitigants. With a condition of their own: 12 of 14.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_GROUP_001 | question | choice |  | Which way does the lender rely on the tie between this owner and the company it owns or sponsors: on money ... |
| OBS_GROUP_011 | question | number | OBS_GROUP_001 is `support_from_owner`; or OBS_GROUP_001 is `cash_from_owned`; or OBS_GROUP_001 is `both` | How much debt does the owner owe on its own account (loans, bonds and leases in its own name), at the latest ... |
| OBS_GROUP_012 | question | number | OBS_GROUP_001 is `cash_from_owned`; or OBS_GROUP_001 is `both` | How much cash did the owner receive from the company in the last financial year (dividends, fees, interest, ... |
| OBS_GROUP_002 | test | yes/no | OBS_GROUP_001 is `support_from_owner`; or OBS_GROUP_001 is `both` | Has the owner bound itself in writing to support the company: by a guarantee of the loan, or by a signed ... |
| OBS_GROUP_003 | test | yes/no | OBS_GROUP_001 is `support_from_owner`; or OBS_GROUP_001 is `both` | Would the company's failure hurt the owner itself: would the owner lose about a fifth or more of its own ... |
| OBS_GROUP_004 | test | choice | OBS_GROUP_001 is `support_from_owner`; or OBS_GROUP_001 is `both` | When the company was last short of money (a loss, a cost overrun, a covenant breach, a payment it could not ... |
| OBS_GROUP_005 | test | yes/no | OBS_GROUP_001 is `support_from_owner`; or OBS_GROUP_001 is `both` | Could the owner, from its own cash and unused committed credit lines and after paying its own debt due in the ... |
| OBS_GROUP_006 | test | yes/no | OBS_GROUP_001 is `cash_from_owned`; or OBS_GROUP_001 is `both` | Can anything stop or limit the company from paying dividends or lending to the owner: a rule on reserves that ... |
| OBS_GROUP_007 | test | yes/no | OBS_GROUP_001 is `cash_from_owned`; or OBS_GROUP_001 is `both` | Does the company owe debt of its own (loans, bonds, leases, guarantees it has given) that is paid from its ... |
| OBS_GROUP_008 | test | yes/no | OBS_GROUP_001 is `support_from_owner`; or OBS_GROUP_001 is `cash_from_owned`; or OBS_GROUP_001 is `both` | In the last five years, did the owner take cash out of the company (dividends, loans to itself, fees, or ... |
| OBS_GROUP_009 | test | yes/no | OBS_GROUP_001 is `support_from_owner`; or OBS_GROUP_001 is `cash_from_owned`; or OBS_GROUP_001 is `both` | Is the company's cash swept into, or mixed with, the cash of the owner or the group (a cash pool, a common ... |
| OBS_GROUP_010 | test | yes/no |  | Does the owner, or a holding company between the owner and the company, owe debt that it can service only ... |
| OBS_GROUP_MIT_001 | mitigant | yes/no | OBS_GROUP_008 or OBS_GROUP_009 or OBS_GROUP_010 goes against its assumption | Do the lender's loan terms bind the company itself to limits on dividends, on loans and guarantees to the ... |
| OBS_GROUP_MIT_002 | mitigant | yes/no | OBS_GROUP_006 or OBS_GROUP_007 goes against its assumption | Does the lender hold a direct claim on the company: a guarantee from it, security over its assets, or the ... |
<!-- build:end -->

## What we know

**How it is tested today.** It is asked of each `owns` link to a party or a group, and each `sponsors` link (FRAMEWORK.md, section 4). OBS_GROUP_001 says which way the lender relies on the tie, and opens the rest. For support coming down, OBS_GROUP_002 to OBS_GROUP_005 ask whether the owner is bound, has a reason, a record and the means. For cash coming up, OBS_GROUP_006 and OBS_GROUP_007 ask what stands in the way, and a yes opens OBS_GROUP_MIT_002. Either way OBS_GROUP_008 and OBS_GROUP_009 ask whether cash has left or is pooled. OBS_GROUP_010 is asked of every tie. A yes to OBS_GROUP_008, OBS_GROUP_009 or OBS_GROUP_010 opens OBS_GROUP_MIT_001.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed, though the support part reads as a robustness claim. Repayment to a lender of the company or of the owner is at stake. OBS_GROUP_001, OBS_GROUP_011 and OBS_GROUP_012 are [discovery](../concepts/discovery.md). OBS_GROUP_004 and OBS_GROUP_008 are [claim tests](../concepts/claim-test.md): a past refusal or drain is an observed counterexample. The other seven tests are [risk signals](../concepts/risk-signal.md): the tie can still work despite them. Today each marks the claim challenged. OBS_GROUP_MIT_001 and OBS_GROUP_MIT_002 are [mitigant](../concepts/mitigant.md) tests.

**What its tests can and cannot establish.** Owning shares does not establish access to cash (paper, Annex A.3; see [inferences that must not be drawn](../concepts/prohibited-inferences.md)). OBS_GROUP_008 speaks of a set, the weak years of the last five, and a no needs each covered. "Never short" in OBS_GROUP_004 counts for nothing.

**History.** OBS_GROUP_010 was new in version 4.0.1, and OBS_GROUP_011 and OBS_GROUP_012 in 4.1.0. In 4.1.1 an `owns` link to a plant stopped bringing these checks, and OBS_GROUP_011 was asked in either direction. In 4.2.0 OBS_GROUP_010 was kept on every tie on purpose (CHANGES.md, versions 4.0.1 to 4.2.0).

## Assumptions and open points

- Where the lender lends to the owner against cash from the company, a yes to OBS_GROUP_010 may be the structure itself. To confirm whether it counts the loan under review.
- Proposal: treat the seven risk signals as checks that open a test.
- No mitigant follows a lost test on support coming down.
- To confirm: "about a fifth" in OBS_GROUP_003 and one year of debt service in OBS_GROUP_005 as guides.

## Sources

- Paper, sections 5 and 6, and Annex A.3.
- FRAMEWORK.md, section 4.
- CHANGES.md, versions 4.0.1, 4.1.0, 4.1.1 and 4.2.0.
