---
title: Sanctions
about: CAS_SANCTIONS_001
---

# Sanctions

<!-- build:begin description -->
Sanctions bind the business and those who finance it, and a breach can freeze accounts and stop payments. The business, its directors and managers, and everyone who owns or controls it are checked against the sanctions lists. The topic also asks whether the business has recently dealt with embargoed countries or listed persons, under what licence or exemption, and whether it screens its own counterparties.
<!-- build:end -->

## Who has to be screened

Sanctions are restrictions that governments and the United Nations place on named persons, companies and countries. They bind not only the business but everyone who finances it, and the consequences of a breach fall on the financier as well: frozen accounts, payments that banks refuse to process, penalties and the loss of correspondent banking. A financier usually has to follow the lists of the United Nations, the European Union, the United States and the United Kingdom, and those of its own country, though which lists bind a given institution depends on where it is established and how it operates.

Screening covers the company, its directors and senior managers, and everyone who owns or controls it up the chain. Each owner and controller is screened as a party of its own, once the ownership has been traced. A match on a name alone proves nothing: it is checked against the date of birth, the nationality and the address before it is recorded either way. Lists change often, so a screening is a result on a date against named lists, and a new screening, or a new name on the shareholder register, reopens the question.

Ownership by a listed person needs particular care. A listed person among the owners calls for care even with a small minority stake, whatever the classification of the company itself. Whether it also makes the company subject to sanctions depends on the rules of each regime: some treat a company owned to a set level by listed persons as itself subject, and they differ in how holdings are added up and in how they treat control without ownership. That classification is for the institution's compliance function or counsel, and the share held, directly and through others, is what they need to make it.

## Dealings that touch a sanctioned party or country

The second half of the question is the business's own trade. Has it, in the last three years, sold to, bought from, shipped through, banked in or been paid from a country under embargo, or dealt with a listed person? Sales through agents and distributors count, and so does where the goods end up, not only where the first buyer sits. Take a supplier of farm machinery whose accounts show strong growth in sales to a distributor in a neighbouring country. The distributor is not listed, but if the shipping papers show the machines moving on to an embargoed country, the dealing is the supplier's to explain.

A dealing found is recorded with whom, where, when and whether it continues. Many dealings are lawful: a licence, a humanitarian exemption, or a period allowed to wind down existing contracts. What the business's own law permits may still be forbidden to the financier, so a lawyer's or the authority's written confirmation has to cover both. Going forward, a written screening policy that is applied, shown by the record of a recent screening, limits new dealings. Neither undoes a dealing already made, which stays on the record for as long as it falls within the period examined.

## How the framework examines it

The condition has to hold in full, ideally from the screening stage. All three tests can contradict it on their own: a screening not done or not kept, a listing of the company, a director, a manager or an owner, and a dealing in the last three years with an embargoed country or a listed person. The last is asked only of the borrower and the repayment source. Once a dealing is found, two mitigation checks follow: written confirmation that every dealing was allowed, and the business's own screening of its counterparties. Neither reverses the finding. Whether a listed owner makes the company itself subject to sanctions, and whether a dealing was allowed, are classifications by counsel or the compliance function.

<!-- build:begin glance -->
- **Condition:** Neither the party nor anyone who owns, controls or directs it is under sanctions, and its business does not deal with anyone who is.
- **Assessment area:** People and governance. **Asked of:** borrower, repayment source, guarantor, sponsor, shareholder, controller. **Ideally by:** Screening.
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

The owners and controllers to be screened are found under [Owners and control](CAS_BENEFICIAL_OWNERSHIP_001.md). A fine or penalty for breaching sanctions belongs to the [Integrity record](CAS_KYC_AML_001.md), which also covers the people who direct the business.

## Limits and open questions

