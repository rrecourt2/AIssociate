---
title: Sources of repayment
about: reference
area: understanding
---

# Sources of repayment

## What it is

The sources of repayment are what repayment of the loan depends on: a primary and a secondary source of repayment, each pointing at something in the structure of the deal. The analysis follows these dependencies wherever they point, and nothing is tied to the word borrower. [Understanding the investment](../explanations/understanding-the-investment.md) follows them on an invented deal.

## What we know

**In the paper.** The framework follows the investment, not its apparent category. A working capital loan can be exposed to an unrelated construction project on the same cash flow, so dependencies are followed beyond the immediate parties (paper, section 3).

**In the framework and the tool today.** The structure leads to the sources of repayment, and they lead to the assessment topics (`FRAMEWORK.md`, sections 1 and 4).

| Repayment depends on | Relationship | What is examined |
|---|---|---|
| A party's cash flow | `borrows`, `relies_on` | The party on its own |
| A promise to pay | `guarantees`, `supports` | The promise, the capacity, a common cause |
| An owner or a group | `owns`, `sponsors`, `controls`, `member_of` | Who they are, support down, cash up |
| A customer, supplier, builder, operator | `sells_to`, `supplies_to`, `builds`, `operates` | Dependency, the contract |
| Another lender | `lends_to` | Who ranks ahead, what they hold, what lets them call |
| An asset | `secures` | Value in distress, the security |
| What the loan pays for | `finances` | Whether it is built and runs |

The testable statement of `CAS_REPAYMENT_THESIS_001` is that the primary and the secondary source of repayment would not fail for the same reason. An answer to `OBS_WAYOUT_001` calls for `borrows` or `relies_on`, and a no to `OBS_WAYOUT_003` for `relies_on`. `OBS_WAYOUT_006` tests the secondary source when the primary fails for its most likely reason. What a facility `relies_on` is the repayment scope, one use of the [analysis scope](analysis-scope.md). The investment wiki follows this map (`README.md`).

## Assumptions and open points

- The framework starts from repayment of a loan. The paper also names return, recovery and development objectives. See [Objective](objective.md).
- Project checks are asked only of the project the loan `finances`. Another project on the same cash flow is described, not checked (`FRAMEWORK.md`, section 4).
- A guarantor that lives on the borrower's dividends is a risk signal, `OBS_GTOR_005`, settled by `OBS_GTOR_010` (CHANGES.md, version 5.0.0). That dependency is not a relationship: see [Roles and relationships](roles-and-relationships.md).
- Proposal: give an invented deal a second project the loan does not pay for, and see which checks reach it.

## Sources

- Paper, section 3.
- `bankability/FRAMEWORK.md`, sections 1 and 4.
- `README.md`, "It gives the wiki its structure".
- `bankability/framework/assessment-topics/0-deal/CAS_REPAYMENT_THESIS_001.yaml`.
- `bankability/CHANGES.md`, version 6.0.0.
