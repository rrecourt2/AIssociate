---
title: Key supplier
about: CAS_SUPPLIER_LINK_001
---

# Key supplier

<!-- build:begin description -->
Production stops when an essential input stops arriving. Here the questions are how much of the need one supplier meets, whether it shows signs of strain, and whether a contract binds it to deliver for the life of the loan. The topic also looks at what would keep production going if it failed, such as stock or a second supplier under contract, and at advances paid to it without security.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Assumption:** The supplier will keep delivering until the loan is repaid, or the buyer can replace it before its own production stops.
- **Assessment area:** Relationships. **Asked of:** supplies_to. **Ideally by:** Due diligence.
- **Statement type:** resilience assumption, modelled.
- **Matters more when:**
  - OBS_SECTOR_001 is `project`. A project usually has one supplier of its fuel, its feedstock or a key service.
  - OBS_SECTOR_002 is `agribusiness`. A crop that is not delivered cannot be made up before the next harvest.
- **Looked at again when a new source arrives:**
  - Supply agreement. A new draft or an amendment can change the volume, the price formula or the term.
- **Leads to:**
  - [Material contract](CAS_CONTRACT_REVIEW_001.md), when OBS_SUPPLIER_004 is yes. The contract is reviewed as an entity of its own.
  - [Financing given to customers and suppliers](CAS_CLIENT_FINANCE_001.md), when OBS_SUPPLIER_005 is yes. Money paid ahead to suppliers is financing the buyer gives, and is tested there with the rest of its loans and advances.
