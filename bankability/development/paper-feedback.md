---
title: Feedback on the methodology paper
about: research
---

# Feedback on the methodology paper

What the work on the framework and the tool teaches about the methodology paper: what held up in practice, what was unclear or hard to apply, and what the paper could say differently. The owner writes the paper, and this page is for him. Points 1 to 29 are about version 76, and points 30 to 47 about version 77.

## Version 76, in the order the feedback arose

The feedback is against version 76 of the paper, of 28 November 2026, and comes from writing a page for each of the 70 claims and 41 concepts, from the five changes of standard 4.5.0 and tool 0.11.0, and from the rebuild of the list in standard 5.0.0.

**What held up.**

- The currency illustration of section 6 maps one to one onto `OBS_FX_008`, the risk signal, and `OBS_FX_009`, the claim test. It became the first marked signal ([decision](decisions/a-risk-signal-names-its-test.md)).
- "A risk signal guides the search; it does not decide the claim" (Annex A.1, rule 5) gave a test for every check. It read 226 of 365 tests as risk signals and 134 as claim tests.
- "Record facts in any order" (Annex A.4) already held. The one `after` in the list, on `OBS_WAYOUT_006`, was dropped.
- "Revisit findings that rely on a contradicted source" (section 6) was built on the existing "look again", once contradicted was given a meaning.
- "Identity is not a name" (Annex A.3): the printed lines now show the ID of two subjects with one name.
- Worked example B, "retain the earlier finding", exposed that a later answer replaces an adverse one. The guide now says a remedy is not a new answer to the test.
- The value the paper sees in keeping the program small (Annex A.3) held back coverage, human review and claim types.

**What was unclear or hard to apply.**

Section 3:
- Checks should follow the investment, yet 19 claims open on the kind of credit (`OBS_SECTOR_001`), and the paper's own case, a company that finances its customers, opens nothing. Whether a mandate (`OBS_ESG_MANDATE_001`) activates is also unclear. ([Kind of business](assessment-topics/CAS_DISCOVERY_SECTOR_001.md), [decision](decisions/activation-by-feature.md); 4 notes)
- A check of unknown applicability "stays open". Is the tool's waiting state that, may the roadmap omit it, and is it a headline state? ([applicability](reference/applicability.md))

Section 4:
- Some mitigants are neither remedy, buffer nor transfer (`OBS_USE_MIT_001`, `OBS_PEP_007`, `OBS_ES_005`). Insurance and covenants are mitigants with claims of their own. ([Covenants](assessment-topics/CAS_COVENANT_DESIGN_001.md), [mitigant](reference/mitigation-measure.md); 6 notes)

Section 5:
- Many claims join conditions with "and", or branches with "or". One type does not fit, one headline cannot show which part failed, and under "or" no check passes the risk-signal test. Some notes ask to split such claims, others only to show the failed part. ([The accounts](assessment-topics/CAS_ACCOUNTS_001.md), [Key supplier](assessment-topics/CAS_SUPPLIER_LINK_001.md), [claim](reference/testable-statement.md); 24 notes)
- Some claims fit no type: completeness of the record, a forecast assumption, a base-case forecast. None reads as an outcome target. ([Operations](assessment-topics/CAS_OPERATIONS_001.md); 8 notes)
- Whose objective sets the type? Safety is a must for one lender and a risk to returns for another. ([objective](reference/objective.md), [decision](decisions/the-type-of-a-claim-stays-a-reading.md); 6 notes)

Section 6:
- Is reassessment a check (Annex A.1, rule 8) or a trigger on a result (Annex A.4)? May age alone reopen a result? ([reassessment](reference/reassessment.md); 5 notes)
- "Size guides priority, not exclusion", yet the tenth of debt in `OBS_FX_008` keeps `OBS_FX_009` from being asked. A trial had shown trifles being challenged. ([Currency risk](assessment-topics/CAS_FX_001.md); 5 notes)
- There are states for a check, none for a claim, and none for "signal fired, test not run". May a signal open mitigants? ([risk signal](reference/risk-signal.md); 6 notes)
- One kind per check is hard to keep: `OBS_FX_008` discovers and tests, one answer can test one claim and signal another, `OBS_CONT_006` asks two things. ([kinds of check](reference/types-of-check.md); 11 notes)
- When a claim names its remedy, its mitigant check becomes its claim test. ([Tax](assessment-topics/CAS_TAX_STRUCTURE_001.md); 6 notes)
- How does a past event, such as a refusal (`OBS_GROUP_004`), bear on a claim about now or the future? ([Labour and community](assessment-topics/CAS_SOCIAL_001.md); 6 notes)
- A "no" often means not found, not evidence against (`OBS_WC_006`). Checks on whether the lender's search ran (`OBS_KYC_006`, `OBS_SANC_001`) fit none of the five kinds. ([Security in law](assessment-topics/CAS_SECURITY_LEGAL_001.md), [claim test](reference/test.md); 13 notes)
- "A contradicted source" is not defined, and Annex A.4's reopening triggers omit it. ([decision](decisions/a-contradicted-source.md); 4 notes)
- Human review: is a fact, an answer or a result reviewed, what is "scope", and which version counts until a person decides? One reviewer reads "preserve reviewed answers" as the reviewed one counting; the attacked design marked the check contested, against the rule that no check waits for a sign-off (Annex A.4). This blocked the change. ([decision](decisions/human-review-waits-for-three-answers.md); 8 notes)
- Coverage: does it belong to an answer, a check or a claim, who sets the set, and what is complete for a set with no register, such as related parties? This held back coverage. ([Related parties](assessment-topics/CAS_RELATED_PARTY_001.md), [decision](decisions/coverage-is-not-built-yet.md); 15 notes)

