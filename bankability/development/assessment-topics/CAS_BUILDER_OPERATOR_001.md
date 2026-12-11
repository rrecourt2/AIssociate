---
title: Builder and operator
about: CAS_BUILDER_OPERATOR_001
---

# Builder and operator

<!-- build:begin description -->
A project not yet built, or without staff, depends on its contractors. The topic asks whether the builder or operator has done comparable work, can stand behind its liability and is firmly bound for long enough. It also asks whether bonds, retentions or a parent guarantee back it and the lender can call them directly, whether a failing firm can be replaced, and whether the sponsor owns it.
<!-- build:end -->

## How the framework examines it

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

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** It is asked of each `builds` and `operates` relationship (FRAMEWORK.md, section 4). No question opens it: six checks are open at once, OBS_BUILDOP_003 for a builder only and OBS_BUILDOP_004 for an operator only. A no to OBS_BUILDOP_001 or OBS_BUILDOP_002 opens OBS_BUILDOP_007, on callable security, and a yes to it leads to CAS_GUARANTOR_CAPACITY_001. A yes to OBS_BUILDOP_006, a firm in the sponsor's group, calls for an `owns`, `controls` or `member_of` relationship, leads to CAS_RELATED_PARTY_001 and opens OBS_BUILDOP_008, which asks whether the lender can enforce the contract and call its security itself. A test lost on OBS_BUILDOP_003, OBS_BUILDOP_004 or OBS_BUILDOP_005 opens no mitigation check.

**In the paper's terms.** A [necessary condition](../reference/testable-statement.md), observed: every test rests on contracts, accounts, registers and references. The lender's repayment is at stake. OBS_BUILDOP_001, OBS_BUILDOP_002, OBS_BUILDOP_003, OBS_BUILDOP_004, OBS_BUILDOP_005 and OBS_BUILDOP_008 are [tests](../reference/test.md). OBS_BUILDOP_006 is a [risk signal](../reference/risk-signal.md): a builder in the sponsor's group can still be made to pay, and OBS_BUILDOP_008 is the test it opens. OBS_BUILDOP_007 is a [mitigation check](../reference/mitigation-measure.md), a transfer to whoever issued the security. An earlier reading took OBS_BUILDOP_002, OBS_BUILDOP_003 and OBS_BUILDOP_005 for risk signals, since the statement says "pay or be replaced". They stay tests: no test opens on any of them, and the only ones that could settle what OBS_BUILDOP_002 or OBS_BUILDOP_005 shows are each other, both asked of every deal. A firm that cannot pay its damages, or cannot be replaced, is for the lender a finding in its own right. A works split without one party answering for the whole is a finding against "bound to do it here".

**What its tests can and cannot establish.** OBS_BUILDOP_001 speaks of a set: the firm's comparable jobs in five years. One called bond or unfinished job is a no, so a yes needs every such job found and examined, and the reason names them. Its own list of references is [reported only](../reference/reported-only.md), and a search that finds nothing counts only within its scope (paper, section 6); the note names the searches a lender can make. OBS_BUILDOP_002 sets net worth against the liability cap, not against the lender's loss; its note asks for the figures, so the margin shows. A yes to OBS_BUILDOP_005 does not show that another firm could take over. OBS_BUILDOP_008 is a reading of the security documents, for counsel where there is a view.

**History.** Since version 4.2.0 the descriptions of the two relationships say that they are for a firm that works for the owner under a contract (CHANGES.md, version 4.2.0). The rebuild gave the topic its statement type and basis, made OBS_BUILDOP_006 a risk signal tested by OBS_BUILDOP_008 (no longer a mitigation check), and added what not knowing means to each test (CHANGES.md, version 5.0.0).

**Open points.**

- Not built: a single test of whether a failing firm can be made to pay or be replaced. It would repeat OBS_BUILDOP_002, OBS_BUILDOP_005 and OBS_BUILDOP_007, and would hide a firm whose damages cannot be collected.
- The statement says "pay or be replaced", while OBS_BUILDOP_002 and OBS_BUILDOP_005 each go against it on their own. The statement is left as it is; whether the lender relies on both remedies is for the whole framework to decide.
- Delay damages against debt service are asked only in CAS_ENERGY_CONSTRUCTION_001 (OBS_ECON_004), though any `builds` relationship relies on them.
- OBS_BUILDOP_003 asks both for one party answering for the whole and for a fixed price and date; the price part bears also on the cost of construction.
- To confirm: OBS_BUILDOP_002, OBS_BUILDOP_003 and OBS_BUILDOP_005 as tests, not the risk signals an earlier reading took them for.
- To confirm: OBS_BUILDOP_006 as a risk signal, with OBS_BUILDOP_008 as its test rather than a mitigation check.
- To confirm: OBS_BUILDOP_008 as a test, and whether an assignment that takes effect only after a default under the loan should count as yes.
- To confirm: five years, "about the same size" and three times the liability cap as guides.

**Sources.**

- Paper, sections 4, 5 and 6, and Annex A.1.
- FRAMEWORK.md, section 4.
- CHANGES.md, versions 4.2.0, 4.5.0 and 5.0.0.
