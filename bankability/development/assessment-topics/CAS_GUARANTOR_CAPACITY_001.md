---
title: The guarantor's capacity
about: CAS_GUARANTOR_CAPACITY_001
---

# The guarantor's capacity

## What it is

The lender relies on the guarantor having means of its own to pay the guaranteed amount in time once the borrower has failed. Means that cannot become cash in time, or that would fail together with the borrower, show it wrong.

## At a glance

<!-- build:begin glance -->
- **Testable statement:** The guarantor can pay the guaranteed amount when it is called, and would not fail for the same reason as the borrower.
- **Assessment area:** Relationships. **Asked of:** guarantor. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, observed.
- **Checks:** 3 questions, 6 tests, 1 risk signal. With a condition of their own: 4 of 10.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_GTOR_001 | question | choice |  | What kind of guarantor is this: a company, a natural person, a bank or insurer, or a government or public ... |
| OBS_GTOR_002 | question | number |  | What is the guarantor's net worth (all it owns less all it owes), leaving out its shares in the borrower and ... |
| OBS_GTOR_003 | test | yes/no |  | Could the guarantor pay the full guaranteed amount within 90 days of a demand, from cash, committed credit ... |
| OBS_GTOR_004 | test | yes/no |  | Do the guarantees, sureties and other contingent liabilities that the guarantor has already given, added to ... |
| OBS_GTOR_005 | risk signal | yes/no |  | Leaving out everything that comes from the borrower and the companies the borrower controls (dividends, fees, ... |
| OBS_GTOR_006 | test | yes/no | OBS_GTOR_001 is `company`; or OBS_GTOR_001 is `person`; or OBS_GTOR_001 is `public_body` | Do the guarantor's latest accounts (for a person: a list of assets with the register or account that shows ... |
| OBS_GTOR_007 | test | choice |  | When a guarantee given by the guarantor was called in the past, or a company it stood behind ran short of ... |
| OBS_GTOR_008 | test | yes/no | OBS_GTOR_001 is `person` | Are the assets that the guarantor has named as its means to pay held in the guarantor's own name alone, and ... |
| OBS_GTOR_010 | test | yes/no | OBS_GTOR_005 goes against its assumption | If the borrower's cash flow fell far enough for it to miss a payment on the loan, and what the guarantor ... |
| OBS_GTOR_009 | question | choice | OBS_GTOR_001 is `bank_or_insurer` | What is the guarantor's credit rating from a rating agency? |
<!-- build:end -->

## What we know

**How it is tested today.** The topic is asked of each guarantor, the role a `guarantees`, `supports` or `completion_support` relationship gives, and follows the [repayment scope](../reference/analysis-scope.md) (FRAMEWORK.md, section 5). OBS_GTOR_001 opens it: the kind of guarantor decides whether OBS_GTOR_006, OBS_GTOR_008 or OBS_GTOR_009 is asked. OBS_GTOR_003, OBS_GTOR_004, OBS_GTOR_005 and OBS_GTOR_007 have no condition. A no to OBS_GTOR_005 opens OBS_GTOR_010, the guarantor's cash flow in the case in which the borrower fails; a no to OBS_GTOR_010 leads to [the repayment thesis](CAS_REPAYMENT_THESIS_001.md). A no to OBS_GTOR_003 leads to [the guarantee](CAS_GUARANTEE_001.md), whose OBS_GUARANTEE_MIT_001 asks about cash collateral or a standby letter of credit behind it. There is no mitigation check here. A new financial model reopens the topic.

**In the paper's terms.** A [resilience assumption](../reference/testable-statement.md), observed: the guarantor still pays when it is called, under the shock that made the borrower fail. The lender's secondary source of repayment is at stake. Its tests read the guarantor's accounts, lists and registers, except OBS_GTOR_010, which is modelled. OBS_GTOR_001, OBS_GTOR_002 and OBS_GTOR_009 are [discovery](../reference/discovery.md). OBS_GTOR_005 is a [risk signal](../reference/risk-signal.md): a guarantor that lives on the borrower is exposed, but the dependency is not proof of joint failure (paper, Annex A.5), so it opens the joint cash-flow test OBS_GTOR_010. OBS_GTOR_003, OBS_GTOR_004, OBS_GTOR_006, OBS_GTOR_007, OBS_GTOR_008 and OBS_GTOR_010 are [tests](../reference/test.md). An earlier reading took OBS_GTOR_004, OBS_GTOR_006, OBS_GTOR_007 and OBS_GTOR_008 as risk signals. They stay tests: the only test that would settle them, OBS_GTOR_003, is asked of every guarantor anyway and already counts the other guarantees that could be called at once, and no test can show that a guarantor which walked away before (OBS_GTOR_007) will not do so again.

**What its tests can and cannot establish.** OBS_GTOR_003 reads the latest accounts, not the guarantor's position on the day of the call; its reason records the amount found and the guaranteed amount, so the margin shows. Full [test coverage](../reference/test-coverage.md) of OBS_GTOR_004 needs a complete list of guarantees given, and a person's appear in no accounts. OBS_GTOR_010 holds or fails under the case it takes, and stays open where no case has been run. A yes to OBS_GTOR_005 can hide a guarantor in the borrower's own market; OBS_GTOR_010 can then be answered too, but nothing opens it. OBS_GTOR_007 tests willingness, which the statement does not state.

**History.** A person is an entity of its own, asked six topics, this one among them (CHANGES.md, version 4.1.0). A guarantee of existing debt gives no role, so nothing examines its giver (CHANGES.md, "Known gaps"). The rebuild gave the topic its statement type and basis, made OBS_GTOR_005 a risk signal that opens the new joint cash-flow test OBS_GTOR_010, and gave the tests what not knowing means (CHANGES.md, version 5.0.0).

## Assumptions and open points

- Not built: a reference point for OBS_GTOR_009. The minimum rating a lender accepts is its own policy, which the framework keeps apart from the evidence (paper, section 5).
- Not built: making OBS_GTOR_006 and OBS_GTOR_008 risk signals with OBS_GTOR_003 in `follow_up_test_ids`. OBS_GTOR_003 is asked of every guarantor anyway, so it is not a test that they open.
- Not built: a mitigation check here, such as cash collateral. OBS_GUARANTEE_MIT_001 asks it under [the guarantee](CAS_GUARANTEE_001.md); its condition does not yet name OBS_GTOR_003 or OBS_GTOR_010.
- No check records the most the giver of a `supports` relationship can be made to pay. To confirm how "the guaranteed amount" is read then.
- Where the guarantor is the secondary source of repayment, OBS_GTOR_010 and OBS_WAYOUT_006 can rest on one case; the note of OBS_GTOR_010 lets it take the reason for failure named under OBS_WAYOUT_006. Whether the two should share one case formally is for the whole framework.
- To confirm: OBS_GTOR_010, its case (a shock that makes the borrower miss a payment, with the guarantor's income from it cut to match, and no dividends where the loan then stops payments to the owners), the 90 days and the twelve months, and that a lender can get a guarantor's cash-flow forecast by due diligence, a person's included.
- To confirm: that OBS_GTOR_005 is a risk signal, and that a no to it no longer by itself gives the topic an adverse finding.
- To confirm: that OBS_GTOR_004, OBS_GTOR_006, OBS_GTOR_007 and OBS_GTOR_008 stay tests although an earlier reading took them as risk signals, and whether OBS_GTOR_007, which tests willingness, belongs with the guarantee instead.

## Sources

- Paper, sections 4, 5 and 6, Annex A.1 and Annex A.5.
- FRAMEWORK.md, section 5.
- CHANGES.md, version 4.1.0, version 5.0.0 and "Known gaps".

