---
title: Insurance
about: CAS_COVERAGE_001
---

# Insurance

<!-- build:begin description -->
Insurance turns a loss that would sink a business into one it can survive, if the cover is adequate and the insurer pays. The policies in force are set against the cost of rebuilding and of lost profit, and their exclusions are read. The topic also asks how large an uninsured loss could be absorbed, how strong the insurer is, and how past claims were handled.
<!-- build:end -->

## What a policy schedule does not show

A business can hold a full set of policies and still be badly exposed. The first gap is the sum insured. Property cover is often set at book value or at a figure carried forward from an earlier year, while what a total loss costs is the price of rebuilding and re-equipping the site as new today. Under many policies an insurer that finds the sum insured below the value cuts every claim in the same proportion, so the shortfall reaches partial losses too. The same applies to business interruption cover: it pays lost gross profit for an indemnity period, and if rebuilding and restarting would take eighteen months, twelve months of cover leaves six to the business.

The second gap is in the exclusions and deductibles. A policy that excludes flood is of little use to a plant on a flood plain, and in some regions riot, political violence or earthquake are the perils that matter most and the ones most often left out. A deductible larger than the cash the business holds works much like an exclusion. The useful reading starts from the hazards of the sites and the sector and then looks for each of them in the wording, not the other way round.

The third gap is whether the insurer would pay. A local insurer that keeps a large risk on its own books may be unable to meet a total loss, whatever the policy says; one that passes the risk on to strongly rated reinsurers can, especially where the insured can claim from the reinsurers directly. And an insurer's past conduct towards the business tells something: a claim refused, reduced after a dispute or a policy not renewed matters if its cause is still there, or if the present insurers were never told of it, which in many countries lets an insurer refuse a claim or cancel the cover.

## How large a gap the business could carry

A gap in cover is a reason to size it, not yet a finding. Suppose a packaging plant whose replacement cost is 50 million is insured for 40 million, with twelve months of business interruption cover against eighteen months to rebuild and a gross profit of 12 million a year. A total loss would leave the business with 10 million of rebuilding and 6 million of lost profit uninsured, 16 million in all. Its operating cash flow last year was 8 million, it holds 3 million in free cash and can still draw 2 million on committed lines, and its debt service over the next twelve months is 5 million. It could carry an uninsured loss of 8 million and still pay its lenders, so this one is twice what it could carry. Raising the sum insured to 50 million and extending the indemnity period to eighteen months closes the gap for the price of a higher premium, which is usually the cheapest remedy available. Where full cover cannot be had, as for some perils in some regions, a reserve, a parent's support or a different structure has to carry what is left.

## How the framework examines it

The assumption is tested mostly on policies, valuations, ratings and claims records. Two tests are asked where the business holds insurance: whether the insurer, or its reinsurers, is rated investment grade, and, after a refused claim or cancelled cover, whether today's cover would pay that kind of loss. A third, whether policies are in force and paid, is asked of every party. Cover below replacement cost and a peril left uninsured are risk signals that open the one calculated test: could the business service its debt for twelve months after a total loss of its largest site, from its cash flow less the uninsured part, its free cash and its undrawn lines? A question records the largest loss it could carry. The test on past refusals is a judgment. There is no mitigation check.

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

The cover for a site or line on which the output depends is asked first under [Operations](CAS_OPERATIONS_001.md), and the condition of the insured assets, which sets what a loss is likely to cost, under [Operating assets](CAS_ASSET_CONDITION_001.md). Whether the insurance of an asset given as security is enough and pays to the lender is examined under [Asset given as security](CAS_SECURITY_ASSET_001.md). The free cash and committed lines counted in the loss case are those examined under [Liquidity](CAS_LIQUIDITY_001.md).

## Limits and open questions

