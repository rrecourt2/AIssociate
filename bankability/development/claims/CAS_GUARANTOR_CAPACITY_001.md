---
title: The guarantor's capacity
about: CAS_GUARANTOR_CAPACITY_001
---

# The guarantor's capacity

## What it is

The lender relies on the guarantor having means of its own to pay the guaranteed amount in time once the borrower has failed. Means that cannot become cash in time, or that would fail together with the borrower, show it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The guarantor can pay the guaranteed amount when it is called, and would not fail for the same reason as the borrower.
- **Pillar:** Links. **Asked of:** guarantor. **Ideally by:** Due diligence.
- **Checks:** 3 questions, 6 tests. With a condition of their own: 3 of 9.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_GTOR_001 | question | choice |  | What kind of guarantor is this: a company, a natural person, a bank or insurer, or a government or public ... |
| OBS_GTOR_002 | question | number |  | What is the guarantor's net worth (all it owns less all it owes), leaving out its shares in the borrower and ... |
| OBS_GTOR_003 | test | yes/no |  | Could the guarantor pay the full guaranteed amount within 90 days of a demand, from cash, committed credit ... |
| OBS_GTOR_004 | test | yes/no |  | Do the guarantees, sureties and other contingent liabilities that the guarantor has already given, added to ... |
| OBS_GTOR_005 | test | yes/no |  | Leaving out everything that comes from the borrower and the companies the borrower controls (dividends, fees, ... |
| OBS_GTOR_006 | test | yes/no | OBS_GTOR_001 is `company`; or OBS_GTOR_001 is `person`; or OBS_GTOR_001 is `public_body` | Do the guarantor's latest accounts (for a person: a list of assets with the register or account that shows ... |
| OBS_GTOR_007 | test | choice |  | When a guarantee given by the guarantor was called in the past, or a company it stood behind ran short of ... |
| OBS_GTOR_008 | test | yes/no | OBS_GTOR_001 is `person` | Are the assets that the guarantor has named as its means to pay held in the guarantor's own name alone, and ... |
| OBS_GTOR_009 | question | choice | OBS_GTOR_001 is `bank_or_insurer` | What is the guarantor's credit rating from a rating agency? |
<!-- build:end -->

## What we know

**How it is tested today.** The claim is asked of each guarantor, the role a `guarantees`, `supports` or `completion_support` link gives, and follows the [perimeter](../concepts/perimeter.md) (FRAMEWORK.md, section 5). OBS_GTOR_001 opens it: the kind of guarantor decides whether OBS_GTOR_006, OBS_GTOR_008 or OBS_GTOR_009 is asked. OBS_GTOR_003, OBS_GTOR_004, OBS_GTOR_005 and OBS_GTOR_007 have no condition. A no to OBS_GTOR_005 leads to [the repayment thesis](../claims/CAS_REPAYMENT_THESIS_001.md). There is no mitigant.

**In the paper's terms.** Our reading: a [robustness claim](../concepts/claim.md), observed and modelled: the guarantor still pays under the shock that made the borrower fail. The lender's second way out is at stake. OBS_GTOR_001, OBS_GTOR_002 and OBS_GTOR_009 are [discovery](../concepts/discovery.md). OBS_GTOR_003 is the one [claim test](../concepts/claim-test.md). The other five tests are [risk signals](../concepts/risk-signal.md). Other guarantees may not all be called at once (OBS_GTOR_004), a past refusal speaks to willingness, not means (OBS_GTOR_007), and with few free assets (OBS_GTOR_006) or assets in another's name (OBS_GTOR_008) cash and credit lines may still pay. For OBS_GTOR_005, in the paper's example of a parent that lives off the borrower, the dependency is not proof of joint failure and calls for a joint cash-flow test (paper, Annex A.5). Today an adverse answer to each marks the claim challenged.

**What its tests can and cannot establish.** OBS_GTOR_003 reads the latest accounts, not the guarantor's position on the day of the call. Full [coverage](../concepts/coverage.md) of OBS_GTOR_004 needs a complete list of guarantees given, and a person's appear in no accounts. A yes to OBS_GTOR_005 hides a guarantor in the borrower's own market.

**History.** A person is a subject of its own, asked six indicators, this one among them (CHANGES.md, version 4.1.0). A guarantee of existing debt gives no role, so nothing examines its giver (CHANGES.md, "Known gaps").

## Assumptions and open points

- Proposal: a claim test that runs the guarantor's cash flow in the borrower's downside case, opened by OBS_GTOR_005.
- Proposal: give OBS_GTOR_009 a reference point that each institution sets in its own layer.
- Proposal: mark OBS_GTOR_006 and OBS_GTOR_008 as risk signals with OBS_GTOR_003 in `tested_by`.
- Proposal: a mitigant, such as cash collateral, asked after OBS_GTOR_003 has gone against the claim.
- No check records the most the giver of a `supports` link can be made to pay. To confirm how "the guaranteed amount" is read then.

## Sources

- Paper, sections 5 and 6, and Annex A.5.
- FRAMEWORK.md, section 5.
- CHANGES.md, version 4.1.0 and "Known gaps".

