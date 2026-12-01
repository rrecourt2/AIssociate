---
title: Sanctions
about: CAS_SANCTIONS_001
---

# Sanctions

## What it is

The lender relies on not lending to anyone under sanctions, nor being repaid from business with anyone under sanctions. A listed party, owner, controller or director, or a dealing with a listed person, would show it wrong.

## At a glance

<!-- build:begin glance -->
- **Claim:** Neither the party nor anyone who owns, controls or directs it is under sanctions, and its business does not deal with anyone who is.
- **Pillar:** People and governance. **Asked of:** borrower, repayment_source, guarantor, sponsor, shareholder, controller. **Ideally by:** Screening.
- **Checks:** 3 tests, 2 mitigants. With a condition of their own: 2 of 5.

| Check | Job | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_SANC_001 | test | yes/no |  | Has the lender screened the party, its directors and its senior managers against every sanctions list the ... |
| OBS_SANC_002 | test | yes/no |  | Is the party, or any of its directors or senior managers, named on a sanctions list, or owned or controlled ... |
| OBS_SANC_003 | test | yes/no |  | In the last three years, has the party sold to, bought from, shipped through, banked in or been paid from a ... |
| OBS_SANC_006 | mitigant | yes/no | OBS_SANC_003 goes against its assumption | Were all those dealings allowed under the sanctions that bind the party and the lender (a licence, an ... |
| OBS_SANC_004 | mitigant | yes/no | OBS_SANC_003 goes against its assumption | Does the party screen its customers, suppliers and banks against sanctions lists before it deals with them, ... |
<!-- build:end -->

## What we know

**How it is tested today.** Nothing opens the topic. It is due at screening, for a party or person in any of six roles. OBS_SANC_001 asks whether the lender has screened the party and those who direct it, and OBS_SANC_002 whether a list names them or their owners. Owners and controllers are screened as parties of their own, once [CAS_BENEFICIAL_OWNERSHIP_001](CAS_BENEFICIAL_OWNERSHIP_001.md) has put them in the structure. OBS_SANC_003 asks the borrower and the repayment source about dealings over three years. A yes opens two mitigants: OBS_SANC_006, a lawyer or the authority confirms every dealing was allowed, and OBS_SANC_004, the party screens its own counterparties.

**In the paper's terms.** Our reading: a [necessary condition](../concepts/claim.md), observed, about the lender's obligations under sanctions: a [requirement](../concepts/requirement.md) that applies before any exposure is found (paper, section 3). OBS_SANC_002 is the [claim test](../concepts/claim-test.md) of the first half. OBS_SANC_001 reads as a [risk signal](../concepts/risk-signal.md) that OBS_SANC_002 settles: a no leaves the claim untested, not false. OBS_SANC_003 is a risk signal too: a dealing with an embargoed country but no listed person, or one that has ended, leaves the claim true. Today a no to the first and a yes to the second each mark the claim challenged. OBS_SANC_006 and OBS_SANC_004 are [mitigant](../concepts/mitigant.md) tests.

**What its tests can and cannot establish.** The first half speaks of a finite set: the party, its directors and senior managers, and its owners and controllers up the chain. A no to OBS_SANC_002 establishes it only with full [coverage](../concepts/coverage.md) of every member and every list the lender must follow (paper, section 6). Lists change, so a new screening reopens the claim. OBS_SANC_003 reaches every counterparty, through agents, by where the goods end up. That set is open: a no rests on what the party discloses (paper, Annex A.3). A yes hides whether the dealing goes on today.

**History.** A natural person, a subject of its own since version 4.1.0, is asked this indicator (CHANGES.md, version 4.1.0).

## Assumptions and open points

- Proposal: word the second half as dealings that the sanctions binding the party or the lender forbid. OBS_SANC_006 becomes its claim test.
- A no to OBS_SANC_006 joins a forbidden dealing with an unconfirmed one. Proposal: record the second as unknown.
- Proposal: mark OBS_SANC_001 as a signal with OBS_SANC_002 in `tested_by`.
- OBS_SANC_002 does not say what share of ownership by a listed person counts. To confirm.

## Sources

- Paper, sections 3 and 6, and Annex A.3.
- CHANGES.md, version 4.1.0.

