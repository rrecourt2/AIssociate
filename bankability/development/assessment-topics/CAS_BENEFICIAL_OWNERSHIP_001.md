---
title: Owners and control
about: CAS_BENEFICIAL_OWNERSHIP_001
---

# Owners and control

<!-- build:begin description -->
Behind every company stand the people who ultimately own and control it, often through holding companies in several countries. The topic traces that chain to the natural persons at the top, checks each step against a register and asks why each company and country is there. It also looks for nominees, trusts, foundations and bearer shares, and for anyone who directs the business without appearing on the register.
<!-- build:end -->

## Following the chain to the top

A company's register names its direct shareholders. The holder may be another company, registered in a second country and owned from a third, and the people who take the profit and give the instructions appear nowhere in the borrower's own papers. Knowing them matters for more than compliance. They decide whether money is put in or taken out, whether the business is sold and how it behaves under strain, and their own record and connections travel with the financing.

The work is to trace each step, with the share held at each, until the chain ends: at natural persons, at a state, or at a company listed on a regulated exchange with no large holder. A structure chart supplied by the company is the starting point, not the evidence. Each step is set against a register or a recent registry extract, and each person at the top is identified from an identity document. A threshold decides whom to identify. A quarter of the shares or votes is the common figure in many jurisdictions, and many institutions go lower where the risk is higher. Where nobody reaches the threshold, practice turns to whoever in fact controls the company, or failing that to its most senior manager. What the company declares shows the chain as it is presented; the institution's own reconciliation of registers and its identity checks are what settle it.

## Where owners stay out of sight

Most layered structures have ordinary explanations: a holding company that groups several businesses, a jurisdiction chosen for its treaties or its courts. What matters is that the owners can give a reason for each company and each country. A company in a country with no tie to the business, the owners or the financing needs its own explanation, and "for tax" is an answer only if someone can say which tax and how.

Some arrangements separate the name on the register from the person behind it. A nominee holds shares for someone else, a trust or a foundation holds them under a deed or statutes, and bearer shares belong to whoever holds the certificate. None of these is improper in itself, and family trusts are common in owner-managed businesses. They are acceptable where the person behind each is named and the arrangement is shown by its own document: the nominee agreement, the trust deed with its settlor, trustees, protector and beneficiaries, the foundation's statutes, or for bearer shares a custodian's record or a register that shows the holder.

Control can also sit outside the shareholding. A former owner who still takes the decisions, a relative, a financier whose consent is needed for everything, or someone with a power of attorney over the shares or the bank accounts can direct a business while the register shows others. The signs are practical: a director who cannot answer for the business, minutes that defer to someone who is not in the room, a name that people in the market give as the owner. Finding nothing counts only for the searches that were made.

Take a distributor whose register shows one holding company abroad, owned 60% by a second company and 40% by a family trust. Tracing it may show that the second company belongs to the two brothers who run the business, and that their father set up the trust for his grandchildren. Once documented, the structure is unremarkable, and the work has shown who decides on new capital and who will inherit control. Where the trail stops at a company that will not say who owns it, no term in the loan agreement closes the gap.

## How the framework examines it

The condition has to hold in full. Five of the seven checks are tests, and any one of them can contradict the condition on its own: a chain not disclosed in writing, a person above the threshold not verified, a step without a stated reason, someone directing the business from off the register, or a nominee, trust or foundation that cannot be seen through. A question opens the chain and is asked again of each company that holds shares. A nominee, a trust, a foundation or bearer shares is a risk signal, not a finding, and the one conditional check is the test it opens. A clean answer on control off the register rests on a search whose scope is recorded.

<!-- build:begin glance -->
- **Condition:** The people who ultimately own and control the party are known, up to natural persons, and no one stands behind them unseen.
- **Assessment area:** People and governance. **Asked of:** borrower, repayment_source, guarantor, sponsor, shareholder, controller. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_BORROWER_001 is `spv`. A special-purpose company has no record of its own: it is only as well known as those behind it.
  - OBS_BORROWER_003 is yes. In a group the chain has more steps, and each step is a place where an owner can stay out of sight.
- **Looked at again when a new source arrives:**
  - Shareholder register. A new register can show a transfer of shares.
  - Registry extract. A new extract can show a holder or a director who was not there before.
- **Looked at again when another check is answered:**
  - OBS_BO_007 is yes. A person who controls without owning changes who is behind the party.
- **Leads to:**
  - [Tax](CAS_TAX_STRUCTURE_001.md), when OBS_BO_004 is no. A step with no stated reason is often there for tax: see what it saves and whether that holds.
