---
title: Related parties
about: CAS_RELATED_PARTY_001
---

# Related parties

<!-- build:begin description -->
Shareholders, directors and the companies they control often trade with, lend to or borrow from the business they own. Such dealings are normal, and they are also a common route for value to leave a company. The topic looks at their size, terms, approval and disclosure, at whether what related parties owe can be recovered, and at businesses moved in or out at a price the owners set.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Condition:** Dealings with related parties take no cash or value out of the party that the lender counts on.
- **Assessment area:** Relationships. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Statement type:** necessary condition, observed.
- **Matters more when:**
  - OBS_BORROWER_003 is yes. A group gives more ways to move cash and value between companies.
  - OBS_LIFECYCLE_001 is `distressed`. In distress, owners can move value out before the creditors reach it.
- **Looked at again when a new source arrives:**
  - Audited financial statements. New accounts carry a new note on related parties and new balances.
  - Scheme of arrangement. A restructuring moves businesses or assets between related parties.
- **Leads to:**
  - [Existing debt](CAS_DEBT_001.md), when OBS_RP_006 is `guarantees_given`. A guarantee for a related party is a debt that the balance sheet may not show.
  - [Changes that need a cause](CAS_CHANGES_001.md), when OBS_RP_PERIMETER_001 is yes. Changes in the figures across the transfer need restated accounts before they are read as a trend.
