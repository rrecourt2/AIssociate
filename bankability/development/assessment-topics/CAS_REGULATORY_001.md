---
title: Licences and regulation
about: CAS_REGULATORY_001
---

# Licences and regulation

<!-- build:begin description -->
Many businesses trade only under a licence, permit or concession, and for a bank or a concessionaire it is the business itself. The topic asks whether each is held in the right name, whether any expires before maturity or lapses on a change of control or on enforcement, and whether a regulator has acted against the business. Proposed rules that would raise costs or cap prices are weighed too.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Condition:** The party holds every licence, permit and concession it needs, and none will lapse, be withdrawn or be overtaken by a new rule before the loan is repaid.
- **Assessment area:** Environment. **Asked of:** borrower, repayment_source. **Ideally by:** Concept note.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_SECTOR_003 is yes. A supervised financial institution cannot trade for a day without its licence.
  - OBS_VALUE_CHAIN_001 is `concessionaire`. The concession is the business, and its terms say when the grantor can end it.
  - OBS_SECTOR_002 is `infrastructure`. Infrastructure is usually run under a licence or a concession from the state.
- **Looked at again when a new source arrives:**
  - Operational license. A new or renewed licence can carry a new expiry date and new conditions.
  - Regulatory document. A letter, a notice or an order from an authority bears directly on the statement.
  - Legal opinion. Counsel's review can find a licence that is missing or a condition that is not met.
- **Leads to:**
  - [Litigation and disputes](CAS_LITIGATION_001.md), when OBS_REG_003 is yes. A notice from a regulator can turn into proceedings.
  - [Security package](CAS_SECURITY_PACKAGE_001.md), when OBS_REG_006 is yes. A lender that cannot pass the licence to a buyer needs a direct agreement with the authority, or other security.
  - [Projections and downside](CAS_PROJECTIONS_001.md), when OBS_REG_004 is yes. A measure that raises costs or caps prices belongs in the lender's base case and its downside.
- **Checks:** 1 question, 5 tests, 2 risk signals, 1 mitigation check. Conditional: 6 of 9.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_REG_001 | question | yes/no |  | Does the party need a licence, a permit or a concession from an authority to carry on its main business? |
| OBS_REG_002 | test | yes/no |  | Does the party hold, in force today and in its own name, every licence, permit and concession that the law ... |
| OBS_REG_003 | test | yes/no | OBS_REG_001 is yes | In the last three years, has a regulator or a licensing authority sent the party a warning, a notice of ... |
| OBS_REG_005 | risk signal | yes/no | OBS_REG_001 is yes | Does any licence, permit or concession that the business depends on expire, or come up for renewal, before ... |
| OBS_REG_006 | test | yes/no | OBS_REG_001 is yes | Can any licence or concession be withdrawn, or does it need a fresh approval, when the ownership of the party ... |
| OBS_REG_004 | risk signal | yes/no |  | Has a law, a regulation or a change to licence terms been proposed, or passed but not yet brought into force, ... |
| OBS_REG_010 | test | yes/no | OBS_REG_004 goes against its assumption | Once the measure found under OBS_REG_004 is in force, could the party still lawfully carry on its main ... |
| OBS_REG_007 | test | yes/no | OBS_REG_005 goes against its assumption | Does the licence or the law give the party a right to renewal if it has met its conditions, or has the same ... |
| OBS_REG_008 | mitigation check | yes/no | OBS_REG_002 or OBS_REG_003 goes against its assumption | Has the authority concerned confirmed in writing that the breach is put right, or that the missing licence is ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** OBS_REG_001 asks whether a licence is needed. Its answer does not close the topic: OBS_REG_002, whether every required licence is held and in force, and OBS_REG_004, on pending rules, are asked whatever it says. Where OBS_REG_002 finds a required licence that the party said it did not need, OBS_REG_001 is answered again. A yes to OBS_REG_001 opens three more checks: notices of breach in three years (OBS_REG_003), expiry before maturity (OBS_REG_005) and withdrawal on a change of owner or on enforcement (OBS_REG_006), which leads to [CAS_SECURITY_PACKAGE_001](CAS_SECURITY_PACKAGE_001.md). An expiry asks whether renewal is a right or has always been granted (OBS_REG_007). A pending rule asks whether the party could still carry on its main business under it (OBS_REG_010), and leads to [CAS_PROJECTIONS_001](CAS_PROJECTIONS_001.md) for its effect on costs and prices. A missing licence or a breach asks OBS_REG_008, the authority's written confirmation that it is put right.

