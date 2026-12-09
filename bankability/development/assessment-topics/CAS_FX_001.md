---
title: Currency risk
about: CAS_FX_001
---

# Currency risk

## What it is

The lender relies on the party still servicing its debt after the currency it earns falls against the currencies of its debt, its inputs and its committed purchases. Cash flow that no longer covers debt service after a fall as deep as one the currency has already had would show it wrong.

## At a glance

<!-- build:begin glance -->
- **Testable statement:** A fall in the currency the party earns, against the currencies it owes and buys in, would not stop it from servicing its debt.
- **Assessment area:** Liquidity and financial risks. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, modelled.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Checks:** 5 questions, 3 risk signals, 2 tests, 5 mitigation checks. With a condition of their own: 11 of 15.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_FX_001 | question | yes/no |  | Does the party earn any of its revenue in a foreign currency, or at prices that are set in one? |
| OBS_FX_003 | question | choice | OBS_FX_001 is yes | In which foreign currencies does the party earn revenue? |
| OBS_FX_002 | question | number | OBS_FX_001 is yes | What share of the party's revenue is earned in a foreign currency, or at prices set in one? |
| OBS_FX_007 | question | yes/no |  | Does the party pay any of its costs in a foreign currency, or at prices that follow one (imported inputs, ... |
| OBS_FX_INPUT_001 | risk signal | number | OBS_FX_007 is yes | What share of the party's input costs is imported, or priced at import parity so that it rises when the local ... |
| OBS_FX_008 | risk signal | yes/no |  | Is more than about a tenth of the party's debt, the proposed loan included, owed in a currency other than the ... |
| OBS_FX_009 | test | yes/no | OBS_FX_008 is yes | If the currency in which the party earns its cash flow fell against the currency of its debt by as much as in ... |
| OBS_FX_CAPEX_001 | risk signal | yes/no |  | Is any committed capital expenditure, or other large purchase commitment, priced in a currency other than ... |
| OBS_FX_010 | test | yes/no | OBS_FX_INPUT_001 or OBS_FX_CAPEX_001 goes against its assumption | If the currency in which the party earns its cash flow fell against the currencies of its imported inputs and ... |
| OBS_FX_011 | question | number | OBS_FX_009 or OBS_FX_010 is answered | In the case of OBS_FX_009 or OBS_FX_010, how many times would the party's cash flow cover the service of all ... |
| OBS_FX_PASSTHROUGH_001 | mitigation check | choice | OBS_FX_INPUT_001 or OBS_FX_008 or OBS_FX_009 or OBS_FX_010 goes against its assumption | When the local currency falls, can the party raise its selling prices within one quarter to recover the rise ... |
| OBS_HEDGE_004 | mitigation check | yes/no | OBS_FX_INPUT_001 or OBS_FX_008 or OBS_FX_CAPEX_001 or OBS_FX_009 or OBS_FX_010 goes against its assumption | In each foreign currency, is the gap between what the party receives and what it pays in a year (costs, ... |
| OBS_HEDGE_003 | mitigation check | number | OBS_FX_INPUT_001 or OBS_FX_008 or OBS_FX_CAPEX_001 or OBS_FX_009 or OBS_FX_010 goes against its assumption | What share of the party's net foreign-currency exposure of the next twelve months is covered by hedging ... |
| OBS_HEDGE_TENOR_001 | mitigation check | yes/no | OBS_FX_INPUT_001 or OBS_FX_008 or OBS_FX_CAPEX_001 or OBS_FX_009 or OBS_FX_010 goes against its assumption | Do the hedging contracts run for as long as the exposure they cover: for a loan in a foreign currency, to its ... |
| OBS_HEDGE_COUNTERPARTY_001 | mitigation check | yes/no | OBS_FX_INPUT_001 or OBS_FX_008 or OBS_FX_CAPEX_001 or OBS_FX_009 or OBS_FX_010 goes against its assumption | Are the hedging contracts made under a signed master agreement with a supervised bank that is not part of the ... |
<!-- build:end -->

## What we know

**How it is tested today.** OBS_FX_001 opens the revenue side, OBS_FX_007 the cost side. OBS_FX_008 and OBS_FX_CAPEX_001 are asked whatever these say, so the topic does not close on one answer (FRAMEWORK.md, section 6). A yes to OBS_FX_008 opens OBS_FX_009, a fall of the earning currency against the currency of the debt as deep as the worst twelve months of ten years. More than about a quarter of input costs imported (OBS_FX_INPUT_001), or a committed purchase priced in another currency (OBS_FX_CAPEX_001), opens OBS_FX_010: the same fall, now raising the cost of those inputs and purchases, held for the years of the loan and answered on the year of lowest cover. A rise in the cost of a purchase that neither the money set aside, its contingency nor committed funding pays, before there is cash flow to pay it, is a no. Where both sides are exposed, one case answers OBS_FX_009 and OBS_FX_010. Once either is answered, OBS_FX_011 records the cover of debt service in that case. The three risk signals and the two tests open the mitigation checks: pass-through (OBS_FX_PASSTHROUGH_001, not on OBS_FX_CAPEX_001 alone, only once OBS_FX_010 goes against the assumption), the net gap in each currency (OBS_HEDGE_004), and the hedges, their term and their bank (OBS_HEDGE_003, OBS_HEDGE_TENOR_001, OBS_HEDGE_COUNTERPARTY_001). The case is then run again with the signed hedges counted, up to their end dates and only with a sound bank, and with any price recovery that a signed contract shows beyond what the case already took, counting nothing twice.

**In the paper's terms.** The framework holds it as a [resilience assumption](../reference/testable-statement.md) (the paper's robustness claim), modelled, with the lender's repayment at stake: it is about what a fall would do. OBS_FX_009 and OBS_FX_010 are its [tests](../reference/test.md), both modelled. OBS_FX_001, OBS_FX_002, OBS_FX_003 and OBS_FX_007 are [discovery](../reference/discovery.md), and OBS_FX_011 records the margin of the two tests. OBS_FX_008, OBS_FX_INPUT_001 and OBS_FX_CAPEX_001 are [risk signals](../reference/risk-signal.md): with a mismatch the party may still pay, and the test each names settles that very exposure, OBS_FX_009 for the debt and OBS_FX_010 for the inputs and purchases. The five others are [mitigation checks](../reference/mitigation-measure.md): pass-through shifts the loss to customers, the hedges shift it to the bank that writes them, and the offset in OBS_HEDGE_004 shows a smaller net exposure that the cases already count.

**What its tests can and cannot establish.** OBS_FX_009 and OBS_FX_010 say whether the party carries one fall that has happened before, at the prices it managed then; a deeper fall, or one that comes with a fall in volume, is outside them, and OBS_FX_011 shows how close the case comes and, where the model gives it, the fall at which cover fails. OBS_FX_008 takes all debt together; only OBS_HEDGE_004 goes currency by currency. Below the guides (a tenth of debt, a quarter of inputs) no test is asked; the answer records the amount. A rise of the local currency against revenue earned in a foreign currency, with costs at home, is tested only where it comes through debt (OBS_FX_008).

**History.** OBS_FX_009 was added, and OBS_FX_002 became a question because it gave an adverse finding on almost every sound deal (CHANGES.md, version 4.0.1). After a trial gave the topic an adverse finding on one very small loan, OBS_FX_008 asks about "about a tenth" of the debt (CHANGES.md, version 4.1.0). Its yes gave the topic an adverse finding by design until it became a risk signal (CHANGES.md, version 4.5.0). The rebuild gave the topic its statement type and basis, made OBS_FX_INPUT_001 and OBS_FX_CAPEX_001 risk signals settled by a new test of the same fall on inputs and committed purchases (OBS_FX_010), added the cover in the case (OBS_FX_011), and opened the mitigation checks on an adverse test with the case run again with them (CHANGES.md, version 5.0.0).

## Assumptions and open points

- Left as it is: below about a tenth OBS_FX_008 is a no and OBS_FX_009 is not asked, although size should guide priority, not exclusion (paper, section 6). The guide came from a trial on a real deal (CHANGES.md, version 4.1.0), and the note records the amount below it.
- Not built: a test of a rise of the local currency against revenue earned in a foreign currency where the debt is local (CHANGES.md, version 4, "Known gaps"). It would open on OBS_FX_002, which became a question because a guide on it gave an adverse finding on almost every sound deal; a new guide there is for the owner.
- To confirm: OBS_FX_010, its fall (the worst twelve months of ten years, as in OBS_FX_009), its inputs raised in step, its prices and volumes as they moved then, the fallen rate held for the years of the loan, a purchase that nothing funds as a no, and OBS_FX_011 as the margin to record.
- To confirm: OBS_FX_009 names no horizon. Where one case answers it with OBS_FX_010, it takes the horizon of OBS_FX_010.
- To confirm: OBS_FX_INPUT_001 and OBS_FX_CAPEX_001 as risk signals, so that a large import share or a foreign-priced purchase no longer gives the topic an adverse finding until OBS_FX_010 is answered.
- To confirm: the guides in OBS_FX_008, OBS_FX_INPUT_001, OBS_HEDGE_004 and OBS_HEDGE_003.

## Sources

- Paper, section 4 (mitigation measures, common risk drivers), section 5 (statement types), section 6 (the currency table, "What a test can establish").
- FRAMEWORK.md, section 6.
- CHANGES.md, versions 4.0.1, 4.1.0, 4.5.0 and 5.0.0, and the version 4 section "Known gaps".

