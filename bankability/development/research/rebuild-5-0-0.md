---
title: What the rebuild of version 5.0.0 changed
about: research
group: decisions
order: 1
---

# What the rebuild of version 5.0.0 changed

## What it is

Every change that the rebuild of version 5.0.0 made to the claims and checks of the Bankability DDQ, claim by claim, each with the reason its AI assistant gave.

> **In the words of its date.** This page is a record of 1 December 2026. It keeps the words then in use, such as claim, indicator, the list and challenged. [Vocabulary](../reference/vocabulary.md) gives today's word for each.

## What we know

**In numbers.** The list went from 551 checks in 70 claims to 640 in 72: 147 questions, 88 signals, 346 tests and 59 mitigants. 89 checks are new, 84 tests became risk signals, 11 mitigants became tests of their claim, and 3 checks moved to another claim with their ID. 280 more checks kept their question and their job and gained a clearer note, a reason, or what not knowing means. No check was removed. 40 claims are necessary conditions, 31 are robustness claims and 1 is an outcome target. How it was done: [the list is rebuilt from the wiki](../decisions/the-list-is-rebuilt-from-the-wiki.md).

**How to read it.** Each claim has one paragraph and a line for each check that is new, changed its job, moved, or changed its condition or its question. The reason is the one the AI assistant gave, and the second reader's where the two differed. A check that only gained a clearer note is counted and not listed: the file has it.

### The opportunity

**[Who is in the deal](../assessment-topics/CAS_DISCOVERY_BORROWER_001.md)** (CAS_DISCOVERY_BORROWER_001). A necessary condition, observed. 9 checks, 8 before: 6 questions, 3 tests. 2 other checks with a clearer note, reason or meaning of unknown.

- OBS_BORROWER_005: new test. It closes the gap the page named: the second half of the claim was untested for a borrower recorded as spv, a no contradicts the claim as worded, it is not asked elsewhere as a test of the kind of borrower, it opens only on spv so the checks asked of every deal stay at seven, and the vehicle's accounts, registry extract and debt schedule exist by due diligence.

**[The request](../assessment-topics/CAS_DISCOVERY_INVESTOR_ROLE_001.md)** (CAS_DISCOVERY_INVESTOR_ROLE_001). A necessary condition, observed. 11 checks, 11 before: 5 questions, 5 tests, 1 mitigant. 5 other checks with a clearer note, reason or meaning of unknown.

**[Stage of the business](../assessment-topics/CAS_DISCOVERY_LIFECYCLE_001.md)** (CAS_DISCOVERY_LIFECYCLE_001). A necessary condition, observed. 5 checks, 5 before: 2 questions, 1 signal, 2 tests. 1 other check with a clearer note, reason or meaning of unknown.

- OBS_LIFECYCLE_CONFIRM_002: from test to signal. A future_state answer denies only the first arm of the claim. OBS_LIFECYCLE_MIT_001 opens on it with against: true, and a yes there establishes the second arm from documents a lender holds by diligence, so all three conditions of rule 3 hold; the finding still shows as a signal and through leads_to to CAS_PROJECTIONS_001 and CAS_FEASIBILITY_001.
- OBS_LIFECYCLE_MIT_001: from mitigant to test. A budget, a timetable and a party that answers for completion do not limit damage once something has gone wrong; they are the second arm of the claim, so a no contradicts the claim and the check is its test, with the question, answer and ID unchanged.

**[Kind of business](../assessment-topics/CAS_DISCOVERY_SECTOR_001.md)** (CAS_DISCOVERY_SECTOR_001). A necessary condition, observed. 10 checks, 8 before: 8 questions, 2 tests. 2 other checks with a clearer note, reason or meaning of unknown.

- OBS_ACTIVITY_001: new question. One question asked of every deal finds three activities that a sector chosen by profit hides (financing customers or suppliers, power for sale, farm produce) and opens the checks that belong to them.
- OBS_SECTOR_CONFIRM_005: new question. A margin under rule 4 and Annex A.1 rule 6: the analyst works out the share anyway to answer 004, and the share shows how close the answer came to half and its trend.

**[How the loan is repaid](../assessment-topics/CAS_REPAYMENT_THESIS_001.md)** (CAS_REPAYMENT_THESIS_001). A robustness claim, modelled. 10 checks, 10 before: 4 questions, 4 tests, 2 mitigants. 6 other checks with a clearer note, reason or meaning of unknown.

### Environment

**[Country](../assessment-topics/CAS_COUNTRY_RISK_001.md)** (CAS_COUNTRY_RISK_001). A necessary condition, observed. 8 checks, 8 before: 1 question, 5 tests, 2 mitigants. 7 other checks with a clearer note, reason or meaning of unknown.

**[Power: tariff and regulation](../assessment-topics/CAS_ENERGY_REGULATORY_001.md)** (CAS_ENERGY_REGULATORY_001). A robustness claim, observed. 7 checks, 7 before: 4 signals, 3 tests. 1 other check with a clearer note, reason or meaning of unknown.

- When the claim applies has changed.
- OBS_EREG_008: from test to signal. A tariff open to review does not falsify a claim that allows being made whole; OBS_EREG_007 opens on it and its note requires the review itself to be covered, and counsel can answer it from the contract and tariff rules.
- OBS_EREG_003: from test to signal. A pending change shows exposure, not an uncompensated loss; OBS_EREG_007 opens on it and settles whether that very change would be made good.
- OBS_EREG_006: from test to signal. A country's record is a reason to look closer, not a cut to this project; OBS_EREG_007 must say why a protection would be honoured against that state, OBS_EREG_009 catches a cut to the project itself, and non-payment now points to the buyer's credit indicator.
- OBS_EREG_009: new test. Closes the gap the page named and that making OBS_EREG_006 a signal widened: a cut to the project's own tariff not made good contradicts the claim as observed; it can open only when OBS_EREG_006 is yes, which any such cut within ten years makes it.
- OBS_EREG_004: from test to signal. Needing support does not falsify the claim; the design lesson in CHANGES.md (the protection must be asked on a subsidised tariff) is kept because 004 still opens OBS_EREG_007, which now challenges the claim when no protection covers a cut or an early end of the support.
- OBS_EREG_007: from mitigant to test. The claim's second limb is being made whole, so whether a binding protection makes good the loss is a test of the claim itself, not a mitigant after it fails; question, answer and disproved_by are unchanged.

**[Licences and regulation](../assessment-topics/CAS_REGULATORY_001.md)** (CAS_REGULATORY_001). A necessary condition, observed. 9 checks, 8 before: 1 question, 2 signals, 5 tests, 1 mitigant. 4 other checks with a clearer note, reason or meaning of unknown.

- OBS_REG_005: from test to signal. An expiry before maturity does not contradict 'none will lapse' where the licence is renewed, OBS_REG_007 opens on it and asks of this very licence, and counsel can answer it from the licence and the law by diligence.
- OBS_REG_004: from test to signal. A proposed measure does not by itself overtake a licence, OBS_REG_010 settles that exposure for each measure, and the cost and price part the claim never named is sent on to CAS_PROJECTIONS_001 by the new leads_to.
- OBS_REG_010: new test. The test that 'overtaken by a new rule' needs once OBS_REG_004 is a signal; no other check in the list asks it of the party's own licences, it opens only on a yes to OBS_REG_004, and counsel can read the draft by diligence.
- OBS_REG_007: from mitigant to test. A right to renewal, or an unbroken record, does not limit the damage of a lapse but shows the expiry need not be one, so it is the test of OBS_REG_005, now asked per licence with an ask and if_unknown.

**[Sector and market](../assessment-topics/CAS_SECTOR_MARKET_001.md)** (CAS_SECTOR_MARKET_001). A robustness claim, modelled. 12 checks, 9 before: 3 questions, 2 signals, 6 tests, 1 mitigant. 5 other checks with a clearer note, reason or meaning of unknown.

- OBS_MARKET_010: new question. This closes the hidden margin of OBS_MARKET_004 that the page's proposal named. The case of that test gives the cover anyway, and nothing else in the list asks for cover at the worst price of ten years.
- OBS_MARKET_005: from test to signal. A competitor's failure leaves the claim about this party possibly true. OBS_MARKET_011 opens on it and settles the same exposure, and a lender can judge the cause on an ordinary deal from public and rating sources.
- OBS_MARKET_011: new test. The claim test that the signal OBS_MARKET_005 needs. It asks one thing, opens only on a yes to that signal, is not asked elsewhere in the list, and its note says it is the analyst's judgement on stated figures.
- OBS_MARKET_006: from test to signal. A margin that rests on a measure the government can withdraw does not make the claim false.
- OBS_MARKET_012: new test. The claim test that the signal OBS_MARKET_006 needs, written as a robustness test: it names the driver, the shock, the horizon and the assumptions, and its severity is a guide.

