---
title: Risk families
about: reference
---

# Risk families

The risk families are the eight broad headings under which the paper guides the search for risks. [Adapting the framework to an institution](../explanations/adapting-the-framework.md) explains how they differ from the assessment areas.

## Rules

- **In the methodology paper.** The eight families are economic viability, delivery and continuity, reliance on others, funding and liquidity, prices and valuation, rights and obligations, conduct and control, and people and environment (paper, section 4). They guide the search and do not activate checks. One exposure can appear under several headings without being recorded twice, and the index must not become the boundary of the investigation (paper, section 4). A proposed index lets investigators reach testable statements by family, and a risk may span several (paper, Annex A.4).
- **Guidance only.** The families suggest where to look, and they do not decide which checks apply.
- **The framework has no families.** It orders its 72 assessment topics by nine [assessment areas](assessment-area.md). No topic has a field for a family, and `bankability/indexes/` holds no index by family.
- **Discovery.** Discovery opens topics through answers, such as the kind of credit (OBS_SECTOR_001) and the sector (OBS_SECTOR_002), not through a family.
- **A reading of ours.** The framework does not carry it. Most families fall in one or two assessment areas:

  | Family | Assessment areas it falls in most |
  |---|---|
  | Economic viability | Environment, Business, Cash flow and debt |
  | Delivery and continuity | Business, Relationships |
  | Reliance on others | Relationships, Business |
  | Funding and liquidity | Cash flow and debt, Liquidity and financial risks |
  | Prices and valuation | Liquidity and financial risks |
  | Rights and obligations | The facility, Environment, Relationships |
  | Conduct and control | People and governance |
  | People and environment | Environmental, social and impact |

  The area of the opportunity falls under none. A topic can span two: CAS_OFFTAKER_CREDIT_001 is about dependency on a customer and about demand.

## Where it is implemented

- `bankability/framework/assessment-areas.yaml`; `FRAMEWORK.md`, section 5: the nine assessment areas that order the 72 assessment topics.
- `bankability/indexes/`: holds no index by family.

## Open points

- The framework has no index by family, which the paper proposes (paper, Annex A.4).
- Proposal: an index in `bankability/indexes/` that names one or more families for each assessment topic, tried on Cedar Foods to see whether it finds a topic the assessment areas hide.
- An index by family must give no check a family as a condition, so that it does not become the boundary of the search.

## Sources

- Paper, section 4 and Annex A.4
- `bankability/FRAMEWORK.md`, section 5
- `bankability/framework/assessment-areas.yaml`
- `bankability/CHANGES.md`, version 6.0.0
