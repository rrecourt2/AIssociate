---
title: Human review waits for three answers
about: decision
status: proposed
date: 2026-12-01
---

# Human review waits for three answers

## What it is

Human review as a state of its own is designed and not built. Three questions come first, and they are the owner's.

## What we know

**Designed and not built, for the owner to decide.** Put forward on 1 December 2026.

**What the paper asks.** Author, review status, reviewer, date and scope, with a reviewed answer preserved when an AI assistant proposes a change: both versions are kept and the difference is flagged (paper, section 6 and Annex A.1). See [human review](../reference/human-review.md).

**The three questions.**
1. What is reviewed: a fact, one answer of a fact to a check, or the result of a check? A person who compares a figure with its page has not judged which check it answers.
2. While a reviewed answer and an AI assistant's version disagree, which one answers the check: the reviewed one, or the newer one with a flag?
3. Does the tool refuse a change to a reviewed fact, or record it and flag it? Today it informs and refuses only what is malformed.

**The design that was attacked.** A fact carries `reviewed`, with who and when. A change that replaces a reviewed fact keeps both and marks the check contested, until a person settles it. It failed on four points: the rule for `replaces` refuses the change that would settle the difference; the latest-dated fact answers a check, so the reviewed one can drop out unseen; a change of `state` or `about` moves a reviewed answer without touching the guarded fields; and sending the same answers again, which is how "look again" is cleared, would be refused.

## Assumptions and open points

- "Reviewed" on the page of checks would read as a sign-off on the result. A plainer wording says what was done: checked against its source, by whom and when.
- The tool does not verify who a reviewer is, as it does not verify who recorded a change (`docs/audit.md`).
- Each design was drawn up from the paper and then attacked by three AI assistants, one for fidelity to the paper, one for the code and earlier deal folders, and one from the seat of the analyst and the AI assistant.

## Sources

- The methodology paper, section 6 and Annex A.1.