### Business

**[Agribusiness: crop, supply and season](../assessment-topics/CAS_AGRI_SUPPLY_001.md)** (CAS_AGRI_SUPPLY_001). A robustness claim, modelled. 11 checks, 9 before: 4 questions, 2 signals, 4 tests, 1 mitigant. 3 other checks with a clearer note, reason or meaning of unknown.

- When the claim applies has changed.
- OBS_AGRI_002: from test to signal. Past side-selling shows that contracted intake can fail, not that the party could not pay, and OBS_AGRI_011, which opens on it, cuts the intake by that shortfall and counts the advances lost.
- OBS_AGRI_005: from test to signal. A season cut by weather or disease shows intake can fall, and OBS_AGRI_011 tests a season at least that deep against the debt.
- OBS_AGRI_011: new test. The robustness claim had no test of debt service through a bad season; it names the driver, shock, horizon and assumptions, opens on its two signals, and now names the debt service year, the cash that counts and that it stays open without a case.
- OBS_AGRI_012: new question. The margin that the case of OBS_AGRI_011 gives anyway, read as a guide beside the monthly test, as OBS_INPUT_012 and OBS_FX_011 do.
- OBS_AGRI_MIT_001: its condition changed. A mitigant names the signal it answers and the claim test that signal calls for, so OBS_AGRI_011 joins OBS_AGRI_005.

**[Operating assets](../assessment-topics/CAS_ASSET_CONDITION_001.md)** (CAS_ASSET_CONDITION_001). A robustness claim, observed. 9 checks, 8 before: 3 questions, 3 signals, 3 tests. 2 other checks with a clearer note, reason or meaning of unknown.

- OBS_ASSET_001: from test to signal. Poor condition leaves the claim true where the projections carry the overhaul or the replacement, which OBS_ASSET_MIT_001 tests from the engineer's estimate and the projections; it still shows as a risk signal, and an if_unknown was added.
- OBS_ASSET_004: from test to signal. A backlog leaves the claim true where the cost of clearing it is in the projections, which OBS_ASSET_MIT_001 now names in its note.
- OBS_ASSET_006: from test to signal. A technical life shorter than the loan leaves the claim true where the replacement is in the projections; a life cut short by a lease or a concession is settled only by a right to renew with its cost carried, and the term itself is also tested in CAS_CONTRACT_REVIEW_001 and CAS_REGULATORY_001.
- OBS_ASSET_MIT_001: from mitigant to test. Whether the projections carry the spending the asset needs is the claim itself, so a no must count against it; it is the one claim test that the three signals on one driver open (paper, section 4), with why, if_unknown and a note on what spending, horizon, funding and record are meant.
- OBS_ASSET_008: new question. Closes the hidden margin of the yes/no in OBS_ASSET_MIT_001 from the two amounts that test already compares; asked only when that test is answered, and not asked elsewhere in the list.

**[Insurance](../assessment-topics/CAS_COVERAGE_001.md)** (CAS_COVERAGE_001). A robustness claim, observed. 10 checks, 7 before: 3 questions, 3 signals, 4 tests. 2 other checks with a clearer note, reason or meaning of unknown.

- OBS_INS_003: from test to signal. The claim turns on a loss the party could not absorb, so a shortfall in sums insured leaves it true where the party can carry the gap, and OBS_INS_008 settles that from figures the list already asks for.
- OBS_INS_004: from test to signal. An excluded peril leaves the claim true where the party could carry the loss from it, and OBS_INS_008, now run for every site one event of that peril could strike, settles it.
- OBS_INS_008: new test. Closes the gap the page named (nothing sized what the party could absorb) with a scenario that names driver, shock, horizon and assumptions, reads its severity as a guide, and uses accounts, the debt schedule, policies and a valuation a lender has by diligence.
- OBS_INS_010: new question. The point of failure of OBS_INS_008, which its case gives anyway (rule 4, a margin).
- OBS_INS_007: from test to signal. An earlier refusal or cancellation does not show the present insurers would refuse; OBS_INS_009 settles it from letters, the claims record and the present policies, and a refusal for fraud still answers it no.
- OBS_INS_009: new test. The test that OBS_INS_007 as a signal needs: whether the cause of each earlier refusal persists or was hidden from the present insurers.

**[Construction](../assessment-topics/CAS_ENERGY_CONSTRUCTION_001.md)** (CAS_ENERGY_CONSTRUCTION_001). A robustness claim, observed. 7 checks, 6 before: 1 question, 5 tests, 1 mitigant. 5 other checks with a clearer note, reason or meaning of unknown.

- OBS_ECON_009: new question. The overrun choice hides how close the remaining budget and contingency are to the independent cost to complete; the engineer's cost report gives both figures anyway, it is asked only on an overrun, and no other check in the list records it.
- OBS_ECON_008: its condition changed. A completion undertaking usually carries debt service until completion, so it answers too little room before the first repayment as it already answered short delay damages; the note says the transfer is examined in CAS_COMPLETION_SUPPORT_001 and CAS_GUARANTOR_CAPACITY_001.

**[Power: generation and sale](../assessment-topics/CAS_ENERGY_GENERATION_001.md)** (CAS_ENERGY_GENERATION_001). A necessary condition, observed. 11 checks, 7 before: 2 questions, 1 signal, 8 tests. 3 other checks with a clearer note, reason or meaning of unknown.

- When the claim applies has changed.
- OBS_EGEN_010: new test. Nothing in the list compared the energy the projections sell with the independent P50 (OBS_ERES_008 only tests P90 against debt service, and OBS_CONT_008 tests the model against the contract), so the delivery half of the claim had no test of generation for a new plant.
- OBS_EGEN_009: new test. A yes to OBS_EGEN_004 holds even where the agreement binds a buyer for only part of the projected energy, which contradicts the bound-buyer half of the claim as worded.
- OBS_EREG_005: moved here from CAS_ENERGY_REGULATORY_001. The grid code bears on whether the plant can deliver, not on whether it keeps its tariff.
- OBS_EGEN_008: from test to signal. Projections set at P50 are missed in about half of all single years, so a single year below them leaves the claim possibly true.
- OBS_EGEN_011: new test. It is the claim test that the signal OBS_EGEN_008 needs, and a no to it contradicts the claim.

**[Power: resource](../assessment-topics/CAS_ENERGY_RESOURCE_001.md)** (CAS_ENERGY_RESOURCE_001). A robustness claim, modelled. 8 checks, 7 before: 3 questions, 5 tests. 4 other checks with a clearer note, reason or meaning of unknown.

- The claim is reworded. It read: "The wind, sun, water or fuel will be there, year after year, in the quantity the projections count on."
- When the claim applies has changed.
- OBS_ERES_010: new question. Closes the hidden-margin gap the page names: the same P90 run gives the lowest cover anyway, it is not asked elsewhere (OBS_DS_008 is the base case), it opens only once OBS_ERES_008 is answered, and its evidence matches OBS_DS_008.

**[Feasibility](../assessment-topics/CAS_FEASIBILITY_001.md)** (CAS_FEASIBILITY_001). A robustness claim, observed. 8 checks, 8 before: 1 question, 6 tests, 1 mitigant. 5 other checks with a clearer note, reason or meaning of unknown.

**[Inputs and suppliers](../assessment-topics/CAS_INPUT_CONC_001.md)** (CAS_INPUT_CONC_001). A robustness claim, observed. 12 checks, 10 before: 3 questions, 1 signal, 5 tests, 3 mitigants. 3 other checks with a clearer note, reason or meaning of unknown.

- OBS_INPUT_010: from test to signal. A gross margin that fell by a fifth when the input rose leaves the price one the party may still bear, and OBS_INPUT_011 opens on it and tests the same largest input against debt service from the base case a lender holds by diligence, so all three conditions of rule 3 hold and the finding still shows as a risk signal.
- OBS_INPUT_011: new test. It closes the gap of a claim whose price half had no test of whether the price can be borne until repayment; OBS_MARKET_004 tests the narrowest spread only for a processor or trader and the lowest selling price for others, and its note lets that case answer this one where it fits.
- OBS_INPUT_012: new question. The case of OBS_INPUT_011 gives the cover of debt service anyway, and a yes or no hides how close it is (Annex A.1, rule 6), as with OBS_RATE_004.
- OBS_INPUT_MIT_001: its condition changed. A single source lets the supplier set the price, which a fixed price or pass-through limits, and the mitigant must also follow OBS_INPUT_011, the test its signal OBS_INPUT_010 calls for.
- OBS_INPUT_MIT_002: its condition changed. It already followed signal OBS_INPUT_010, so by rule 3 it also follows OBS_INPUT_011, the test that signal calls for.

**[Operations](../assessment-topics/CAS_OPERATIONS_001.md)** (CAS_OPERATIONS_001). A robustness claim, observed. 11 checks, 9 before: 2 questions, 2 signals, 5 tests, 2 mitigants. 5 other checks with a clearer note, reason or meaning of unknown.