Worked examples:
- In example B, does a favourable retest restore the claim? The tool's latest-date rule turns on this. ([coverage](reference/test-coverage.md))

Section 7:
- No stages are named, only five uses, and approval is a decision, not a stage. ([stage](reference/stage.md), [record and wiki](reference/record-and-wiki.md))

Annex A.1:
- Rule 1 puts basis on the claim, yet most claims mix observed and modelled tests, example A included. ([Agribusiness](assessment-topics/CAS_AGRI_SUPPLY_001.md); 5 notes)
- Rule 3 lets the institution set severity, yet claims fix it: the party's worst year, a reference point of 1.2. Is such a proxy a stated shock? ([Cash flow against debt service](assessment-topics/CAS_DEBT_SERVICE_001.md), [driver](reference/risk-driver.md); 12 notes)
- "One headline state per check is enough (e.g. contradicted, partial coverage)", yet example B is both. Which wins? ([headline state](reference/assessment-status.md); 7 notes)

Annex A.2:
- Relationships are subjects here but have their own identity in Annex A.3. Are a guarantee's terms facts on it, or a contract? ([The guarantee](assessment-topics/CAS_GUARANTEE_001.md))

Annex A.3:
- Most prohibited inferences are drawn by an AI assistant, not the program. What should a regression test assert? ([prohibited inferences](reference/limits-of-inference.md); 5 notes)

Annex A.4:
- "Minimum inputs" are allowed and waiting "merely for another check" is not, with no test to tell them apart (`OBS_TS_011`). ([Terms](assessment-topics/CAS_TERM_SHEET_001.md); 4 notes)
- What becomes of a result when its check later turns out not to apply? ([decision](decisions/no-check-waits-for-another.md))
- Are the nine pillars an index? They are not listed, yet decide whom a claim is asked of. One reviewer grounds this in Annex A.2 instead. ([decision](decisions/who-is-asked-stays-with-the-pillar.md); 5 notes)

Annex A.5:
- Is a guarantor's or buyer's exposure to the same shock a risk signal or a joint test? ([Key customer](assessment-topics/CAS_OFFTAKER_CREDIT_001.md))

Annex B:
- Its references are numbered in Annex A.3, and some have no link.

**What the paper could say differently.**

1. Annex A.1, rule 1: say whether a claim holds one proposition, and if not, that its headline names the failed part.
2. Section 6: say what coverage belongs to, who sets the set, and what complete means without a register.
3. Section 6: say a check asks one thing, and that "not found" is missing evidence, not evidence against.
4. Section 6: give a claim states, including "signal fired, test not run", and say which dimension is the headline.
5. Section 6, risk-signal row: say whether a signal may carry a threshold and what its answer opens.
6. Section 5: say who sets a claim's type, and whether basis belongs to the claim or to each test.
7. Annex A.1, rule 3: say whether a historical worst case counts as a stated shock.
8. Section 6 and Annex A.4: define a contradicted source, and say whether reassessment is a check kind.
9. Section 6, human review row: name the unit of review and which version counts until review.
10. Annex A.4: give the test that tells a minimum input from waiting merely for another check. And in the last line of the paper, name the versions it describes: it says DDQ v4.4.0 and prototype v0.10.0, and the working branch is at 5.0.0 and 0.12.0.

**From the rebuild of version 5.0.0.** Every claim was rebuilt on the paper: see [the list is rebuilt from the wiki](decisions/the-list-is-rebuilt-from-the-wiki.md).

What held up:

- A type and a basis could be given to all 72 claims: 40 necessary conditions, 31 robustness claims and one outcome target (Annex A.1, rule 1).
- "The meaning of unknown" (Annex A.1, rule 5) could be written for every test of a claim: all 346 now say it.
- Example D gave the first outcome claim, [Development outcomes reached](assessment-topics/CAS_OUTCOME_TARGET_001.md). Example B gave a test of workplace safety, and Example A the case of a lost customer with its funding step.
- "Financing provided to customers or suppliers" (section 3) became a claim that a discovery question opens: [Financing given to customers and suppliers](assessment-topics/CAS_CLIENT_FINANCE_001.md).

What was unclear or hard to apply:

- **What makes a check a risk signal** (section 6; Annex A.1, rule 5). The pages had read 226 tests as signals. A trial run then showed a signal that pointed at a test asked of every deal: the test had been answered before, and a manager's past default no longer showed. The paper does not say that the test must be one the signal calls for, nor what an exposure means that nobody can test further. With three conditions added, 88 checks are signals ([decision](decisions/a-risk-signal-names-its-test.md)).
- **Necessary or robustness** (section 5). A claim that rests on a forecast, such as liquidity over the next twelve months, read as necessary to some AI assistants, because the lender cannot do without it. The list now takes a necessary condition as a state of fact or law that observation settles ([decision](decisions/the-type-of-a-claim-stays-a-reading.md)).
- **A mitigant that is part of the claim** (Annex A.1, rule 7). Eleven mitigants became tests of their claim, because the claim itself names what they ask: a tax claim that is provided for, people who were compensated. Remedy, buffer and transfer do not cover that case.
- **A signal whose test sits in another claim** (Annex A.1, rule 8; Annex A.4). The rebuild asked most often for this, and "avoid duplicate tests" points the same way. The tool lets a signal name a test of its own claim only.
- **Size and the test** (section 6). A test that needs a model opens on its signals, and a signal with a guide figure stays silent below it. So size can still exclude.
- **A project that is not financed** (section 3). The checks on power are asked of the project the loan pays for. A plant that sells power and is not financed by the loan gets none, though the paper follows the cash wherever it is earned.