- **One case, twelve months.** The loss case is the largest site, the most underinsured site, or the sites one event of an uninsured peril could strike, against twelve months of debt service. Debt service beyond that is not tested, and the time an insurer takes to pay is not modelled.
- **Where no gap is found, the proxies stand.** Without a shortfall or an uninsured peril, replacement cost and a year of gross profit are the measure, and nothing sizes what the business could absorb.
- **Liability cover has no test of its limit.** Full coverage would set every site, its hazards and the liabilities against each policy's exclusions and deductibles.
- **Policy for the decision.** Many institutions require full reinstatement cover, or cover in force as a condition of the loan, whatever the business could carry. That is their policy, not a finding of this topic. Twelve months of lost profit and investment grade are indicative thresholds.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** A [resilience assumption](../reference/testable-statement.md), observed: a gap in cover shows how the loan might fail, not that it cannot be repaid. OBS_INS_001 opens the topic; OBS_INS_005 does not wait for it, so the topic cannot close on one answer (`bankability/FRAMEWORK.md`, section 6), and a party with no policy answers it no. OBS_INS_003 and OBS_INS_004 are [risk signals](../reference/risk-signal.md) that both name OBS_INS_008, the one test of the other basis, a calculation on the case it names (paper, Example A; section 4: one test for exposures to one risk driver). OBS_INS_010 records its point of failure. OBS_INS_007 is a risk signal that names OBS_INS_009: an earlier refusal says nothing of the present insurers unless its cause remains or was hidden from them; a refusal for fraud or a false statement answers OBS_INS_009 no. An earlier reading also took OBS_INS_006 for a risk signal. It stays a [test](../reference/test.md): its question already counts rated reinsurers, and showing that an unrated insurer that keeps the risk could pay needs a review of its capital that a lender does not usually have. Insurance is itself a transfer (paper, section 4), so the topic tests a [mitigation check](../reference/mitigation-measure.md) that other topics lean on, such as OBS_OPS_MIT_002 in [CAS_OPERATIONS_001](CAS_OPERATIONS_001.md). Full [test coverage](../reference/test-coverage.md) needs the sites, their hazards and the liabilities set against every policy.

**History.** Version 5.0.0 gave the topic a statement type and a basis, made OBS_INS_003 and OBS_INS_004 risk signals tested by the new OBS_INS_008 with its point of failure in OBS_INS_010, made OBS_INS_007 a risk signal tested by the new OBS_INS_009, and said what not knowing means for OBS_INS_004, OBS_INS_005, OBS_INS_006 and OBS_INS_007 (`bankability/CHANGES.md`, version 5.0.0).

**Open points.**

- OBS_OPS_MIT_002 in [CAS_OPERATIONS_001](CAS_OPERATIONS_001.md) asks nearly what OBS_INS_003 asks, for one site and for the time a rebuild takes, and leads here. To confirm whether one answer should serve both.
- A [reassessment](../reference/reassessment.md) at each renewal date that OBS_INS_005 records was proposed. Not built: a renewal brings a new policy schedule, which the existing reopening trigger on a new insurance policy already names.
- To confirm: the statement type, a resilience assumption. It could be read as a necessary condition where the lender makes cover in force a condition of the loan; that is a policy for the decision, and the assumption as worded turns on what a loss would do.
- To confirm: OBS_INS_008 as a new test, with a total loss of the largest site and twelve months of debt service as its guide case, and OBS_INS_003 and OBS_INS_004 as the risk signals that open it. Many lenders require full reinstatement cover whatever the party's cash; that is a policy for the decision, not a finding of this topic.
- To confirm: OBS_INS_009 as a new test, and OBS_INS_007 as the risk signal that opens it. Where there is no insurance adviser, the analyst judges on a letter from the party's own broker.
- To confirm: that OBS_INS_006 stays a test, though an earlier reading took it for a risk signal: no test that a lender could usually answer would show an unrated insurer able to pay a large claim.
- To confirm: whether a year of gross profit and investment grade are the guides a lender uses.

**Sources.** Methodology paper, sections 4, 5 and 6, and Example A. `bankability/FRAMEWORK.md`, section 6. `bankability/CHANGES.md`, version 5.0.0.