- **Checks:** 1 question, 5 tests, 1 risk signal. Conditional: 1 of 7.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_BO_006 | question | choice |  | Who holds the party's shares directly? |
| OBS_BO_001 | test | yes/no |  | Has the party given the lender its whole chain of ownership in writing, step by step and with the share held ... |
| OBS_BO_002 | test | yes/no |  | Has every natural person who ultimately owns or controls the party above the lender's threshold been ... |
| OBS_BO_005 | risk signal | yes/no |  | Is any step in the chain between the party and its ultimate owners held through a nominee, a trustee, a ... |
| OBS_BO_004 | test | yes/no |  | Can the party give a business, legal or tax reason for every company and every country in the chain between ... |
| OBS_BO_007 | test | yes/no |  | Does anyone who is not on the shareholder register direct the party's decisions in practice: a relative of ... |
| OBS_BO_008 | test | yes/no | OBS_BO_005 goes against its assumption | Is the person behind each nominee, trust or foundation named, and is the arrangement shown by its own ... |
<!-- build:end -->

Each owner and controller found is examined as a party of its own under [Sanctions](CAS_SANCTIONS_001.md), [Integrity record](CAS_KYC_AML_001.md) and [Political exposure](CAS_PEP_001.md). A step for which the party can state no reason goes to [Tax](CAS_TAX_STRUCTURE_001.md), since such a step is often there for tax: the question is what it saves and whether that holds. Whether the shareholders agree, have pledged their shares or plan a sale is asked under [Shareholders](CAS_OWNERSHIP_001.md).

## Limits and open questions

- **A search that finds nothing.** That no one directs the business from behind the register cannot be shown outright. A clean answer counts for the searches made, where and when: the institution's own screening and media search on owners and directors, the shareholder agreement, the minutes, the powers of attorney and the company registers of the countries of the deal.
- **The threshold is the institution's.** A quarter of the shares or votes, and registry extracts no older than about twelve months, are indicative. An institution applies its own, and usually a lower threshold where the risk is higher.
- **Disclosure is not verification.** A chain given in writing shows what the company says. Only the reconciliation to registers and the identity checks, which are the institution's own know-your-customer work, show that it is true.
- **Bearer shares** are named in the risk signal, but the test that follows reaches them only through its guidance: the holder counts as named only where a custodian's record or the register shows who holds them.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** OBS_BO_006 opens the chain. Each kind of holder calls for an `owns` or `controls` relationship, and a holder that is not a natural person is then asked OBS_BO_006 and OBS_BO_002 in turn (FRAMEWORK.md, section 7). A holder recorded as a person is not: that kind of entity is asked only six other topics. The other five checks are asked only of the borrower and the repayment source. A yes to OBS_BO_005 opens OBS_BO_008; a yes to OBS_BO_007 calls for a `controls` relationship, marks the topic for review, and the person found is verified under OBS_BO_002.

OBS_BO_005 is a [risk signal](../reference/risk-signal.md) because a holder the lender sees through hides no one. OBS_BO_008 is a [test](../reference/test.md), not a mitigation check: it neither removes nor absorbs anything. An earlier reading made OBS_BO_001, OBS_BO_004 and OBS_BO_007 risk signals. They stay tests because the only test that could clear what each shows is OBS_BO_002, which is asked of every deal and cannot be made to wait for them. OBS_BO_002 and OBS_BO_008 speak of finite sets, and their notes say what a yes must cover (paper, Annex A.1, rules 2 and 6); the set OBS_BO_007 searches has no boundary (paper, section 6; FRAMEWORK.md, section 8).

**History.** Version 4.0.1 dropped a check that repeated a neighbour, and one on owners whose question OBS_BO_002 now asks (`bankability/CHANGES.md`, version 4.0.1). The rebuild gave the topic its statement type and basis, made OBS_BO_005 a risk signal tested by OBS_BO_008, had its request to the client name foundations and bearer shares, made OBS_BO_008 a test instead of a mitigation check, and added to the tests what not knowing means, the set a yes must cover and the searches behind a no (`bankability/CHANGES.md`, version 5.0.0).

**Open points.**

- Not built: treating OBS_BO_001, OBS_BO_004 and OBS_BO_007 as risk signals. Each could only open OBS_BO_002, which is asked anyway.
- Not built here: recording each step with its share, date and source, after the Beneficial Ownership Data Standard (paper, Annex B), so that coverage of the chain can be counted. It belongs on the `owns` relationship in the ontology, not in a check of this topic.
- To settle: the notes of OBS_BO_006 and OBS_BO_002 speak of a party that is a natural person, a kind never asked this topic (`ontology/entity-kinds.yaml`).
- To settle: OBS_BO_008 reaches bearer shares only through its note; its question names nominees, trusts and foundations.
- To confirm: OBS_BO_005 as a risk signal, so that a nominee, a trust or a foundation the lender sees through does not give the topic an adverse finding.
- To confirm: OBS_BO_008 as the test it opens, and its reading of bearer shares (a custodian's record or the register must show the holder).
- To confirm: OBS_BO_001, OBS_BO_004 and OBS_BO_007 kept as tests, although none of them by itself shows an owner unseen: no test of this topic opens on them.
- To confirm: a quarter as the guide threshold, and extracts no older than about twelve months.

**Sources.** Methodology paper, sections 4 to 6, Annex A.1 (rules 1 to 7) and Annex B. FRAMEWORK.md, sections 7 and 8. `ontology/entity-kinds.yaml`. `bankability/CHANGES.md`, versions 4.0.1 and 5.0.0.
