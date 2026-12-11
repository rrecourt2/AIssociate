---
title: Builder and operator
about: CAS_BUILDER_OPERATOR_001
---

# Builder and operator

<!-- build:begin description -->
A project not yet built, or without staff, depends on its contractors. The topic asks whether the builder or operator has done comparable work, can stand behind its liability and is firmly bound for long enough. It also asks whether bonds, retentions or a parent guarantee back it and the lender can call them directly, whether a failing firm can be replaced, and whether the sponsor owns it.
<!-- build:end -->

## What the contractors carry

Before a plant runs, its value is a contract and a site. The firm that builds it decides whether it is finished on time, at the price agreed and performing as specified. Once it runs, the firm that operates it, where the owner has no staff of its own, decides whether it keeps performing. In project finance the borrower is often a company formed for the project, with no people and no money beyond what its owners put in, so these contracts carry most of the risk.

The usual answer for construction is a single contract under which one builder takes on design, supply and construction for a fixed price and a fixed completion date. It does not remove the risk, but it gives it an owner. Where the works are split between several contractors, delays and cost overruns tend to fall in the gaps between them, and those gaps belong to the borrower unless one party has signed to answer for the whole. Even a fixed price usually leaves parts that can move, such as provisional sums, indexation or ground conditions. For an operator the corresponding question is time: a contract shorter than the loan, or one the operator can leave at will, ends the protection before the debt is repaid.

A contract is only as good as the firm behind it. Damages for delay and warranties for performance are worth nothing from a firm that cannot pay them. The relevant measure is the net worth of the company that actually signs, often a thinly capitalised local subsidiary, set against the cap on its liability. Experience matters as much: comparable work of the same technology and size, finished on time and confirmed by the client, not taken from the firm's own list of references. One job abandoned, or one bond called, says more than ten that went well.

## Who answers when a firm fails

Where a builder's record or its balance sheet is thin, the usual remedy is security that can be called without its consent: a performance bond or a letter of credit from a bank, money retained from its payments, or a guarantee from its parent. Each moves part of the risk to whoever issued it, and a bond that lapses at handover does not cover defects that appear afterwards.

The other remedy is replacement. A direct agreement between the contractor and the lender lets the lender step in or appoint a substitute before the contract can be ended. It is worth little where only this firm can do the work, because of its own technology, a licence or the only local presence.

A builder or operator in the sponsor's own group is common and often sensible. It changes one thing: the sponsor then sits on both sides of the contract and decides whether damages are claimed or a bond is called. What restores the position is an assignment of those rights to the lender, preferably one that takes effect before any default under the loan.

In the Cedar Foods example the project is a second UHT line in the hall that already houses the first. The supplier has not been chosen, and nobody has yet said who will install the line. For equipment added to a running plant of this kind, a supply and installation contract with the maker, at a fixed price and with a fixed date, is the usual form. It would also put a contract behind the budget of EUR 14 million, which the CFO gave before any supplier was chosen.

## How the framework examines it

What is tested is a condition. Six of the eight checks are tests, and any one can contradict it on its own: a record of comparable work, net worth against the liability cap, a fixed price and date for the whole of the works (asked of a builder), a contract as long as the loan (asked of an operator), the right to remove and replace, and, for a firm in the sponsor's group, the lender's own right to enforce. Ownership by the sponsor is a risk signal, which opens that last test. The mitigation check on callable security is asked only after the record or the net worth has gone against the condition.

<!-- build:begin glance -->
- **Condition:** The builder or operator has done this kind of work well before, is bound by contract to do it here, and can be made to pay or be replaced if it fails.
- **Assessment area:** Relationships. **Asked of:** builds, operates. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_LIFECYCLE_001 is `greenfield`. Until the project is built there is no cash flow, so repayment rests on the builder.
  - OBS_BORROWER_001 is `spv`. A single-purpose company has no staff and no means of its own, so it can do only what its contractors do.
- **Looked at again when a new source arrives:**
  - EPC contract. A signed or amended construction contract changes the price, the date and what the builder answers for.
  - O&M agreement. A signed or amended operating contract changes the term and what the operator answers for.