- **Checks:** 2 questions, 3 risk signals, 2 tests. Conditional: 3 of 7.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_SUPPLIER_001 | question | number |  | What share of the buyer's need for this input does the supplier deliver? |
| OBS_SUPPLIER_002 | risk signal | yes/no |  | If this supplier stopped delivering, could the buyer get the same input in the volume it needs from other ... |
| OBS_SUPPLIER_003 | risk signal | yes/no |  | In the last 24 months, has the supplier shown a sign that it may not keep delivering: a missed or short ... |
| OBS_SUPPLIER_004 | risk signal | yes/no | OBS_SUPPLIER_002 goes against its assumption | Does a signed contract oblige the supplier to deliver the volume the buyer needs, at a fixed price or under a ... |
| OBS_SUPPLIER_005 | test | yes/no |  | Has the buyer paid the supplier in advance for more than about one month of deliveries (advances, deposits or ... |
| OBS_SUPPLIER_MIT_001 | test | choice | OBS_SUPPLIER_002 or OBS_SUPPLIER_003 or OBS_SUPPLIER_004 goes against its assumption | What would keep the buyer supplied if this supplier stopped: stock of the input that lasts until a new ... |
| OBS_SUPPLIER_006 | question | number | OBS_SUPPLIER_MIT_001 is answered | In the case of OBS_SUPPLIER_MIT_001, by how many days would the buyer's stock and its second supplier carry ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** It is asked of each `supplies_to` relationship, which a yes to OBS_INPUT_001, among other checks, calls for. OBS_SUPPLIER_001 measures the supplier's share. Two checks with no condition look for exposure: OBS_SUPPLIER_002, whether the buyer could replace the supplier within about three months at no more than about a tenth more cost, and OBS_SUPPLIER_003, signs of distress at the supplier. A no to OBS_SUPPLIER_002 opens OBS_SUPPLIER_004, a contract that binds the supplier until final repayment; a yes there leads to CAS_CONTRACT_REVIEW_001. An adverse answer to any of the three opens OBS_SUPPLIER_MIT_001, which asks whether stock or a second supplier bound by contract would carry production until a replacement delivers, set against the time to replace estimated for OBS_SUPPLIER_002. OBS_SUPPLIER_006 records the days to spare or short. OBS_SUPPLIER_005, unsecured advances to the supplier, stands apart; a yes leads to [CAS_CLIENT_FINANCE_001](CAS_CLIENT_FINANCE_001.md), where the buyer's advances to all its suppliers are tested together, and its note asks that OBS_ACTIVITY_001 record the financing so that the topic opens.

**In the paper's terms.** A resilience assumption, modelled: production goes on if the supplier stops, either because it keeps delivering or because the buyer bridges to a replacement. Repayment by the buyer is at stake. The test that decides it, OBS_SUPPLIER_MIT_001, sets stock and bound supply against an estimated time to replace in the case of a complete stop, so it shows whether the statement fails under that case; OBS_SUPPLIER_003, OBS_SUPPLIER_004 and OBS_SUPPLIER_005 rest on what is observed. OBS_SUPPLIER_001 is [discovery](../reference/discovery.md). OBS_SUPPLIER_002, OBS_SUPPLIER_003 and OBS_SUPPLIER_004 are [risk signals](../reference/risk-signal.md): with any of them adverse the supplier may still deliver, or the buyer may still bridge. All three point to the same exposure, this supplier stopping, and one [test](../reference/test.md) takes them together: OBS_SUPPLIER_MIT_001, whose answer neither contradicts the statement's second half. It was a [mitigation check](../reference/mitigation-measure.md); it is a test because stock held and supply already under contract are the buyer's own means, as unrestricted cash is in the paper's Example A, not something added once the risk shows. OBS_SUPPLIER_006 is its margin. OBS_SUPPLIER_005 stays a test, observed: no test here settles a loss of advances, which falls outside the statement (see below). The time to replace a supplier is a judgment, and the note of OBS_SUPPLIER_MIT_001 asks who made it.

**What its tests can and cannot establish.** OBS_SUPPLIER_MIT_001 sets two times against each other, how long the buyer can produce without the supplier and how long a replacement takes to qualify and deliver, and OBS_SUPPLIER_006 shows the margin; both rest on an estimate of the time to replace. A yes to OBS_SUPPLIER_002 with no sign of distress opens no test, so a buyer whose stock would not last the three months of the guide is not tested. A replacement at a much higher cost keeps production going, so OBS_SUPPLIER_MIT_001 does not test it; the price of the input is tested under CAS_INPUT_CONC_001. A contract under OBS_SUPPLIER_004 gives a right to delivery, not the means to deliver, as the paper says of a right to payment (paper, section 4). Suppliers are taken one at a time, so two that rely on the same scarce input are not tested together (paper, section 4). The framework has no mitigation check here: a stock the buyer undertakes to build, or a second source newly contracted, would be answered through OBS_SUPPLIER_MIT_001 again on a new date.

**History.** OBS_SUPPLIER_004 replaced a version 3 check on a remaining tenor below five years, which meant nothing without the loan (CHANGES.md, version 4.0.1). The rebuild made OBS_SUPPLIER_002, OBS_SUPPLIER_003 and OBS_SUPPLIER_004 risk signals tested by OBS_SUPPLIER_MIT_001, which became the test, and added its margin in days, OBS_SUPPLIER_006 (CHANGES.md, version 5.0.0). For the whole framework, OBS_SUPPLIER_005 was given a lead to [CAS_CLIENT_FINANCE_001](CAS_CLIENT_FINANCE_001.md), the new topic on financing given to customers and suppliers (CHANGES.md, version 5.0.0).

**Open points.**

- Not built: a separate modelled test of days of production against the time to replace. OBS_SUPPLIER_MIT_001 already makes that comparison, and OBS_SUPPLIER_006 records the margin.
- OBS_SUPPLIER_005 stays on this relationship, because it is asked of the `supplies_to` relationship and the book of advances is asked of the buyer; it leads to [CAS_CLIENT_FINANCE_001](CAS_CLIENT_FINANCE_001.md), and one list of advances by recipient answers both. To confirm that it stays a test here, although no test of this topic settles a loss of advances.
- To confirm: OBS_SUPPLIER_MIT_001 as the test, and OBS_SUPPLIER_002, OBS_SUPPLIER_003 and OBS_SUPPLIER_004 as risk signals, so that a supplier in distress no longer gives the topic an adverse finding until OBS_SUPPLIER_MIT_001 is answered.
- To confirm: OBS_SUPPLIER_006, the days to spare, as the margin to record.
- To confirm: the basis, modelled, because OBS_SUPPLIER_MIT_001 rests on a case and an estimate of the time to replace rather than on what is seen alone.
- To confirm: the guides of three months and a tenth (OBS_SUPPLIER_002) and one month (OBS_SUPPLIER_005).

**Sources.**

- Paper, sections 4, 5 and 6, and Example A.
- CHANGES.md, versions 4.0.1 and 5.0.0.
