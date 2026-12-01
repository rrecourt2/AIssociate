---
title: Country
about: CAS_COUNTRY_RISK_001
---

# Country

## What it is

The lender relies on the country letting a sound business turn its earnings into payments to a lender abroad, and on the country's courts enforcing the lender's claim. Exchange controls that delay or limit debt service abroad, or enforcement that takes years, show it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** Nothing in the country would stop a sound business from paying a foreign lender on time, or stop that lender from enforcing its claim there.
- **Pillar:** Environment. **Asked of:** deal. **Ideally by:** Screening.
- **Checks:** 1 question, 5 tests, 2 mitigants. With a condition of their own: 2 of 8.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_COUNTRY_001 | question | text |  | In which country is the borrower incorporated, in which are its main assets, and from which does it earn the ... |
| OBS_COUNTRY_003 | test | yes/no |  | Is the government of the country from which the loan is serviced in default on its foreign debt, ... |
| OBS_COUNTRY_006 | test | yes/no |  | In the last five years, has armed conflict or civil unrest stopped businesses from operating in the region ... |
| OBS_COUNTRY_004 | test | yes/no |  | In the last ten years, has the country delayed or blocked private payments abroad, frozen bank deposits, or ... |
| OBS_FX_CAPITAL_CONTROLS_001 | test | yes/no |  | Under the rules and the practice of today, do exchange controls or a shortage of foreign currency delay or ... |
| OBS_COUNTRY_005 | test | yes/no |  | Could a foreign lender obtain a judgment or an arbitral award against the borrower on the loan, have it ... |
| OBS_COUNTRY_007 | mitigant | yes/no | OBS_COUNTRY_003 or OBS_COUNTRY_004 or OBS_FX_CAPITAL_CONTROLS_001 goes against its assumption | Is debt service paid from an account outside the country, into which buyers pay export proceeds or other ... |
| OBS_COUNTRY_008 | mitigant | yes/no | OBS_COUNTRY_003 or OBS_COUNTRY_004 or OBS_FX_CAPITAL_CONTROLS_001 or OBS_COUNTRY_006 goes against its assumption | Is the lender protected against the event that the test found, by political risk insurance or a guarantee ... |
<!-- build:end -->

## What we know

**How it is tested today.** OBS_COUNTRY_001 names the countries of incorporation, main assets and revenue. Three tests look at the record: the state's foreign debt (OBS_COUNTRY_003), conflict or seizure in five years (OBS_COUNTRY_006), and blocks on payments abroad in ten years (OBS_COUNTRY_004). Two look at the position today: exchange controls on debt service (OBS_FX_CAPITAL_CONTROLS_001) and enforcement within about three years (OBS_COUNTRY_005). Any of the first four against its assumption asks for political risk cover or treatment as a preferred creditor (OBS_COUNTRY_008). The three on transfer also ask for an account abroad (OBS_COUNTRY_007). OBS_COUNTRY_005 has no mitigant. Its no leads to [CAS_SECURITY_LEGAL_001](CAS_SECURITY_LEGAL_001.md). The indicator is asked of the deal and is due at screening, where the country is a fatal flaw (FRAMEWORK.md, section 9). OBS_COUNTRY_004 and OBS_FX_CAPITAL_CONTROLS_001 are due at the concept note, OBS_COUNTRY_005 at due diligence.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed. OBS_COUNTRY_001 is [discovery](../concepts/discovery.md). OBS_COUNTRY_003, OBS_COUNTRY_004 and OBS_COUNTRY_006 are [risk signals](../concepts/risk-signal.md): a state in default, or a block within ten years, leaves the claim possibly true. OBS_FX_CAPITAL_CONTROLS_001 and OBS_COUNTRY_005 are [claim tests](../concepts/claim-test.md). OBS_COUNTRY_007 and OBS_COUNTRY_008 are [mitigant](../concepts/mitigant.md) tests. Cover or a guarantee in OBS_COUNTRY_008 transfers the risk. An account abroad in OBS_COUNTRY_007 is a remedy: it keeps the cash out of reach of the controls.

**What its tests can and cannot establish.** The claim speaks of the future: the best result is no contradiction within scope (paper, section 6, "What a test can establish"). The three record checks end in a search, which counts only with what was searched, where and when (paper, Annex A.3). OBS_COUNTRY_005 rests on counsel's view of recent cases, an [interpretation](../concepts/fact-and-interpretation.md). A yes or no hides how long a delay lasts.

## Assumptions and open points

- Proposal: treat OBS_COUNTRY_003, OBS_COUNTRY_004 and OBS_COUNTRY_006 as risk signals that ask the mitigants without marking the claim challenged.
- Proposal: answer each test for each country named in OBS_COUNTRY_001. One answer for the deal hides which country it concerns.
- OBS_FX_CAPITAL_CONTROLS_001 asks about today's rules, not how they could change before maturity.
- Treatment as a preferred creditor (OBS_COUNTRY_008) is open to some lenders only. To confirm it reads as generic.
- A no to OBS_COUNTRY_005 joins enforcement that never succeeds and enforcement slower than about three years. Only the first plainly contradicts the claim. To confirm the guide.

## Sources

- Paper, section 5 (claim types), section 6 ("What a test can establish"), Annex A.3 (searches).
- FRAMEWORK.md, section 9 (screening).

