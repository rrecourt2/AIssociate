---
title: Country
about: CAS_COUNTRY_RISK_001
---

# Country

<!-- build:begin description -->
A sound business can still be prevented from paying abroad by the country it works in. The warning signs are a state struggling with its foreign debt, conflict or seizure reaching the region or sector, and transfers blocked or deposits converted. The topic also asks how quickly a foreign judgment can be collected there, and whether offshore collection accounts or political risk insurance give protection.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Condition:** Nothing in the country would stop a sound business from paying a foreign lender on time, or stop that lender from enforcing its claim there.
- **Assessment area:** Environment. **Asked of:** deal. **Ideally by:** Screening.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_VALUE_CHAIN_001 is `concessionaire`. A concession is granted by the state and can be taken back by it.
  - OBS_COLLATERAL_001 is `single_asset`. Security on one asset is worth only what the courts of its country will enforce.
- **Looked at again when a new source arrives:**
  - Credit rating report. A change in the rating of the state, or in its outlook, says the state's own position has moved.
  - Legal opinion. Local counsel's opinion can change the view on exchange controls and on enforcement.
  - Regulatory document. A new rule on exchange or on payments abroad can close a route that OBS_FX_CAPITAL_CONTROLS_001 found open.
- **Leads to:**
  - [Currency risk](CAS_FX_001.md), when OBS_COUNTRY_003 is yes. A state short of foreign currency usually has a currency that is falling.
  - [Security in law](CAS_SECURITY_LEGAL_001.md), when OBS_COUNTRY_005 is no. Where enforcement is slow or uncertain, the security has to be looked at asset by asset.
  - [The guarantor's capacity](CAS_GUARANTOR_CAPACITY_001.md), when OBS_COUNTRY_008 is yes. Where the protection is cover or a guarantee, the insurer or the guarantor that takes the risk must be able to pay, and must not fail with the country.
- **Checks:** 1 question, 5 tests, 2 mitigation checks. Conditional: 2 of 8.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_COUNTRY_001 | question | text |  | In which country is the borrower incorporated, in which are its main assets, and from which does it earn the ... |
| OBS_COUNTRY_003 | test | yes/no |  | Is the government of the country from which the loan is serviced in default on its foreign debt, ... |
| OBS_COUNTRY_006 | test | yes/no |  | In the last five years, has armed conflict or civil unrest stopped businesses from operating in the region ... |
| OBS_COUNTRY_004 | test | yes/no |  | In the last ten years, has the country delayed or blocked private payments abroad, frozen bank deposits, or ... |
| OBS_FX_CAPITAL_CONTROLS_001 | test | yes/no |  | Under the rules and the practice of today, do exchange controls or a shortage of foreign currency delay or ... |
| OBS_COUNTRY_005 | test | yes/no |  | Could a foreign lender obtain a judgment or an arbitral award against the borrower on the loan, have it ... |
| OBS_COUNTRY_007 | mitigation check | yes/no | OBS_COUNTRY_003 or OBS_COUNTRY_004 or OBS_FX_CAPITAL_CONTROLS_001 goes against its assumption | Is debt service paid from an account outside the country, into which buyers pay export proceeds or other ... |
| OBS_COUNTRY_008 | mitigation check | yes/no | OBS_COUNTRY_003 or OBS_COUNTRY_004 or OBS_FX_CAPITAL_CONTROLS_001 or OBS_COUNTRY_006 goes against its assumption | Is the lender protected against the event that the test found, by political risk insurance or a guarantee ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** OBS_COUNTRY_001 names the countries of incorporation, main assets and revenue. Three tests look at the record: the state's foreign debt (OBS_COUNTRY_003), conflict or seizure in five years (OBS_COUNTRY_006), and blocks on payments abroad in ten years (OBS_COUNTRY_004). Two look at the position today: exchange controls on debt service (OBS_FX_CAPITAL_CONTROLS_001) and enforcement within about three years (OBS_COUNTRY_005). OBS_COUNTRY_004, OBS_COUNTRY_006 and OBS_FX_CAPITAL_CONTROLS_001 are answered for each country the cash or the assets concern, and the reason names it. Any of the first four against its assumption asks for political risk cover or treatment as a preferred creditor (OBS_COUNTRY_008), which leads to [CAS_GUARANTOR_CAPACITY_001](CAS_GUARANTOR_CAPACITY_001.md) for the party that takes the risk. The three on transfer also ask for an account abroad (OBS_COUNTRY_007). OBS_COUNTRY_005 has no mitigation check. Its no leads to [CAS_SECURITY_LEGAL_001](CAS_SECURITY_LEGAL_001.md). A new rule on exchange or on payments abroad reopens the topic. The topic is asked of the deal and is due at screening, where the country is a fatal flaw (FRAMEWORK.md, section 9). OBS_COUNTRY_004 and OBS_FX_CAPITAL_CONTROLS_001 are due at the concept note, OBS_COUNTRY_005 at due diligence.

**In the paper's terms.** A [necessary condition](../reference/testable-statement.md), observed: the statement is a state of law and practice, and every test rests on registers, published records, documents and counsel's opinion (paper, section 5). The lender's repayment and recovery are at stake. OBS_COUNTRY_001 is [discovery](../reference/discovery.md). The other five are [tests](../reference/test.md). OBS_COUNTRY_003, OBS_COUNTRY_004 and OBS_COUNTRY_006 stay tests although a wrong answer leaves the statement possibly true: no test that a lender can answer shows that a state in default, a past block or a past conflict or seizure will not stop payments during the loan. OBS_FX_CAPITAL_CONTROLS_001 looks only at today's rules. OBS_COUNTRY_007 and OBS_COUNTRY_008 are [mitigation checks](../reference/mitigation-measure.md). An account abroad in OBS_COUNTRY_007 is a remedy for the share of debt service it covers. It does not change the country, so the answer to the test that opened it stays. Cover or a guarantee in OBS_COUNTRY_008 transfers the risk.

**What its tests can and cannot establish.** The statement speaks of the life of the loan, but its tests look at the state of the country today and its record. The record checks bear on the life of the loan only as base rates, and the best result is no contradiction within scope (paper, section 6, "What a test can establish"). The three record checks end in a search, which counts only with what was searched, where and when (paper, Annex A.3). OBS_FX_CAPITAL_CONTROLS_001 and OBS_COUNTRY_005 rest on a reading of law and practice, an [interpretation](../reference/information-and-inference.md), whose author the reason names. OBS_COUNTRY_005 records the time counsel gives in its reason, not as a number of its own.

**History.** The rebuild gave the topic its statement type and basis, gave every test an answer for not knowing, asked the transfer and conflict tests to be answered for each country concerned, said what follows once each mitigation check holds, led OBS_COUNTRY_008 to the capacity of the insurer or guarantor, and added a new rule on exchange as a reason for review (CHANGES.md, version 5.0.0).

**Open points.**

- Proposal not built: treat OBS_COUNTRY_003, OBS_COUNTRY_004 and OBS_COUNTRY_006 as risk signals. No test that a lender can answer would settle what they find: OBS_FX_CAPITAL_CONTROLS_001 looks only at today's rules.
- Proposal built in part: OBS_COUNTRY_004, OBS_COUNTRY_006 and OBS_FX_CAPITAL_CONTROLS_001 are answered for each country concerned and name it. One answer per country, kept apart, would need the structure of the deal.
- OBS_FX_CAPITAL_CONTROLS_001 asks about today's rules, not how they could change before maturity. A new rule reopens the topic instead.
- To confirm: that OBS_COUNTRY_003, OBS_COUNTRY_004 and OBS_COUNTRY_006, read on this page before as risk signals, go against the statement when they go wrong.
- To confirm: that treatment as a preferred creditor (OBS_COUNTRY_008) reads as generic. It is open to some lenders only.
- To confirm: the guide of about three years in OBS_COUNTRY_005. A no joins enforcement that never succeeds and enforcement slower than the guide, and the reason now says which.
- To confirm: the periods of five years in OBS_COUNTRY_006 and ten years in OBS_COUNTRY_004.
- To confirm: that the statement is a necessary condition, read as the law, practice and record of the country, and not a resilience assumption about what the country would do during the loan.
- To confirm: that OBS_COUNTRY_008 leads to [CAS_GUARANTOR_CAPACITY_001](CAS_GUARANTOR_CAPACITY_001.md) only for cover or a guarantee. The terms of a political risk policy (exclusions, waiting periods, how a claim is made) are tested nowhere.

**Sources.**

- Paper, section 4 (mitigation measures), section 5 (statement types), section 6 ("What a test can establish"), Annex A.3 (searches).
- FRAMEWORK.md, section 9 (screening).
- CHANGES.md, version 5.0.0.