What the paper could say differently, beside the ten points above:

11. Section 6: say that a risk signal calls for a test that looks at that very exposure, and what an exposure means that cannot be tested further.
12. Section 5: say whether a necessary condition is a state of fact or law at a date, and whether a claim about the future can be one.
13. Annex A.1, rule 7: say what a mitigant is when the claim itself names it.
14. Annex A.4: say whether a test in one claim may settle a signal in another.

**From a trial on a listed company, 1 December 2026.** A real company, an invented loan, and what was changed after it: see [what the trial taught](research/a-trial-on-a-listed-company.md).

What held up:

- **Risk signal against test** (section 6). Debt in another currency than the revenue showed as a signal with its test, and the concept note gave the exposure its size and the test its result. The readers found that the right treatment. They objected to the words "risk signal" in a note for a committee.
- **The memo index** (Annex A.4). The first concept note had no shape and walked the pillars. With the claims mapped to the parts of a memo, a second note scored 38 to 39 of 40 with three readers who did not know which was which, against 28 to 30. The index is now in the list: [decision](decisions/the-memo-index-is-the-outline-of-a-draft.md).
- **"Not finding a problem counts only insofar as the test could have detected it"** (section 6). The audit found that every answer against a claim was right, and that nine favourable or neutral answers did not follow the method of their check. The tool now holds a favourable answer against the note of its check.
- **"Retain inputs"** (section 6). An assumption behind a worked figure, recorded as a fact of its own, let the tool name every figure that rested on it when it changed.

What was unclear or hard to apply:

- **Who settles a check** (Annex A.4, the roadmap "grouped by specialist or source"). About twenty checks could be settled only by the lender's own screening. The list no longer says who settles a check, so the AI assistant wrote a note on each by hand. The paper groups the roadmap by source, and does not say where the list should hold that.
- **A failed necessary condition** (section 5). "The objective cannot be met as specified unless the condition changes" reads as stopping the deal. Four claims of that type were challenged in the trial, among them a rise in receivables without a known cause. A credit reader would not stop a deal on that.
- **What an index may say** (Annex A.4). "An index is a way into the record, not another assessment." The memo index says for each part what it holds, which is also an instruction to whoever drafts it. The paper does not say whether an index may carry that.
- **The decision of a concept note** (section 7). The paper lists what the DDQ supports at each stage, and not what is decided there. The guide had taken the decision of a financial proposal for the only one, so the first note asked a committee for nothing.

What the paper could say differently:

15. Annex A.4: say where the list or an index holds who can settle a check: the company, the lender's own search, counsel or a specialist.
16. Section 5: say whether every failed necessary condition stops a deal, or whether materiality still applies to it.
17. Section 7: say what each document lets its reader decide, without fixing its form: a concept note, whether to spend the work of due diligence, and on which terms.

**From four trials held side by side, 2 December 2026.** The folder of that trial against the folders of three earlier ones, and what the owner made of it: see [what four trials show](research/four-trials-side-by-side.md).

What held up:

- **"Retesting earlier cases helps us see what improves"** (Annex A.1). Three earlier folders came up to the current list with one command and kept every answer. The same evidence then read differently: of 41 answers against a claim in one folder, 8 became risk signals.
- **Knowledge before documents** (section 1). Apart from any draft, the wiki and the record of the four folders held 18 to 31 of 45 things that a concept note needs to know.
- **Context debt** (section 1). In each folder, part of what a note needs was only in the draft: what the findings mean for the structure, the order of the work that is left, a proposed category.

What was unclear or hard to apply:

- **What a draft gives back** (section 7). "Each new document should draw on what we know and expose what we still need to learn." The paper does not say what becomes of what is worked out while a document is drafted. The guide now sends it onto a page of the wiki: [decision](decisions/a-draft-tests-the-knowledge.md).
- **Where the common standard ends and an institution's document begins** (section 7). The guide carries a default outline for a draft. The version after the trial went further: it gave a concept note a decision that it always asks for, and a length. Both were taken out after the owner's reading of 2 December 2026.
- **A failed necessary condition, again** (section 5). In one earlier folder six claims of that type are challenged, among them the kind of business and changes without a cause. Readers of two folders called the lines that name such claims as stopping the deal mechanical, or trivial.
- **Whether a folder knows enough** (Annex A.1). The paper warns against taking completion for assurance, and names what tells more when cases are retested: missed risks, unjustified challenges, unnecessary questions, effort and cost. It does not say how to tell whether one folder knows enough for a document. The comparison used 45 things to know, which are a reading of ours, beside a count of the checks answered.

What the paper could say differently:

18. Section 7: say what a draft gives back: what is worked out while drafting returns to the wiki, so that the next document does not have to find it again.
19. Section 7 or Annex A.1: say how to tell whether a folder knows enough for a document, if not by the share of its checks that are answered.