- OBS_OPS_009: new question. Closes the gap the page names (the yes of OBS_OPS_002 hides the headroom), asked only on a yes, and computed from the two volumes OBS_OPS_002 already needs; not asked elsewhere in the list.
- OBS_OPS_004: from test to signal. Past utility or transport stoppages do not falsify a forward claim; OBS_OPS_008 opens on it and its favourable answer shows the projections count on no better use of capacity than a record that includes those stoppages, answerable at diligence from the model and the volumes the list already asks for.
- OBS_OPS_005: from test to signal. A past miss against the party's own budget does not falsify the claim if the projections are held to what was actually achieved, which OBS_OPS_008 tests directly and a lender can answer from the model and three years of volumes.
- OBS_OPS_008: new test. The claim test the two signals require: projected use of capacity no higher than the record, with the reference stated as a guide an institution can change, the model and date recorded, and a no leading to CAS_PROJECTIONS_001; not a duplicate of OBS_PROJ_005, which compares revenue growth and margin, not volume against capacity.
- OBS_OPS_MIT_001: its condition changed. Now also opens on OBS_OPS_003, the exposure its question answers most directly (the page's proposal), and on OBS_OPS_008, the test its signal calls for, with a note saying what follows once it holds.

**[Revenue and customers](../assessment-topics/CAS_REVENUE_001.md)** (CAS_REVENUE_001). A robustness claim, modelled. 11 checks, 10 before: 4 questions, 2 signals, 4 tests, 1 mitigant. 2 other checks with a clearer note, reason or meaning of unknown.

- OBS_REV_003: from test to signal. Three customers that carry half of revenue do not show that losing any one of them stops debt service.
- OBS_REC_GOV_001: from test to signal. Slow state debtors do not by themselves stop debt service. OBS_REV_009 opens on this signal and runs the state's bodies as one case, with everything they owe counted as unpaid.
- OBS_REV_009: new test. It closes the gap the page named: no test ran any customer other than the largest, or counted unpaid invoices.
- OBS_REC_SECURITY_001: its condition changed. Added {check: OBS_WC_005, against: true}: receivables backed by a bank, an insurer or collateral transfer the loss on long-overdue invoices; both indicators are asked of borrower and repayment source under the same applies_when.

### People and governance

**[Owners and control](../assessment-topics/CAS_BENEFICIAL_OWNERSHIP_001.md)** (CAS_BENEFICIAL_OWNERSHIP_001). A necessary condition, observed. 7 checks, 7 before: 1 question, 1 signal, 5 tests. 3 other checks with a clearer note, reason or meaning of unknown.

- OBS_BO_005: from test to signal. A nominee, trust, foundation or bearer holding the lender can see through leaves the owners known, so a yes is an exposure, not a contradiction; OBS_BO_008 opens on it with against: true, settles that very exposure, and is answerable from nominee agreements, trust deeds, statutes or a custodian's record held by diligence.
- OBS_BO_008: from mitigant to test. A holder the lender cannot see through leaves someone behind unseen, which contradicts the claim as worded; seeing through it neither removes, absorbs nor transfers anything, so it is a claim test, not a mitigant.

**[Board](../assessment-topics/CAS_BOARD_001.md)** (CAS_BOARD_001). A necessary condition, observed. 8 checks, 6 before: 2 questions, 1 signal, 5 tests. 3 other checks with a clearer note, reason or meaning of unknown.

- OBS_BOARD_004: from test to signal. A board that met fewer than four times can still have seen the figures each quarter in writing, so the claim can hold.
- OBS_BOARD_008: new test. It tests the claim's second half directly, figures before the board in every quarter of the last year, and is the test the signal OBS_BOARD_004 needs.
- OBS_BOARD_009: new test. No check tested the claim's main limb, that borrowing, large investments and dealings with owners need the body's approval.

**[Bank: supervision and governance](../assessment-topics/CAS_FI_GOVERNANCE_001.md)** (CAS_FI_GOVERNANCE_001). A necessary condition, observed. 9 checks, 6 before: 2 signals, 5 tests, 2 mitigants. 3 other checks with a clearer note, reason or meaning of unknown.

- OBS_FIG_002: from test to signal. A fine or an order the supervisor has since closed leaves 'no open concern' true, so a yes is a signal.
- OBS_FIG_007: new test. It is the claim test that the OBS_FIG_002 signal needs: whether every finding of the last three years is closed on the supervisor's record, with a finding under a plan treated as open.
- OBS_FIG_004: from test to signal. A committee that meets too rarely or keeps poor minutes does not by itself make risk control dependent on the people who lend.
- OBS_FIG_008: new test. It tests the part of OBS_FIG_004 that contradicts the claim, the line of the head of risk.
- OBS_FIG_MIT_001: its condition changed. It now also opens on the new test OBS_FIG_007, as rule 3 asks. Its note says that it is a remedy, to be followed by the failed test answered again on a new date, and that a plan on schedule does not close the concern.
- OBS_FIG_MIT_002: new mitigant. OBS_FIG_003 was a claim test with no mitigant, and the page proposed this remedy.

**[Internal controls](../assessment-topics/CAS_INTERNAL_CONTROLS_001.md)** (CAS_INTERNAL_CONTROLS_001). A necessary condition, observed. 8 checks, 7 before: 1 signal, 6 tests, 1 mitigant. 6 other checks with a clearer note, reason or meaning of unknown.

- OBS_IC_005: from test to signal. All three conditions of rule 3 hold. Most management letters list open points over cash or the books that do not let one person act unseen, so the claim can still be true.
- OBS_IC_008: new test. It closes the gap that the signal opens. It is conditional, so the count asked of every deal stays at 6.

**[Integrity record](../assessment-topics/CAS_KYC_AML_001.md)** (CAS_KYC_AML_001). A necessary condition, observed. 8 checks, 8 before: 7 tests, 1 mitigant. 6 other checks with a clearer note, reason or meaning of unknown.

- The claim is reworded. It read: "Nothing in the record of the party or of the people who own and run it points to fraud, corruption or money laundering, and the party has its own rules against bribery."

**[Litigation and disputes](../assessment-topics/CAS_LITIGATION_001.md)** (CAS_LITIGATION_001). A robustness claim, modelled. 9 checks, 7 before: 3 questions, 2 signals, 3 tests, 1 mitigant. 2 other checks with a clearer note, reason or meaning of unknown.

- OBS_LIT_006: its condition changed. Opens on its signal OBS_LIT_003 and on a case found by OBS_LIT_007; the note gains if_unknown, the default severity an institution can change, the horizon, the treatment of unprovided cases and what to record.
- OBS_LIT_003: from test to signal. A missing provision overstates the accounts but the party may still pay; OBS_LIT_006 opens on it and, at the amount claimed (at least the lawyers' expected loss), shows whether this very case breaks the claim, from figures the list already asks for.
- OBS_LIT_004: from test to signal. An open inquiry is an allegation that may end in a small fine; the new OBS_LIT_009 opens on it and is answerable from counsel's advice or the law's maximum, and the integrity finding still shows through the leads_to to CAS_KYC_AML_001 and CAS_REGULATORY_001.
- OBS_LIT_009: new test. Closes the gap the page named: no test set the worst outcome of an inquiry against what the party can pay, so OBS_LIT_004 had nothing to settle it; nothing elsewhere in the list asks it.
- OBS_LIT_010: new question. The margin of OBS_LIT_006 and OBS_LIT_009, a proposal on the page, from the figure already worked out to answer them; conditional, so no deal-wide question is added.

**[Shareholders](../assessment-topics/CAS_OWNERSHIP_001.md)** (CAS_OWNERSHIP_001). A necessary condition, observed. 10 checks, 8 before: 3 questions, 1 signal, 6 tests. 4 other checks with a clearer note, reason or meaning of unknown.

- OBS_OWN_007: from test to signal. A dispute that has ended leaves the shareholders settled and in agreement today, OBS_OWN_011 opens on it and a yes there shows this very dispute no longer breaks the claim, and the lender can answer it from judgments, settlements, resolutions and the register; an open dispute still contradicts the claim through OBS_OWN_011, which the note says to answer no at once.
- OBS_OWN_011: new test. The claim test the signal needs, asked only on a yes to OBS_OWN_007, so the count asked of every deal does not rise; as fixed, it judges the state of each dispute rather than the form in which it ended.
- OBS_OWN_012: new question. A no to OBS_OWN_010 hides whether payouts took a third or nearly all of the profit, the same accounts give the share anyway, and no other check of the list asks it.

**[Political exposure](../assessment-topics/CAS_PEP_001.md)** (CAS_PEP_001). A necessary condition, observed. 8 checks, 7 before: 2 questions, 5 tests, 1 mitigant. 5 other checks with a clearer note, reason or meaning of unknown.

- OBS_PEP_008: new test. OBS_PEP_003 shows only that the closer look is on file; nothing tested whether it explains the wealth behind the stake, the first half of the claim, and the page named that gap.

**[Sanctions](../assessment-topics/CAS_SANCTIONS_001.md)** (CAS_SANCTIONS_001). A necessary condition, observed. 5 checks, 5 before: 3 tests, 2 mitigants. 4 other checks with a clearer note, reason or meaning of unknown.

**[Source of the owners' funds](../assessment-topics/CAS_SOURCE_OF_FUNDS_001.md)** (CAS_SOURCE_OF_FUNDS_001). A necessary condition, observed. 9 checks, 6 before: 2 questions, 1 signal, 6 tests. 3 other checks with a clearer note, reason or meaning of unknown.

- OBS_SOF_007: new question. A margin beside OBS_SOF_002, asked only on a no, whose number the comparison in OBS_SOF_002's note already produces; it says how much equity cannot be counted.
- OBS_SOF_008: new test. The claim says 'lawful' and no check tested it; a named, affordable, documented source can still be the proceeds of crime, and screening the named source is ordinary source-of-wealth practice, distinct from the party's own record under CAS_KYC_AML_001.
- OBS_SOF_003: from test to signal. A third party's account, a detour or cash can still carry the party's own lawful money, and OBS_SOF_009 opens on it, settles that same route from statements a lender can demand, and gives no where the party cannot trace it, so the finding still shows.
- OBS_SOF_009: new test. The claim test the signal needs: it covers the leg from the party's account to the business that OBS_SOF_004 (source to the party's account) does not, so OBS_SOF_004 could not serve as the test.

**[Management](../assessment-topics/CAS_SUCCESSION_001.md)** (CAS_SUCCESSION_001). A robustness claim, observed. 7 checks, 7 before: 4 tests, 3 mitigants. 7 other checks with a clearer note, reason or meaning of unknown.

### Cash flow and debt

**[The accounts](../assessment-topics/CAS_ACCOUNTS_001.md)** (CAS_ACCOUNTS_001). A necessary condition, observed. 12 checks, 11 before: 1 question, 1 signal, 10 tests. 9 other checks with a clearer note, reason or meaning of unknown.

- OBS_ACC_006: from test to signal. An auditor can leave early over fees, a merger of firms or a group's choice of one auditor and the accounts still be reliable; OBS_ACC_013 opens on it, settles exactly this departure, and is answerable from the resignation letter and board minutes.
- OBS_ACC_013: new test. Closes the gap that making OBS_ACC_006 a signal leaves: an auditor that left over the figures still goes against the claim; it is asked nowhere else in the list and only when an early departure is found.

**[Changes that need a cause](../assessment-topics/CAS_CHANGES_001.md)** (CAS_CHANGES_001). A necessary condition, observed. 6 checks, 6 before: 6 tests. 6 other checks with a clearer note, reason or meaning of unknown.

**[Profitability](../assessment-topics/CAS_COST_001.md)** (CAS_COST_001). A robustness claim, observed. 7 checks, 6 before: 4 questions, 3 tests. 2 other checks with a clearer note, reason or meaning of unknown.

- OBS_COST_009: new question. A yes to OBS_COST_007 hides how close the worst year came to a loss.

**[Existing debt](../assessment-topics/CAS_DEBT_001.md)** (CAS_DEBT_001). A necessary condition, observed. 6 checks, 7 before: 2 questions, 3 tests, 1 mitigant. 4 other checks with a clearer note, reason or meaning of unknown.

**[Cash flow against debt service](../assessment-topics/CAS_DEBT_SERVICE_001.md)** (CAS_DEBT_SERVICE_001). A robustness claim, observed. 9 checks, 9 before: 2 questions, 2 signals, 3 tests, 2 mitigants. 3 other checks with a clearer note, reason or meaning of unknown.

- OBS_DS_008: its condition changed. It is the one test that settles both signals, opened by them with against: true, adds no check to every deal, and its note now records the case, inputs, model version and date, the treatment of single sums with the cover apart from them, and the conversion rate when OBS_DS_006 opened it.
- OBS_DS_005: from test to signal. Debt above about four times EBITDA does not contradict that cash flow covers debt service; OBS_DS_008, which opens on it, shows with bullets counted whether a later year falls short, and a lender usually has a base case for a leveraged corporate loan by diligence (CAS_PROJECTIONS_001 already assumes projections and a downside).
- OBS_DS_006: from test to signal. The cover in OBS_DS_003 already starts from cash, so weak conversion does not contradict the claim; OBS_DS_008 at the past conversion rate settles whether it breaks the forecast cover.

**[Bank: capital](../assessment-topics/CAS_FI_CAPITAL_001.md)** (CAS_FI_CAPITAL_001). A robustness claim, modelled. 10 checks, 7 before: 3 questions, 1 signal, 5 tests, 1 mitigant. 3 other checks with a clearer note, reason or meaning of unknown.

- OBS_FIC_007: new question. Closes the hidden margin of OBS_FIC_006 that the page proposed, from the same calculation, at no extra cost.
- OBS_FIC_003: from test to signal. A high payout leaves today's capital able to absorb likely losses, OBS_FIC_008 opens on it and tests this very exposure, and a lender can rerun the plan from figures it already holds, so all three conditions of rule 3 hold; it still prints as a risk signal.
- OBS_FIC_008: new test. The test that the payout signal needs: the capital plan rerun with past payouts or a binding limit, with driver, shock, horizon and assumptions named and the rate a guide; not asked elsewhere in the list.
- OBS_FIC_009: new test. Closes the quality-of-capital gap named in CHANGES.md 4.0.1: a loss takes the same points off tier 1 as off total capital, so where tier 2 debt flatters the total ratio the tier 1 headroom must be tested on the same guide.
- OBS_FIC_MIT_001: its condition changed. New capital also answers a failed OBS_FIC_008 or OBS_FIC_009; the note now says the failed test is rerun with it counting nothing twice, without changing what the question means.

**[Bank: earnings](../assessment-topics/CAS_FI_EARNINGS_001.md)** (CAS_FI_EARNINGS_001). A robustness claim, modelled. 7 checks, 6 before: 3 questions, 2 signals, 2 tests. 1 other check with a clearer note, reason or meaning of unknown.

- OBS_FIE_005: from test to signal. Large one-off gains leave the claim on lasting earnings possibly true; OBS_FIE_007 opens on it and reruns the same worst-year cover without those very gains, from the audited accounts; the guide of a third is unchanged and an answer below it records the amount.
- OBS_FIE_006: from test to signal. Interest booked and not received leaves the claim possibly true; OBS_FIE_007 takes that very amount (interest income less interest received in the cash flow statement) out of the profit and reruns the cover test; the guide of a tenth is unchanged.
- OBS_FIE_007: new test. It builds the page's proposal to take one-off gains out of the profit OBS_FIE_002 uses, is asked nowhere else in the list, opens only on the two signals, and is answerable from the audited accounts by diligence.

**[Bank: loan quality](../assessment-topics/CAS_FI_PORTFOLIO_001.md)** (CAS_FI_PORTFOLIO_001). A robustness claim, observed. 13 checks, 9 before: 2 questions, 6 signals, 5 tests. 2 other checks with a clearer note, reason or meaning of unknown.

- OBS_FIP_008: from test to signal. Counting loans late leaves the claim possibly true, since the loans may still be provided for, and OBS_FIP_010 settles that very exposure from an arrears report a lender gets at diligence.
- OBS_FIP_004: from test to signal. Restructured loans kept as performing are where losses hide but may be provided for; OBS_FIP_010 adds them to the count and tests coverage, a problem-loan measure analysts use.
- OBS_FIP_010: new test. Closes the gap the page named (a yes to OBS_FIP_002 rests on the institution's own classification) and is the test that the signals OBS_FIP_008 and OBS_FIP_004 open; not asked elsewhere, OBS_FIC_006 tests capital rather than coverage.
- OBS_FIP_006: from test to signal. Fast growth makes the bad-loan ratio uninformative rather than wrong, and OBS_FIP_011 settles it from a loan list with dates, which the coverage of the first half needs anyway.
- OBS_FIP_011: new test. The test the growth signal needs: loans by year of lending at the same age show whether the new lending is worse; asked nowhere else in the list.
- OBS_FIP_003: from test to signal. A sector or region above a quarter of the book is an exposure, not a loss capital cannot take; OBS_FIP_012 stresses that same sector or region against capital.
- OBS_FIP_007: from test to signal. Ten exposures above capital do not by themselves show that their failure would take the capital; OBS_FIP_012 fails the largest connected groups against capital.
- OBS_FIP_009: from test to signal. This is the paper's own currency-mismatch signal (section 6); OBS_FIP_012 takes a loss on those very loans against capital.
- OBS_FIP_012: new test. The second half of the claim had no test; it stresses each concentration found against the capital above the minimum, from figures the list already asks for, with the shock, the horizon and the guide loss rates named.
- OBS_FIP_013: new question. The margin of OBS_FIP_012, which the same calculation gives, as OBS_FIC_007 does for OBS_FIC_006.

**[Projections and downside](../assessment-topics/CAS_PROJECTIONS_001.md)** (CAS_PROJECTIONS_001). A robustness claim, modelled. 8 checks, 8 before: 3 questions, 5 tests. 6 other checks with a clearer note, reason or meaning of unknown.

**[Tax](../assessment-topics/CAS_TAX_STRUCTURE_001.md)** (CAS_TAX_STRUCTURE_001). A necessary condition, observed. 6 checks, 6 before: 1 question, 1 signal, 4 tests. 2 other checks with a clearer note, reason or meaning of unknown.

- OBS_TAX_005: from test to signal. A large assessment that is paid or provided for leaves the claim true, and OBS_TAX_007, which opens on it, settles that same assessment from evidence a lender holds by diligence; the note now asks for the profit each amount is measured against.
- OBS_TAX_007: from mitigant to test. Whether what the authority claims is paid or provided for is the first half of the claim itself, so it is the claim test the signal opens, not a mitigant; its question, assumption and disproved_by are unchanged and it gains why, ask, if_unknown and a note on what counts.

### Liquidity and financial risks

**[Financing given to customers and suppliers](../assessment-topics/CAS_CLIENT_FINANCE_001.md)** (CAS_CLIENT_FINANCE_001). A new claim. A robustness claim, modelled. 6 checks: 4 signals, 1 test, 1 mitigant.

- OBS_CLIENTFIN_001: new signal. Signal: the size of the book at its highest point against tangible equity (guide about a quarter) shows how much of the party's cash rests on others repaying.
- OBS_WC_009: moved here from CAS_WORKING_CAP_001, from test to signal. Advances to suppliers and farmers not returned within a season are a loan book gone bad, so they belong with the test of the whole book; ID, question, answer and note kept, a why and tested_by OBS_CLIENTFIN_005 added, and it became a signal.
- OBS_CLIENTFIN_002: new signal. Signal of loan quality: share more than ninety days overdue, rescheduled or rolled over, with the tenth guide that OBS_WC_005 already uses for trade receivables.
- OBS_CLIENTFIN_003: new signal. Signal of concentration: one borrower or linked group owing more than about a tenth of tangible equity, the large-exposure mark of the Basel framework, since one default alone then matters.
- OBS_CLIENTFIN_005: new test. The claim test: the month-by-month forecast of OBS_LIQ_007 run with collections at the worst rate of three years and the largest borrower paying nothing, which also shows a book funded by borrowing that falls due first.
- OBS_CLIENTFIN_MIT_001: new mitigant. Mitigant: deduction from payments to the same borrowers and security reduce the loss, a guarantee or credit insurance transfers it, and the case is run again with it, counting nothing twice.

**[Bank: funding and liquidity](../assessment-topics/CAS_FI_LIQUIDITY_001.md)** (CAS_FI_LIQUIDITY_001). A robustness claim, modelled. 12 checks, 10 before: 3 questions, 3 signals, 4 tests, 2 mitigants. 4 other checks with a clearer note, reason or meaning of unknown.

- OBS_FIL_002: from test to signal. Concentrated deposits leave the claim possibly true, OBS_FIL_011 opens on this signal and takes these same depositors out, and a gap case can be answered from the gap report or the maturity table; the note now records the share below the guide and the amounts by horizon.
- OBS_FIL_003: from test to signal. Loans above stable funding show reliance on renewal without contradicting the claim, and OBS_FIL_011 takes that same short-term wholesale funding to be not renewed.
- OBS_FIL_007: from test to signal. Its comparison leaves out loan repayments coming in, so the claim can still hold, and OBS_FIL_011 sets those repayments against the same unrenewed wholesale funding, by currency.
- OBS_FIL_011: new test. It closes the gap the page named: no check set scheduled receipts against funding payments under stated assumptions (paper, section 5), and it names the driver, shock, horizons and assumptions, with a run-off the institution can change.
- OBS_FIL_012: new question. The yes or no of OBS_FIL_011 hides the margin, and the gap report that answers the test gives the cumulative surplus anyway (Annex A.1, rule 6).
- OBS_FIL_004: its condition changed. A mitigant names the claim test its signals call for, so it now opens on OBS_FIL_011 too, and its note works that case again without counting the pledged securities twice where the case has been run.

**[Currency risk](../assessment-topics/CAS_FX_001.md)** (CAS_FX_001). A robustness claim, modelled. 15 checks, 13 before: 5 questions, 3 signals, 2 tests, 5 mitigants.

- OBS_FX_INPUT_001: from test to signal. A large imported share is an exposure with which the party may still pay.
- OBS_FX_CAPEX_001: from test to signal. A foreign-priced purchase does not by itself show that debt cannot be serviced. OBS_FX_010 opens on it and now settles that very purchase, its funding included, so the exposure still shows as a risk signal until it is tested.
- OBS_FX_010: new test. It closes the gap the page named: OBS_FX_009 moves only debt, so nothing tested the fall on imported inputs and committed purchases.
- OBS_FX_011: new question. The model that answers OBS_FX_009 or OBS_FX_010 gives the stressed cover anyway, and the paper asks for headroom and point of failure.
- OBS_FX_PASSTHROUGH_001: its condition changed. Rule 3 has a mitigant name the tests its signals call for. The added note avoids counting the past price recovery twice, and the hidden opening on a capital purchase alone is noted as a doubt.
- OBS_HEDGE_004: its condition changed. It names the tests its signals call for, and its note keeps the offset from being counted twice in the case.
- OBS_HEDGE_003: its condition changed. It names the tests, and its note reruns the case with the signed hedges for their share and term, as the paper's mitigant test asks (verify, test counterparty, recalculate).
- OBS_HEDGE_TENOR_001: its condition changed. It names the tests, and its note counts a hedge in the rerun only up to its end date.
- OBS_HEDGE_COUNTERPARTY_001: its condition changed. It names the tests, and its note excludes from the rerun hedges with a bank that fails the check unless a reason is given.

**[Liquidity](../assessment-topics/CAS_LIQUIDITY_001.md)** (CAS_LIQUIDITY_001). A robustness claim, modelled. 8 checks, 6 before: 2 questions, 5 tests, 1 mitigant. 4 other checks with a clearer note, reason or meaning of unknown.

- OBS_LIQ_009: new question. The margin of OBS_LIQ_007: a yes hides how close the party comes to running out, the same forecast gives the lowest balance anyway, and a negative figure is the shortfall the mitigant must cover (paper, Example A); no other check of the list asks it for this claim.
- OBS_DEBT_010: moved here from CAS_DEBT_001. Short-term debt that finances fixed assets, losses or loans to others says nothing of whether the party paid its lenders or disclosed all its debt; it bears on whether what falls due in twelve months can be paid without new borrowing.
- OBS_LIQ_MIT_001: its condition changed. Added {check: OBS_REV_009, against: true}: money promised in writing is the funding step of worked example A after the worst customer case; both checks are asked of borrower and repayment source, so the condition can hold.

**[Interest rate and price risk](../assessment-topics/CAS_RATE_PRICE_RISK_001.md)** (CAS_RATE_PRICE_RISK_001). A robustness claim, modelled. 10 checks, 8 before: 3 questions, 2 signals, 3 tests, 2 mitigants. 3 other checks with a clearer note, reason or meaning of unknown.

- OBS_RATE_004: new question. The page names the hidden headroom of the rate test, the same calculation yields the cover at no extra effort, and no other indicator asks for a stressed cover after a rise in rates.
- OBS_PRICE_002: from test to signal. A loss above a year's operating profit can still be met from cash and committed lines, and OBS_PRICE_006 tests exactly this move on this peak position from figures the lender holds.
- OBS_PRICE_004: from test to signal. A walk-away in the past does not by itself stop debt service. OBS_PRICE_006 counts the forward contracts at risk as open and tests whether the party still pays.
- OBS_PRICE_006: new test. The page shows that the price half of the claim had no test of debt service after the move.
- OBS_PRICE_005: its condition changed. A mitigant names the claim test its signals call for (rule 3), so OBS_PRICE_006 was added.

**[Working capital](../assessment-topics/CAS_WORKING_CAP_001.md)** (CAS_WORKING_CAP_001). A necessary condition, observed. 7 checks, 7 before: 1 question, 1 signal, 5 tests. 3 other checks with a clearer note, reason or meaning of unknown.

- OBS_WC_006: from test to signal. With no independent count the stock may still exist, OBS_WC_010 opens on the no and settles existence, and a lender can commission that check; the assumption now states what the question asks, and a why and if_unknown were added.
- OBS_WC_010: new test. It closes the gap left by making OBS_WC_006 a signal: one shortfall against a reconciled stock list contradicts the claim that the stock exists, with coverage recorded as in Example B; nothing else in the list asks it.

### Environmental, social and impact

**[Environment](../assessment-topics/CAS_ENVIRONMENTAL_001.md)** (CAS_ENVIRONMENTAL_001). A necessary condition, observed. 10 checks, 9 before: 2 questions, 6 tests, 2 mitigants. 8 other checks with a clearer note, reason or meaning of unknown.

- The claim is reworded. It read: "No environmental harm done by the party's operations, now or in the past, could close a site, cost more than the party has set aside, or come back on the lender."
- OBS_ENV_010: new question. A margin beside OBS_ENV_009, from figures the estimate and the accounts give anyway (Annex A.1, rule 6).

**[E&S screening](../assessment-topics/CAS_ES_SCREENING_001.md)** (CAS_ES_SCREENING_001). A necessary condition, observed. 8 checks, 8 before: 3 questions, 2 signals, 3 tests. 1 other check with a clearer note, reason or meaning of unknown.

- OBS_ES_003: from test to signal. A site or supply in a conflict, forced-labour or forest-clearing setting leaves the claim possibly true (its note says it is about the setting, not the conduct); OBS_ES_005 opens on it with against: true and, covering and visiting each flagged site, settles that exposure; an independent E&S review is ordinary by due diligence; the leads_to on land, supply and country risk still fire.
- OBS_ES_004: from test to signal. Lenders that follow a safeguard standard take category A deals after a full assessment and independent review, so an A calls for OBS_ES_005 rather than contradicting the claim; the barred-lender case is named in the note and left for credit review.
- OBS_ES_005: from mitigant to test. An independent assessment neither removes, absorbs nor shifts a risk, so it is not a mitigant (paper, section 4; Annex A.1, rule 7); without it, a flagged setting or category A is not shown to be assessable against the lender's standard.

**[Impact and additionality](../assessment-topics/CAS_IMPACT_001.md)** (CAS_IMPACT_001). A necessary condition, observed. 8 checks, 7 before: 4 questions, 1 signal, 3 tests. 2 other checks with a clearer note, reason or meaning of unknown.

- When the claim applies has changed.
- OBS_IMPACT_008: from test to signal. A yes on loans to comparable borrowers leaves the claim possibly true. OBS_IMPACT_013 opens on it and settles the same financing for this borrower from correspondence, term sheets and debt terms, so all three conditions of rule 3 hold.
- OBS_IMPACT_013: new test. It is the claim test on financial additionality for this borrower that OBS_IMPACT_008's market branch needs.

**[Land and supply chain](../assessment-topics/CAS_LAND_SUPPLY_CHAIN_001.md)** (CAS_LAND_SUPPLY_CHAIN_001). A necessary condition, observed. 10 checks, 10 before: 1 question, 2 signals, 5 tests, 2 mitigants. 4 other checks with a clearer note, reason or meaning of unknown.

- The claim is reworded. It read: "The land the party uses is held securely and was acquired fairly, and neither that land nor the party's supply chain involves the clearing of natural forest or forced or child labour."
- OBS_LAND_002: from test to signal. Displacement with fair consultation and compensation leaves 'acquired fairly' true (condition a). OBS_LAND_005 opens on it with against: true and settles fairness for those same people (condition b).
- OBS_LAND_004: from test to signal. Indigenous or customary users on or near the land do not by themselves make the acquisition unfair (a).
- OBS_LAND_005: from mitigant to test. How displaced people and customary users were treated is what decides 'acquired fairly', so a no contradicts the claim.
- OBS_SUPPLYCHAIN_001: its condition changed.
- OBS_SUPPLYCHAIN_002: its condition changed. if_unknown added: unchecked land or supply leaves the claim not verified, which matches the note's 'not known'.
- OBS_SUPPLYCHAIN_003: its condition changed.

**[Development outcomes reached](../assessment-topics/CAS_OUTCOME_TARGET_001.md)** (CAS_OUTCOME_TARGET_001). A new claim. An outcome target, observed. 3 checks: 1 question, 1 test, 1 mitigant.

- OBS_OUTCOME_001: new test. Claim test: at its target date, measured on the same definition, boundary and method as its baseline, has every agreed outcome reached its target; one miss is a no, a result on another basis is not an answer, the borrower's report is own word until traced to records or verified.
- OBS_OUTCOME_002: new question. Margin of the test (Annex A.1 rule 6), asked once OBS_OUTCOME_001 is answered: for the weakest outcome, the share of the targeted change reached (Example D: 75 percent, a miss of five percentage points).
- OBS_OUTCOME_MIT_001: new mitigant. Remedy mitigant on OBS_OUTCOME_001 against: an agreed corrective plan with actions, a responsible party and a new date; OBS_OUTCOME_001 is answered again on the new date and the earlier miss is kept.

**[Labour and community](../assessment-topics/CAS_SOCIAL_001.md)** (CAS_SOCIAL_001). A necessary condition, observed. 10 checks, 8 before: 1 signal, 8 tests, 1 mitigant. 5 other checks with a clearer note, reason or meaning of unknown.

- OBS_SOC_010: new test. No check tested whether the workplaces meet the safety rules today, only past deaths and disabling accidents and labour law; this claim test follows worked example B (a set of sites and required guards, one absence contradicts, partial coverage stays visible) and is asked where the deal is category A or B.
- OBS_SOC_006: from test to signal. Unequal but lawful terms leave the claim possibly true, and OBS_SOC_009 opens on it and settles for the same workers whether the terms are lawful, from contracts, payroll, housing and worker interviews that an E&S consultant gathers in diligence.
- OBS_SOC_009: new test. Closes the gap of a signal without a test: a fee for the job, held papers or terms below the law contradict lawful and safe employment, and nothing else in the list asks it of the party's own workforce.
- OBS_SOC_008: its condition changed. The action plan now opens on OBS_SOC_010 as well, and its note asks, after a missing guard or measure, why the safety system let it be missing and that it be seen in place on a later inspection (worked example B, mitigant row).

### Links

**[Builder and operator](../assessment-topics/CAS_BUILDER_OPERATOR_001.md)** (CAS_BUILDER_OPERATOR_001). A necessary condition, observed. 8 checks, 8 before: 1 signal, 6 tests, 1 mitigant. 6 other checks with a clearer note, reason or meaning of unknown.

- OBS_BUILDOP_006: from test to signal. Judged against the original claim, a builder owned by the sponsor can still be experienced, bound, and made to pay or be replaced.
- OBS_BUILDOP_008: from mitigant to test. It is the claim test the signal OBS_BUILDOP_006 needs. If the lender cannot enforce against a firm the sponsor controls, nothing else in the indicator settles that, and it is a finding against 'can be made to pay'.

**[Completion support](../assessment-topics/CAS_COMPLETION_SUPPORT_001.md)** (CAS_COMPLETION_SUPPORT_001). A necessary condition, observed. 6 checks, 5 before: 6 tests. 4 other checks with a clearer note, reason or meaning of unknown.

- OBS_COMPSUPPORT_007: new test. A fixed end date was recorded but never compared with anything, so support that lapses before the loan's completion longstop passed unseen; nothing else in the list asks it, it opens only on 'other', and the facility agreement holds the longstop at diligence.

**[Material contract](../assessment-topics/CAS_CONTRACT_REVIEW_001.md)** (CAS_CONTRACT_REVIEW_001). A necessary condition, observed. 9 checks, 8 before: 3 questions, 5 tests, 1 mitigant. 6 other checks with a clearer note, reason or meaning of unknown.

- OBS_CONT_009: new question. The yes/no of OBS_CONT_005 hides how long the tail is; the contract and the term sheet that answer OBS_CONT_005 give both dates anyway (Annex A.1 rule 6), and no other check asks it.

**[Owner and group](../assessment-topics/CAS_GROUP_LINK_001.md)** (CAS_GROUP_LINK_001). A robustness claim, observed. 16 checks, 14 before: 4 questions, 3 signals, 7 tests, 2 mitigants. 6 other checks with a clearer note, reason or meaning of unknown.

- OBS_GROUP_006: from test to signal. A block on payments up to the owner is a claim test of cash coming up; ID and all fields kept.
- OBS_GROUP_007: from test to signal. Signal of lenders of the company ranking first, moved with OBS_GROUP_013, the test it names; ID and all fields kept.
- OBS_GROUP_010: from test to signal. Signal of an owner whose debt needs the company's cash, moved with OBS_GROUP_013, the test it names; still asked of every owner tie as before.
- OBS_GROUP_013: new test. The weak-year test that decides the claim; its when still names OBS_GROUP_007 and OBS_GROUP_010, now in the same indicator.
- OBS_GROUP_014: new question. The margin of OBS_GROUP_013 goes with its test.
- OBS_GROUP_MIT_001: its condition changed. It answers the signal OBS_GROUP_010, so its condition names the test that signal calls for; its note now says for whom it is a remedy.
- OBS_GROUP_MIT_002: its condition changed. A direct claim on the company answers OBS_GROUP_006, OBS_GROUP_007 and OBS_GROUP_013, all now here.

**[The guarantee](../assessment-topics/CAS_GUARANTEE_001.md)** (CAS_GUARANTEE_001). A necessary condition, observed. 9 checks, 9 before: 1 question, 7 tests, 1 mitigant. 9 other checks with a clearer note, reason or meaning of unknown.

**[The guarantor's capacity](../assessment-topics/CAS_GUARANTOR_CAPACITY_001.md)** (CAS_GUARANTOR_CAPACITY_001). A robustness claim, observed. 10 checks, 9 before: 3 questions, 1 signal, 6 tests. 5 other checks with a clearer note, reason or meaning of unknown.

- OBS_GTOR_005: from test to signal. The paper's own example (Annex A.5) of this very exposure: dependence on the borrower is not proof of joint failure and opens the joint cash-flow test OBS_GTOR_010, which settles it; the lead to the repayment thesis moved to that test.
- OBS_GTOR_010: new test. The claim test OBS_GTOR_005 needs as a signal: the guarantor's cash in the borrower's downside case with its receipts from the borrower cut, dividends counted as nil where the loan blocks them, with driver, shock, horizon and a guide severity named; asked only when OBS_GTOR_005 goes against.

**[Key customer](../assessment-topics/CAS_OFFTAKER_CREDIT_001.md)** (CAS_OFFTAKER_CREDIT_001). A robustness claim, observed. 9 checks, 9 before: 3 questions, 3 signals, 2 tests, 1 mitigant. 2 other checks with a clearer note, reason or meaning of unknown.

- OBS_OFFTAKER_009: from test to signal. A weak or unknown standing does not make the claim false. It opens OBS_OFFTAKER_007, whose yes shows that losing this same customer leaves the claim true, and a lender can answer that test.
- OBS_OFFTAKER_007: its condition changed. Asked only once the first half is in doubt (no contract, or a signal or late payment), a no leaves neither half.
- OBS_OFFTAKER_010: from test to signal. A customer that squeezes price and terms still buys and pays. Whether the seller could sell elsewhere at about the same price (OBS_OFFTAKER_007) settles that exposure.
- OBS_OFFTAKER_005: from test to signal. A contract that costs nothing to leave leaves the claim possibly true and opens OBS_OFFTAKER_007, which settles it.

**[Other lenders](../assessment-topics/CAS_OTHER_LENDERS_001.md)** (CAS_OTHER_LENDERS_001). A necessary condition, observed. 8 checks, 8 before: 3 signals, 4 tests, 1 mitigant. 2 other checks with a clearer note, reason or meaning of unknown.

- OBS_LENDER_002: from test to signal. The claim is qualified by 'without the lender having a say', so security or account control held by the other lender leaves it true where an agreement stops that lender enforcing without the lender's consent, which OBS_LENDER_MIT_001 tests from the intercreditor agreement; if_unknown added.
- OBS_LENDER_005: from test to signal. A loan callable at will breaks the claim only where the other lender may call it without the lender's say, which the standstill in OBS_LENDER_MIT_001 tests; the leads_to liquidity still carries the finding; if_unknown added.
- OBS_LENDER_006: from test to signal. An earlier default under the other loan breaks the claim only if the other lender may act on it without the lender's consent, which OBS_LENDER_MIT_001 tests; the leads_to covenant design still carries it; if_unknown added.
- OBS_LENDER_MIT_001: from mitigant to test. The claim names the lender's say, so the agreement giving it is what contradicts or upholds the claim once security, a call at will or an earlier default is shown; why, ask, if_unknown and a note on the reach of the agreement, the insolvency order and counsel's reading added.
- OBS_LENDER_MIT_002: its condition changed. A mitigant names the claim test its signal OBS_LENDER_005 calls for, so OBS_LENDER_MIT_001 joins its when; its note now calls it a remedy after which OBS_LENDER_004 is answered again.

**[Support between projects](../assessment-topics/CAS_PORTFOLIO_SUPPORT_001.md)** (CAS_PORTFOLIO_SUPPORT_001). A necessary condition, observed. 11 checks, 8 before: 1 question, 1 signal, 9 tests. 5 other checks with a clearer note, reason or meaning of unknown.

- OBS_PORTSUPPORT_010: new test. OBS_PORTSUPPORT_005 goes against the claim only when a trigger is unclear, so triggers limited to construction delay or cost overrun passed.
- OBS_PORTSUPPORT_011: new test. OBS_PORTSUPPORT_006 passed a release before repayment that its own note calls a gap. A yes/no test lets a later shortfall without support contradict the claim, and leaves the reference point and options of OBS_PORTSUPPORT_006 unchanged.
- OBS_PORTSUPPORT_008: from test to signal. A shared customer, resource or tariff leaves the claim able to hold. The paper's guarantee example (Annex A.5) says such a dependency is not proof of joint failure and calls for a joint cash-flow test.
- OBS_PORTSUPPORT_009: new test. It is the joint cash test that settles the shared-driver signal. A no shows, under a stated shock and horizon, that the supporting project's cash would not reach the supported project, and a lender can answer it from both projects' models by diligence.

**[Related parties](../assessment-topics/CAS_RELATED_PARTY_001.md)** (CAS_RELATED_PARTY_001). A necessary condition, observed. 12 checks, 10 before: 3 questions, 2 signals, 7 tests. 4 other checks with a clearer note, reason or meaning of unknown.

- OBS_RP_PEAK_001: from test to signal. A peak above the year-end balance does not by itself take value out. OBS_RP_PEAK_002 opens on it and is answered from figures already asked, with a favourable answer showing that the very balance is small against capital.
- OBS_RP_PEAK_002: new test. It is the test that settles OBS_RP_PEAK_001: the peak balance measured against the reference point of OBS_RP_EXPOSURE_001.
- OBS_RP_PERIMETER_001: from test to signal. A merger or carve-out with an unrelated party leaves a claim about related-party value true.
- OBS_RP_PERIMETER_002: new test. Nothing tested whether a related-party transfer of a business was at a fair price, although the page names this as what shows the claim wrong.

**[Key supplier](../assessment-topics/CAS_SUPPLIER_LINK_001.md)** (CAS_SUPPLIER_LINK_001). A robustness claim, modelled. 7 checks, 6 before: 2 questions, 3 signals, 2 tests. 1 other check with a clearer note, reason or meaning of unknown.

- OBS_SUPPLIER_002: from test to signal. A buyer that cannot replace the supplier within three months or at under a tenth more cost still meets the claim if the supplier keeps delivering or stock and contracted supply bridge to a replacement, which OBS_SUPPLIER_MIT_001 tests for this same supplier from stock records, contracts and the time to replace recorded here.
- OBS_SUPPLIER_003: from test to signal. Distress shows the supplier may stop, not that it will; the claim still holds if the buyer bridges to a replacement, and OBS_SUPPLIER_MIT_001 opens on it and settles that very exposure, so the finding still shows as a signal and challenges the claim when the answer is neither.
- OBS_SUPPLIER_004: from test to signal. A supplier may keep delivering without a contract, and OBS_SUPPLIER_MIT_001, already open whenever this check is asked, tests whether the buyer carries on without it.
- OBS_SUPPLIER_MIT_001: from mitigant to test, its condition changed. Stock held and supply already under contract are the buyer's own means at the date of the test, like the unrestricted cash in the baseline of the paper's Example A, so whether they last until a replacement delivers is the test of the claim's second half, not a mitigant.
- OBS_SUPPLIER_006: new question. The choice hides whether stock outlasts the replacement by days or months, the figures that answer the test give the margin anyway, and no other check in the list asks it.

**[Support undertaking](../assessment-topics/CAS_SUPPORT_UNDERTAKING_001.md)** (CAS_SUPPORT_UNDERTAKING_001). A necessary condition, observed. 7 checks, 6 before: 1 signal, 6 tests. 3 other checks with a clearer note, reason or meaning of unknown.

- OBS_SUPPORTLTR_001: from question to test. A letter that states an intention or a policy only contradicts 'something definite' in the claim as worded, and the page showed that no_firm_promise went against nothing; the question, options and earlier answers are unchanged.
- OBS_SUPPORTLTR_004: from test to signal. Every supports link makes its giver a guarantor, so OBS_GTOR_007 already searches the same giver's record of walking away; a leads_to CAS_GUARANTOR_CAPACITY_001 and one note sentence say to search once there and answer here counting only undertakings of this kind.
- OBS_SUPPORTLTR_007: new test. It is the claim test that the signal OBS_SUPPORTLTR_004 needs: it is asked only after a past refusal, asks one thing, is not asked elsewhere in the list in this form, and a lender can answer it at legal documentation from the undertaking, the opinion and the record of the earlier refusal.

### The facility

**[Authorisation](../assessment-topics/CAS_AUTHORIZATION_001.md)** (CAS_AUTHORIZATION_001). A necessary condition, observed. 6 checks, 6 before: 6 tests. 6 other checks with a clearer note, reason or meaning of unknown.

**[Conditions and follow-up](../assessment-topics/CAS_CONDITIONS_001.md)** (CAS_CONDITIONS_001). A necessary condition, observed. 9 checks, 9 before: 1 question, 7 tests, 1 mitigant. 7 other checks with a clearer note, reason or meaning of unknown.

- OBS_COND_003: from test to question. A change since approval does not make the claim as worded false, and no test opens on it, so it is the paper's reassessment: a question that reopens the claim through a new look_again_when trigger; the real findings it could hide (a dropped condition, a drawing against an unmet condition) still show under OBS_COND_001 and OBS_COND_004.
- OBS_COND_009: its condition changed. Its condition on OBS_COND_003 reads 'is: true' because that check no longer has an assumption, which keeps it opening on the same answers as before; its note now says it is a remedy whose result is followed under OBS_COND_008, with the yes to OBS_COND_005 kept.

**[Covenants](../assessment-topics/CAS_COVENANT_DESIGN_001.md)** (CAS_COVENANT_DESIGN_001). A necessary condition, observed. 14 checks, 11 before: 3 questions, 1 signal, 10 tests. 8 other checks with a clearer note, reason or meaning of unknown.

- OBS_COV_013: new question. Builds the page's proposal to record the headroom under OBS_COV_004 as a number; the same downside run gives it, and it is asked only when OBS_COV_004 passes.
- OBS_COV_014: new question. Builds the page's proposal to record the time between first breach and shortfall, which OBS_COV_004's note already asks the run to show; months make periods of different lengths comparable.
- OBS_COV_008: from test to signal. A breach in the latest certificate is the warning the claim says covenants give, so it cannot by itself contradict the claim; OBS_COV_012 opens on it and settles whether it came in time, from the certificate and its accounts.
- OBS_COV_012: new test. The claim test that the signal OBS_COV_008 needs: a breach first reached only after cash flow stopped covering debt service shows the covenants warned too late, on the same criterion as OBS_COV_004, from documents the lender receives at monitoring.

**[Legal standing](../assessment-topics/CAS_LEGAL_CAPACITY_001.md)** (CAS_LEGAL_CAPACITY_001). A necessary condition, observed. 4 checks, 4 before: 4 tests. 4 other checks with a clearer note, reason or meaning of unknown.

**[Asset given as security](../assessment-topics/CAS_SECURITY_ASSET_001.md)** (CAS_SECURITY_ASSET_001). A necessary condition, observed. 12 checks, 10 before: 2 questions, 2 signals, 8 tests. 6 other checks with a clearer note, reason or meaning of unknown.

- OBS_SECASSET_006: from test to signal. A junior charge, or one deducted in the forced-sale value, leaves the claim true; OBS_SECASSET_011 opens on it, settles this very exposure and is answerable from counsel, the registers and the valuation.
- OBS_SECASSET_011: new test. The claim test that the signal 006 needs: whether each claim found ranks ahead, binds a buyer or can stop the sale and is deducted, with a claim released as a condition of drawing counted as gone.
- OBS_SECASSET_008: from test to signal. Where enforcement must go through the courts the lender can still take and sell the asset, so a no is an exposure, settled by OBS_SECASSET_012 from figures the list already asks for (the valuer's sale time in 004, counsel's court time in 008).
- OBS_SECASSET_012: new test. The claim test that the signal 008 needs: whether the forced-sale value allows for the time, costs and auction discount of a court sale.

**[Security in law](../assessment-topics/CAS_SECURITY_LEGAL_001.md)** (CAS_SECURITY_LEGAL_001). A necessary condition, observed. 9 checks, 7 before: 2 signals, 6 tests, 1 mitigant. 4 other checks with a clearer note, reason or meaning of unknown.

- OBS_SECLG_002: from test to signal. A prior general charge, lien or attachment that is discharged at the first drawing or cannot stop enforcement leaves the security creatable, registrable and enforceable, and OBS_SECLG_007, answerable from counsel, the registers and the conditions of drawing, settles it; the finding still prints as a signal.
- OBS_SECLG_007: new test. Closes the gap of a signal without a test: it opens only on a yes to OBS_SECLG_002 and asks whether what was found stops enforcement, nothing about value.
- OBS_SECLG_004: from test to signal. Preferential claims for wages, taxes and insolvency costs exist almost everywhere and reduce recovery without stopping enforcement, so as a test it marked the claim challenged on nearly every deal; the part that contradicts the claim is tested by OBS_SECLG_008 and the question's meaning is unchanged.
- OBS_SECLG_008: new test. Asks only the part of OBS_SECLG_004 that contradicts the claim, an open-ended suspension or a bar on a foreign lender, opens only on a yes to OBS_SECLG_004, and counsel answers it.
- OBS_SECLG_MIT_001: its condition changed. Opens also on the new test OBS_SECLG_008, which the signal OBS_SECLG_004 now calls for, and its note says how the added recovery is counted without double counting.

**[Security package](../assessment-topics/CAS_SECURITY_PACKAGE_001.md)** (CAS_SECURITY_PACKAGE_001). A robustness claim, modelled. 8 checks, 7 before: 2 questions, 1 signal, 4 tests, 1 mitigant. 3 other checks with a clearer note, reason or meaning of unknown.

- OBS_SECPKG_007: from test to signal. Shared security or a senior creditor takes part of the proceeds without by itself leaving the lender unpaid, so the claim can still be true; OBS_SECPKG_009 opens on it, settles this very exposure, and is answerable from the intercreditor agreement, the debt schedule and the valuations.
- OBS_SECPKG_009: new test. It closes the gap that a signal needs a test that opens on it, and adds what a credit analyst expects: other creditors that share or rank ahead are taken at their peak, as undrawn lines are usually drawn by default; no check elsewhere in the list asks it.
- OBS_SECPKG_MIT_001: its condition changed. A guarantee answers a shortfall shown by OBS_SECPKG_009 as well as OBS_SECPKG_006; the note says it is a transfer that leaves the failed answer standing, which shortfall to compare, and where the guarantor is tested.

**[Terms](../assessment-topics/CAS_TERM_SHEET_001.md)** (CAS_TERM_SHEET_001). A robustness claim, modelled. 8 checks, 7 before: 4 questions, 3 tests, 1 mitigant. 4 other checks with a clearer note, reason or meaning of unknown.

- OBS_TS_012: new question. It closes a hidden margin that the page names: a yes to OBS_TS_007 hides how short the cash is.

## Assumptions and open points

- Every change is the work of one AI assistant, read again by a second. Nobody who does credit work has read it. The page of each claim lists under "To confirm" what such a reader should look at first.
- The reasons are those the AI assistants gave. Where a reason is missing, the check changed in a way its AI assistant did not report, and the file and the page of the claim have it.
- **Claims reported as joining two claims, and not split.** Labour and community ([CAS_SOCIAL_001](../assessment-topics/CAS_SOCIAL_001.md)), the basis of a forecast and its downside ([CAS_PROJECTIONS_001](../assessment-topics/CAS_PROJECTIONS_001.md)), and title against value ([CAS_SECURITY_ASSET_001](../assessment-topics/CAS_SECURITY_ASSET_001.md)) are the next to consider. For the others, the second half has no test of its own, or its failure reads the same for repayment.
- **Asked of the tool, and not built.** A risk signal that names a test in another claim, for the same subject: this was asked most often. A condition that looks across subjects, from a link to a party or from a financed project to its borrower. "And" and "not" in when a claim applies. A changed input that reopens a test.
- **Asked of the lists in `bankability/ontology/`, and not built.** A kind of subject for a development outcome, so that its baseline, target and result are numbers of their own. A role for whoever gives protection, such as an insurer or the bank behind a letter of credit, so that its capacity is tested as a guarantor's is. A link to a driver, for exposures that fail together.
- **For the owner.** Indicators for a fund that borrows. Whether what is a lender's own policy belongs in an institution's layer, not in the common list. The guide figures, which the pages list under "To confirm".
- Equity return and exit have no claim: the list is for lending.

## Sources

- The reports of the AI assistants that rebuilt and read each claim on 1 December 2026. They are not in the repository.
- The list before the rebuild, version 4.5.0, and after it, version 5.0.0.
- The methodology paper, version 76.
