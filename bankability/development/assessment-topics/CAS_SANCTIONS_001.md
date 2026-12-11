---
title: Sanctions
about: CAS_SANCTIONS_001
---

# Sanctions

<!-- build:begin description -->
Sanctions bind the business and those who finance it, and a breach can freeze accounts and stop payments. The business, its directors and managers, and everyone who owns or controls it are checked against the sanctions lists. The topic also asks whether the business has recently dealt with embargoed countries or listed persons, under what licence or exemption, and whether it screens its own counterparties.
<!-- build:end -->

## How the framework examines it

<!-- build:begin glance -->
- **Condition:** Neither the party nor anyone who owns, controls or directs it is under sanctions, and its business does not deal with anyone who is.
- **Assessment area:** People and governance. **Asked of:** borrower, repayment_source, guarantor, sponsor, shareholder, controller. **Ideally by:** Screening.
- **Statement type:** necessary condition, observed.
- **Looked at again when a new source arrives:**
  - AML and sanctions screening. A new screening is run against the lists as they stand now, and lists change.
  - Shareholder register. A new holder has not been screened.
- **Checks:** 3 tests, 2 mitigation checks. Conditional: 2 of 5.

| Check | Type | Answer | Asked when | Question |
|---|---|---|---|---|
| OBS_SANC_001 | test | yes/no |  | Has the lender screened the party, its directors and its senior managers against every sanctions list the ... |
| OBS_SANC_002 | test | yes/no |  | Is the party, or any of its directors or senior managers, named on a sanctions list, or owned or controlled ... |
| OBS_SANC_003 | test | yes/no |  | In the last three years, has the party sold to, bought from, shipped through, banked in or been paid from a ... |
| OBS_SANC_006 | mitigation check | yes/no | OBS_SANC_003 goes against its assumption | Were all those dealings allowed under the sanctions that bind the party and the lender (a licence, an ... |
| OBS_SANC_004 | mitigation check | yes/no | OBS_SANC_003 goes against its assumption | Does the party screen its customers, suppliers and banks against sanctions lists before it deals with them, ... |
<!-- build:end -->

## Development notes

For those who maintain the framework: how the checks open one another, how the topic stands against the methodology paper, what its tests can and cannot establish, what awaits confirmation, and the history of the topic.

**How it is tested today.** Nothing opens the topic. It is due at screening, for a party or person in any of six roles. OBS_SANC_001 asks whether the lender has screened the party and those who direct it, and OBS_SANC_002 whether a list names them or their owners. Owners and controllers are screened as parties of their own, once [CAS_BENEFICIAL_OWNERSHIP_001](CAS_BENEFICIAL_OWNERSHIP_001.md) has put them in the structure. The note of OBS_SANC_002 names that set and asks for all of it before a no. Where an owner or controller is listed, it records the share held, and leaves whether that makes the party itself subject to sanctions to the lender's compliance function or counsel, under the rules of each list. OBS_SANC_003 asks the borrower and the repayment source about dealings over three years, and its note asks whether each goes on today. A yes opens two mitigation checks: OBS_SANC_006, a lawyer or the authority confirms every dealing was allowed, and OBS_SANC_004, the party screens its own counterparties.

**In the paper's terms.** A [necessary condition](../reference/testable-statement.md), observed, about the lender's obligations under sanctions: a [requirement](../reference/requirement.md) that applies before any exposure is found (paper, section 3). All its tests rest on screening, registers and documents. OBS_SANC_001, OBS_SANC_002 and OBS_SANC_003 are [tests](../reference/test.md); there is no [risk signal](../reference/risk-signal.md). OBS_SANC_001 stays a test, though a no leaves the statement untested rather than false: the test it would point at, OBS_SANC_002, is asked of every deal and does not open on it, and the lender must screen before it lends. OBS_SANC_003 stays a test: no test settles the statement as worded once a dealing is found, since a licence confirmed by OBS_SANC_006 does not make a dealing with a listed person something else, and as a risk signal an unlawful dealing with an embargoed country would no longer show. OBS_SANC_006 and OBS_SANC_004 are [mitigation checks](../reference/mitigation-measure.md): the first a classification by counsel or the authority, after which the yes to OBS_SANC_003 stands; the second a remedy for new dealings, after which OBS_SANC_003 is answered again at the next review.

**What its tests can and cannot establish.** The first half speaks of a finite set: the party, its directors and senior managers, and its owners and controllers up the chain. A no to OBS_SANC_002 establishes it only with full [test coverage](../reference/test-coverage.md) of every member and every list the lender must follow (paper, section 6). Lists change, so a new screening reopens the topic. OBS_SANC_003 reaches every counterparty, through agents, by where the goods end up. That set is open: a no rests on what the party discloses, checked against its accounts and the lender's own screening of the counterparties it names (paper, Annex A.3). A yes to OBS_SANC_003 gives the topic an adverse finding whether the dealing has ended, was licensed, or touched an embargoed country without a listed person; its record says which.

**History.** A natural person, an entity of its own since version 4.1.0, is asked this topic (CHANGES.md, version 4.1.0). The rebuild gave the topic its statement type and basis, kept every check's type, and wrote into the notes the set for OBS_SANC_002 and the share a listed owner holds, what not knowing and a no mean for OBS_SANC_003, and what follows each mitigation check (CHANGES.md, version 5.0.0).

**Open points.**

- Proposal, not built: word the second half as dealings that the sanctions binding the party or the lender forbid, with OBS_SANC_006 as its test and OBS_SANC_003 as its risk signal. It would stop a licensed dealing with a listed person from contradicting the statement, a change of what the statement relies on that is for the owner to decide.
- Proposal, not built: record an unconfirmed dealing as unknown in OBS_SANC_006. While OBS_SANC_006 is a mitigation check, both mean it does not hold; its note now asks the reason to say which.
- Proposal, not built: mark OBS_SANC_001 as a risk signal with OBS_SANC_002 in `follow_up_test_ids`. OBS_SANC_002 is asked of every deal and does not open on it. A check on whether the lender's search ran fits none of the five kinds ([paper feedback](../paper-feedback.md)).
- The statement speaks of persons under sanctions, while OBS_SANC_003 also asks about countries under embargo. Whether trade with an embargoed country belongs in the statement is for the owner.

**To confirm.**

- What share of ownership by a listed person makes a yes to OBS_SANC_002: any share, as "anyone who owns" in the statement reads, or the share that makes the party subject to sanctions under the rules of each list. The note records the share and leaves the threshold open.
- That OBS_SANC_001 stays a test, though the page read it as a risk signal: a no leaves the statement untested rather than false.
- That a yes to OBS_SANC_003 for a dealing that has ended, or was licensed, is a finding against the statement.
- That three years is the right look-back for OBS_SANC_003.

**Sources.**

- Paper, sections 3, 5 and 6, and Annex A.1 and A.3.
- CHANGES.md, versions 4.1.0 and 5.0.0.
- [Paper feedback](../paper-feedback.md).