- **Leads to:**
  - [Related parties](CAS_RELATED_PARTY_001.md), when OBS_BUILDOP_006 is yes. A contract with a related party needs the price and the terms an outsider would get.
  - [The guarantor's capacity](CAS_GUARANTOR_CAPACITY_001.md), when OBS_BUILDOP_007 is yes. Where the security is a parent's guarantee, it is worth what the parent can pay.
- **Checks:** 6 tests, 1 risk signal, 1 mitigation check. Conditional: 2 of 8.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_BUILDOP_001 | test | yes/no |  | In the last five years, has the builder or operator delivered work of the same technology and of about the ... |
| OBS_BUILDOP_002 | test | yes/no |  | Is the net worth of the builder or operator, in its latest audited accounts, at least three times the most it ... |
| OBS_BUILDOP_003 | test | yes/no |  | Does the builder take on the whole of the works for a fixed price and a fixed completion date, as the one ... |
| OBS_BUILDOP_004 | test | yes/no |  | Does the operator's contract run at least until the final maturity of the loan, with no right for the ... |
| OBS_BUILDOP_005 | test | yes/no |  | If the builder or operator fails to perform, do the contract and a direct agreement with the lender allow it ... |
| OBS_BUILDOP_006 | risk signal | yes/no |  | Is the builder or operator owned or controlled by the sponsor, the borrower or their owners? |
| OBS_BUILDOP_007 | mitigation check | yes/no | OBS_BUILDOP_001 or OBS_BUILDOP_002 goes against its assumption | Is the performance of the builder or operator backed by security that can be called without its consent (a ... |
| OBS_BUILDOP_008 | test | yes/no | OBS_BUILDOP_006 goes against its assumption | Are the rights under the contract, and under its bonds and guarantees, assigned to the lender, so that the ... |
<!-- build:end -->

A builder or operator in the sponsor's group is examined as a related party under [Related parties](CAS_RELATED_PARTY_001.md), which asks for the price and terms an outsider would get. A parent's guarantee given as security is weighed under [The guarantor's capacity](CAS_GUARANTOR_CAPACITY_001.md). Delay damages set against debt service are asked for power projects under [Construction](CAS_ENERGY_CONSTRUCTION_001.md), and the sponsor's own promise to finish the project under [Completion support](CAS_COMPLETION_SUPPORT_001.md).

## Limits and open questions

- **A record is a set of jobs.** A clean record needs every comparable job in the period found and examined. The firm's own references count only as reported until a client, a lender or an independent engineer confirms them, and a search that finds nothing counts only as far as it reached.
- **Net worth against the cap, not against the loss.** Three times the liability cap, five years and "about the same size" are indicative, and an institution can set its own.
- **A right to replace is not a replacement.** The contract can allow another firm to take over without one being available.
- **Pay or be replaced.** The condition is met by either remedy as worded, while the tests treat each as necessary. Whether both are needed is undecided.
- **Delay damages.** Whether damages for late completion would cover debt service in the meantime is asked only for power projects.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic is asked of each `builds` and `operates` relationship (FRAMEWORK.md, section 4). No question opens it: six checks are open at once, OBS_BUILDOP_003 for a builder only and OBS_BUILDOP_004 for an operator only. A no to OBS_BUILDOP_001 or OBS_BUILDOP_002 opens OBS_BUILDOP_007, a [mitigation check](../reference/mitigation-measure.md) and a transfer to whoever issued the security. A yes to OBS_BUILDOP_006 calls for an `owns`, `controls` or `member_of` relationship and opens OBS_BUILDOP_008. A test lost on OBS_BUILDOP_003, OBS_BUILDOP_004 or OBS_BUILDOP_005 opens no mitigation check. An earlier reading took OBS_BUILDOP_002, OBS_BUILDOP_003 and OBS_BUILDOP_005 for [risk signals](../reference/risk-signal.md), since the condition says "pay or be replaced". They stay [tests](../reference/test.md): no test opens on any of them, and the only checks that could settle what OBS_BUILDOP_002 or OBS_BUILDOP_005 shows are each other, both asked of every deal. A firm that cannot pay its damages, or cannot be replaced, is a finding in its own right, and a works split without one party answering for the whole is a finding against "bound to do it here". OBS_BUILDOP_001's own list of references is [reported only](../reference/reported-only.md) (paper, section 6). OBS_BUILDOP_008 is a reading of the security documents, for counsel where there is a view.

**History.** Since version 4.2.0 the descriptions of the two relationships say that they are for a firm that works for the owner under a contract (`bankability/CHANGES.md`, version 4.2.0). Version 5.0.0 gave the topic its statement type and basis, made OBS_BUILDOP_006 a risk signal tested by OBS_BUILDOP_008 (no longer a mitigation check), and added what not knowing means to each test (`bankability/CHANGES.md`, version 5.0.0).

**Open points.**

- Not built: a single test of whether a failing firm can be made to pay or be replaced. It would repeat OBS_BUILDOP_002, OBS_BUILDOP_005 and OBS_BUILDOP_007, and would hide a firm whose damages cannot be collected.
- The condition says "pay or be replaced", while OBS_BUILDOP_002 and OBS_BUILDOP_005 each go against it on their own. The condition is left as it is; whether the lender relies on both remedies is for the whole framework to decide.
- Delay damages against debt service are asked only in CAS_ENERGY_CONSTRUCTION_001 (OBS_ECON_004), though any `builds` relationship relies on them.
- OBS_BUILDOP_003 asks both for one party answering for the whole and for a fixed price and date; the price part bears also on the cost of construction.
- To confirm: OBS_BUILDOP_002, OBS_BUILDOP_003 and OBS_BUILDOP_005 as tests, not the risk signals an earlier reading took them for.
- To confirm: OBS_BUILDOP_006 as a risk signal, with OBS_BUILDOP_008 as its test rather than a mitigation check.
- To confirm: OBS_BUILDOP_008 as a test, and whether an assignment that takes effect only after a default under the loan should count as yes.
- To confirm: five years, "about the same size" and three times the liability cap as guides.

**Sources.** Methodology paper, sections 4, 5 and 6, and Annex A.1. FRAMEWORK.md, section 4. `bankability/CHANGES.md`, versions 4.2.0, 4.5.0 and 5.0.0.
