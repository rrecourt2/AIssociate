---
title: Insurance
about: CAS_COVERAGE_001
---

# Insurance

<!-- build:begin description -->
Insurance turns a loss that would sink a business into one it can survive, if the cover is adequate and the insurer pays. The policies in force are set against the cost of rebuilding and of lost profit, and their exclusions are read. The topic also asks how large an uninsured loss could be absorbed, how strong the insurer is, and how past claims were handled.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Assumption:** A loss the party could not absorb is insured, and the insurer would pay.
- **Assessment area:** Business. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, observed.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Matters more when:**
  - OBS_COLLATERAL_001 is `single_asset`. One uninsured loss would take both the cash flow and the security.
  - OBS_SECTOR_001 is `project`. A single project has no other business to carry it through a loss.
- **Looked at again when a new source arrives:**
  - Insurance policy. Policies are renewed each year, and the cover can change at each renewal.
  - Insurance broker report. A broker's report can show gaps, unpaid premiums or a change of insurer.
- **Checks:** 3 questions, 4 tests, 3 risk signals. Conditional: 8 of 10.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_INS_001 | question | yes/no |  | Does the party hold insurance? |
| OBS_INS_002 | question | choice | OBS_INS_001 is yes | Which kinds of insurance does the party hold? |
| OBS_INS_005 | test | yes/no |  | Do the policy schedules, or a confirmation from the insurer or the broker, show that the party's policies are ... |
| OBS_INS_003 | risk signal | yes/no | OBS_INS_001 is yes | Do the sums insured cover the cost of replacing the party's operating assets as new, and at least twelve ... |
| OBS_INS_004 | risk signal | yes/no | OBS_INS_001 is yes | Do the policies exclude, or leave uninsured, a peril that could stop the party's operations at its sites (for ... |
| OBS_INS_008 | test | yes/no | OBS_INS_003 or OBS_INS_004 goes against its assumption | If the party's largest site, or the sites that one event of a peril left uninsured could strike, suffered a ... |
| OBS_INS_010 | question | number | OBS_INS_008 is answered | In the case of OBS_INS_008, what is the largest uninsured loss the party could carry and still pay its debt ... |
| OBS_INS_006 | test | yes/no | OBS_INS_001 is yes | Is the insurer that carries the property and business interruption cover rated investment grade for financial ... |
| OBS_INS_007 | risk signal | yes/no | OBS_INS_001 is yes | In the last five years, has an insurer refused a claim by the party, paid less than was claimed after a ... |
| OBS_INS_009 | test | yes/no | OBS_INS_007 goes against its assumption | For each refusal, reduction, cancellation or refusal to renew found in OBS_INS_007, do the policies in force ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** The topic applies to a corporate or a project credit (OBS_SECTOR_001). OBS_INS_001 opens the topic. OBS_INS_005, on policies in force and paid, does not wait for it, so the topic cannot close on one answer (FRAMEWORK.md, section 6): a party with no policy answers it no. A yes to OBS_INS_001 opens OBS_INS_002, on the kinds held, and four checks: sums insured against replacement cost and a year of gross profit (OBS_INS_003), an excluded peril (OBS_INS_004), the insurer's strength (OBS_INS_006) and refused claims or cancelled cover (OBS_INS_007). A shortfall in OBS_INS_003 or an uninsured peril in OBS_INS_004 opens OBS_INS_008: after a total loss of the largest site, or of the sites that one event of that peril could strike, could the party still pay its debt service of the next twelve months from its cash flow less the uninsured part, its unrestricted cash and the lines it could still draw? OBS_INS_010 records the point of failure of that case, the largest uninsured loss the party could carry. A yes to OBS_INS_007 opens OBS_INS_009: whether the cover in force today insures the kind of loss that was refused, with the cause gone and the history told to the present insurers; a claim refused for fraud or a false statement by the party answers it no. No mitigation check follows an adverse finding.

