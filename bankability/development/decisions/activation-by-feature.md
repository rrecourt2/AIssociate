---
title: A check opens on what is discovered, not on the kind of credit
about: decision
status: decided
date: 2026-12-01
---

# A check opens on what is discovered, not on the kind of credit

## What it is

The paper asks that checks follow what is found in the business, wherever it is found, and not the category the deal appears to fit. Version 5.0.0 builds a first case: one question that finds an activity, whatever the kind of credit.

## What we know

**A first case built in version 5.0.0, on the owner's word that the list be rebuilt on the paper.** Put forward on 1 December 2026.

**What the paper asks.** Follow the investment, not the category it appears to fit. A manufacturer that lends to its customers needs some of the same checks as a bank, and a sector suggests where to look, not what will be found (paper, section 3). The same checks apply wherever the activity or the dependency is found (paper, section 6).

**What is built.** `OBS_ACTIVITY_001` asks, of every deal, whether the business, besides what it is described as, finances its customers or suppliers, sells power, or buys farm produce, at a scale that matters for repayment. An answer opens [Financing given to customers and suppliers](../assessment-topics/CAS_CLIENT_FINANCE_001.md), the three claims on power, the claim on agribusiness and the checks on tracing supply, whatever the kind of credit and the sector. It is the one check that version 5.0.0 added to those asked of every deal. See [discovery](../reference/discovery.md) and [applicability](../reference/applicability.md).

**Where the list still stands.** `OBS_SECTOR_001` asks what kind of credit this is. Fourteen claims apply only to a company or a project, and five only to a financial institution. They are the view of a party, and the new question reaches an activity without changing them.

## Assumptions and open points

- The checks on power are asked of the project that the loan pays for. A plant that sells power and is not what the loan pays for gets none of them, whatever its share of revenue.
- A condition cannot say "and" or "not". So the claim on credit given cannot leave out a financial institution: the note of `OBS_ACTIVITY_001` does.
- `OBS_ACTIVITY_001` is answered for the deal. Where only one of two borrowers finances its customers, the answer has to be recorded for that party.
- Proposed, and left for the owner: open [Land and supply chain](../assessment-topics/CAS_LAND_SUPPLY_CHAIN_001.md) on the environmental and social topics found, in place of the kind of credit.
- Each new option of the question should come with an invented deal as its case. None has one yet.

## Sources

- The methodology paper, sections 3 and 6.
- `bankability/ddq/indicators/0-deal/CAS_DISCOVERY_SECTOR_001.yaml`, and `bankability/CHANGES.md`, version 5.0.0.
