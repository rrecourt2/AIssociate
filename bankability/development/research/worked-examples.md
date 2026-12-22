---
title: Worked examples
about: research
group: practice
order: 9
---

# Worked examples

A method for due diligence is easiest to judge on a case. This wiki uses two kinds: one invented company that is followed all the way through, and the short examples of the methodology paper. Trials on real companies have also been run. They stay private, and what they taught is written here in general form.

## Cedar Foods

Cedar Foods is an invented dairy processor in Kenya. It asks for a seven-year loan of EUR 12 million towards a second production line, while its revenue and its existing debt are in shillings. The company, its documents and its figures are made up, and it is small enough to read in one sitting.

The example is kept in the repository under `examples/cedar-foods/`, in the order in which the work would be done:

- **Three documents**: a teaser, an extract from the annual report for 2025 and the notes of a call with the chief financial officer.
- **What an AI assistant found in them**: one file for each document, holding the entries it proposes for the record, each with its source and, where it quotes, the words quoted.
- **An adjustment for this deal**: a check on the price of raw milk that the framework did not have, the checks on insurance deferred, and a note on an open check saying what is still missing.
- **The pages kept on the investment**: the opportunity, the parties and the assets, as an analyst or a reviewer would read them.

The repository's README gives the few commands that replay the example from an empty folder. They end with a check of every quotation, citation, figure and link.

Several pages of this wiki follow Cedar Foods. [How Bankability works](../explanations/how-bankability-works.md) goes through one piece of work on it. [Currency risk](../assessment-topics/CAS_FX_001.md) takes the euro loan through the framework's tests, and [The guarantee](../assessment-topics/CAS_GUARANTEE_001.md) shows what can and cannot be said while the guarantor is not yet named. [What evidence can and cannot establish](../explanations/what-does-the-evidence-establish.md) uses what Cedar's accounts and its chief financial officer say about the same customer.

## The examples of the methodology paper

Version 76 of the [methodology paper](https://github.com/rrecourt2/AIssociate/blob/9dc1dad5dd292418f0035d2f8b0e611146d8cc7c/bankability/development/methodology.md) develops its argument on four short examples of how a check is written: customer dependence, worker safety, integrity and resource efficiency. A fifth, later in the paper, concerns a guarantee that may fail when it is needed. They are the reference cases for the design. [Addressing risks](../explanations/addressing-risks.md) works through the arithmetic of the first, and [Objectives beyond repayment](../explanations/beyond-repayment.md) starts from the second. Version 78 of the paper keeps worker safety, in its section 6, and the guarantee, in its section 3, and no longer works through the others.

## Trials on real companies

The framework and the tool have been tried on real companies, each with an invented loan. Those trials are never committed to the repository, and no name appears here ([The trials stay private](../decisions/trials-stay-private.md)). Two pages record what they showed:

- [What a trial on a listed company taught](a-trial-on-a-listed-company.md), with what was changed because of it.
- [What four trials show side by side](four-trials-side-by-side.md), which holds four of them against one another and against the paper.

Both pages keep the words of their date, and the [vocabulary](../reference/vocabulary.md) gives today's word for each.

## What an example cannot show

An invented company behaves as its author expects, and a trial with an invented loan never meets a management team that answers back. Neither tests how the method holds up over the months of a live transaction, with several people working on one record. That experience is still to come, and it is one of the reasons the [open questions](../explanations/open-questions.md) are kept in view.
