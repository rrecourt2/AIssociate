---
title: Reliance
about: concept
---

# Reliance

## What it is

Reliance is what repayment of the loan rests on: a first way out and a second, each pointing at something in the structure of the deal. The analysis follows it wherever it points, and nothing is tied to the word borrower.

## What we know

**In the paper.** The framework follows the investment, not its apparent category. A working capital loan can be exposed to an unrelated construction project on the same cash flow, so dependencies are followed beyond the immediate parties (paper, section 3).

**In the list and the tool today.** The structure leads to the reliance, and the reliance to the claims (`FRAMEWORK.md`, sections 1 and 4).

| Repayment relies on | Link | What is examined |
|---|---|---|
| A party's cash flow | `borrows`, `relies_on` | The party on its own |
| A promise to pay | `guarantees`, `supports` | The promise, the capacity, a common cause |
| An owner or a group | `owns`, `sponsors`, `controls`, `member_of` | Who they are, support down, cash up |
| A customer, supplier, builder, operator | `sells_to`, `supplies_to`, `builds`, `operates` | Dependence, the contract |
| Another lender | `lends_to` | Who ranks ahead, what they hold, what lets them call |
| An asset | `secures` | Value in distress, the security |
| What the loan pays for | `finances` | Whether it is built and runs |

`CAS_REPAYMENT_THESIS_001` claims two ways out that would not fail for the same reason. An answer to `OBS_WAYOUT_001` calls for `borrows` or `relies_on`, and a no to `OBS_WAYOUT_003` for `relies_on`. `OBS_WAYOUT_006` tests the second way out when the first fails for its most likely reason. What a facility `relies_on` is the [perimeter](analysis-scope.md). The wiki of a deal follows this map (`README.md`).

## Assumptions and open points

- The list starts from repayment of a loan. The paper also names return, recovery and development objectives. See [objective](objective.md).
- Project checks are asked only of the project the loan `finances`. Another project on the same cash flow is described, not checked (`FRAMEWORK.md`, section 4).
- A guarantor that lives on the borrower's dividends is a risk signal, `OBS_GTOR_005`, settled by `OBS_GTOR_010` (CHANGES.md, version 5.0.0). That reliance is not a [link](roles-and-relationships.md).
- Proposal: give an invented deal a second project the loan does not pay for, and see which checks reach it.

## Sources

- Paper, section 3.
- `bankability/FRAMEWORK.md`, sections 1 and 4.
- `README.md`, "It gives the wiki its structure".
- `bankability/ddq/indicators/0-deal/CAS_REPAYMENT_THESIS_001.yaml`.