**In the paper's terms.** The framework holds a [resilience assumption](../reference/testable-statement.md), observed, with the lender's repayment at stake: "a loss the party could not absorb" and "the insurer would pay" say what a large loss would do, and a gap in cover shows how the loan might fail, not that it cannot be repaid. Policies, valuations, ratings and claims records settle most of its tests. OBS_INS_008 is the one test of the other basis, a calculation on the case it names (paper, Example A). OBS_INS_001, OBS_INS_002 and OBS_INS_010 are [questions](../reference/discovery.md). OBS_INS_005, OBS_INS_008, OBS_INS_006 and OBS_INS_009 are [tests](../reference/test.md). OBS_INS_003 and OBS_INS_004 are [risk signals](../reference/risk-signal.md) that both name OBS_INS_008: the statement is about a loss the party could not absorb, so a gap in cover leaves it true where the party could carry the gap (paper, section 4: one test for exposures to one risk driver). OBS_INS_007 is a risk signal that names OBS_INS_009: an earlier refusal or cancellation says nothing of the present insurers unless its cause is still there or was hidden from them. An earlier reading also took OBS_INS_006 for a risk signal. It stays a test: its question already counts rated reinsurers, and showing that an unrated insurer that keeps the risk could pay a large claim needs a review of its capital that a lender does not usually have. Insurance is itself a transfer (paper, section 4), so the topic tests a [mitigation check](../reference/mitigation-measure.md) that other topics lean on, such as OBS_OPS_MIT_002 in [CAS_OPERATIONS_001](CAS_OPERATIONS_001.md).

**What its tests can and cannot establish.** Full [test coverage](../reference/test-coverage.md) needs the sites, their hazards and the liabilities, each set against every policy's exclusions and deductibles. OBS_INS_008 sizes what the party could absorb only once a gap in cover has been found; where OBS_INS_003 and OBS_INS_004 find none, replacement cost and a year of gross profit remain the proxies. Its case is the largest site, the most underinsured site, or the sites one event of an uninsured peril could strike, against twelve months of debt service: debt service beyond twelve months is not tested, and the timing of the insurer's payment is not modelled. Liability cover has no test of its limit. OBS_INS_009 is a judgment on each refusal or cancellation found, and a yes needs each one examined.

**History.** The rebuild gave the topic a statement type and a basis, made OBS_INS_003 and OBS_INS_004 risk signals tested by the new OBS_INS_008 with its point of failure in OBS_INS_010, made OBS_INS_007 a risk signal tested by the new OBS_INS_009, and said what not knowing means for OBS_INS_004, OBS_INS_005, OBS_INS_006 and OBS_INS_007 (CHANGES.md, version 5.0.0).

**Open points.**

- OBS_OPS_MIT_002 in [CAS_OPERATIONS_001](CAS_OPERATIONS_001.md) asks nearly what OBS_INS_003 asks, for one site and for the time a rebuild takes, and leads here. To confirm whether one answer should serve both.
- A [reassessment](../reference/reassessment.md) at each renewal date that OBS_INS_005 records was proposed. Not built: a renewal brings a new policy schedule, which the existing reopening trigger on a new insurance policy already names.
- To confirm: the statement type, a resilience assumption. It could be read as a necessary condition where the lender makes cover in force a condition of the loan; that is a policy for the decision, and the statement as worded turns on what a loss would do.
- To confirm: OBS_INS_008 as a new test, with a total loss of the largest site and twelve months of debt service as its guide case, and OBS_INS_003 and OBS_INS_004 as the risk signals that open it. Many lenders require full reinstatement cover whatever the party's cash; that is a policy for the decision, not a finding of this topic.
- To confirm: OBS_INS_009 as a new test, and OBS_INS_007 as the risk signal that opens it. Where there is no insurance adviser, the analyst judges on a letter from the party's own broker.
- To confirm: that OBS_INS_006 stays a test, though an earlier reading took it for a risk signal: no test that a lender could usually answer would show an unrated insurer able to pay a large claim.
- To confirm: whether a year of gross profit and investment grade are the guides a lender uses.

**Sources.**

- Paper, sections 4, 5 and 6, and Example A.
- FRAMEWORK.md, section 6.
- CHANGES.md, version 5.0.0.

