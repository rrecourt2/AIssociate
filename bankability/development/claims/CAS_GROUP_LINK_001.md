---
title: Owner and group
about: CAS_GROUP_LINK_001
---

# Owner and group

## What it is

The lender relies on the tie between an owner and the company it owns or sponsors: money comes down when the company is short, and none is drained. An owner that would not or could not put money in, or cash taken out of a weak company, shows it wrong. Whether cash can come up to an owner whose debt needs it is a claim of its own, [CAS_GROUP_CASH_001](CAS_GROUP_CASH_001.md).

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

**How it is tested today.** It is asked of each `owns` link to a party or a group, and each `sponsors` link (FRAMEWORK.md, section 4; CHANGES.md, version 4.1.1). OBS_GROUP_001, on which way the lender relies on the tie, opens the rest. OBS_GROUP_011 and OBS_GROUP_012 record what the owner owes on its own account and what it received from the company; they stay here, and OBS_GROUP_013 in [CAS_GROUP_CASH_001](CAS_GROUP_CASH_001.md) can draw on them. For support coming down, OBS_GROUP_002 to OBS_GROUP_005 ask whether the owner is bound, has a reason, a record and the means. Unless the answer is neither, OBS_GROUP_008 and OBS_GROUP_009 ask whether cash has left or is pooled. OBS_GROUP_MIT_001 (the lender's terms bind the company to limits on what the owner can take) is opened by OBS_GROUP_008 or OBS_GROUP_009 going wrong here, and by a yes to OBS_GROUP_010 in CAS_GROUP_CASH_001 on the same tie: an owner that needs more of the company's cash than the company can spare is the drain this claim is about. It no longer also opens on OBS_GROUP_013. A shortfall there needs a yes to OBS_GROUP_010 anyway, and the tool does not treat a check of another claim that is not asked as a condition that cannot hold, so the mitigant waited for OBS_GROUP_013 on every tie where nothing called for it.

**In the paper's terms.** A [robustness claim](../concepts/claim.md), observed. It is about what the owner will do when the company is short, and whether it will leave cash in a weak company, which is a claim about the future; a failed test shows how repayment might fail and does not by itself rule it out. Repayment to a lender of the company or of the owner is at stake. Its tests rest on accounts, agreements and registers; since OBS_GROUP_013 moved out, none is modelled. OBS_GROUP_001, OBS_GROUP_011 and OBS_GROUP_012 are [questions](../concepts/discovery.md). OBS_GROUP_002 to OBS_GROUP_005, OBS_GROUP_008 and OBS_GROUP_009 are [claim tests](../concepts/claim-test.md). OBS_GROUP_MIT_001 is a remedy for a lender to the company, a [mitigant](../concepts/mitigant.md).

The page read OBS_GROUP_002, OBS_GROUP_003, OBS_GROUP_005 and OBS_GROUP_009 as risk signals. They stay claim tests. For OBS_GROUP_002 and OBS_GROUP_003, no test a lender can answer shows that an owner who is not bound, or has little to lose, will pay all the same. An owner without the means (OBS_GROUP_005) cannot put money in. A pooled balance (OBS_GROUP_009) bites when the company or the owner is weak, which is when the cash is needed, so a test in normal times would not settle it.

**What its tests can and cannot establish.** Owning shares does not establish access to cash (paper, Annex A.3; see [inferences that must not be drawn](../concepts/prohibited-inferences.md)). OBS_GROUP_008 speaks of a set, the weak years of the last five, and a no needs each of them examined and named. A `never_short` answer to OBS_GROUP_004 shows nothing, yet counts as a test answered in the claim's favour. Limits on the company (OBS_GROUP_MIT_001) protect a lender to the company and hold back the cash a lender to the owner relies on.

**History.** OBS_GROUP_010 was new in version 4.0.1, and OBS_GROUP_011 and OBS_GROUP_012 in 4.1.0. Since 4.1.1 OBS_GROUP_011 is asked in either direction (CHANGES.md, versions 4.0.1 to 4.1.1). The rebuild gave the claim its type and basis, made OBS_GROUP_007 and OBS_GROUP_010 risk signals tested by the new OBS_GROUP_013, added the margin OBS_GROUP_014, and gave each test a meaning for unknown and, where a no could mean nobody looked, the search behind it. The claim then joined three, support coming down, cash coming up and no drain, and one headline hid whether support would not come down or cash could not come up. Cash coming up became the claim CAS_GROUP_CASH_001, and OBS_GROUP_006, OBS_GROUP_007, OBS_GROUP_010, OBS_GROUP_013, OBS_GROUP_014 and OBS_GROUP_MIT_002 moved there with their IDs; the claim here lost its middle clause, and the reason of holding companies mattering more moved with them (CHANGES.md, version 5.0.0).

## Assumptions and open points

- Not built: marking OBS_GROUP_002, OBS_GROUP_003, OBS_GROUP_005 and OBS_GROUP_009 as signals, for the reasons above.
- Not built: pointing at CAS_GROUP_CASH_001 the `leads_to` of other claims that still point here for cash coming up (OBS_BORROWER_001 on `holding_company` in CAS_DISCOVERY_BORROWER_001, the owner with debt of its own in CAS_SOURCE_OF_FUNDS_001, cash earned in subsidiaries in CAS_ACCOUNTS_001). Those files belong to other claims.
- To confirm: OBS_GROUP_002, OBS_GROUP_003, OBS_GROUP_005 and OBS_GROUP_009 as claim tests, which the page had read as risk signals.
- To confirm: OBS_GROUP_MIT_001 opening on OBS_GROUP_010, a signal of another claim on the same tie, and no longer on OBS_GROUP_013.
- To confirm: "about a fifth" in OBS_GROUP_003 and one year of debt service in OBS_GROUP_005 as guides.

## Sources

- Paper, sections 3 to 6, and Annexes A.1 and A.3.
- FRAMEWORK.md, section 4.
- CHANGES.md, versions 4.0.1, 4.1.0, 4.1.1, 4.5.0 and 5.0.0.
