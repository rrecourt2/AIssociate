---
title: Related parties
about: CAS_RELATED_PARTY_001
---

# Related parties

## What it is

The lender relies on the party it counts on not to lose cash or value to its owners, its managers and the companies they control. A price that favours a related party, a loan to one that cannot be got back, or a business moved out at a price the owners set shows it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** Dealings with related parties take no cash or value out of the party that the lender counts on.
- **Pillar:** Links. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Checks:** 3 questions, 7 tests. With a condition of their own: 7 of 10.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_RP_001 | question | yes/no |  | Does the party buy from, sell to, lend to, borrow from, guarantee for or share costs with related parties ... |
| OBS_RP_006 | question | choice | OBS_RP_001 is yes | What kinds of dealings does the party have with related parties? |
| OBS_RP_002 | question | number | OBS_RP_001 is yes | What is the total yearly value of the party's dealings with related parties (sales, purchases, fees, rents ... |
| OBS_RP_003 | test | yes/no | OBS_RP_001 is yes | Are the prices and terms of the party's dealings with related parties the same as it gets, or would get, from ... |
| OBS_RP_004 | test | yes/no | OBS_RP_001 is yes | Must each dealing with a related party be approved by directors or shareholders who have no interest in it, ... |
| OBS_RP_EXPOSURE_001 | test | number | OBS_RP_001 is yes | What do related parties owe the party (loans, advances and trade receivables), as a percentage of its ... |
| OBS_RP_PEAK_001 | test | number | OBS_RP_006 is `loans_given` | What was the highest balance of loans and advances that related parties owed the party during the last ... |
| OBS_RP_DEMAND_001 | test | choice | OBS_RP_006 is `loans_given` | Can the party call back what it has lent to related parties, and could they pay? |
| OBS_RP_005 | test | yes/no |  | Does the note on related parties in the audited accounts name every related party, dealing and balance that ... |
| OBS_RP_PERIMETER_001 | test | yes/no |  | In the last 24 months, has a business, a subsidiary or a plant been moved into or out of the party (through a ... |
<!-- build:end -->

## What we know

**How it is tested today.** It is asked of the borrower and the repayment source, and follows the [perimeter](../concepts/perimeter.md) (FRAMEWORK.md, section 5). A yes to OBS_RP_001 calls for a link to each related party and opens OBS_RP_006, OBS_RP_002 and the tests OBS_RP_003, OBS_RP_004 and OBS_RP_EXPOSURE_001. Loans given, in OBS_RP_006, open OBS_RP_PEAK_001 and OBS_RP_DEMAND_001. OBS_RP_005 and OBS_RP_PERIMETER_001 have no condition. After a no to OBS_RP_001 the tool marks the seven checks that hang on it not relevant, and the claim rests on those two. No mitigant follows.

**In the paper's terms.** Our reading: a necessary condition, observed. Repayment by the party is at stake. OBS_RP_001, OBS_RP_006 and OBS_RP_002 are [discovery](../concepts/discovery.md). OBS_RP_003 is a [claim test](../concepts/claim-test.md): a price that favours a related party takes value out. OBS_RP_DEMAND_001 is a claim test where the related party could not pay, and a risk signal where nothing is in writing. OBS_RP_004, OBS_RP_EXPOSURE_001, OBS_RP_PEAK_001, OBS_RP_005 and OBS_RP_PERIMETER_001 are [risk signals](../concepts/risk-signal.md): the claim can still hold. Today each marks it challenged. The paper's Example C makes complete disclosure the claim itself. Here OBS_RP_005 tests disclosure under a claim about value.

**What its tests can and cannot establish.** The claim covers a set: every dealing with every related party. Full [coverage](../concepts/coverage.md) needs the parties reconciled to the shareholder register, the directors and the organisation chart (OBS_RP_005, its note), and each dealing compared with a market price. A search cannot rule out hidden parties beyond its scope (paper, section 6, Example C).

**History.** Since version 3.0.1 OBS_RP_005 is asked always, not only when dealings were off arm's length (CHANGES.md, version 3.0.1). A trial found no option in OBS_RP_006 for the owners' guarantees and security for the party's debt. Version 4.1.0 added it, with pay and advances to insiders, and set the indicator to follow the perimeter (CHANGES.md, version 4.1.0).

## Assumptions and open points

- Proposal: OBS_RP_004, OBS_RP_EXPOSURE_001, OBS_RP_PEAK_001 and OBS_RP_PERIMETER_001 do not by themselves challenge the claim.
- Proposal: in OBS_RP_DEMAND_001, only a related party that could not pay goes against the claim.
- To confirm whether complete disclosure (OBS_RP_005) needs a claim of its own.
- To confirm: a no to OBS_RP_003 also covers terms that favour the party, which take no value out.
- To confirm: a tenth of tangible equity (OBS_RP_EXPOSURE_001) and 1.5 times the year-end balance (OBS_RP_PEAK_001) as guides.

## Sources

- Paper, sections 5 and 6, and Example C.
- FRAMEWORK.md, section 5.
- CHANGES.md, versions 3.0.1 and 4.1.0.