- **Lists change.** A clean screening holds for its date and the lists used. A new screening, or a new shareholder, reopens the topic.
- **Dealings rest on disclosure.** The set of the business's counterparties has no boundary. A clean answer rests on what the business discloses, checked against the countries in its accounts and the screening of the customers, suppliers and banks it names.
- **A licensed dealing still counts.** As the condition is worded, a dealing that was allowed, or has ended, still goes against it, and the record says which it was. Whether that is right is undecided.
- **The share a listed owner holds.** Whether any share counts, or only the share that makes the company subject under each regime, is not settled. The record keeps the share and the classification.
- **Three years** of dealings is a guide that awaits confirmation.

## Development notes

For those who maintain the framework: how the checks open one another, what awaits confirmation, and the history of the topic.

**Logic.** Nothing opens the topic: it is due at screening, for a party in any of six roles. Owners and controllers are screened as parties of their own once [CAS_BENEFICIAL_OWNERSHIP_001](CAS_BENEFICIAL_OWNERSHIP_001.md) has put them in the structure; the note of OBS_SANC_002 names that set and asks for all of it before a no (full [test coverage](../reference/test-coverage.md), paper, section 6). A yes to OBS_SANC_003 opens OBS_SANC_006 and OBS_SANC_004. The topic is a [requirement](../reference/requirement.md) that applies before any exposure is found (paper, section 3), and it has no [risk signal](../reference/risk-signal.md). OBS_SANC_001 stays a test, though a no leaves the condition untested rather than false: the test it would point at, OBS_SANC_002, is asked of every deal and does not open on it, and the lender must screen before it lends. OBS_SANC_003 stays a test: a licence confirmed by OBS_SANC_006 does not make a dealing with a listed person something else, and as a risk signal an unlawful dealing with an embargoed country would no longer show. After OBS_SANC_006 the yes to OBS_SANC_003 stands; after OBS_SANC_004, a remedy for new dealings, OBS_SANC_003 is answered again at the next review. The counterparty set of OBS_SANC_003 is open (paper, Annex A.3).

**History.** A natural person, an entity of its own since version 4.1.0, is asked this topic (`bankability/CHANGES.md`, version 4.1.0). The rebuild gave the topic its statement type and basis, kept every check's type, and wrote into the notes the set for OBS_SANC_002 and the share a listed owner holds, what not knowing and a no mean for OBS_SANC_003, and what follows each mitigation check (version 5.0.0).

**Open points.**

- Proposal, not built: word the second half as dealings that the sanctions binding the party or the lender forbid, with OBS_SANC_006 as its test and OBS_SANC_003 as its risk signal. It would stop a licensed dealing with a listed person from contradicting the condition, a change of what the condition relies on that is for the owner to decide.
- Proposal, not built: record an unconfirmed dealing as unknown in OBS_SANC_006. While OBS_SANC_006 is a mitigation check, both mean it does not hold; its note now asks the reason to say which.
- Proposal, not built: mark OBS_SANC_001 as a risk signal with OBS_SANC_002 in `follow_up_test_ids`. OBS_SANC_002 is asked of every deal and does not open on it. A check on whether the lender's search ran fits none of the five kinds ([paper feedback](../paper-feedback.md)).
- The condition speaks of persons under sanctions, while OBS_SANC_003 also asks about countries under embargo. Whether trade with an embargoed country belongs in the condition is for the owner.
- To confirm what share of ownership by a listed person makes a yes to OBS_SANC_002: any share, as "anyone who owns" in the condition reads, or the share that makes the party subject to sanctions under the rules of each list. The note records the share and leaves the threshold open.
- To confirm that OBS_SANC_001 stays a test, though the page read it as a risk signal: a no leaves the condition untested rather than false.
- To confirm that a yes to OBS_SANC_003 for a dealing that has ended, or was licensed, is a finding against the condition.
- To confirm that three years is the right look-back for OBS_SANC_003.

**Sources.** Methodology paper, sections 3, 5 and 6, and Annex A.1 and A.3. `bankability/CHANGES.md`, versions 4.1.0 and 5.0.0. [Paper feedback](../paper-feedback.md).
