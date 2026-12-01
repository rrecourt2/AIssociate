---
title: Cash up from the company
about: CAS_GROUP_CASH_001
---

# Cash up from the company

## What it is

The lender relies on the cash that an owner needs from the company it owns to reach the owner, after the company's own lenders are paid and past any limit on what the company may pay up, even in a weak year. A rule, a covenant or a veto that blocks the payment, or a weak year in which the company cannot cover both its own debt service and what the owner needs, shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The cash the owner needs from the company for the owner's own debt service can reach the owner, past the company's own lenders and any limit on the company's payments, even in the company's weakest recent year.
- **Pillar:** Links. **Asked of:** owns, sponsors. **Ideally by:** Due diligence.
- **Type:** robustness claim, modelled.
- **Checks:** 2 tests, 2 signals, 1 question, 1 mitigant. With a condition of their own: 5 of 6.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_GROUP_006 | test | yes/no | OBS_GROUP_001 is `cash_from_owned`; or OBS_GROUP_001 is `both` | Can anything stop or limit the company from paying dividends or lending to the owner: a rule on reserves that ... |
| OBS_GROUP_007 | signal | yes/no | OBS_GROUP_001 is `cash_from_owned`; or OBS_GROUP_001 is `both` | Does the company owe debt of its own (loans, bonds, leases, guarantees it has given) that is paid from its ... |
| OBS_GROUP_010 | signal | yes/no |  | Does the owner, or a holding company between the owner and the company, owe debt that it can service only ... |
| OBS_GROUP_013 | test | yes/no | OBS_GROUP_007 or OBS_GROUP_010 goes against its assumption | If the company's cash flow fell to that of its weakest of the last three financial years, would it still ... |
| OBS_GROUP_014 | question | number | OBS_GROUP_013 is answered | In the case of OBS_GROUP_013, by how much does the company's cash left after its own debt service exceed what ... |
| OBS_GROUP_MIT_002 | mitigant | yes/no | OBS_GROUP_006 or OBS_GROUP_007 or OBS_GROUP_013 goes against its assumption | Does the lender hold a direct claim on the company: a guarantee from it, security over its assets, or the ... |
<!-- build:end -->

## What we know

**How it is tested today.** It is asked of each `owns` and `sponsors` link, as [CAS_GROUP_LINK_001](CAS_GROUP_LINK_001.md) is (FRAMEWORK.md, section 4), and it has no condition of its own: OBS_GROUP_010, whether the owner or a holding company above the company has debt that only the company's cash can service, is asked of every such tie whichever way the lender relies on it (CHANGES.md, version 4.2.0). Where OBS_GROUP_001 in CAS_GROUP_LINK_001 is `cash_from_owned` or `both`, OBS_GROUP_006 asks whether anything can stop or limit the company's payments to the owner, and OBS_GROUP_007 whether the company has lenders of its own who are paid first. A yes to OBS_GROUP_007 or OBS_GROUP_010 opens OBS_GROUP_013: in the company's weakest of its last three years, would its cash cover first its own debt service and then what the owner's debt needs from it? OBS_GROUP_014 records the headroom or the shortfall in that case. OBS_GROUP_MIT_002, a direct claim of the lender on the company, is opened by OBS_GROUP_006, OBS_GROUP_007 or OBS_GROUP_013 going wrong. The figures of what the owner owes and what it received from the company, OBS_GROUP_011 and OBS_GROUP_012, are asked in CAS_GROUP_LINK_001; OBS_GROUP_013 can draw on them, though its note does not name them. A no to OBS_WAYOUT_003 in CAS_REPAYMENT_THESIS_001, cash earned by a company other than the borrower, leads here.

**In the paper's terms.** A [robustness claim](../concepts/claim.md): it says what a weak year would do to the cash the owner needs, which is a claim about the future. Its basis is modelled, after OBS_GROUP_013, which decides it as a case under assumptions; OBS_GROUP_006, a [claim test](../concepts/claim-test.md), is observed in the company's loans, articles and the rules of its country. OBS_GROUP_007 and OBS_GROUP_010 are [risk signals](../concepts/risk-signal.md), each tested by OBS_GROUP_013: a company with lenders of its own, or an owner that needs the company's cash, can still leave the claim true, and OBS_GROUP_013 asks whether the cash covers both. OBS_GROUP_014 is the margin of OBS_GROUP_013, a [question](../concepts/discovery.md) (paper, Annex A.1, rule 6). OBS_GROUP_MIT_002 is a transfer, a [mitigant](../concepts/mitigant.md): the lender then relies on the company as guarantor, security giver or co-borrower, which is checked on that link. The paper names this as something discovered: cash earned elsewhere in the group calls for the ability to transfer cash, competing creditors and limits on distributions (paper, section 3). OBS_GROUP_006, OBS_GROUP_007 and OBS_GROUP_013 ask those three.