**From the change of vocabulary, 9 December 2026.** The owner fixed the words of Bankability, and the framework, the record and the tool were renamed to match: see [One vocabulary for the framework, the tool and the wiki](decisions/one-vocabulary.md) and [Vocabulary](reference/vocabulary.md). This part is in today's words. The parts above keep the words of their date.

What held up:

- **Every concept of the paper kept its place.** The renaming changed words and no structure. Each concept of the paper has one word and one reference page, no check was removed, and no question changed its meaning.
- **"Keep the assessment separate from the decision"** (section 5). Because the paper keeps the two apart, the statuses could be reworded to describe the evidence, as "supported by available evidence", "no adverse findings so far" and "adverse finding", without a change to how the tool works them out.
- **Necessary condition and outcome target** (the worked examples). These were the paper's words already. The framework's files now say them too.

What was unclear or hard to apply:

- **One word for two things.** The paper says "claim" for the sentence that is tested and, beside "indicator", for the unit that holds the sentence and its checks (section 5, Annex A.3). A page had to choose at each use. The framework now has two words: testable statement and assessment topic.
- **"Claim" beside a lender's own claims.** In a lender's documents a claim is a creditor's right, an insurance claim or a tax claim. Pages on security, insurance and tax had to keep that sense beside the paper's.
- **"Fact" and "assertion".** The paper says "facts" for what the record holds (Annex A.1, rule 8) and "assertions" for the same (Annex A.3). The record now holds recorded information, in entries, and "fact" is kept for what is established.
- **"Mitigant" for the measure and for the check.** The paper's "mitigant" is what limits a loss (section 4), and its "mitigant test" is a check (section 6). The framework says mitigation measure for the first and mitigation check for the second.
- **"DDQ" and "standard"** both name the framework in the paper (its title, sections 5 and 7, Annex A.1, rule 8).

What the paper could say differently:

20. Throughout: take the words of the vocabulary page where the next version allows it. The ones that removed most doubt on the pages are testable statement and assessment topic for the two senses of "claim", resilience assumption for "robustness claim", mitigation measure and mitigation check for the two senses of "mitigant", and due diligence framework for "DDQ" and "standard".
21. Section 5: say in so many words that a status describes the evidence so far and is not a judgment.

**From the description of a topic and the wiki in three areas, 10 December 2026.** The owner asked for a wiki that an executive and an investment professional can read with profit, and for a description of each assessment topic beside its testable statement: see [The wiki in three areas, a description for every topic, and the specific word](decisions/the-wiki-in-three-areas.md).

What held up:

- **The three types of statement** (section 5). "It may be a necessary condition, a robustness claim or an outcome target." The types gave each topic its specific word: 40 conditions, 31 assumptions and one target. A page now says which of the three is tested, where it said "the statement".
- **"What a test can establish"** (section 6). The explanation of evidence could be written for a reader who does not use the framework, because the section already separates what a source shows from what it supports. It needed examples, and no new idea.
- **Materiality as a finding of its own** (section 6). The paper's principle is one of three positions on [When is a risk too small to pursue?](research/when-is-a-risk-too-small-to-pursue.md), and the page could set out what each costs because the paper states the principle without fixing a number.

What was unclear or hard to apply:

- **A claim is not a description** (section 5). "An indicator groups a claim with its checks." The claim is the first thing a reader meets of an indicator. It must be falsifiable, so it is narrow and takes one side. On 72 pages the statements, most of which began "The lender relies on", read as a form, and did not tell a finance director or an environmental and social specialist what the subject was. The framework now gives each topic a description of what is examined and why, which need not be falsifiable, and keeps the statement beneath it.
- **From whose side a claim is worded** (sections 3 and 5). The paper says that "development, environmental and social objectives matter in their own right", and words its claims from the lender's side. A description can be written from the subject's side, so that a legal, technical or environmental and social reader recognises the question. The statement beneath it still says what the lender relies on. This is the open point of version 5.0.0 on whose objective sets the type, seen from the reader's side.
- **One word for three types.** "Claim" covers a condition, an assumption and a target. A page that says "the assumption is contradicted" is more exact than one that says "the statement is contradicted", and the paper offers no word between the general one and the three long ones.

What the paper could say differently:

22. Section 5: give an indicator a description of what is examined and why, beside its claim, and say that the description need not be falsifiable.
23. Section 5: say from whose side a claim is worded, where the same topic serves a lender, a specialist and the company itself.
24. Sections 5 and 6: where the type is known, say "condition", "assumption" or "target" in place of "claim".

**From the wiki by subject and the revision of the website, 11 and 12 December 2026.** The owner asked for a smaller website and a wiki organised by subject, with capital raising, due diligence, monitoring and reporting shown as applications of one methodology: see [The wiki by subject, with four reading areas and no second catalogue](decisions/the-wiki-by-subject.md).

What held up:

- **Use for one question or throughout** (section 7). "It can be used for one question or throughout the investment", and "Decision points tell us what we need to know, not the order in which to find it out." The page on the investment lifecycle could present four applications in any order because the section already says both.
- **The company's side** (section 7). "The company controls disclosure; the lender verifies independently." The page on preparing to raise capital rests on that sentence: a company can prepare with the same framework, and what it hands over still arrives as reported.
- **A document draws on what is known** (section 7). "Each new document should draw on what we know and expose what we still need to learn." The paragraph on reporting was written from that sentence and from the guide's rules for a draft.
- **The close of the executive summary.** The sentences on sharing whatever information there is, and on what is worth investigating next, are one of the passages given to the editors of the pages as the measure of the voice.

