---
title: Country
about: CAS_COUNTRY_RISK_001
---

# Country

<!-- build:begin description -->
A sound business can still be prevented from paying abroad by the country it works in. The warning signs are a state struggling with its foreign debt, conflict or seizure reaching the region or sector, and transfers blocked or deposits converted. The topic also asks how quickly a foreign judgment can be collected there, and whether offshore collection accounts or political risk insurance give protection.
<!-- build:end -->

## What a country can do to a sound business

A loan to a business in another country carries two credits at once: the borrower's and the country's. A well-run company can have the money to pay and still fail to pay, because the central bank will not sell it foreign currency, because each transfer abroad waits weeks for an approval, or because a decree converts debts and deposits in foreign currency into local currency at a rate the state sets. These are the risks of transfer and convertibility, and they reach every borrower in the country at once. Conflict and expropriation work differently: they stop the business itself, by closing the region where its plant stands or by taking the plant.

The first step is to name the countries, and there is often more than one. A company may be incorporated in one, hold its main assets in a second and earn in a third, and the cash that services the loan may pass through a fourth. Each matters for a different reason: the country of the assets for conflict, seizure and enforcement, and the country of the revenue, with every country the cash passes through, for transfer. Working this out often teaches as much about the business as about the country: where its cash actually goes, which currency it earns, and which of its assets a court could reach.

## Reading the country's record

A sovereign rating summarises the state's ability to pay its own creditors. It is a useful start and an incomplete answer. A state in default, restructuring its debt or drawing emergency financing to meet its payments abroad usually rations foreign currency for everyone else, and that is the clearest warning. A regular programme with the International Monetary Fund is not in itself an emergency. A rating says less about whether the country has blocked private payments before, and a country that has done so within memory has the rules and the habit to do it again. What the rules require today, and how long a transfer really takes, are best learned from local counsel and from the business's own last payments abroad.

Enforcement is the other half. A lender that wins a judgment or an arbitral award must have it recognised where the borrower's assets are, and then collect. The useful question for counsel is how long contested enforcement by a foreign creditor has taken in recent cases, not how long the procedure says it should take.

## What protection changes, and what it leaves

Where a business earns in foreign currency, buyers can pay into an account outside the country, and debt service is paid from it before the money crosses the border. That protects the share of debt service the account covers, provided the country's rules allow proceeds to be held abroad. Political risk insurance, or a guarantee that names the risk, passes the loss to another party, whose own ability to pay then has to be examined. Some lenders are treated as preferred creditors, which rests on practice: it can help where a country restricts transfers, not against conflict or seizure. None of these changes the country.

In the Cedar Foods example the company has its plant and all its sales in Kenya, its revenue and its existing borrowings are all in shillings, and Kenya is the one country recorded for it. The loan it asks for is in euros. Every instalment would have to be converted from shillings into euros and, if the lender is abroad, sent out of the country, which puts exchange controls and transfer at the centre of the question. An account abroad offers little: Cedar has no export proceeds to collect outside the country.

## How the framework examines it

