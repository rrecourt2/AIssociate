---
title: Source of the owners' funds
about: CAS_SOURCE_OF_FUNDS_001
---

# Source of the owners' funds

## What it is

The lender relies on the owners' money in the business being theirs, from a named and lawful source that could have produced it. Money with no traceable source, more than the source could produce, or borrowed or repayable, would show it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** The money the party puts into the business comes from a source that is known and lawful, and it is the party's own.
- **Pillar:** People and governance. **Asked of:** sponsor, shareholder. **Ideally by:** Due diligence.
- **Checks:** 1 question, 5 tests. With a condition of their own: 4 of 6.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_SOF_006 | question | yes/no |  | Is the party to put money or assets into the business as part of this financing: equity, a shareholder loan, ... |
| OBS_SOF_001 | test | yes/no | OBS_SOF_006 is yes | Has the party stated in writing where that money comes from (which business, sale, inheritance or loan) and ... |
| OBS_SOF_002 | test | yes/no | OBS_SOF_001 is yes | Do the party's accounts, tax returns or other records of its wealth show that it could have earned or saved ... |
| OBS_SOF_004 | test | yes/no | OBS_SOF_001 is yes | Do documents from someone other than the party (a bank's statement, a sale agreement, a notary's deed) show ... |
| OBS_SOF_003 | test | yes/no | OBS_SOF_006 is yes | Does the money reach the business by a roundabout way: from a third party's account, through several accounts ... |
| OBS_SOF_005 | test | yes/no |  | Has the party borrowed the money for its stake in the business, or does anyone have a right to get that money ... |
<!-- build:end -->

## What we know

**How it is tested today.** OBS_SOF_006 opens it: does the party put money or assets in for this financing. A yes opens OBS_SOF_001, the source named in writing, and OBS_SOF_003, money that arrives by a roundabout way. A yes to OBS_SOF_001 opens OBS_SOF_002, the amount against the party's wealth, and OBS_SOF_004, documents from others that trace it. A no makes those two not relevant. OBS_SOF_005, a borrowed stake or a right to have it repaid, is asked of every owner. A yes calls for a `lends_to` link to the owner and points to [CAS_GROUP_LINK_001](CAS_GROUP_LINK_001.md). OBS_PEP_001, OBS_OWN_008 and OBS_USE_004 point here. There is no mitigant.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed, about the lender's duty to know where money comes from, and the owners' cash lost before the lender's. OBS_SOF_006 is [discovery](../concepts/discovery.md). OBS_SOF_001, OBS_SOF_002 and OBS_SOF_005 are [claim tests](../concepts/claim-test.md): a source not named is not known, an amount the source could not produce came partly from elsewhere, and borrowed money is not the party's own. OBS_SOF_004 is one where the documents show another source. OBS_SOF_003 is a [risk signal](../concepts/risk-signal.md): cash or a detour can still carry the party's own lawful money. Today a yes marks the claim challenged.

**What its tests can and cannot establish.** The claim speaks of all the money put in, including payments over the last two years to prepare the financing. Full [coverage](../concepts/coverage.md) traces each payment to its source and finds it in another's record (paper, section 6). A source that explains a tenth explains a tenth, and a yes/no to OBS_SOF_002 hides how much is unexplained. No check tests "lawful" directly: a named, plausible, documented source can still be unlawful. OBS_SOF_003 is settled only once the money is paid in.

**History.** A natural person, a subject of its own since version 4.1.0, is asked this indicator (CHANGES.md, version 4.1.0).

## Assumptions and open points

- OBS_SOF_004 joins documents not given with documents that show another source. Proposal: record the first as unknown.
- Proposal: read OBS_SOF_003 as a risk signal that points to OBS_SOF_004.
- OBS_SOF_005 counts a disclosed loan to the owner, served from its other income, against the claim. To confirm.
- Proposal: a [reassessment](../concepts/reassessment.md) of OBS_SOF_003 and OBS_SOF_004 once the money is paid in.
- No check asks how the owner acquired or valued assets it puts in. To confirm whether one is needed.

## Sources

- Paper, section 6.
- CHANGES.md, version 4.1.0.