What was unclear or hard to apply:

- **What exists and what could be supported** (section 7). The table is headed "What the DDQ and wiki could support", and the paragraphs around it describe some things as possible and others as if in place. A public page has to say which is which. The page on the lifecycle needed a table of its own, with a column for what exists today.
- **What new information does to an earlier finding.** Monitoring shares one row of the table with restructuring. The rest is spread over the reassessment row of section 6, rule 7 of Annex A.1, the reopening triggers of Annex A.4 and "Update and revisit" in Annex A.5. The page on monitoring had to assemble it: new information confirms a finding, changes it, makes it out of date, or raises a question that was not asked before.
- **Reporting as a use of the record.** The paper treats a document as a draft made at each use. Annual reviews are named once, in the row on monitoring. Covenant assessments and E&S reports after disbursement are not named, and nothing says what such a report needs from the record.
- **The company's use is one paragraph** (section 7). It says that a company could use the framework and that the two records stay apart. It does not say what a company gains that a lender's information request does not already give it.
- **Users for whom repayment is not the objective.** Section 3 says that "Development, environmental and social objectives matter in their own right." Section 7 names analysts, counsel and companies. A page that also speaks to an E&S officer, a technical assistance provider or a grant provider has to carry the sentence of section 3 into section 7 by itself.

What the paper could say differently:

25. Section 7: separate what exists from what the methodology could support, and name the versions of the framework and the tool that the statement is about.
26. Section 7: name capital raising, due diligence, monitoring and reporting as applications of one methodology, and say in one place what new information does to an earlier finding.
27. Section 7: say what a company gains from preparing with the framework, beyond having its documents ready.
28. Section 7: say that reports after disbursement draw on the same record, and what an annual review, a covenant assessment or an E&S report needs from it.
29. Section 7: say who uses the framework where repayment is not the objective, and for what.

## Version 77

The feedback is against version 77 of the paper, of 22 December 2026. It comes from a check of the paper's logic on the same day, above all of what it now says about explanations. Each argument was followed through, each figure was worked out again, and each statement about the framework or the tool was held against the repository. No deal has been run against this version.

**What held up.**

- **The argument about explanations** (sections 2 and 5). That a company kept its margins tells us little. How it kept them can be tested, and the tests can tell one explanation from another. This is clearer than in version 76.
- **The words.** Testable statement, assessment topic, resilience assumption and mitigation check are the words of the [vocabulary](reference/vocabulary.md), and "claim" is left to creditors. The paper keeps "DDQ".
- **The worked cases.** The counts, dates and sums are right for the machine guards, for the amendment that reached the lender late and for the blocked cash (sections 6, 7 and 10). The hedge does call for collateral just when the debt becomes cheaper in local currency (section 6). A company that passes on a cost increase euro for euro does see its percentage margin fall (section 5): in the example below, from 20% to 18.2%. Moving the date of an adjustment can leave the annual margin "largely intact" (section 7): in the same example, a month's delay takes 10 off a year's gross profit of 220 and adds 10 to a peak drawing of 40.
- **What the paper says about the framework and the tool** ("The working draft"). The versions and the counts are right: framework 6.1.1, with 72 topics and 643 checks, and tool 0.14.1. Of the paper's 18 links, 16 open. The two ISO pages refuse an automated request and were not checked.
- **The earlier points.** As this check reads them, version 77 answers points 1, 12, 16 to 18, 20 to 22 and 24 to 28, and answers points 2, 3, 5, 6, 8 to 10, 19, 23 and 29 in part. Points 4, 7, 11 and 13 to 15 stay open. Four of those, 7 and 13 to 15, are about Annex A, which this version leaves out.

**What was unclear or hard to apply.**

Explanations:

