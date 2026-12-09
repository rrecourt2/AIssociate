---
title: A risk signal names the test that settles it
about: decision
status: decided
date: 2026-12-01
---

# A risk signal names the test that settles it

## What it is

A check of the list can be a risk signal. An answer against its assumption shows an exposure and calls for a test. It does not mark the claim challenged.

## What we know

**Built for one check in version 4.5.0, and for the list in version 5.0.0, on the owner's word that the list be rebuilt on the paper.** Put forward on 1 December 2026.

**Why.** The paper keeps the two apart: a risk signal guides the search and does not decide the claim (paper, Annex A.1, rule 5), and debt in a currency the company does not earn calls for a test of repayment after a devaluation, without establishing a shortfall (paper, section 6). Before, any test that went against its assumption marked its claim challenged.

**How.** A signal carries `tested_by`, which names the test of its claim that settles what it shows. While that test is not answered, the claim stays not tested, or stands so far, and `status` prints a line "Risk signal" with the test to answer. Once the test is answered on more than someone's own word, the signal counts as answered and the claim goes by its tests. Where the test it names is not asked of that subject, the answer goes against the claim, as that of any test does. A claim under several signals prints one line. See [risk signal](../reference/risk-signal.md).

**Three conditions.** A check is a signal only where all three hold. With the wrong answer, the claim can still be true. The indicator holds a test that the signal opens, and whose favourable answer shows that this very exposure does not break the claim. And a lender can answer that test, from figures the list asks for, from documents, or from a model that the borrower or the lender usually has by then. Where one fails, the check stays a test of the claim. The build refuses a signal whose test does not open on it.

**Why the conditions.** A trial run of the rebuild made a past default of a manager a signal and pointed it at a test that is asked of every deal. That test had been answered before, so the default no longer showed at all. A test that opens on the signal cannot have been answered without it. And an exposure that nobody can test further is, for the lender, a finding against the claim.

**Where it stands.** Version 5.0.0 holds 88 signals. Before the rebuild, the pages of the claims read 226 of the 365 tests as risk signals. Most of those stay tests of their claim, because no test could be named that meets the conditions. Each page says which, and why.

**Rejected.** A sixth state "exposed" for a claim: an analyst reads exposure as the amount lent, and one idea would have had four names. Working out from `when` which test settles a signal: the signal names it. Marking every test that reads as a signal: most have no test that settles them, and their claims could then never be challenged.

## Assumptions and open points

- Each signal is the reading of an AI assistant, read again by a second. Someone who does credit work should confirm them: each page lists its signals under "To confirm".
- A signal can name a test of its own claim only. The rebuild asked most often for a signal to name a test in another claim, for the same subject. That needs a change to the tool.
- A guide figure in a signal, such as about a tenth of the debt, can keep its test from being asked. The paper says of a signal that size guides priority, not exclusion (paper, section 6). The note of such a signal asks to record the amount below the guide.
- The mitigants of a claim open on its signals, as before.

## Sources

- The methodology paper, section 6 and Annex A.1.
- `bankability/CHANGES.md`, standard 4.5.0 and tool 0.11.0.
