---
title: Key supplier
about: CAS_SUPPLIER_LINK_001
---

# Key supplier

<!-- build:begin description -->
Production stops when an essential input stops arriving. Here the questions are how much of the need one supplier meets, whether it shows signs of strain, and whether a contract binds it to deliver for the life of the loan. The topic also looks at what would keep production going if it failed, such as stock or a second supplier under contract, and at advances paid to it without security.
<!-- build:end -->

## When one supplier can stop the plant

Most inputs can be bought from someone else at a price. The supplier that matters is the one that cannot be replaced quickly: the owner of the only pipeline or grid connection, the holder of a licence or a technology, the one producer within transport distance, or simply a supplier whose product a customer has approved and whose replacement would have to go through tests and certification again. The time to replace, counted from the day deliveries stop to the day a new supplier's first deliveries arrive, is the figure on which everything else turns. It is an estimate, and it is often longer than management first suggests.

Two things can keep production going when such a supplier falters. The first is the supplier itself: a sound business, bound by a contract to deliver the volume needed at an agreed price or formula for as long as the loan runs. A contract gives a right to delivery, not the means to deliver, so its value depends on the supplier's own condition, and a missed delivery, a loss, a default or a lost licence in recent years is a warning. The second is the buyer's own cover: stock that lasts until a replacement delivers, or a second supplier that already delivers part of the need and is bound to deliver more. A second source that has been named and has never delivered buys no time at all. The comparison that settles the matter is between two periods: how long the buyer can produce without the supplier, and how long a replacement takes.

The nature of the input often decides which cover is possible. Coal, grain or spare parts can be stockpiled. Fresh produce, gas through a pipe or electricity cannot, and then only a second source carries production. In the Cedar Foods example the dairy buys its raw milk from three cooperatives, under contracts that fix volumes but not prices, and receives about a third less milk in the dry months. Raw milk keeps for days, not weeks, so stock buys almost nothing. What would carry the plant if one cooperative failed is the other two, and only as far as they could and must deliver more. The question gains weight because the second line would double capacity while adding no milk.

## Money paid ahead

A buyer that pays its supplier before delivery, through advances to growers, deposits on equipment or goods held at the supplier's site, is lending to it, usually without security. If the supplier fails, the input stops and the money is lost at the same time. More than about a month of deliveries paid ahead without a bank guarantee deserves to be treated as credit given, and examined with the buyer's other loans and advances. A refund guarantee from a bank, or payment against delivery, removes most of it.

A replacement found at a much higher cost keeps the plant running but squeezes its margin. That is a question about the price of the input, examined with the buyer's inputs as a whole rather than with one supplier.

## How the framework examines it

The assumption has two halves: the supplier keeps delivering until the loan is repaid, or the buyer can replace it before production stops. Three risk signals look for exposure: a supplier that cannot be replaced within about three months at no more than a tenth more cost, signs of distress, and, where it cannot be replaced, no contract binding it. Any of them opens one test of the second half, which sets the days that stock and bound second supply would carry production against the estimated time to replace. It is modelled on a complete stop, and the time to replace is a judgment. A second test, on unsecured advances, stands apart. Three of the seven checks are conditional.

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

A contract that binds the supplier is read in full under [Material contract](CAS_CONTRACT_REVIEW_001.md). Advances paid ahead are tested with all the buyer's other loans and advances under [Financing given to customers and suppliers](CAS_CLIENT_FINANCE_001.md). The price of the input, and dependence on inputs as a whole, are examined under [Inputs and suppliers](CAS_INPUT_CONC_001.md), and a crop delivered by growers under [Agribusiness: crop, supply and season](CAS_AGRI_SUPPLY_001.md).

## Limits and open questions

- **Everything turns on the time to replace.** The test and the days to spare both rest on an estimate, recorded with who made it and from what. Three months, a tenth more cost and one month of advances are indicative, and an institution sets its own.
- **A replaceable supplier is not tested further.** Where the supplier could be replaced within the guide and shows no distress, no test is asked, so a buyer whose stock would not last those three months is not examined.
- **A dearer replacement keeps production going**, so the test does not catch it. The cost is examined with the price of the input.
- **Suppliers are taken one at a time.** Two suppliers that rely on the same scarce input are not tested together.
- **A loss of advances** falls outside the assumption, which is about production continuing. It is tested by a separate check here and with the buyer's other advances elsewhere.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** It is asked of each `supplies_to` relationship, which a yes to OBS_INPUT_001, among other checks, calls for. OBS_SUPPLIER_002 and OBS_SUPPLIER_003 have no condition; a no to OBS_SUPPLIER_002 opens OBS_SUPPLIER_004. OBS_SUPPLIER_MIT_001 sets stock and bound supply against the time to replace estimated for OBS_SUPPLIER_002, and OBS_SUPPLIER_006 is its margin. OBS_SUPPLIER_002, OBS_SUPPLIER_003 and OBS_SUPPLIER_004 are [risk signals](../reference/risk-signal.md) pointing to the same exposure, this supplier stopping, and one [test](../reference/test.md) takes them together. OBS_SUPPLIER_MIT_001 was a [mitigation check](../reference/mitigation-measure.md); it is a test because stock held and supply already under contract are the buyer's own means, as unrestricted cash is in the paper's Example A, not something added once the risk shows. Its identifier still carries MIT. OBS_SUPPLIER_005 stays a test, observed. A stock the buyer undertakes to build, or a second source newly contracted, is answered through OBS_SUPPLIER_MIT_001 again on a new date. The note of OBS_SUPPLIER_005 asks that OBS_ACTIVITY_001 record the financing, so that CAS_CLIENT_FINANCE_001 opens.

**History.** OBS_SUPPLIER_004 replaced a version 3 check on a remaining tenor below five years, which meant nothing without the loan (CHANGES.md, version 4.0.1). Version 5.0.0 made OBS_SUPPLIER_002, OBS_SUPPLIER_003 and OBS_SUPPLIER_004 risk signals tested by OBS_SUPPLIER_MIT_001, which became the test, added OBS_SUPPLIER_006, and gave OBS_SUPPLIER_005 a lead to [CAS_CLIENT_FINANCE_001](CAS_CLIENT_FINANCE_001.md), the new topic on financing given to customers and suppliers (CHANGES.md, version 5.0.0).

**Open points.**

- Not built: a separate modelled test of days of production against the time to replace. OBS_SUPPLIER_MIT_001 already makes that comparison, and OBS_SUPPLIER_006 records the margin.
- OBS_SUPPLIER_005 stays on this relationship, because it is asked of the `supplies_to` relationship and the book of advances is asked of the buyer; it leads to [CAS_CLIENT_FINANCE_001](CAS_CLIENT_FINANCE_001.md), and one list of advances by recipient answers both. To confirm that it stays a test here, although no test of this topic settles a loss of advances.
- To confirm: OBS_SUPPLIER_MIT_001 as the test, and OBS_SUPPLIER_002, OBS_SUPPLIER_003 and OBS_SUPPLIER_004 as risk signals, so that a supplier in distress no longer gives the topic an adverse finding until OBS_SUPPLIER_MIT_001 is answered.
- To confirm: OBS_SUPPLIER_006, the days to spare, as the margin to record.
- To confirm: the basis, modelled, because OBS_SUPPLIER_MIT_001 rests on a case and an estimate of the time to replace rather than on what is seen alone.
- To confirm: the guides of three months and a tenth (OBS_SUPPLIER_002) and one month (OBS_SUPPLIER_005).

**Sources.** Methodology paper, sections 4, 5 and 6, and Example A. CHANGES.md, versions 4.0.1 and 5.0.0.