- **Two kinds of test under one word** (sections 4, 5, 7 and 8). That a company "is able to pass on increases in costs" is a resilience assumption. That it has done so because its contracts adjust the price every quarter is an explanation. Either can be true without the other. Section 4 covers only the first: its statements name an objective and have one of three types, and a failed test counts against the investment. When a test in section 5 fails, the result counts against our explanation, which for the lender can be bad news or good news. The paper calls both falsification. The table "What we rely on" leaves explanations out, although sections 7 and 8 rely on them. Section 7 says what the wiki keeps before the test, which is the hypothesis and the evidence that would settle it, and what it keeps once our understanding has changed. It does not say how the result of the test is recorded.
- **The same gap in the tool.** Explanations are kept in the prose of the wiki and not in the record ([Open questions](explanations/open-questions.md#hypotheses-and-investigations-in-the-record)). On the Cedar Foods example, a check was added that asks whether customers paid the price that the formula gives, and it was answered "no". Entered as a test, it gave the topic on revenue and customers an adverse finding. Entered as a question, it changed no result.
- **The step from the past to the years until repayment** (section 5). The section rightly rejects the step from ten good years to the next one. The tests that follow all concern past margins, and the lender needs to know about the years in which the loan is repaid. The executive summary and section 2 promise to go further and say under what circumstances the company might struggle. Section 5 does so only for the timing of cash, and section 8 returns to the question in monitoring, once the loan has been made. The missing idea is in the chapter that note [6] cites, *The Reach of Explanations*. *Reach* is Deutsch's word for how far an explanation carries to cases that nobody has observed, and he puts it down to the explanation being hard to vary ([a published summary](https://arxiv.org/abs/2012.09318)). Section 5 takes up "hard to vary" and leaves out *reach*. In its example, the explanation carries as far as the contracts do. The framework already asks whether a contract ends before the final repayment date (`OBS_CONT_005`).
- **When an explanation has failed** (sections 5 and 7). A customer paid less than the formula implies. The paper offers three readings: we "misunderstood the contract, missed a subsequent agreement or overlooked a concession". Each keeps the explanation and repairs something around it. That the contracts do not explain the prices is not mentioned. Section 5 rightly asks for independent evidence of a concession, and does not say what to conclude when there is none, or when the repairs multiply. Section 7 lists what makes a result need another look and leaves explanations out, although its own example is a change in our view of the competitive position.
- **Where knowledge comes from** (the subtitle, sections 1 and 5). The website's About page says that "knowledge develops through our attempts to identify and correct errors". The paper says this only in note [5]. What the reader meets first is "bottom-up", used once and not explained, and "the accumulation of knowledge". Together they suggest the view that section 5 rejects: collect enough observations and understanding will follow. The method starts from a question, proposes explanations and looks for what would show them to be wrong.

The company that adjusts its prices every quarter:

- **Drawings when the higher price arrives** (sections 2, 5, 8 and 9). Section 8 expects drawings "to fall as customers pay the first invoices at the higher price". At that moment they would stop rising. Take a company that delivers one unit a month at a price of 100 and a cost of 80, and spends the other 20. It pays its suppliers on delivery, and its customers pay after two months. The cost rises to 90 in month 2. The price follows in month 4, at the quarterly reset.

  | Month | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
  |---|---|---|---|---|---|---|---|---|
  | Cost paid | 80 | 90 | 90 | 90 | 90 | 90 | 90 | 90 |
  | Price invoiced | 100 | 100 | 100 | 110 | 110 | 110 | 110 | 110 |
  | Collected from customers | 100 | 100 | 100 | 100 | 100 | 110 | 110 | 110 |
  | Gross margin | 20% | 10% | 10% | 18.2% | 18.2% | 18.2% | 18.2% | 18.2% |
  | **Additional drawing** | **0** | **10** | **20** | **30** | **40** | **40** | **40** | **40** |

  Of the 40, half is margin lost in months 2 and 3, and half is the higher amount that customers now owe. Neither comes back by itself. The drawing falls only if the company earns more than it spends: with 3 a month to spare, it peaks at 25 in month 5 and then falls by 3 a month. The correction helps section 8. If drawings do fall at that moment, the fall itself needs explaining, and late payments to suppliers are the first place to look. It also helps section 9: the additional drawings of different clients stay in place, so they overlap more than the text suggests.
- **A sharper test from the same delay** (section 5). If quarterly adjustments held the margins, monthly margins should dip after each rise in costs and recover at the next reset, as in the table. If they never dip, something else held them, such as inputs bought in advance. Recalculating invoices shows that the contracts were applied, as the section itself says. This test bears on whether they explain the margins. None of the other explanations leads us to expect a dip that ends on the contract's own dates, and the test takes only monthly figures.

The framework as a whole:

- **What a set of passes establishes** (sections 3, 4 and 6). Section 3 says that resilience emerges from the way the parts of a business interact. Section 4 records "the result of testing each statement separately". Nothing says what separate passes establish together. Version 76 did, in its section 6: "Passing individual tests does not establish safety." Version 77 makes the point only for a portfolio (section 9). A single company may survive a rise in input costs or a customer that pays late, but not both in the same quarter.
- **What "bankability" means** (sections 2, 4 and 6). The investigation starts from what a company's bankability depends on, and the word is never explained. If it means what a lender is prepared to finance, as the repository's README has it, it depends on that lender's appetite for risk, which section 6 keeps apart from the findings. If it means the ability to repay, the obligations to workers and neighbouring communities, which section 4 says "matter in their own right", do not follow from the question.
- **What would count against Bankability** (section 10 and "The working draft"). The paper opens with the claim that Bankability helps lenders and companies to investigate. Both exercises under "Learning by doing" compare AI assistants with each other, and neither compares an investigation that uses the framework with one that does not. "The working draft" leaves the effect to be tested on actual investments and does not say how. By its own standard, the paper should say what would count against its claim. Limiting the documents to those available at the time is not enough where a company's history is public: the assistant may have learnt the outcome in training.

Where the paper and the repository differ, beside points 39 to 41 below:

- **Several statements for one topic** (section 4). The paper now allows this, and says itself that the framework has one statement for each topic. Some topics join several statements in that one sentence, so this is work to consider for the framework.
- **The size of a mismatch** (section 6). In the paper it may help determine how soon we look. In the framework it also decides whether we look: up to about a tenth of the debt, the test is not asked (`OBS_FX_008`, `OBS_FX_009`). See [When is a risk too small to pursue?](research/when-is-a-risk-too-small-to-pursue.md)
- **"Without relying on predefined categories"** (section 5). In the framework, 19 of the 72 topics open on the kind of credit and 5 on the sector. "Predefined risk categories" would be accurate.
- **The JSON file** (section 10). "The intention is to publish" the questions, tests and rules in a versioned JSON file. It exists: `aissociate/framework.json`, built from the YAML.
- **"An open framework"** (executive summary and section 10). `LICENSE` says that the licence is under discussion, with MIT proposed. Version 76 said "Licence and ownership to be confirmed", and version 77 leaves that out. Section 10 does call open source a plan.

**What the paper could say differently.** The wording is there to be used or rewritten. Points 30 to 38 follow the order above, and points 30, 31 and 34 matter most.

30. Section 4, the table "What we rely on": add a row, "An explanation": "An account of how a result came about. We test it through what else it leads us to expect. If we look and do not find it, the explanation is wrong, or something else we assumed is." The sentence above the table would then read: "A testable statement specifies what it depends on and under which conditions it is expected to hold. Where an objective is at stake, it also specifies whose." Section 7, after the sentence on what the wiki can retain: "The page on an explanation says what it led us to expect, what we found and which alternatives remain."
31. Section 5, at the end of "How much of the result can we explain?": "An explanation also tells us how far it carries. The contracts explain the margins for as long as they are in force. If they expire before the loan is repaid, we need to know why customers agreed to them and whether they would do so again. Margins would also come under pressure if the index departed from the prices the company pays, or if costs rose faster than prices were adjusted. We can test each of these as a resilience assumption." This also joins section 5 to section 4, because the explanation shows which resilience assumptions matter.
32. Section 5, after the three readings of a customer that paid less: "It may also mean that our explanation is wrong. Each exception that needs a reason of its own makes the explanation easier to vary." Section 7, "Revisiting earlier findings": "A result needs revisiting when an input, assumption, explanation, definition or applicable requirement it relies on changes."
33. Section 5, at its opening: "Knowledge develops through our attempts to identify and correct errors. What accumulates includes the explanations we have given up, and why." In the subtitle, drop "bottom-up", or say what it means: starting from the business and not from a category of risk.
34. The passages on drawings:
    - Section 2: "The interval between paying suppliers and collecting the higher selling price may explain much of the rise in the company's working capital requirement when input costs go up."
    - Section 5: "How much this contributed to the stability of margins depends on the share of sales covered, how closely the index followed actual input costs and how soon prices were adjusted."
    - Section 8: "If selling prices adjust quarterly, we may expect drawings on the working capital line to stop rising as customers pay the first invoices at the higher price." The next paragraph would open: "Drawings may indeed level off at the time we expected. If the company managed this only by delaying payments to suppliers, …"
    - Section 9: "If it pays its suppliers in dollars, a depreciation of the local currency may add to its need for financing every month until it collects the first invoices at the higher price. What it has drawn by then does not repay itself."
35. Section 5, after the paragraph on recalculating the price of each delivery: "The explanation also implies something less obvious. If prices are adjusted once a quarter, margins should be lower in the months after a rise in costs and recover at the next adjustment. If monthly margins never dipped, something else must have protected them."
36. Section 6, after the paragraph on tests that rely on the same source: "A business can pass every test on its own and still fail when the same circumstances affect several of them at once. Where findings share a cause, we test them together." The borrower and its parent in section 3 are already an example.
37. Section 2, under its question, one possibility: "By bankability we mean a company's ability to meet its obligations, to lenders and to others, on the terms proposed and in the circumstances we have considered. Whether that is enough is for each lender to decide."
38. Section 10, after the two exercises: "The comparison that matters most gives the same assistant the same documents, with and without the DDQ. If the DDQ uncovers no more of the risks that later proved to matter, or only adds work, it has not helped. This requires cases whose outcome the assistant cannot already know."
39. Section 4, "Discovery indicators": a guarantor that depends on the borrower is given as something that "may only occur to us in the course of the investigation". The framework now asks this of every guarantor (`OBS_GTOR_005`) and, where the answer is unfavourable, tests both cash flows together (`OBS_GTOR_010`). Say that it is now in the DDQ, or choose a dependency that is not.
40. Section 4, "What makes a check relevant?": give a third reason, beside a discovery and a requirement. Some checks are asked of every investment, because otherwise nothing would be discovered. In the framework, 123 of the 643 are asked of every borrower or deal without any condition.
41. Section 4, the table: word a necessary condition as a state and not as a step: "Something that must be the case at a given date, in fact or in law." It is now something that must hold "for a particular step to be taken", which no longer fits the machine guards of section 6, version 76's own example of a necessary condition. The framework says "a state of fact or law that must hold", and most of its 40 conditions describe how things stand, such as who owns the company. The example of the permit can stay. Below the table, "the proposed step cannot be taken" would become "we cannot proceed".
42. Section 5, on what is hard to vary: say that the test works only over a period in which the index moved, because any index fits a flat one. The clearest example of an explanation that is easy to vary is already in section 2. "Pricing power" accounts for stable margins, for rising ones and, once it is said to have weakened, for falling ones. The formula names an index, a date and the customers it binds.
43. Section 6, "Keeping the assessment separate from the decision": whether there is a shortfall depends on the depreciation that each lender chooses, so the result is not free of appetite. What two lenders can share is the point at which a shortfall arises, which the table of checks already asks for: "With the same cash flows, the depreciation at which a shortfall arises is the same for both. Whether that is far enough is for each to decide."
44. Section 7, on a finding that an AI assistant disputes: both versions are kept. Say which one counts until a person has decided. This is one of the three questions that hold up human review in the tool ([decision](decisions/human-review-waits-for-three-answers.md)).
45. Section 8, "Preparing to raise capital": a company that selects the pages it shares leaves the lender not knowing whether anyone looked at the rest, and section 1 says why that matters. "As both work from the same DDQ, a lender can see which questions the pages leave open."
46. Section 9, "Portfolio simulations": how often demand exceeds an amount depends on how likely each path of the exchange rate is, and section 6 says that we may know little about likelihoods of that kind. Ask instead at what depreciation the combined demand exceeds what the bank can fund. [Taleb and Douady](https://arxiv.org/abs/1208.1189) propose a test of fragility that needs no probabilities.
47. Section 10, on a fast model that flags which checks a document might affect: section 4 asks for particular scrutiny of answers that rule out many checks, and such a model rules out checks for every document. Add that what it does not flag has not been reviewed. The model named is also an outside service, so confidential documents would need the bank's approval.

Smaller points, by section:

- Section 3: that language models are "remarkably good" at moving between levels of abstraction is a claim about AI without a source, and the section relies on it.
- Section 4, "Discovery indicators": a test of delays should compare delayed receipts with payments due. "Expected receipts" tests the base case.
- Section 5, "What an explanation leads us to expect": "allowing for rebates and credit notes" can be read as leaving them out, which would hide the concession of section 7. "What the customer actually paid after rebates and credit notes" cannot.
- Section 5, "Distinguishing between explanations": the rival explanation is that competitors faced similar cost increases. In a quarter in which the cost index fell, it does not lead us to expect a price rise. "Was able to raise prices along with the market price of the finished product" does.
- Section 5, "How much of the result can we explain?": an unexplained difference may also come from causes acting together. Two products sell at 100 and cost 90 and 70. The contract adds 10 to the price of the first, and sales move from 50 of each to 30 and 70. The gross margin rises from 20% to 26.2%. Taken out one at a time, the adjustment accounts for 2.2 points and the mix for 2.4. The other 1.6 are unexplained, although nothing is unknown.
- Section 5, "The Bankability roadmap", note [7]: the sentence is about relying less on a dependency, and [Aghion and Bolton](https://ideas.repec.org/a/oup/restud/v59y1992i3p473-494..html) write about who gets to decide. Add "or agree in advance who decides if it fails".
- Section 7, "A hierarchy of explanations": the executive summary and section 2 say "network". A borrower and a parent that depend on each other do not fit in a hierarchy. "Explanations at different levels" would serve.
- Section 9: one wiki for each client, where section 1 has one for each investment. The simulation also needs amounts and dates from the record, and not only the wiki.
- Section 10: the "few simple rules" are not named. The website's About page lists five principles, beginning with "Keep the rules simple", but not the rules either.
- Section 10, "A deterministic core": a difference of opinion may also concern the facts, or the explanation.
- Words: "discovery indicators" is used in one subsection and nowhere else in the repository. "Development wiki" and "Python plugin", in the annex, are not explained, and "in reviewing the development wiki" may mean in reviewing the DDQ.

## Version 78

The example in sections 5 and 6 follows a price adjustment through to the cash collected. The higher receipts stop borrowing from rising. What will repay the amount already drawn? The two questions call for different evidence.

Section 4 distinguishes the DDQ from the wider framework. The notes retain [Annexes A.1 to A.5 of version 76](https://github.com/rrecourt2/AIssociate/blob/9dc1dad5dd292418f0035d2f8b0e611146d8cc7c/bankability/development/methodology.md#L269-L406) as the basis for development except where the paper or later decisions revise them.

## Version 79

The new annex asks what depends on an explanation and whether the investigation would have revealed an error. Section 6 proposes removing arbitrary cut-offs. The currency test in the current DDQ still uses one.

## Reviewing the investigation

A conclusion about all sales can become doubtful while every contract we examined remains unchanged. The [proposed review of the investment wiki](reference/reassessment.md#investment-wiki-lint) gives one way to test this. It also asks whether a reviewer can see, from a single entry, where two explanations led us to expect different results and what the evidence settled.

## Open points

- Most pages still cite version 76. Review them against version 79 as work on each topic resumes.
- Would the existing checks prompt an analyst to investigate how the additional borrowing is repaid? Try the example with and without the DDQ.
- The feedback on version 76 comes from reading, from one invented deal, Cedar Foods, and from one trial on a real company that was held against three earlier ones, all from public documents, not from a live deal.
- The three earlier private trials were brought to the current list and read side by side. No AI assistant worked on them again, so nobody answered the new checks on them.
- The feedback on version 77 comes from reading, and from one run of the tool on Cedar Foods. The company that adjusts its prices every quarter is invented. Deutsch's use of *reach* was checked against published summaries and not against the book.
- Nobody who does credit work has read any of it.

## Sources

- The methodology paper, versions 76, [77](https://github.com/rrecourt2/AIssociate/blob/9dcfb9b732608cc40e2302a2d1221d7b514ac458/bankability/development/methodology.md) and [78](methodology.md).
- The pages of the claims and the concepts.
- The decisions of 1 and 2 December 2026.
- For version 77: framework 6.1.1, tool 0.14.1 and the About page of the website, as they stood on 22 December 2026.