**In the paper's terms.** A [necessary condition](../reference/testable-statement.md), observed: the statement is a state of law, and every test rests on the licences, the authority's documents and counsel's reading (paper, section 5). The statement also speaks of the future (no lapse, withdrawal or new rule before repayment); the checks test it from what is in force and in preparation today. The lender's repayment and recovery are at stake. OBS_REG_001 is [discovery](../reference/discovery.md). OBS_REG_002, OBS_REG_003, OBS_REG_006, OBS_REG_007 and OBS_REG_010 are [tests](../reference/test.md). OBS_REG_005 and OBS_REG_004 are [risk signals](../reference/risk-signal.md): an expiry or a pending rule leaves the statement possibly true, and each opens the test that settles it (OBS_REG_007, OBS_REG_010), which counsel can answer by due diligence. OBS_REG_003 stays a test, though the page read it as a risk signal: a breach found by an authority is a breach of law, and it must show as a finding, not only as a reason to look closer. OBS_REG_006 stays a test: a licence that does not pass on enforcement fails the lender just when it relies on it, and the remedy, the authority's consent or a direct agreement, is a matter for the security. OBS_REG_007 was a mitigation check and is now the test of the expiry: a right to renewal does not limit the damage of a lapse, it shows that the expiry need not be one. OBS_REG_008 is a [mitigation check](../reference/mitigation-measure.md) and a remedy: once it holds for a missing licence, OBS_REG_002 is answered again on a new date, and the earlier answer is kept; a breach found under OBS_REG_003 stays on the record (paper, Annex A.1, rule 7).

**What its tests can and cannot establish.** The statement speaks of a finite set: the licences the law requires for the main business. A yes to OBS_REG_002 verifies it only with a full list from counsel or the authority's register, set against the licences held, and its note asks the reason to name that list ([test coverage](../reference/test-coverage.md); paper, section 6, "What a test can establish"). A yes resting on the party's word is [reported only](../reference/reported-only.md) (FRAMEWORK.md, section 8). OBS_REG_006, OBS_REG_007 and OBS_REG_010 rest on counsel's reading of the licence and the law, an [interpretation](../reference/information-and-inference.md) whose author the reason names. A record of renewals in OBS_REG_007 is weaker than a right, and says nothing of a licence in its first term. No test can show that a rule not yet proposed will not come; a new regulatory document reopens the topic instead. A yes or no to OBS_REG_005 hides the dates, which its note asks to record per licence.

**History.** The copy of version 3.0.0 asked OBS_REG_004 only when the industry was not regulated. Since 3.0.1 it is always asked (CHANGES.md, version 3.0.1). In version 4, OBS_REG_002 and OBS_REG_003 took over the questions of two dropped checks (CHANGES.md, version 4.0.1). The rebuild gave the topic its statement type and basis, made OBS_REG_005 and OBS_REG_004 risk signals with OBS_REG_007 and the new OBS_REG_010 as their tests, turned OBS_REG_007 from a mitigation check into a test, and asked OBS_REG_002 to name the list of required licences it was checked against (CHANGES.md, version 5.0.0).

**Open points.**

- Proposal not built: let a no to OBS_REG_002 also open OBS_REG_003, OBS_REG_005 and OBS_REG_006. A no to OBS_REG_002 where the party said it needs no licence shows OBS_REG_001 to be wrong; its note now says to answer OBS_REG_001 again, which opens them.
- Proposal built in part: OBS_REG_005 and OBS_REG_004 are risk signals. OBS_REG_003 stays a test: a breach found by an authority is a breach of law, and the authority's confirmation that it is put right (OBS_REG_008) answers it. OBS_REG_006 stays a test: no test in this topic can show that the authority would let the licence pass on enforcement.
- OBS_REG_006 bears on recovery after enforcement, not on the right to trade. Whether it belongs with the security is for the whole framework to decide.
- OBS_REG_004 asks about rules that raise costs or cap prices, which the statement does not name. Its test OBS_REG_010 takes only the right to carry on the business; the effect on margin goes to [CAS_PROJECTIONS_001](CAS_PROJECTIONS_001.md).
- The statement joins a state of law today with a statement about the life of the loan. Whether to split it is for the whole framework to decide.
- To confirm: OBS_REG_010, a new test, and its yardstick of the scale the lender's base case relies on.
- To confirm: OBS_REG_007 as the test of OBS_REG_005. A licence in its first term with renewal at the authority's discretion answers no, and the topic then has an adverse finding.
- To confirm: OBS_REG_005 and OBS_REG_004 as risk signals, which no longer give the topic an adverse finding on their own. A pending measure that only raises costs or caps prices now gives no adverse finding here, and is left to [CAS_PROJECTIONS_001](CAS_PROJECTIONS_001.md).
- To confirm: the statement type necessary condition and the basis observed, for a statement that also speaks of the life of the loan.

**Sources.**

- Paper, section 4 (mitigation measures), section 5 (statement types), section 6 ("What a test can establish"), Annex A.1 (rules 3, 5 and 7).
- CHANGES.md, versions 3.0.1, 4.0.1 and 5.0.0.
