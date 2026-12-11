---
title: Risk driver
about: reference
---

# Risk driver

A risk driver is a price, a rate, a policy, a hazard or another external condition that several exposures share. [Understanding the investment](../explanations/understanding-the-investment.md) places risk drivers among the things an analyst maps.

## Rules

- **In the methodology paper.** Drivers are one of five things to examine in an investment (paper, section 3). Risks under different labels can share a cause, so common drivers are recorded and exposures to the same shock tested together (paper, section 4). A driver is a kind of entity, and exposures relate to it (paper, Annex A.2). A scenario links the driver, the shock, the horizon and the assumptions, and the institution sets the severity (paper, Annex A.1, row 3). Exposure to a driver is in the first small vocabulary of relationships, and a shared driver does not establish a dependency (paper, Annex A.3). The paper calls a risk driver a driver.
- **Linked for testing.** Exposures to the same risk driver are linked so that they can be tested together.
- **No dependency.** Sharing a risk driver does not make one party depend on another.
- **The framework holds no risk drivers.** Neither the 7 kinds of [entity](entity.md) in `entity-kinds.yaml` nor the 21 types of [relationship](roles-and-relationships.md) in `relationship-types.yaml` is a risk driver or an exposure to one.

## Where it is implemented

- Risk drivers live in the wording of checks: a price and an exchange rate in `OBS_WAYOUT_004`, a commodity price in `OBS_PRICE_001`, drought and flood in `OBS_AGRI_005` and `OBS_ENV_005`.
- `OBS_PORTSUPPORT_008` is a risk signal that two projects depend on the same customer, resource or tariff, and opens a joint test, `OBS_PORTSUPPORT_009`: whether the supporting project could still pay under the shock they share.
- Two more tests put one shock on two exposures, each in its own wording: `OBS_GTOR_010`, whether a guarantor could still pay when what it receives from the borrower falls with the borrower's cash flow, and `OBS_INS_008`, the loss of the sites that one event could strike.
- None of these checks names a risk driver that another assessment topic could share.
- In the invented Cedar Foods deal, the CFO says that milk prices rose in the drought (F-012), and the plant gets about a third less milk in the dry months (F-016). Our reading: these are two exposures, cost and volume, to one risk driver, the rainfall, held as two separate entries.

## Open points

- The paper treats a driver as an entity, and the framework has none. A definition is added when a check needs it ([decided](../decisions/the-ontology-follows-the-methodology.md)), and exposure to a risk driver waits for one ([proposed](../decisions/ontology-one-flat-folder.md)).
- Proposal: add a kind of entity `driver` and a type of relationship `exposed_to`, and try them on Cedar Foods with the rainfall behind F-012 and F-016.
- Undecided: where the shock and its severity are recorded, since the institution sets severity (paper, Annex A.1).

## Sources

- Paper, sections 3 and 4, Annex A.1, A.2 and A.3.
- `bankability/ontology/entity-kinds.yaml`, `bankability/ontology/relationship-types.yaml`.
- `decisions/the-ontology-follows-the-methodology.md`, `decisions/ontology-one-flat-folder.md`.
- The record of the invented Cedar Foods deal (F-012, F-016).
- `bankability/CHANGES.md`, version 6.0.0.