- **Checks:** 3 questions, 7 tests, 2 risk signals. Conditional: 9 of 12.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_RP_001 | question | yes/no |  | Does the party buy from, sell to, lend to, borrow from, guarantee for or share costs with related parties ... |
| OBS_RP_006 | question | choice | OBS_RP_001 is yes | What kinds of dealings does the party have with related parties? |
| OBS_RP_002 | question | number | OBS_RP_001 is yes | What is the total yearly value of the party's dealings with related parties (sales, purchases, fees, rents ... |
| OBS_RP_003 | test | yes/no | OBS_RP_001 is yes | Are the prices and terms of the party's dealings with related parties the same as it gets, or would get, from ... |
| OBS_RP_004 | test | yes/no | OBS_RP_001 is yes | Must each dealing with a related party be approved by directors or shareholders who have no interest in it, ... |
| OBS_RP_EXPOSURE_001 | test | number | OBS_RP_001 is yes | What do related parties owe the party (loans, advances and trade receivables), as a percentage of its ... |
| OBS_RP_PEAK_001 | risk signal | number | OBS_RP_006 is `loans_given` | What was the highest balance of loans and advances that related parties owed the party during the last ... |
| OBS_RP_PEAK_002 | test | number | OBS_RP_PEAK_001 goes against its assumption | At its highest during the last financial year, what did related parties owe the party in loans and advances, ... |
| OBS_RP_DEMAND_001 | test | choice | OBS_RP_006 is `loans_given` | Can the party call back what it has lent to related parties, and could they pay? |
| OBS_RP_005 | test | yes/no |  | Does the note on related parties in the audited accounts name every related party, dealing and balance that ... |
| OBS_RP_PERIMETER_001 | risk signal | yes/no |  | In the last 24 months, has a business, a subsidiary or a plant been moved into or out of the party (through a ... |
| OBS_RP_PERIMETER_002 | test | yes/no | OBS_RP_PERIMETER_001 goes against its assumption | Was each business, subsidiary or plant moved between the party and a related party in the last 24 months ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** It is asked of the borrower and the repayment source, and follows the [repayment scope](../reference/analysis-scope.md) (FRAMEWORK.md, section 5). A yes to OBS_RP_001 calls for a relationship to each related party and opens OBS_RP_006, OBS_RP_002 and the tests OBS_RP_003, OBS_RP_004 and OBS_RP_EXPOSURE_001. Loans given, in OBS_RP_006, open the test OBS_RP_DEMAND_001 and the risk signal OBS_RP_PEAK_001; a peak above about 1.5 times the year-end balance opens OBS_RP_PEAK_002, the peak as a share of tangible equity. OBS_RP_005 and the risk signal OBS_RP_PERIMETER_001 have no condition; a business, subsidiary or plant moved in or out opens OBS_RP_PERIMETER_002, whether each transfer with a related party was at a price that an independent valuation supports. After a no to OBS_RP_001 the tool marks the eight checks that hang on it not applicable, and the statement rests on OBS_RP_005 and, where a business was moved, OBS_RP_PERIMETER_002. No mitigation check follows.

**In the paper's terms.** The framework holds a [necessary condition](../reference/testable-statement.md), observed: every test rests on the accounts, registers, valuations and the party's own documents, and the lender's repayment is at stake. OBS_RP_001, OBS_RP_006 and OBS_RP_002 are [discovery](../reference/discovery.md). OBS_RP_003, OBS_RP_DEMAND_001, OBS_RP_PEAK_002 and OBS_RP_PERIMETER_002 are [tests](../reference/test.md): a price that favours a related party, a loan that cannot be got back, a large balance at the peak and a transfer at a price the owners set each take value out. OBS_RP_PEAK_001 and OBS_RP_PERIMETER_001 are [risk signals](../reference/risk-signal.md): a peak above the year-end balance, or a business moved, can leave the statement true, and the test each opens shows whether this very exposure takes value out. This page once read OBS_RP_004, OBS_RP_EXPOSURE_001 and OBS_RP_005 as risk signals too. They stay tests. A no to OBS_RP_004 shows a weak control rather than value taken out, but the only test it could open is OBS_RP_003, which is asked anyway on the same condition, so it has no test of its own to settle it. OBS_RP_EXPOSURE_001 counts trade receivables that no test of the framework can show will be collected, and credit practice takes such balances off equity. OBS_RP_005 finds a dealing that the accounts the lender relies on leave out, and no test opens on it; the paper's Example C treats one undisclosed dealing as contradicting a statement of disclosure.

**What its tests can and cannot establish.** The statement covers a set: every dealing with every related party. A yes to OBS_RP_003 needs each kind of dealing compared, the largest first, and OBS_RP_PERIMETER_002 each transfer with a related party set against a valuation; one counterexample decides a no. Full [test coverage](../reference/test-coverage.md) needs the parties reconciled to the shareholder register, the directors, the organisation chart, the bank statements and the lender's own screening (OBS_RP_005, its note). A search cannot rule out hidden parties beyond its scope (paper, section 6, Example C). OBS_RP_PEAK_002 counts loans and advances only, not trade receivables at the peak. A no to OBS_RP_003 also covers terms that favour the party, which take no value out. Whether a valuation supports a price is a judgment, recorded with who made it.

**History.** Since version 3.0.1 OBS_RP_005 is asked always, not only when dealings were off arm's length (CHANGES.md, version 3.0.1). A trial found no option in OBS_RP_006 for the owners' guarantees and security for the party's debt. Version 4.1.0 added it, with pay and advances to insiders, and set the topic to follow the repayment scope (CHANGES.md, version 4.1.0). The topic was given its statement type and basis; OBS_RP_PEAK_001 and OBS_RP_PERIMETER_001 became risk signals opening the new tests OBS_RP_PEAK_002 and OBS_RP_PERIMETER_002; the tests said what not knowing means; and OBS_RP_003 and OBS_RP_005 said what set a favourable answer must cover and what the reason names (CHANGES.md, version 5.0.0).

**Open points.**

- Proposal: OBS_RP_004 and OBS_RP_EXPOSURE_001 do not by themselves give the topic an adverse finding. Not built: neither has a test of its own to open (see above). Built for OBS_RP_PEAK_001 and OBS_RP_PERIMETER_001.
- Proposal: in OBS_RP_DEMAND_001, only a related party that could not pay goes against the statement. Not built: a check has one type, and a loan with nothing in writing cannot be called, so credit practice treats it as capital given away.
- Complete disclosure (OBS_RP_005) may need a topic of its own, as in the paper's Example C. Not built: a new topic is decided for the whole framework.
- To confirm: OBS_RP_PEAK_002, the peak balance against a tenth of tangible equity, as a new test.
- To confirm: OBS_RP_PERIMETER_002, an independent valuation made at the time, or an unrelated offer, as the evidence of a fair price for a transfer, and a transfer without either as a no.
- To confirm: OBS_RP_PEAK_001 and OBS_RP_PERIMETER_001 as risk signals.
- To confirm: OBS_RP_004, OBS_RP_EXPOSURE_001 and OBS_RP_005 as tests rather than risk signals.
- To confirm: a no to OBS_RP_003 also covers terms that favour the party, which take no value out.
- To confirm: a tenth of tangible equity (OBS_RP_EXPOSURE_001, OBS_RP_PEAK_002) and 1.5 times the year-end balance (OBS_RP_PEAK_001) as guides.

**Sources.**

- Paper, sections 4 to 6, Example C and Annex A.1.
- FRAMEWORK.md, section 5.
- CHANGES.md, versions 3.0.1, 4.1.0 and 5.0.0.
