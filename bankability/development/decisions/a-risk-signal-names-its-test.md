---
title: A risk signal names the test that settles it
about: decision
status: proposed
date: 2026-12-01
---

# A risk signal names the test that settles it

## What it is

A test of the list can be marked as a risk signal. An answer against its assumption shows an exposure and calls for a test. It does not mark the claim challenged.

## What we know

**Built on the working branch, for the owner to confirm.** Put forward on 1 December 2026.

**Why.** The paper keeps the two apart: a risk signal guides the search and does not decide the claim (paper, Annex A.1, rule 5), and debt in a currency the company does not earn calls for a test of repayment after a devaluation, without establishing a shortfall (paper, section 6). Before, any test that went against its assumption marked its claim challenged.

**How.** A signal carries `tested_by`, which names the tests of its claim that settle what it shows. While none of them is answered, the claim stays not tested, or stands so far, and `status` prints a line "Risk signal" with the test to answer. Once one is answered on more than someone's own word, the signal counts as answered and the claim goes by its tests. Where none of the tests it names is asked of that subject, the answer goes against the claim, as that of any test does. The checks that open on a signal still open, so no check changes state. The build refuses a signal that names no test of its own indicator. See [risk signal](../concepts/risk-signal.md).

**Where it stands.** One check is marked: `OBS_FX_008`, with `OBS_FX_009`, in [Currency risk](../claims/CAS_FX_001.md). Of the 365 tests of the list, the pages of the claims read 226 as risk signals and 134 as tests of the claim. Each page names its own.

**Rejected.** A sixth state "exposed" for a claim: an analyst reads exposure as the amount lent, and one idea would have had four names. Working out from `when` which test settles a signal: few tests name another test there, and most of those open on the favourable answer. Marking every test that reads as a signal: most have no test in the list that settles them, and their claims could then never be challenged.

## Assumptions and open points

- Which other tests to mark is for the owner, in small batches, each replayed on the trials. A test is marked only where the list holds, or gets, the test that settles it.
- `OBS_FX_009` is asked only when `OBS_FX_008` is yes, and `OBS_FX_008` asks about more than a tenth of the debt. The paper says of a signal that size guides priority, not exclusion (paper, section 6). The guide of a tenth can keep the test from being asked at all.
- The hedging checks open on the signal, as before. Whether they should open only once the test has gone against the claim is for someone who does credit work.
- Each design was drawn up from the paper and then attacked by three AI assistants, one for fidelity to the paper, one for the code and earlier deal folders, and one from the seat of the analyst and the AI assistant.

## Sources

- The methodology paper, section 6 and Annex A.1.
- `bankability/CHANGES.md`, standard 4.5.0 and tool 0.11.0.
