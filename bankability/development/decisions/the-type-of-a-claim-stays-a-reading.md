---
title: The type of a claim is in the list
about: decision
status: decided
date: 2026-12-01
---

# The type of a claim is in the list

## What it is

Each claim records its type, which is a necessary condition, a robustness claim or an outcome target, and its basis, which is observed or modelled.

## What we know

**Built in version 5.0.0, on the owner's word that the list be rebuilt on the paper.** On 1 December 2026 it was first proposed to keep the type as a reading on the page of each claim. The rebuild of the same day put it in the list: see [the list is rebuilt from the wiki](the-list-is-rebuilt-from-the-wiki.md).

**What the paper asks.** Each claim has a type and a basis, observed or modelled (paper, section 5 and Annex A.1, rule 1). A failed necessary condition means that the objective cannot be met as specified. A failed robustness test shows how the investment might fail, and does not by itself rule it out. See [claim](../reference/testable-statement.md).

**What the list holds.** `type` and `basis` are two fields of an indicator. Of the 72 claims, 40 are necessary conditions, 31 are robustness claims and 1 is an outcome target. The build refuses a type without a basis, and a claim with a type and no test of the claim. `show` prints both fields. The guide tells the AI assistant to name a challenged necessary condition first.

**How the type is told.** A necessary condition is a state of fact or law that observation settles. A claim about the future, under a shock, a price or a forecast, is a robustness claim, however much the lender relies on it. The line was drawn after a trial run read forecasts as necessary conditions. The objective at stake is the lender's repayment or recovery, unless the claim says otherwise.

**Rejected.** A type that changes the headline the tool prints: "a necessary condition" reads to a credit analyst as a condition precedent, and the tool does not judge. Leaving the topics of discovery without a type: each has a test of what it describes, and reads as a necessary condition.

## Assumptions and open points

- The types are readings by AI assistants. Someone who does credit work should confirm them. The pages of the claims name the doubtful ones under "To confirm".
- The paper puts the basis on the claim, while several claims mix observed and modelled tests. The list takes the basis of the test that decides the claim most directly, and the page of the claim names the tests of the other basis.
- An institution can change a type in its own layer.

## Sources

- The methodology paper, section 5 and Annex A.1.
- `bankability/README.md`, "An indicator".
