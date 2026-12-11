---
title: Owners and control
about: CAS_BENEFICIAL_OWNERSHIP_001
---

# Owners and control

<!-- build:begin description -->
Behind every company stand the people who ultimately own and control it, often through holding companies in several countries. The topic traces that chain to the natural persons at the top, checks each step against a register and asks why each company and country is there. It also looks for nominees, trusts, foundations and bearer shares, and for anyone who directs the business without appearing on the register.
<!-- build:end -->

## How the framework examines it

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

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** OBS_BO_006 opens the chain. Four kinds of holder call for a relationship from the holder: `owns`, or for a trust, a foundation or a nominee `owns` or `controls`. A holder that is not a natural person is then asked OBS_BO_006 and OBS_BO_002 in turn (FRAMEWORK.md, section 7). A holder recorded as a person is not: that kind of entity is asked only six other topics. The other five checks are asked only of the borrower and the repayment source. A yes to OBS_BO_005 opens OBS_BO_008, which asks whether the lender can see through each nominee, trust or foundation, and, by its note, each holding of bearer shares. A no to OBS_BO_004 leads to [CAS_TAX_STRUCTURE_001](CAS_TAX_STRUCTURE_001.md). A yes to OBS_BO_007 calls for a `controls` relationship and marks the topic for review, and the person found is verified under OBS_BO_002. The notes of OBS_BO_002 and OBS_BO_008 say what set a yes must cover and what the reason names; the note of OBS_BO_007 names the searches a lender can do, so that a no is not only a search nobody made. Each test says in `if_unknown` what not knowing means.

**In the paper's terms.** The framework holds it as a [necessary condition](../reference/testable-statement.md) (`statement_type: necessary_condition`), observed (`basis: observed`): every test rests on registers, extracts, identity documents and the lender's own searches. At stake is the lender's duty to know whom it lends to. OBS_BO_006 is [discovery](../reference/discovery.md). OBS_BO_005 is a [risk signal](../reference/risk-signal.md): a nominee, a trust or a foundation in the chain does not by itself hide the owner, and OBS_BO_008 is the [test](../reference/test.md) it opens. OBS_BO_008 is a test, not a mitigation check: it neither removes nor absorbs anything, and a holder the lender cannot see through leaves someone behind unseen. OBS_BO_001, OBS_BO_002, OBS_BO_004 and OBS_BO_007 are tests. An earlier reading made OBS_BO_001, OBS_BO_004 and OBS_BO_007 risk signals. They stay tests because the only test that could clear what each shows is OBS_BO_002, which is asked of every deal and cannot be made to wait for them: an undisclosed chain, a step with no stated reason and a person who directs the party off the register each leave the lender, until then, not knowing who stands behind the party.

**What its tests can and cannot establish.** OBS_BO_002 speaks of a finite set, the natural persons above the lender's threshold: verifying it needs every step reconciled to a register and every identity checked (paper, Annex A.1, rules 2 and 6). OBS_BO_008 speaks of a finite set too, the holders that OBS_BO_005 found; a yes settles that exposure and no more. The set that OBS_BO_007 searches has no boundary: a no counts only with what was searched, where and when (paper, section 6; FRAMEWORK.md, section 8). OBS_BO_001 shows what the party says, not whether it is true; OBS_BO_002 tests that.

**History.** Version 4.0.1 dropped a check that repeated a neighbour, and one on owners whose question OBS_BO_002 now asks (CHANGES.md, version 4.0.1). The rebuild gave the topic its statement type and basis, made OBS_BO_005 a risk signal tested by OBS_BO_008 and had its request to the client name foundations and bearer shares, made OBS_BO_008 a test instead of a mitigation check, and added to the tests what not knowing means, the set a yes must cover and the searches behind a no (CHANGES.md, version 5.0.0).

**Open points.**

- Not built: treating OBS_BO_001, OBS_BO_004 and OBS_BO_007 as risk signals. Each could only open OBS_BO_002, which is asked anyway.
- Not built here: recording each step with its share, date and source, after the Beneficial Ownership Data Standard (paper, Annex B), so that coverage of the chain can be counted. It belongs on the `owns` relationship in the ontology, not in a check of this topic.
- To settle: the notes of OBS_BO_006 and OBS_BO_002 speak of a party that is a natural person, a kind never asked this topic (`ontology/entity-kinds.yaml`).
- To settle: OBS_BO_008 reaches bearer shares only through its note; its question names nominees, trusts and foundations.
- To confirm: OBS_BO_005 as a risk signal, so that a nominee, a trust or a foundation the lender sees through does not give the topic an adverse finding.
- To confirm: OBS_BO_008 as the test it opens, and its reading of bearer shares (a custodian's record or the register must show the holder).
- To confirm: OBS_BO_001, OBS_BO_004 and OBS_BO_007 kept as tests, although none of them by itself shows an owner unseen: no test of this topic opens on them.
- To confirm: a quarter as the guide threshold, and extracts no older than about twelve months.

**Sources.**

- Paper, sections 4 to 6, Annex A.1 (rules 1 to 7), Annex B.
- FRAMEWORK.md, sections 7 and 8. `ontology/entity-kinds.yaml`.
- CHANGES.md, versions 4.0.1 and 5.0.0.