Whose repayment is at stake depends on who lends. For a lender to the owner the claim is the source of repayment itself. For a lender to the company it is the drain: an owner that needs more than the company can spare takes it all the same, so a yes to OBS_GROUP_010 also opens OBS_GROUP_MIT_001, the limits on the company, in CAS_GROUP_LINK_001. A shortfall under OBS_GROUP_013 needs that yes, since an owner that needs nothing from the company answers yes to OBS_GROUP_013. The paper's example of a parent that depends on the borrower for much of its liquidity calls for this joint test of timing, other creditors and transfer restrictions, and says that the dependency alone does not prove a joint failure (paper, Annex A.5), which is why OBS_GROUP_010 is a signal and OBS_GROUP_013 the test. For a lender to the company the remedy, OBS_GROUP_MIT_001, is listed under CAS_GROUP_LINK_001, not under this claim, and OBS_GROUP_MIT_002, listed here, does not answer a shortfall for that lender. OBS_GROUP_006 is asked only where the lender relies on cash coming up, because for a lender to the company a limit on payments protects it.

An earlier reading took OBS_GROUP_006 for a risk signal. It stays a claim test: a block on payments bites when the company or the owner is weak, which is when the cash is needed, so a test in normal times would not settle it.

**What its tests can and cannot establish.** Owning shares does not establish access to cash (paper, Annex A.3; see [inferences that must not be drawn](../concepts/prohibited-inferences.md)). OBS_GROUP_013 takes one past year as the weak case, or the weakest year of the lender's base case where the company has no three years of accounts, and leaves out the limits of OBS_GROUP_006; it says whether the cash covers both sets of lenders, not whether it can lawfully be paid up. Only both answers together settle the claim. Whether a rule of law blocks a payment (OBS_GROUP_006) is a classification that counsel makes where the law is not plain. A direct claim on the company (OBS_GROUP_MIT_002) moves the reliance to that link; where the loan is to the company itself, it does not answer a shortfall under OBS_GROUP_013, which then comes from what the owner needs.

**History.** The checks were asked in CAS_GROUP_LINK_001, whose claim joined support coming down, cash coming up and no drain under one headline. The rebuild made cash coming up a claim of its own, so that on a holding-company or a special-purpose deal the headline shows whether support would not come down or cash could not come up. OBS_GROUP_006, OBS_GROUP_007, OBS_GROUP_010, OBS_GROUP_013, OBS_GROUP_014 and OBS_GROUP_MIT_002 moved here with their IDs and all their fields, and OBS_WAYOUT_003 was given a `leads_to` to it (CHANGES.md, version 5.0.0). OBS_GROUP_010 was new in version 4.0.1, and OBS_GROUP_013 and OBS_GROUP_014 in the rebuild of CAS_GROUP_LINK_001 (CHANGES.md, versions 4.0.1 and 5.0.0).

## Assumptions and open points

- The design for the whole list proposed opening this claim only where OBS_GROUP_001 is `cash_from_owned` or `both`. Not built: OBS_GROUP_010 would then no longer be asked of a tie the lender relies on for support or not at all, which CHANGES.md, version 4.2.0, kept on purpose, and OBS_GROUP_MIT_001 would lose one of the answers that open it. The claim has no condition, and OBS_GROUP_006 and OBS_GROUP_007 keep theirs.
- Not built: pointing at this claim the `leads_to` of other claims that still point at CAS_GROUP_LINK_001 for cash coming up (in CAS_DISCOVERY_BORROWER_001, CAS_SOURCE_OF_FUNDS_001 and CAS_ACCOUNTS_001).
- To confirm: the claim, its type robustness and its basis modelled, with OBS_GROUP_006 observed.
- To confirm: OBS_GROUP_013 and its case, the weakest of the company's last three years, cash from operations less the capital spending needed to keep the business running, against twelve months of debt service, with the limits of OBS_GROUP_006 left out.
- To confirm: OBS_GROUP_007 and OBS_GROUP_010 as risk signals tested by OBS_GROUP_013, and OBS_GROUP_006 as a claim test.
- To confirm: the claim read from the side of a lender to the company, where OBS_GROUP_010 is asked although the lender does not rely on cash coming up.

## Sources

- Paper, sections 3 to 6, and Annexes A.1, A.3 and A.5.
- FRAMEWORK.md, section 4.
- CHANGES.md, versions 4.0.1, 4.2.0 and 5.0.0.
