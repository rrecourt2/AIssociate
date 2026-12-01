---
title: Currency risk
about: CAS_FX_001
---

# Currency risk

## What it is

The lender relies on the party still servicing its debt after the currency it earns falls against the currencies of its debt, its inputs and its committed purchases. Cash flow that no longer covers debt service after a fall as deep as one the currency has already had would show it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** A fall in the currency the party earns, against the currencies it owes and buys in, would not stop it from servicing its debt.
- **Pillar:** Liquidity and financial risks. **Asked of:** borrower, repayment_source. **Ideally by:** Due diligence.
- **Applies only when:** OBS_SECTOR_001 is `corporate`; or OBS_SECTOR_001 is `project`.
- **Checks:** 4 questions, 3 tests, 1 signal, 5 mitigants. With a condition of their own: 9 of 13.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_FX_001 | question | yes/no |  | Does the party earn any of its revenue in a foreign currency, or at prices that are set in one? |
| OBS_FX_003 | question | choice | OBS_FX_001 is yes | In which foreign currencies does the party earn revenue? |
| OBS_FX_002 | question | number | OBS_FX_001 is yes | What share of the party's revenue is earned in a foreign currency, or at prices set in one? |
| OBS_FX_007 | question | yes/no |  | Does the party pay any of its costs in a foreign currency, or at prices that follow one (imported inputs, ... |
| OBS_FX_INPUT_001 | test | number | OBS_FX_007 is yes | What share of the party's input costs is imported, or priced at import parity so that it rises when the local ... |
| OBS_FX_008 | signal | yes/no |  | Is more than about a tenth of the party's debt, the proposed loan included, owed in a currency other than the ... |
| OBS_FX_009 | test | yes/no | OBS_FX_008 is yes | If the currency in which the party earns its cash flow fell against the currency of its debt by as much as in ... |
| OBS_FX_CAPEX_001 | test | yes/no |  | Is any committed capital expenditure, or other large purchase commitment, priced in a currency other than ... |
| OBS_FX_PASSTHROUGH_001 | mitigant | choice | OBS_FX_INPUT_001 or OBS_FX_008 goes against its assumption | When the local currency falls, can the party raise its selling prices within one quarter to recover the rise ... |
| OBS_HEDGE_004 | mitigant | yes/no | OBS_FX_INPUT_001 or OBS_FX_008 or OBS_FX_CAPEX_001 goes against its assumption | In each foreign currency, is the gap between what the party receives and what it pays in a year (costs, ... |
| OBS_HEDGE_003 | mitigant | number | OBS_FX_INPUT_001 or OBS_FX_008 or OBS_FX_CAPEX_001 goes against its assumption | What share of the party's net foreign-currency exposure of the next twelve months is covered by hedging ... |
| OBS_HEDGE_TENOR_001 | mitigant | yes/no | OBS_FX_INPUT_001 or OBS_FX_008 or OBS_FX_CAPEX_001 goes against its assumption | Do the hedging contracts run for as long as the exposure they cover: for a loan in a foreign currency, to its ... |
| OBS_HEDGE_COUNTERPARTY_001 | mitigant | yes/no | OBS_FX_INPUT_001 or OBS_FX_008 or OBS_FX_CAPEX_001 goes against its assumption | Are the hedging contracts made under a signed master agreement with a supervised bank that is not part of the ... |
<!-- build:end -->

## What we know

**How it is tested today.** OBS_FX_001 opens the revenue side, OBS_FX_007 the cost side. OBS_FX_008 and OBS_FX_CAPEX_001 are asked whatever these say, so the topic does not close on one answer (FRAMEWORK.md, section 6). A yes to OBS_FX_008 opens OBS_FX_009, a fall as deep as the worst of the last ten years. OBS_FX_008 is a signal with OBS_FX_009 in `tested_by`: its yes leaves the claim not tested or standing so far, and `status` prints "Risk signal" until OBS_FX_009 is answered on more than someone's own word (CHANGES.md, version 4.5.0). An adverse answer to OBS_FX_INPUT_001, OBS_FX_008 or OBS_FX_CAPEX_001 opens the four hedging checks; pass-through (OBS_FX_PASSTHROUGH_001) follows the first two only. No mitigant waits for OBS_FX_009.

**In the paper's terms.** Our reading: a [robustness claim](../concepts/claim.md), modelled, on repayment. OBS_FX_001, OBS_FX_002, OBS_FX_003 and OBS_FX_007 are [discovery](../concepts/discovery.md). OBS_FX_008, OBS_FX_INPUT_001 and OBS_FX_CAPEX_001 are [risk signals](../concepts/risk-signal.md): the claim can hold with a mismatch. Only OBS_FX_008 is marked one; an adverse answer to the other two still marks the claim challenged. OBS_FX_009 is the one [claim test](../concepts/claim-test.md). The other five are [mitigant](../concepts/mitigant.md) tests.

**What its tests can and cannot establish.** A yes to OBS_FX_009 holds for one shock, and hides the headroom and the point of failure. OBS_FX_008 takes all debt together; only OBS_HEDGE_004 goes currency by currency. No check reruns OBS_FX_009 with hedges counted, as the paper's mitigant test does (paper, section 6).

**History.** OBS_FX_009 was added, and OBS_FX_002 became a question because it challenged almost every sound deal (CHANGES.md, version 4.0.1). After a trial challenged the claim on one very small loan, OBS_FX_008 asks about "about a tenth" of the debt (CHANGES.md, version 4.1.0). Its yes marked the claim challenged by design until it became a signal (CHANGES.md, version 4.5.0).

## Assumptions and open points

- Size should guide priority, not exclusion (paper, section 6), yet below a tenth OBS_FX_008 is a no and OBS_FX_009 is not asked.
- A rise of the local currency against revenue earned in a foreign currency is not tested. The list names this gap (CHANGES.md, version 4, "Known gaps").
- Proposal: mark OBS_FX_INPUT_001 and OBS_FX_CAPEX_001 as signals too. Each first needs a test of its own: OBS_FX_009 does not move input costs or committed purchases.
- Proposal: open the mitigants on an adverse OBS_FX_009, rerun it with hedges and pass-through counted, and record the fall at which cover fails.
- To confirm: the guides in OBS_FX_008, OBS_FX_INPUT_001, OBS_HEDGE_004 and OBS_HEDGE_003.

## Sources

- Paper, section 5 (claim types), section 6 (the currency table, "What a test can establish").
- FRAMEWORK.md, section 6.
- CHANGES.md, versions 4.0.1, 4.1.0 and 4.5.0, and the version 4 section "Known gaps".