The condition has to hold, and it is examined from screening onwards, since a country that would stop payment is a fatal flaw. One question names the countries concerned. Five tests follow, and any one of them can contradict the condition on its own: three read the record (the state's foreign debt, conflict or seizure in five years, blocked payments in ten), and two read the position today (exchange controls, and enforcement within about three years). Two mitigation checks are asked only after an adverse answer: an account abroad after an adverse answer on the state's foreign debt, on blocked payments or on exchange controls, and insurance, a guarantee or treatment as a preferred creditor after any of those or after conflict or seizure. The tests on exchange controls and enforcement rest on counsel's reading of law and practice.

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

A state short of foreign currency usually has a currency that is falling, which [Currency risk](CAS_FX_001.md) examines. Where enforcement is slow or uncertain, [Security in law](CAS_SECURITY_LEGAL_001.md) looks at the security asset by asset. Where the protection is insurance or a guarantee, [The guarantor's capacity](CAS_GUARANTOR_CAPACITY_001.md) asks whether the insurer or the guarantor can pay and would not fail with the country. A state's record of cutting power tariffs, found under [Power: tariff and regulation](CAS_ENERGY_REGULATORY_001.md), leads here.

## Limits and open questions

- **The record and the life of the loan.** The condition speaks of the life of the loan, but the tests read the country today and its past. The record serves as a base rate, and the best a clean result can say is that nothing was found within what was searched, where and when.
- **Today's rules only.** The test on exchange controls asks about the rules and practice of today, not how they might change before maturity. A new rule on exchange or on payments abroad reopens the topic.
- **The periods are indicative.** About three years for enforcement, five years for conflict and seizure and ten for blocked payments are a guide, and an institution can set its own. A no on enforcement may mean that a foreign claim cannot be enforced at all or only that it takes longer, and the answer says which.
- **The terms of the protection.** Treatment as a preferred creditor is open to some lenders only. The terms of a political risk policy (its exclusions, its waiting periods, how a claim is made) are not examined anywhere in the framework.
- **Condition or assumption.** Whether the topic is a condition about the law, practice and record of the country, or an assumption about what the country would do during the loan, awaits confirmation.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** The topic is asked of the deal and is due at screening, where the country is a fatal flaw (FRAMEWORK.md, section 9); OBS_COUNTRY_004 and OBS_FX_CAPITAL_CONTROLS_001 are due at the concept note and OBS_COUNTRY_005 at due diligence. OBS_COUNTRY_001 is [discovery](../reference/discovery.md): every other check is answered for a country it names, and OBS_COUNTRY_004, OBS_COUNTRY_006 and OBS_FX_CAPITAL_CONTROLS_001 for each country the cash or the assets concern, a yes in any being a yes that names it. OBS_COUNTRY_003, OBS_COUNTRY_004 and OBS_COUNTRY_006 stay [tests](../reference/test.md) although an adverse answer leaves the condition possibly true: no test a lender can answer would show that a state in default, a past block or a past conflict will not stop payments during the loan, and OBS_FX_CAPITAL_CONTROLS_001 looks only at today's rules. OBS_COUNTRY_007 is a remedy for the share of debt service the account covers; it does not change the country, so the answer to the test that opened it stays. OBS_COUNTRY_008 transfers the risk, and leads to [CAS_GUARANTOR_CAPACITY_001](CAS_GUARANTOR_CAPACITY_001.md) for the party that takes it. OBS_COUNTRY_005 has no mitigation check; its no leads to [CAS_SECURITY_LEGAL_001](CAS_SECURITY_LEGAL_001.md), and the time counsel gives is recorded in the reason, not as a number of its own. OBS_FX_CAPITAL_CONTROLS_001 and OBS_COUNTRY_005 are an [interpretation](../reference/information-and-inference.md) whose author the reason names.

**History.** Version 5.0.0 gave the topic its statement type and basis, gave every test an answer for not knowing, asked the transfer and conflict tests to be answered for each country concerned, said what follows once each mitigation check holds, led OBS_COUNTRY_008 to the capacity of the insurer or guarantor, and added a new rule on exchange as a reason for review (`bankability/CHANGES.md`, version 5.0.0).

**Open points.**

- Proposal not built: treat OBS_COUNTRY_003, OBS_COUNTRY_004 and OBS_COUNTRY_006 as risk signals. No test that a lender can answer would settle what they find: OBS_FX_CAPITAL_CONTROLS_001 looks only at today's rules.
- Proposal built in part: OBS_COUNTRY_004, OBS_COUNTRY_006 and OBS_FX_CAPITAL_CONTROLS_001 are answered for each country concerned and name it. One answer per country, kept apart, would need the structure of the deal.
- OBS_FX_CAPITAL_CONTROLS_001 asks about today's rules, not how they could change before maturity. A new rule reopens the topic instead.
- To confirm: that OBS_COUNTRY_003, OBS_COUNTRY_004 and OBS_COUNTRY_006, read on this page before as risk signals, go against the condition when they go wrong.
- To confirm: that treatment as a preferred creditor (OBS_COUNTRY_008) reads as generic. It is open to some lenders only.
- To confirm: the guide of about three years in OBS_COUNTRY_005. A no joins enforcement that never succeeds and enforcement slower than the guide, and the reason now says which.
- To confirm: the periods of five years in OBS_COUNTRY_006 and ten years in OBS_COUNTRY_004.
- To confirm: that the condition is a necessary condition, read as the law, practice and record of the country, and not a resilience assumption about what the country would do during the loan.
- To confirm: that OBS_COUNTRY_008 leads to [CAS_GUARANTOR_CAPACITY_001](CAS_GUARANTOR_CAPACITY_001.md) only for cover or a guarantee. The terms of a political risk policy (exclusions, waiting periods, how a claim is made) are tested nowhere.

**Sources.** Methodology paper, section 4 (mitigation measures), section 5 (statement types), section 6 ("What a test can establish") and Annex A.3 (searches). FRAMEWORK.md, section 9 (screening). `bankability/CHANGES.md`, version 5.0.0.
