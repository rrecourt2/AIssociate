# Changes

## Tool 0.15.0: one folder for each client, with sources, wiki and output

On 23 December 2026 the owner decided that a wiki belongs to a client and not to a deal, and asked for the folders to be made much simpler: "just the wiki, sources and output". The decision is on `bankability/development/decisions/one-folder-for-each-client.md`. The framework stays at 6.1.1: no topic, check or answer changed.

**What changed.**

- **Three folders in place of ten.** `Sources` holds what comes in, `Wiki` what is understood, with the record behind it in `Wiki/record`, and `Output` what is written from the wiki.
- **Nothing is filed.** The analyst puts a document into `Sources`, in any sub-folder, and `status` lists what is new there. The command `file`, the inbox, the manifest and the index of the client's documents are gone. `status` still says which documents to ask for, by the data room of the framework.
- **The pages of the wiki stand side by side.** The eight folders and their headings are gone. The list of pages starts with `overview.md` and `history.md`, then come the pages that matter most, in the order the tool already worked out. A detail names another page in its top lines, as in `part_of: history`, and is listed under it.
- **`about` names whose page it is.** Only one page names an entity first, and `check` reports a second. A page that is nobody's own, such as the history, leaves it empty. The overview is the page of the opportunity and of the client.
- **The browser view** opens on the overview and shows the same list. It is `Wiki/wiki.html`. The file that opened it from the top of the folder is gone.
- **The guide** describes the three folders, and no longer how to file a document.
- **The README's picture** is taken again.

**What it costs.** Less than before. The tool has 2,838 lines, from 2,900, with the move of older folders included. The guide has 13,832 words, from 14,388. `status` on the Cedar Foods example has 1,457 words, from 1,456.

**A folder made by an earlier version.** Run `upgrade` once. It moves the documents, the pages, the record and the drafts to the three folders and repoints the links between them and the sources in the record, which notes the move in its log. A file whose name is taken gets the name of its old folder behind it, and the client's document keeps its name. The tool deletes nothing: it says which folders can be removed, and names any file it does not know. This was tried on Cedar Foods, made with 0.14.1, where `check` printed "No problems found." before and after and `status` said the same, and on a copy with pages in all the old places, drafts, sub-folders of the client's own and files of the same name. The owner's private trials have not been moved.

**Given up.** The client's documents were kept in a folder that could be handed on as it was. The whole folder is now internal, and what is shared is chosen each time.

**Not done.**

- A second loan to the same client. The checks on the company carry over and the new loan gets its own, but 72 checks are asked of the opportunity as a whole and are answered once for each folder. On Cedar Foods, the answer that a guarantee is asked for the first loan counted for the second. These checks are to be asked for each loan.
- The guide and the tool still say "deal" in many places where "client" is now meant.
- The list of pages has been tried with nine pages, not with the forty or more of a large deal.
- The sections of a page, and how an explanation and a history are written, are as they were. A proposal is with the owner.

**For the owner to confirm.**

- That the record sits in `Wiki/record`, and the text of a scan beside it.
- That the client's documents are no longer kept apart.
- Tool 0.15.0 itself. It is one commit and can be reverted.

## Methodology v79 · 22 December 2026

The [paper](development/methodology.md) sets out six questions for testing explanations and proposes removing arbitrary materiality thresholds from the base DDQ. The framework and tool are unchanged.

## Methodology v78 · 22 December 2026

The [paper](development/methodology.md) follows a contractual price adjustment through to repayment. The [feedback](development/paper-feedback.md) retains the review of v77. The wiki distinguishes the questionnaire from the wider framework and records which earlier design rules still apply. The framework and the tool are unchanged.

## Framework 6.1.1: the wiki by subject, and the specific word in the texts of the checks

The owner asked on 11 December 2026 for the website and the wiki to be made smaller and plainer. He found too much content, too many sections, repetition and a manner of writing that showed an AI assistant had produced it, and he traced much of this to treating the design kit, the editorial guide and the methodology paper as material to publish. The assignment went to the website and to the wiki together. This entry covers what changed in this repository. The decision is on `bankability/development/decisions/the-wiki-by-subject.md`.

**What changed.**

- **A short entry point by subject.** `index.md` covers four subjects: how Bankability approaches investigation and knowledge, applying the framework in investment practice, evidence, uncertainty and professional judgment, and research, design decisions and development. Under each it leads to a few chosen pages, with a reason to follow each link. `contents.md` stays the complete index, which the build writes.
- **Four reading areas and three catalogues**, in place of three areas. The reading areas carry the names of the four subjects. The catalogues are the assessment topics, the technical reference and the design decisions. `wiki.json` gives each area its `kind`, which the website's menu can follow.
- **No second catalogue of the framework.** The website's framework explorer is where assessment areas, topics and checks are browsed. The nine pages of the assessment areas and the overviews of two areas are removed, eleven pages in all, and `framework.md` explains how the framework is organised without listing the topics. Every assessment topic keeps its page. `wiki.json` records where each removed page now leads.
- **Five new pages on subjects that a reader recognises**: The investment lifecycle, Preparing to raise capital, Monitoring an investment, When can management information be relied upon? and How complete is the evidence? Capital raising, due diligence, monitoring and reporting are presented as four applications of one methodology, and each page says what is built and what is intended. "What evidence can and cannot establish" is now the overview of its subject, and "Adapting the framework" is called "Adapting the framework to an institution".
- **The shape of an explanation.** A link stands in the sentence where it helps, and no page ends with a list of related pages: the "Read on" sections of 6.1.0 are gone. What the framework and the tool do today, and what is open, come last in one section, and headings follow the subject of the page.
- **How a public page is edited.** One writing skill, Better Writing, is the primary one. `editorial/VOICE.md` is new: a few passages that the owner wrote himself, each with its basis. `AGENTS.md` has a rule on editing a public page, and the wiki's README gives the new shapes and says how a figure stands in a page. No figure was made.
- **The specific word in the texts of the checks.** In 105 checks of 47 topics, `if_unknown`, `note`, `why` and the reasons of `review_when` say "the condition" or "the assumption" where they said "the statement": 130 sentences. No question, answer, option, identifier or field changed. One topic, Conditions and follow-up, keeps "the statement", because its subject is the conditions of the facility and "the condition" would be read as one of those. Where "statement" means a bank statement, an auditor's statement or the statement of changes in equity, it stays.
- **Roles in plain words.** The page of a topic prints the roles it is asked of with spaces: "repayment source".
- **Two corrections found on the way.** The list of open questions said that the design for the coverage of a set had been set aside. It is proposed and not built, and the page now says so. The page on how the system is built said that the build writes a page for each assessment area, which it no longer does.
- **The owner's example of an importer and a trader** stands on "Understanding the investment": what the map of a group shows can change who should borrow.

**What it costs.** The tool has no new line. The build has 471 lines, from 496: it no longer writes a page for an assessment area. `status` on the Cedar Foods example stays at 1,456 words, and the guide is unchanged. The wiki has 187 pages, from 192. The pages that a reader is led through, which are the landing page, the page on the framework's organisation, the explanations and two research pages, come to 26 pages and about 25,200 words, with the five new pages among them. Before, with the overviews and the pages of the assessment areas, they were 32 pages and about 30,300 words.

**A deal that runs on framework 6.1.0.** Run `upgrade` once. It puts framework 6.1.1 into the folder and reports 105 changed checks, and it lists those that the deal has answered, to be read again with `show`. Nothing that is asked changed, so no answer has to be given again. This was tried on the Cedar Foods example, made with 6.1.0: one answered check was listed, and `check` printed "No problems found." before and after.

**Not done.**

- No page of its own for reporting, for environmental and social work, for legal work or for technical assistance. The owner asked for none.
- The roles that a topic is asked of have no title in the ontology. The build shows the identifier with spaces.
- The texts of the checks speak of "the lender" and "the loan" throughout. Whether they should be worded for other users of the framework is a change to consider one idea at a time.
- The framework still spells "percent". Changing it would alter the wording of three questions.
- The methodology paper and the editorial guide keep their words. The feedback on the paper has five new points.

**For the owner to confirm.**

- Framework 6.1.1 itself. The entry for 6.1.0 left "the statement" in the texts of the checks for him to decide. His assignment of 11 December asks that remaining inconsistencies of terminology be resolved at their upstream source, and the change was made on that reading. It is one commit and can be reverted.
- The names of the four reading areas, the five new pages and the new title.
- `editorial/VOICE.md`. Each passage is his own, taken from the paper or from his assignment.
- Better Writing as the one primary skill.
- How far the editing went. An AI assistant with a fresh context edited eight pages, and another checked their statements against the repository: its findings were corrected. Seventeen other pages were brought to the same shape by the AI assistant that drafted the reorganisation, without an editor with a fresh context. No person who does credit, legal or environmental and social work has read the new pages.

## Framework 6.1.0 and tool 0.14.1: a description for every topic, and the wiki in three areas

The owner asked on 10 December 2026 for the development wiki to be reconsidered. It read as a repository put on display: a contents page that listed every page, topics that all began "The lender relies on", and the same three headings on every page. He wanted a reference that an investment professional or a bank executive reads with profit, with the precise material kept for those who develop the framework. He approved the proposal, with its sample pages, on the same day. The decision is on `bankability/development/decisions/the-wiki-in-three-areas.md`.

**What changed.**

- **A description for every assessment topic.** A topic has a new field, `description`: what is examined and why, in 40 to 70 words, in the language of practice. It is written from the subject's side, has no fixed opening and need not be falsifiable. The testable statement stays beneath it, word for word, with every check. `bankability/README.md` gives the rule under "Writing a description", and the build refuses a description that breaks it.
- **The nine assessment areas** each have a short lead in place of their earlier description.
- **"Threshold" for "reference point"**, in the note or the reason of six checks (`OBS_DS_003`, `OBS_DS_005`, `OBS_EGEN_009`, `OBS_RP_EXPOSURE_001`, `OBS_RP_PEAK_002`, `OBS_SECPKG_009`), in the memo index, in one message of the tool, in three sentences of the guide and in the documents. No question and no figure changed.
- **The specific word.** A page says "condition", "assumption" or "target" where one of them is meant, and "the statement" where all three are. The vocabulary page has rows for them, and for description, hypothesis, conditional check, adverse answer and threshold.
- **The wiki has three areas and a technical reference.** Understanding Bankability explains the approach. Due diligence framework has an overview, a page for each assessment area and the page of each topic. Research and development holds the methodology paper, the worked examples, the open questions and the decisions. `index.md` is now a landing page, written by hand, and `contents.md` lists every page.
- **The page of an assessment topic** opens with its description and with what is tested, labelled as a condition, an assumption or a target. An explanation of the subject follows under headings of its own, with an example where one helps. The checks come under "How the framework examines it", then "Limits and open questions", and what a maintainer needs under "Development notes". All 72 pages are written to this shape. Each was read against the framework and against practice by a reader other than its writer, and corrected.
- **Fifteen topics at full depth.** A page of about 1,000 words can say what a topic is about, and not much more. Fifteen topics, which the proposal named and the owner approved, have a page of about 3,000 words: How the loan is repaid, Country, Sector and market, Revenue and customers, Owners and control, Integrity record, The accounts, Cash flow against debt service, Projections and downside, Liquidity, Currency risk, Labour and community, Owner and group, Covenants and Security package. Each explains the subject under four to six headings, works one example through with figures, and sets out what can be done about a finding, with what each response changes and what it leaves. Most examples are on Cedar Foods. They state every assumption they add to its documents, and share two: 150 shillings to the euro, and interest at 7%.
- **Reference entries and explanations.** A reference entry now opens with its definition, followed by "Rules", "Where it is implemented", "Open points" and "Sources". Each of the seventeen explanations ends with "Read on", which says where a reader might go next and why.
- **Open points that the writing brought up.** Writing a page from the checks showed places where a check, its note and its condition do not say the same thing, and a few where a text of the framework uses a word of the tool. Twelve are recorded for confirmation, eleven under "Open points" on the pages of their topics (Material contract, Related parties, Inputs and suppliers, Cash flow against debt service, Owner and group, Sector and market, Owners and control, Labour and community, Completion support, Kind of business, Conditions and follow-up) and one on the reference entry on a mitigation measure. No check was changed.
- **One way of writing a percentage.** The wiki wrote "per cent", "percent" and the sign. It now writes the sign beside a numeral and "percent" in words, which is the framework's own spelling.
- **New pages.** An overview of each area, "What is not yet known", "Worked examples", and the first open question with a page of its own, "When is a risk too small to pursue?". "What evidence can and cannot establish" and the reference entry on evidence quality are rewritten.
- **The build writes more and checks more.** It writes the contents page, the page of each assessment area, the overview of the framework and the lists of the reference entries and the decisions, from the framework and from `bankability/development/wiki.json`. It now also reports a link to a heading that its page does not have, a page that the contents page does not list exactly once, and a page that names a group which `wiki.json` does not hold.
- **The standing instructions.** `AGENTS.md`, the wiki's README and `bankability/README.md` describe the wiki as it now is.

**What it costs.** The tool has no new line: it stays at 2,900, and its one changed message is why it is 0.14.1. The build has 496 lines, from 353; the proposal had estimated 90 to 120 more. The descriptions come to about 4,900 words, where the proposal had estimated 3,600. They are in `aissociate/framework.json` and in the copy of the framework in a deal folder. The tool prints none of them, so `status` on the Cedar Foods example stays at 1,456 words. The guide is at 14,395 of 14,400 words.

**A deal that runs on framework 6.0.0.** Run `upgrade` once. It puts framework 6.1.0 into the folder and names the six checks whose wording changed. Every answer, decision and question is kept. This was tried on the Cedar Foods example, made with the earlier version: `check` printed "No problems found." before and after.

**Not done.**

- The field `assumption` of a check keeps its name, although a check of a condition carries it too. Renaming it would change every deal folder for one word.
- The methodology paper and the editorial guide keep their words. The feedback on the paper has three new points.
- The tool does not print the description of a topic. Whether `show` should is for a trial to say.

**For the owner to confirm.** The 72 descriptions and the nine leads were written and checked against the checks of each topic, and were not shown to him one by one before they went in: he approved the proposal as a whole and asked for the complete wiki. The same holds for the explanations on the topic pages. AI assistants wrote them, and other AI assistants checked each against the framework and against practice. No person who does credit, legal or environmental and social work has read them yet. The fifteen longer pages had more reading than the others: a second AI assistant read each as a specialist in the subject would, a third checked each statement of fact against the framework and the example, and after the revision each page was read once more in full, with its figures worked out again. A last reader then set the worked examples of the fifteen pages against one another and against the example's documents, and the sentences that cite IFC Performance Standards 2 and 4, the Articles of Agreement of the International Monetary Fund and ISAE 3400 were set against those texts. That is still not a practitioner's read.

Two questions came out of the writing and are his to decide. The texts of the framework say "the statement" in 141 places, in 49 topic files, where the specific word is usually meant: the condition, the assumption or the target. Changing them is a patch of the framework, and `upgrade` would name every check it touches. And the framework spells "percent", where British usage would write "per cent".

## Framework 6.0.0 and tool 0.14.0: one vocabulary

The owner asked on 9 December 2026 for a rewrite to an editorial guide of that date, and for the schemas to follow it. The guide fixes the words of Bankability, so that a lender or an analyst can read a page without first learning the project's own terms. It is in `editorial/`. This entry is the first in those words. The entries below keep the words of their date.

**What changed.**

- **The words.** An indicator with its claim is an assessment topic with a testable statement. A pillar is an assessment area, and a layer an analysis level. A subject is an entity, and a link a relationship. A fact is an entry of recorded information. The standard, the list and the DDQ are the due diligence framework, and an institution's or a deal's layer of it is its adjustments. `bankability/development/reference/vocabulary.md` gives every word with the earlier one beside it.
- **The framework's files and fields.** `bankability/standard.yaml` is `framework.yaml`. `ddq/` is `framework/`, with `assessment-areas.yaml` and `assessment-topics/`. The ontology has `entity-kinds.yaml` and `relationship-types.yaml`, and the tool ships `aissociate/framework.json`. A topic has `assessment_area`, `testable_statement`, `statement_type` (`necessary_condition`, `resilience_assumption` or `outcome_target`) and `review_when`. A check has `contradicted_by`, `follow_up_test_ids` and `is_mitigation_check`. No check was removed and no identifier changed: the framework holds 72 topics and 643 checks, as before.
- **The wording inside the checks.** 294 texts in 75 files, among them questions, notes and reasons, now use the same words: "the statement" for "the claim", "primary" and "secondary source of repayment" for the first and second way out, "judgment". No question changed its meaning. The memo index is version 2.0.0, and its part 8 is "Risks and mitigation measures".
- **The record has format 2.** Its tables are `recorded_information`, `entities` and `relationships`, and an entry gives its `information_origin`. `upgrade` brings a folder of an earlier version to format 2 and keeps the earlier record beside the new one, as `record.format-1.json`. Every other command refuses a record of format 1 and names `upgrade`. An institution's file that still has earlier field names is read under the new ones.
- **What the tool prints.** The views are `show <deal> assessments`, `information`, `entities` and `relationships`. A check is open, answered, has conflicting evidence, is not applicable, awaits an earlier answer, awaits a named entity, or is deferred, excluded or closed by decision. The assessment status of a topic is adverse finding, conflicting evidence, not yet tested, no adverse findings so far, or supported by available evidence. An adverse finding names its kind by the statement type: condition not met, assumption contradicted, target not met, or downside test failed under its stated assumptions. An answer that rests only on a report is marked "client statement only" or "stated evidence only", and a topic whose favourable answers are all of that kind shows "supporting evidence needed". What the summary counted as waiting is now two counts: awaiting an earlier answer, and awaiting a named entity.
- **The development wiki.** Sixteen explanatory pages in eight reader areas, written for a lender or an analyst. The 41 pages of the concepts are short reference pages, and a vocabulary page is added. The pages of the topics are under `assessment-topics/`. The contents page follows the reader areas. One decision records the change, and supersedes the decision on names in part. `bankability/development/wiki.json` gives the reader areas, and the earlier path of each folder and page that moved.
- **The documents.** The README, the guide and its references, `FRAMEWORK.md`, `bankability/README.md`, the design and the note for a security reviewer are in the new words. Their statements about the repository were checked against it and corrected where they had drifted.

**What it costs.** The tool is at 2,900 lines of Python, from 2,746, and the limit in `tests/test_audit.py` went from 2,750 to 2,900: reading a record of format 1 and the longer names take the room. The limit of 3,000 lines, which needs the owner's word, is not touched. The guide is at 14,398 of 14,400 words and `SKILL.md` at 2,499 of 2,500. The longer words were paid for by tightening, and no rule was dropped. `status` on the Cedar Foods example prints 1,456 words, as before. There are 46 tests, from 39.

**A deal that runs on 0.13.1.** Run `upgrade` once. It writes the record in format 2 and keeps the earlier one beside it, puts framework 6.0.0 into the folder, and writes the parts of the pages that the tool writes again. Every answer, decision and question is kept. The text that an AI assistant wrote on a page stays as it is, with the earlier words in it.

**What the owner said on 10 December 2026.**

- The editorial guide goes into the repository. It is in `editorial/`, as he gave it, and `AGENTS.md` says how it is used.
- The limit on the tool's lines can go to 3,000. The number in `tests/test_audit.py` stays at 2,900 until a change needs the room.
- On "the statement" and "the topic", to do what was recommended. So they stand on the pages of the topics and inside the checks. The editorial guide would also allow "the condition", "the assumption" or "the target". Those words already name parts of a check, so one word is used throughout.

**Left for the owner.**

- The model of financing alternatives and of investigations, which the editorial guide proposes for a pilot, is not built. It adds to the record, so it is a change of its own, with a case. The proposal is on `bankability/development/decisions/financing-alternatives-and-investigations.md`.
- The methodology paper keeps its earlier words. The feedback on the paper lists them.
- Whatever reads `aissociate/standard.json` or the folders of the development wiki by their earlier names has to follow. The earlier names of the fields are under `renamed` in `aissociate/framework.json`, and the earlier paths of the wiki's pages under `renamed` in `bankability/development/wiki.json`.

## Tool 0.13.1: the knowledge is the product, and a draft tests it

The owner asked on 2 December 2026 for the trial of 1 December to be held against three earlier trials and against the paper. His reading of the result: good, not very different from what came before, and too much emphasis on the concept note. The main product is the knowledge that a concept note needs, as the paper outlines it. The note is an instrument to check whether the right knowledge is there, and each organization has its own format. [What four trials show side by side](development/research/four-trials-side-by-side.md) has the comparison in general form, and a [decision](development/decisions/a-draft-tests-the-knowledge.md) records his reading.

**What changed, for the owner to confirm.** Three lines of the page on drafting. The tool and the list are as they were.

- **A draft shows whether the folder knows enough.** What is worked out while drafting, such as what a finding means for the structure, goes onto a page of the wiki first, and the view stays in the draft. In each of the four folders, part of what a concept note needs was only in the draft: a ranking of the points, what the findings mean for the structure, the order in which to obtain what is missing, and in the latest the view and a proposed environmental and social category.
- **The line on a CIP** says again, as it did until tool 0.12.0, that a concept note describes the opportunity and lists what still needs testing. Version 0.13.0 had put in its place the decision that a note always asks for. What its reader decides is now a clause of the line. The old line also listed what to name. That list is not back: the bullet on the work that is left covers it.
- **A concept note has no length in the guide.** Version 0.13.0 gave it about five pages.

**What the comparison showed about the list and the tool.** All three earlier folders came up to list 5.1.0 with `upgrade` and kept every answer, the oldest from list 4.3.1 and from the folder layout of its time. Of 41 answers against a claim in one of them, 8 are now risk signals. `show <deal> memo` printed each by the parts of a memo.

**What it costs.** The guide is at 14,399 words, from 14,373, of 14,400: its budget is full. The tool is unchanged at 2,746 lines. The word counts in the entry below are corrected, each by 7: they had left out the seven marks of the folder tree in `SKILL.md`, which the test counts. So `SKILL.md` is at 2,498 of 2,500, not at 2,491.

**Left for the owner.** Whether the three lines stand. Whether the common guide should carry an outline for a draft at all, since the paper leaves document writing to the institution. Whether the page of the opportunity should name a place for what the findings mean for the structure. Whether every challenged necessary condition should read as stopping the deal: in one earlier folder six claims of that type are challenged. Whether the latest folder should get a round for knowledge, with sources on the country, the sector and the press. And a proposal that is not built: the tool's part of a page prints one line for each party under the same claim, where `status` prints one.

**A deal that runs on 0.13.0.** Nothing changes: the tool and the list are the same.

## Standard 5.1.0 and tool 0.13.0: a credit case that can be pulled from a deal

The owner asked on 1 December 2026 for a trial on a real company, and then that the system be improved from it so that a good credit case can be pulled from a deal. The trial ran on a listed company, from a prospectus, a rating letter and the latest results, with an invented loan: six sessions of an AI assistant that had only the guide and the tool, an audit against the documents, and two readers who scored the concept note it drafted. [What the trial taught](development/research/a-trial-on-a-listed-company.md) says what it showed, in general form. The trial is not in the repository.

**The result.** The first concept note scored 26 of 40 with both readers. After the changes below, a fresh AI assistant drafted the note again on a copy of the folder. Three readers who did not know which note was which gave the new one 38, 38 and 39 of 40, against 30, 28 and 29 for the first as corrected, and each chose it. A fourth found 120 of its 125 figures held by the fact they cite, and all 64 facts that it read against their page right. Nobody who does credit work has read either note.

- **An index of a memo**, `bankability/indexes/memo.yaml`, the paper's memo index (Annex A.4). It maps every claim to one of seven parts of a credit memo: the transaction, business and market, financials, structure and security, integrity and governance, environmental and social, impact and additionality. Two more parts draw together the risks and the decision. Each part says what it holds. The build refuses a claim that no part names. An institution gives the parts of its own memo in its layer, or changes one: `{"do": "change", "target": "part:financials", "set": {...}}`.
- **`show <deal> memo` prints a deal by those parts.** Under each part come its claims: where each stands, how many of its tests are answered, each answer for it and against it with the facts it rests on, what was measured, the mitigants, the decisions and the tests still open. Claims that stand the same for several parties share one entry. Claims with nothing answered are named in one line, and a part none of whose claims is asked of the deal says so. The part on risks lists what is challenged, contested or under a risk signal, wherever its claim is placed, and the checks marked as what matters. The part on the decision names a challenged necessary condition first, then the agreed actions, the open structure and the questions without an answer, by whom they are asked of. Last come the values the record holds under a label, each label with its values in the order of their dates: the material of a financial table, which also shows what a table still lacks. `show <deal> memo financials` prints one part.
- **The guide gives a concept note a shape.** A CIP always asks whether to spend the work of due diligence, and on which terms: a term that is missing is a term to explore. A draft starts with a summary of at most a page: what the reader is asked to decide, the case in a few sentences with both ways out, the points the decision turns on with what is known for and against each, and the view. The parts of the memo are the outline, and say nothing twice. The business is shown with the loan added, in one table, before and with it. A figure that was worked out carries its assumption, a reference point is a number cited to its check, and the borrower's own ratio stands beside the team's. Only the risks that matter are named, in words the reader knows: the IDs of checks and claims, the word pillar and the tool's labels stay out. The work that is left is grouped by who can do it, each group with what it would settle. The team proposes the environmental and social category for the specialist to confirm. This replaces the rule that a claim's standing is given "in the tool's words": the verdict stays the tool's, the words are the reader's.
- **`check` reads a draft for its reader.** It reports a check or a claim that a draft names by its ID outside a citation in square brackets.
- **A favourable answer is held against the note of its check.** `add` prints the note of each test or mitigant that a set newly answers in favour. The audit found nine answers that did not follow the method in their note, all favourable or neutral, and none of the answers that went against a claim wrong.
- **A quotation is on the page its fact names.** `add` and `check` report a quotation that the text of the source has on another page than the `place` says. On the trial folder it found one such slip among about 370 facts. A quotation that runs over the mark of a page is no longer reported as missing. `show <deal> text <source> printed 12` prints the page that is printed as 12, and the lines of a search give both numbers where they differ: three sessions of the trial lost time on the difference.
- **`show <deal> text all <words>`** searches the text of every source. The guide asks for it before a fact says that the folder does not hold something, and before a draft, for the words a lender needs wherever they stand: covenant, consent, guarantee, pledge, default. In the trial a fact said that the borrower's own accounts were not in the folder, when one document held them, and a page on what the banks must consent to was never read.
- **The inferences are read again before a draft goes out.** The sample of ten facts to compare with their pages holds no inference, and most of the faulty facts that the audit found were inferences. The guide now asks for each inference that a draft cites to be read against the facts it names.
- **`check` and the standard's own figures.** A page that a text refers to, as in "p. 272", is no longer read as a figure, and the page in a fact's `place` no longer backs one. The reference point of a test passes where the paragraph names its check: in a draft, as a citation in square brackets. A mark on what matters that names a replaced fact is reported, and a note on a check that is no longer open is not.
- **`"add"` adds to a list** that a record already holds, such as the map of a source or the answers of a fact, without sending the list again. A set that sends a list whole and adds to it at once is refused.
- **A lender linked to a member of a group** answers the group's call for a lender link. `status` prints one line where several parties or links stand the same under a claim, as it does for checks. `upgrade` names the fields of each check that changed, where no more than 40 changed, says where a check moved from, and names the changed checks that the deal has answered.
- **Three new checks.** `OBS_LIQ_010`, a signal: could the party have to pay back a customs duty or a tax it was exempted from, or a grant or an incentive, if it misses a condition, for an amount that matters? Its test, `OBS_LIQ_011`, runs the cash forecast again with those amounts paid in the weakest month. `OBS_FEAS_009`, a test asked where the business is expanding: has the company that will run the project, or a partner bound by contract, made each product it adds before? The trial found a duty saved that was larger than a year's profit, repayable if exports fell short, and an expansion whose largest line was a product the company had never made. Neither had a place in the list. The list has 643 checks in 72 claims: 147 questions, 89 signals, 348 tests and 59 mitigants.
- **`OBS_LIQ_010` has no `when` of its own**, against the rule that a new check has one. It was first built to open on a tax regime or a government measure that goes against its assumption. A reviewer showed that a party which meets its conditions today answers no to both, which switched the signal off in the very case the trial found. No answer in the list shows that a benefit was granted on a condition. The check is asked of every party that the liquidity claim is made about, so each deal has one more check to answer: the Cedar Foods example has 239 open, from 238. By the count that the tests hold, 199 checks are without a condition, as before, because the claim itself has one.
- **Fourteen notes say more.** How to answer where the accounts do not split capital spending (`OBS_DS_001`), where no schedule of repayments exists (`OBS_DS_002`), where the borrower reports a cover of its own (`OBS_DS_003`) and where debt fell for good during the year (`OBS_DS_005`). That a processor of farm produce is in agribusiness (`OBS_SECTOR_002`), where the claim on the environment now also matters more. That many small suppliers call for no single supplier (`OBS_INPUT_001`). That accounts which report no customer of a tenth are evidence for their year (`OBS_BUYER_CONC_001`). And `OBS_OPS_007`, `OBS_WC_001`, `OBS_MGMT_002`, `OBS_BO_006`, `OBS_IC_005`, `OBS_ES_004`, `OBS_DEBT_009`. No question changed.
- **The guide, in small things**: an assumption behind a worked figure is a fact of its own, so that `check` names what rests on it when it changes; the cost of a project and each source of its funding are facts about it; a study that a party paid for is that party's word where it speaks in its favour; a small subsidiary stays a fact about the group; many small suppliers get no link; if a milder case than the one a test names already fails, the test is decided; an estimate gives the cautious end as the answer and the range in the statement; a check is read in full before it is answered.

**Reviewed.** Three reviewers, one for the tool, one for the guide and one for the list with its documents, tried to show the change wrong, each with a case. They found about thirty points: two crashes of the memo view on a claim that a deal added itself, a reference point that could back a wrong figure, the condition on `OBS_LIQ_010`, four notes that said more than their question, three claims in the wrong part of the memo, and seven untrue numbers in these documents. All are put right, or listed below.

**What it costs.** The tool is at 2,746 lines, from 2,587. Its working limit goes from 2,600 to 2,750: the memo view takes about 75 lines, and the other changes the rest. The guide is at 14,373 words, from 13,352, and its budget goes from 13,500 to 14,400: 517 of the new words are in the page on drafting. `SKILL.md` is at 2,498 of 2,500. Both limits are for the owner to confirm.

**Left for the owner.** Whether the list should say again who settles a check, since the trial's assistant wrote twenty notes by hand for checks that only the lender can settle. Whether every challenged necessary condition should read as stopping the deal. Whether `OBS_LIQ_010` may stand without a `when`. Whether a part of a memo should carry an instruction in `holds`: the decision part asks for the work that is left by who can do it, and the tool can list only the open questions by whom they are asked of. The points on the pages of [Liquidity](development/assessment-topics/CAS_LIQUIDITY_001.md) and [Feasibility](development/assessment-topics/CAS_FEASIBILITY_001.md) under "To confirm".

**A deal that runs on 5.0.0.** `upgrade` lists three new checks and the changed ones with the fields that changed: notes, and nothing that changes what an answer means. It names the changed checks that the deal has answered, to read again. Every answer stands. `show <deal> memo` works once the folder is upgraded.

## Standard 5.0.0 and tool 0.12.0: the list rebuilt from the wiki

The owner asked on 1 December 2026 that the list be rebuilt from the development wiki, so that it follows the methodology paper, version 76: old checks updated, and new checks and new claims created. One AI assistant rebuilt each claim from its page, and a second one read it again and put right what it found, by the rules now in `README.md`, "Writing a claim and its checks". Three more then reviewed the whole. The list goes from 551 checks in 70 claims to 640 in 72. No check is removed, and no ID and no kind of answer changes. [What the rebuild changed](development/research/rebuild-5-0-0.md) lists every change with its reason. Nobody who does credit work has read it yet: the page of each claim lists under "To confirm" what such a reader should look at first.

- **Every claim has a type and a basis.** `type` is `necessary`, `robustness` or `outcome`, and `basis` is `observed` or `modelled` (paper, section 5 and Annex A.1). 40 claims are necessary conditions, 31 are robustness claims and one is an outcome target. 55 rest on what is observed and 17 on a model. A necessary condition is a state of fact or law that observation settles. A claim about the future, under a shock or a forecast, is a robustness claim. `show` prints both fields, and the guide tells the AI assistant to name a challenged necessary condition first.
- **88 risk signals, under a stricter rule.** A check is a signal only where three things hold: the claim can still be true on the wrong answer; a test of the same claim opens on the signal and settles that very exposure; and a lender can answer that test. 84 tests became signals, and 3 signals are new. The pages had read 226 tests as signals. Most of those stay tests of their claim: an exposure that nobody can test further is, for the lender, a finding against the claim. The build now refuses a signal whose test does not open on it. Such a test may have been answered before the signal showed anything, and would then hide it.
- **Every test of a claim says what not knowing means**, in `if_unknown`: all 346 of them. 280 checks kept their question and their job and gained a clearer note or reason.
- **89 new checks.** 55 tests, most of them the test that a signal calls for, such as debt service after the loss of a customer or after a rise in the price of an input; 28 questions, most of them the margin beside a test; 3 signals and 3 mitigants. All but one are asked only when an answer or a signal calls for them. 199 checks carry no condition, against 205 before.
- **11 mitigants are now tests of their claim**, where the claim itself names what they ask: whether a tax claim is paid or provided for, whether the people who used the land were compensated, whether the lender can enforce against a builder that the sponsor controls.
- **A claim on credit given to customers and suppliers**, `CAS_CLIENT_FINANCE_001`: the party could still pay its debts if its loans and advances came back as badly as in its worst recent year, and the one owing most paid nothing (paper, section 3). It is asked where the business finances its customers or suppliers, of every agribusiness and of every buyer of farm produce. `OBS_WC_009`, on advances that have not come back, moves into it with its ID. It was asked of every company and project before.
- **A claim on development outcomes**, `CAS_OUTCOME_TARGET_001`, the first of the type outcome: each outcome agreed for the loan reaches its target by its date, measured on the same basis as its baseline (paper, Example D). Like `CAS_IMPACT_001`, it applies where the lender's mandate asks for impact (`OBS_ESG_MANDATE_001` is `dfi_impact`). An institution whose mandate always asks for it can make both apply to every deal in its own layer.
- **One question finds what the business also does.** `OBS_ACTIVITY_001` asks whether the business, besides what it is described as, finances its customers or suppliers, sells power, or buys farm produce, at a scale that matters for repayment. An answer opens the claim on credit given, the three claims on power, the claim on agribusiness and the checks on tracing supply, whatever the kind of credit. It is the one new check asked of every deal. An option left out means that what was read does not show it.
- **Limits on paying cash up are a risk signal.** `OBS_GROUP_006` asks whether anything limits the company from paying cash to its owner. Almost every company has such a limit, so a yes had challenged the claim on nearly every deal that relies on cash coming up. It now calls for `OBS_GROUP_013`, new, which asks whether what the limits leave covers the company's own debt and the owner's need in the company's weakest year.
- **Checks that moved**, each with its ID and its answers: `OBS_WC_009`, `OBS_EREG_005` to `CAS_ENERGY_GENERATION_001`, and `OBS_DEBT_010` to `CAS_LIQUIDITY_001`. `OBS_SOC_010` is new, a test of whether the workplaces meet the safety rules today (paper, Example B).
- **Built and taken back.** A split of `CAS_GROUP_LINK_001` into support coming down and cash coming up was built, and withdrawn after the final review: for a lender to the company, a shortfall then read as the failure of a claim that lender does not rely on. The other claims reported as joining two are listed on the page of changes.
- **The example.** Cedar Foods answers `OBS_ACTIVITY_001` with `farm_produce`, from the CFO's call.
- **The tool.** A claim under several risk signals prints one line. A test that a signal names, and that is put off to a later stage, still counts as asked, so the signal stays a signal. Two facts that give the same options of a multiple-choice check in another order no longer contest each other. The build refuses a type without a basis, a claim with a type and no test of the claim, and a signal whose test does not open on it. `upgrade` says in how many of the changed checks what is asked, of whom, when, or what an answer means has changed, and to which of those the deal holds an answer. The tool is at 2,587 lines.
- **The methodology paper is in the wiki**, word for word: `development/methodology.md`.

**A deal that runs on 4.5.0.** `upgrade` lists 89 new checks and 408 changed ones. In 156 of those, what is asked, of whom, when, or what an answer means has changed, and it names the ones the deal has answered. Every answer stands. Where a test became a signal, a claim that it alone challenged is now not tested, or stands so far, under a risk signal, until the test it names is answered. Where a mitigant became a test, an answer against it now challenges the claim. `OBS_COMPSUPPORT_003` and `OBS_CHG_004` kept their IDs while what counts against them changed: read an earlier answer to either again. The checks of `CAS_IMPACT_001` wait for the answer on the lender's mandate, and the checks on power for `OBS_ACTIVITY_001`. A deal that answered `OBS_WC_009` should record under `OBS_ACTIVITY_001` that the business finances its suppliers, so that the answer stays asked. On the Cedar Foods example no check that was answered changed, and every claim stands where it stood: 238 checks are open, against 242 before, and `status` prints 1,456 words. The three private trials were not replayed on this version.

## Tool 0.11.0 and standard 4.5.0: closer to the methodology paper

Small steps from the methodology paper, version 76, each tried on the Cedar Foods example. No check is added or dropped: 551 checks in 70 claims, as before.

- **No check waits merely for another check.** `OBS_WAYOUT_006` no longer carries `after`, which was the only use of it in the list. The check is open from the start, and its note still says to name the most likely reason first. A check with a condition shows as waiting until the condition is known. That was never a block: an answer recorded to a waiting check counts, and a test now holds that. `after` still works in a layer of an institution or of a deal.
- **A condition goes by the latest answer.** Where facts of different dates answer a check, the latest answers it. A condition on that check now goes by the latest too. Before, an earlier answer could keep a check open that the latest answer had made not relevant. A fact without a date of its own counts as of the date of its source. Before, any dated fact took its place, however old.
- **A risk signal is kept apart from a test result.** A test can be marked as a signal: it names in `tested_by` the tests of its claim that settle what it shows. An answer against its assumption shows an exposure, and no longer marks the claim challenged. `status`, the page of the opportunity and the page of the subject print a line "Risk signal" with the test to answer, and the page of checks marks the answer "a risk signal". Once one of the tests it names is answered on more than someone's own word, the signal is settled: it counts as answered, and the claim goes by its tests. Where none of the tests it names is asked of that subject, because it is switched off or not relevant there, the answer goes against the claim, as that of any test does. The checks that open on a signal still open. One check is marked, `OBS_FX_008`, with `OBS_FX_009` as the test that settles it: debt in a currency the party does not earn calls for the test of a fall of that currency, and does not by itself show a shortfall. On the Cedar Foods example the claim on currency is no longer challenged. It is not tested, under a risk signal. The build refuses a signal that names no test of its own indicator.
- **A contradicted source reopens what else rests on it.** When a fact gives way to a fact from another source that answers a check differently, each claim with a test that rests on the first source is to look at again, and the line names the facts to read. Differently means, for a test, that one answer goes against its assumption and the other does not, and for a yes/no or a choice that the values differ. Sending their answers again clears it. A figure that another source only makes more precise, with the same answers, contradicts nothing: on the Cedar Foods example the teaser's revenue of about KES 4.1bn against the audited KES 4,060m changes nothing.
- **Two subjects with the same name are told apart.** Where two subjects share a name, also once one of them has ended, the tool prints each with its ID, as in "Cedar Foods Ltd (P-001)". A shared name does not make a shared identity.
- **The guide: a remedy is not a new answer to the test.** Where a test went against the claim and the company says it has put the matter right, the AI assistant answers the mitigant, and answers the test again only on evidence, with its date. The latest answer takes the place of the finding, so the company's word must not become that answer.
- **What goes against a claim comes first** in the list of claims that need attention: challenged, then contested, then under a risk signal, then to look at again. Before, they came in the order of the list, and on a large deal a challenged claim could fall below the fifteen lines that `status` prints.

**A deal that runs on 4.4.0.** `upgrade` lists `OBS_WAYOUT_006` and `OBS_FX_008` as changed. Every answer stands, and every check stays in the state it was in, but for `OBS_WAYOUT_006`. A claim that was challenged only by `OBS_FX_008` is now not tested, or stands so far, under a risk signal.

## The repository in two parts

The repository now shows two parts. `bankability/` holds Bankability: the ontology, the Bankability DDQ and its indexes. `aissociate/`, `skill/aissociate/` and `examples/` hold AIssociate, one implementation of it. Files moved and nothing else changed: the tool stays at 0.10.0 and the standard at 4.4.0, and `python3 bankability/build.py` builds `aissociate/standard.json` byte for byte as before. A deal folder is not touched.

- **`standard/` is `bankability/`.** The kinds of subject, of link and of source are in `ontology/`. The indicators, the stages and the pillars are in `ddq/`. The data room is in `indexes/`, as the first index.
- **Limits, held in the tests.** The common list holds at most 1,200 checks in 100 claims, and at most 220 checks without a condition. `status` on the Cedar Foods example prints at most 1,600 words, `SKILL.md` holds at most 2,500 and the whole guide 13,500. The last four numbers are proposed, and not yet confirmed.
- **A wiki of the development**, in `bankability/development/`: a page for each of the 70 claims and for 41 concepts, the decisions with what was rejected, and the feedback on the methodology paper. The build keeps it in step with the list. It is not part of the plugin.
- **`AGENTS.md`** says how to work in the repository: the loop, the rules and the limits.

## Tool 0.10.0: the package renamed

The Python package is now `aissociate`, so the command is `python3 -m aissociate`, and the skill's launcher is `scripts/run.py`. Nothing else changes, and the standard stays at 4.4.0. A deal folder made before works unchanged: nothing in it names the package.

- **The licence is under discussion.** The MIT licence is proposed, and `LICENSE` says so.

## Tool 0.9.0 and standard 4.4.0: AIssociate

Most of what follows came out of a worked example on a third real company, from its public documents only, and out of the owner's reading of its wiki. The tool and its guide are now AIssociate, the AIssociate plugin. The list of checks is the Bankability DDQ, which the files call the standard, now at 4.4.0: no check is added, dropped or asked differently, and none says any longer what settles it. The skill is in `skill/aissociate` and packs to `dist/aissociate.zip`. The Python package stays `bankability2` and the launcher `scripts/bk2.py`, so a deal folder made by 0.8.0 works unchanged.

- **No `settled_by`.** Version 4.3.0 gave each check what settles it: the company, a screening, the terms, the lender, an expert or public sources. Who or what settles a check depends on the deal, so the analyst and the assistant say it for each deal, where it helps, in the note on an open check. `status` and the page of checks no longer count or filter the open checks by it. The page gives the open checks by stage in its first lines, and its names for a screening are every party and person the record names. `upgrade` takes a deal on 4.3.x to 4.4.0 and lists no check as changed: every answer stands. A check that a deal's or an institution's own layer added with `settled_by` keeps that field, which nothing reads any more; `adjust` with `{"do": "change", "target": "<the check>", "set": {"settled_by": null}, "reason": "No longer read."}` takes it out.
- **A rounded figure passes.** `check` lets a figure pass when a cited record holds the same figure, or one that rounds to it at the precision the page writes, with a scale word such as bn on either side: KES 4.1bn against KES 4,060m. A figure cut short does not: KES 4.0bn is reported. Where the page and the record both give a scale word and the two differ, the figure is reported unless the amounts are equal: KES 4,060bn against KES 4,060m is reported, and so is 50bn against 50 million, while KES 4.06bn against KES 4,060m passes. A whole number below 10 is now checked where a scale word follows it. The short k and m count as scale words only when they are written against the number, as in 4,060m or 50k.
- **A question can carry a note**: why it was reworded or narrowed. It shows with the question: on the page of its subject, in `show <ID>` and in the view.
- **An open check can carry a note on what is missing**, for one subject, with `adjust` and `"do": "note"`. It answers nothing, shows beside the open check on the page of checks, in `status` where the check is listed (every one with `--all`) and in `show <check>`, and goes once the check is answered.
- **Own word on the page of checks.** A favourable answer to a test that rests only on what a party says of itself, or only on evidence the check lists as `stated`, is marked `own word` there and in `show <check>`.
- **What the wiki has not taken in.** `show <deal> uncited` lists the current facts that no page cites, by source, and `status` says how many there are. A fact that only a draft cites is listed: it has not been taken into the wiki. `pages` prints how many words each page holds.
- **No drafts in the view.** A draft is written when the analyst asks for one, from the wiki and the record. It is the analyst's document in `Internal/outputs`, not part of the wiki, so the browser view no longer lists the drafts or carries their text. `check` still reads them, and a link from a page to a draft opens the file.
- **A timeline in the wiki.** `pages` writes `Internal/wiki/timeline.md` from the log of the record: what was recorded, when and by whom, the newest first. Where a page of that name is there that the tool did not write, as a folder made by 0.8.0 may hold, `pages` leaves it alone, writes no timeline and says to rename the page.
- **The guide:** what a group says does not answer a check asked of one of its companies unless it gives something of that company's own. An answer that took work is kept on a page. Every few sources, and before a draft, the assistant reads the changed pages for meaning. An earlier text of a page is in the version history of the folder's storage.

## Version 4: a new framework

Version 4 rebuilds the checks on the framework in [FRAMEWORK.md](FRAMEWORK.md). The data room and the stages are unchanged from version 3. Version 4.0.1 is version 4.0.0 after two reviews. Version 4.1.0 is version 4.0.1 after its first trial on a real company, version 4.1.1 is 4.1.0 after a second pass of that trial, version 4.2.0 follows an assessment of which open checks of that deal are material, version 4.2.1 is 4.2.0 after a review, version 4.2.2 adds notes from the third round of the trial, version 4.3.0 says what settles each check, version 4.3.1 adds what a trial on a second company showed, and version 4.4.0, at the top of this file with tool 0.9.0, takes what settles a check out again. The seven before 4.4.0 come first here, the latest on top. The sections after them describe version 4 as it stood at 4.0.1.

### Version 4.3.1: what a second company showed

Assistants with only the skill built the record of a second company, listed on a stock exchange, from what it had published. Their reports named a few places where the standard left a choice open. No check is added, dropped or asked differently.

- **What a listed company publishes has a kind.** A page of its website, a news release and a broker's research report are public sources, and the description of `public_source` now says so. A sustainability report is filed as an annual report, the company's own report on its governance as board composition, and a notice filed with a stock exchange as a regulatory document. An assistant had filed website pages as company records, which many checks count as supporting evidence: `company_record` now says that it is for what the company keeps, not for what it publishes about itself.
- **Three years of revenue give two changes.** The note of `OBS_REV_004` says how the average is taken.
- **Lines that come up for renewal in the same year are taken together.** The note of `OBS_LENDER_004` says so: one by one each could be repaid from a year's cash flow, together they could not.
- **Where the party is a group**, its consolidated accounts are "party alone" for `OBS_ACC_004`.

**A deal that runs on 4.3.0.** `upgrade` lists three checks as changed, each by its note. A source that was filed under a kind that fits less well can be changed in place: send its `id` with the new `kind`. It keeps its ID and its place in the folder.

### Version 4.3.0: what settles each check

After the third round an assistant divided the open checks of the trial deal by hand into a few pieces of work: one request to the company, one screening of names, the terms of the loan, the lender's own answers, and a little public search. The standard now carries that division, so that the tool can print it.

- **`settled_by` on every check.** It names the main route to an answer: `company` (its documents or its answers), `screening` (a search on a name), `terms` (the terms of this financing once they are on paper), `lender` (the lender itself), `expert` (counsel, an engineer, a valuer, a consultant) or `public` (registries, statistics, regulations, the press). Three readers tagged the 551 checks and a fourth read every tag: 360 company, 70 terms, 53 expert, 30 lender, 22 public, 16 screening.
- **`ask_whom` is gone.** `settled_by: lender` (gone since 4.4.0) says the same.
- **"Analyst" for "officer".** The kind of source `officer_note` is now `analyst_note`.
- **The first pillar is called "The opportunity".** It is an opportunity until terms are on paper.
- **A part of an asset is examined with the whole.** An asset that is `part_of` another asset is asked no checks. A line or a machine inside a plant can then be recorded as what it is.

No check is added or dropped: 551 checks as before.

**Open, for a practitioner to confirm.** One value is the main route, and some checks have two: the party is asked and a register is searched, or the company is asked first and the terms settle it. The second route is not recorded. The tests that count the proposed loan and do not wait for its terms are tagged `company`, and have to be answered again once the terms are known.

**A deal that runs on 4.2.2.** `upgrade` lists as changed only the checks whose question, answer, conditions or note changed: what settles a check and the evidence it lists do not change what an answer means. It takes the record to the new names: a source of kind `officer_note` becomes `analyst_note`, and `officer` becomes `analyst` where a fact says who said it and where a decision says who took it or who owns it. The standard carries the list of such names under `renamed`. With tool 0.6.0 it also moves the pages of the wiki to the new shelves, repoints the links between them and writes the contents page, the page of checks and the browser view again. The words in the pages themselves stay as they were written.

### Version 4.2.2: notes from the third round of the trial

In the third round an assistant was asked where the decisions of a subsidiary are taken, and another acted on a credit colleague's review of the open checks. The documents showed a company with no board of its own, whose large decisions were resolved by the board of its parent. The standard already examines such a company at the parent: `OBS_BOARD_001` is answered no, `OBS_BOARD_006` asks who oversees in the board's place, and the parent is asked the board checks as a company of the group. The changes say this plainly and settle two readings on which a colleague and an assistant differed.

- **A company led by one office-holder has no board.** The note of `OBS_BOARD_001` says so, also where the owner's board takes its large decisions.
- **The board of the parent in the board's place.** The note of `OBS_BOARD_006` asks the fact to say so, and to count how many members of that board manage the party: if all of them do, the body does not count. The parent's board is tested where the parent is asked these checks, which is when it is recorded as a member of the group the loan relies on.
- **Independent of the significant shareholders.** `OBS_BOARD_003` said "not a shareholder nor a shareholder's relative". Read to the letter, that ruled out a director whose relative had a very small holding, while the claim speaks of the main shareholder. The question, its assumption and its wording for the company now say "significant shareholder". The note gives a guide for what is significant, and says that a director named by a financial investor that does not control the company counts.
- **Which earnings make an asset matter.** `OBS_ASSET_007` asks whether an asset carries about a tenth of the earnings that repay the loan. One reader took the plant's own contribution and another its owner's profit after interest, and they got opposite answers. The note says the first is meant, set against the same line of the whole business.

No check is added or dropped: 551 checks as before.

**Open, for a practitioner to confirm.** Whether a body that oversees a subsidiary should count when most, and not all, of its members are that subsidiary's own managers: today the fact says so and nothing tests it. And whether `OBS_BOARD_007`, which asks if the board ever turned a proposal down, should be a test of the claim and not a question: a company overseen by its parent's board is asked one test of its own.

**A deal that runs on 4.2.1.** `upgrade` lists the four checks as changed. Read the answer to `OBS_BOARD_003` again where a director's small holding decided it, and the answer to `OBS_ASSET_007` where the owner's profit after interest was the measure. Version 0.5.2 of the tool comes with this version of the standard, and two things read differently with it. A claim stands only when every test is answered on evidence the check lists as supporting or best, with nothing thin, old or on someone's own word, so a claim that stood may now stand so far. And a decision without an owner or a date speaks only of the subject it names in `about`: on an open check it takes the check off for that subject.

### Version 4.2.1: after a review of 4.2.0

A reviewer read 4.2.0 before it was released and found gates that could hide a check when it matters.

- **"No terms yet" made 24 checks fall away.** `OBS_TS_001` asked whether a term sheet was agreed. At screening the honest answer is no. The checks on terms, covenants and conditions then left the list, and nothing brought them back. `OBS_TS_011` takes its place. It asks how far the terms have got on paper, and its answers are proposed, agreed and signed. It has no answer for "none yet". While it is open the 24 checks wait, and `status` lists the question as the thing to do. It is due by the concept stage. `OBS_TS_001` was due at screening.
- **The funding test fell away where the use of the money was vague.** `OBS_USE_003` waited for a yes on `OBS_USE_001`, which is a test and not an opening question. A loan with no list of uses then lost the test of whether the plan is funded. `OBS_USE_003` is asked without a condition again.
- **"None" could be read as "none yet".** The note of `OBS_SECPKG_001` now says to choose "none" only where the loan is to be unsecured, and to leave the question open while the security is not settled. The note of `OBS_ASSET_007` says to answer again when the security is settled.

One check is dropped and one is new: 551 checks as before, of which 119 questions, 365 tests and 67 mitigants.

**Open, for a practitioner to confirm.** Since 4.2.0 the three checks on traceability are asked of an agribusiness, or where `OBS_ES_003` flags the place or the source of the raw materials. A manufacturer that buys a farm or forest commodity from a setting that no list flags is not asked them.

**A deal that runs on 4.2.0.** After `upgrade`, an answer to `OBS_TS_001` no longer counts. Leave `OBS_TS_011` open until terms are on paper. Where `OBS_SECPKG_001` was answered "none" because the security was not yet discussed, withdraw that answer.

### Version 4.2.0: a check waits for the answer that opens it

**The assessment.** After the second pass the trial deal had 580 checks open or waiting. Three assessors, each working as a credit analyst on a third of the pillars, judged every one of them: would it change a credit decision on this deal, and what would settle it?

| Judgement | Checks |
|---|---|
| Material, and the record already decides it | 67 |
| Material, needs the company | 96 |
| Material, needs a third party: a screening, a registry, counsel, a consultant | 64 |
| Material, needs the terms of the loan | 55 |
| Conditional: a real question only if an earlier answer turns out a certain way | 180 |
| Not material for this deal | 118 |

So about half were material. A third were conditional, most of them mitigants that are asked only if a test goes against its claim. A fifth would not have changed a decision on this deal. The 67 that the record already decided were facts recorded without the check they answer.

**What was not material, and what changed.**

- **Checks on terms were open before there were terms.** The tests of the term sheet, the covenants and the conditions, 24 checks, are now asked once a term sheet is agreed (`OBS_TS_001`). The checks on security in law, the assignment of payments and the forced-sale value are asked once something is offered as security (`OBS_SECPKG_001`).
- **A clause of the lender's own agreement was asked once for each other lender.** `OBS_LENDER_007` is dropped. `OBS_COV_011` asks the same once, of the facility.
- **Every plant was examined as if repayment hung on it.** `OBS_ASSET_007` is new: does repayment depend on this asset, or is it security? The five tests on its condition, its upkeep and its remaining life are asked when the answer is yes. A contract and a customer already had a question of this kind.
- **Three checks did not wait for their own opening question.** `OBS_OFFTAKER_004` now waits for `OBS_OFFTAKER_001`, `OBS_CONT_005` for `OBS_CONT_001`, and `OBS_OWN_007` for `OBS_OWN_006`.
- **Forest and traceability were asked of a recycler.** `OBS_SUPPLYCHAIN_001`, `OBS_SUPPLYCHAIN_002` and `OBS_SUPPLYCHAIN_003` are asked of an agribusiness, or where `OBS_ES_003` has flagged the place or the source of the raw materials.
- **Sources and uses were asked before a use was set out.** `OBS_USE_003` waits for `OBS_USE_001`. Version 4.2.1 takes this back.
- **A company that runs its own plant was asked for its operator's contract.** The descriptions of `operates` and `builds` now say that they are for a party that works for the owner under a contract.

One check is dropped and two are new: 551 checks, of which 119 questions, 365 tests and 67 mitigants.

**Left as it was, on purpose.** `OBS_GROUP_010` is still asked of every owner tie, also where the lender relies on it in neither direction: an owner that needs the company's cash takes it whatever the lender relies on. The checks on other lenders are still asked of each lender link: the fix there is to give a link only to a lender that matters.

**A deal that runs on 4.1.1.** The tool's `upgrade` command puts 4.2.0 into the deal folder. Then:

- Answer `OBS_ASSET_007` for each asset. Until then the tests on the asset wait.
- An answer to `OBS_LENDER_007` no longer counts. Answer `OBS_COV_011` once there are terms.
- Checks on terms, covenants and conditions are asked once `OBS_TS_001` is answered yes, and checks on security once `OBS_SECPKG_001` names a kind of security. Version 4.2.1 changes the first of the two.

### Version 4.1.1: after the second pass of the trial

**The second pass.** The deal folder of the first trial was upgraded to 4.1.0 and worked on again by assistants that had only the skill and the tool. They brought the record in line with the new standard, took in nine more documents and a new purpose for the loan, reworked the wiki and drafted the proposal again. A reviewer compared the two passes and read sampled facts against the original documents.

**What held.** Open checks fell from 630 to 357. Eight claims were challenged, against fourteen, and the reviewer judged each of the eight justified. The three overstated challenges of the first pass were gone. 43 of 44 sampled facts matched their documents, and 12 of 12 figures stood in the originals at the place the fact gives.

**What did not, and what changed.**

- **An owner link brought checks wherever it pointed.** A company that owns its plant was asked the nine tests of "Owner and group". `owns` now carries `counts_for: [party, group]`: it gives its role, and is asked its checks, only where it points at a party or a group. Who owns a plant or a project is still recorded with `owns`. `sponsors` is unchanged, and its description now says that it is for whoever stands behind the borrower or the project the loan pays for.
- **A financed project was asked what is asked of a whole business.** Of its 29 open checks most repeated, in the same words, what the group was asked. Thirteen checks are now asked only of the borrower and the repayment source: `OBS_ENV_004`, `OBS_ENV_006` and `OBS_ENV_007`, `OBS_SUPPLYCHAIN_001` to `OBS_SUPPLYCHAIN_005`, and `OBS_SOC_001`, `OBS_SOC_003`, `OBS_SOC_004`, `OBS_SOC_005` and `OBS_SOC_006`. The project keeps what is its own: its impact assessment and permits, contamination and climate exposure of its site, its land, its neighbours and its guards. The notes of five of the thirteen now say to count what the loan pays for: the workers who build it, its expected emissions and the suppliers of its equipment.
- **The parent fell out of view when its subsidiary became the borrower.** People and governance was asked of a company only while it held a role of its own, so the listed parent of the group was no longer asked about its board, its controls or its shareholders, and a pledge over its shares counted against no claim. The tool now asks each member of a group what is asked of a legal entity, in the group's place. For an owner that is not itself asked, the notes of `OBS_OWN_008` and `OBS_OWN_009` now say to look up the chain of owners: a pledge over the owner's shares is recorded with its level, and counts under `OBS_OWN_009` when its enforcement would change who controls the party. The note of `OBS_OWN_008` also gives a sense of size: a pledge counts when it could move control or a blocking stake.
- **What an owner owes on its own account** was asked only where the lender relies on cash coming up from the company. `OBS_GROUP_011` is now asked whenever the lender relies on the tie in either direction: an owner's own debt comes before any support it can give.
- **"Stands" was said too early.** A claim stood as soon as one test was answered in its favour, with others still open. The tool now says "stands so far" until every test of the claim is answered. A question on which two facts disagree now makes its claim contested, as a test does. [FRAMEWORK.md](FRAMEWORK.md) has the five places a claim can stand in.

No check was added or dropped and no ID changed.

**A deal that runs on 4.1.0.** The tool's `upgrade` command puts 4.1.1 into the deal folder. Then look at these:

- An `owns` link that points at an asset or a project gives no role any more. Nothing needs to be done.
- An answer that was recorded for a financed project to one of the thirteen checks no longer counts there. The tool lists it.
- A claim that stood with tests still open now stands so far.
- A member of a group that holds no role of its own is asked the checks on people and governance. Answers recorded for it count again.

### Version 4.1.0: after the first trial on a real company

**The trial.** Version 4.0.1 was tried on a real, listed company, from its public documents only. Assistants that had nothing but the skill and the tool built the record and the wiki from eight documents, took in two later ones and drafted a financial proposal. A reviewer then checked a sample of the recorded facts against the documents and read every page. The company is not named here, and its deal folder is not part of this repository.

**What held.** 85 of the 88 sampled facts matched their documents. Each assistant picked the deal up from the record where the last one had stopped. The claims pointed at the real issues: the reviewer judged ten of the fourteen challenged claims justified, among them how the loan would be repaid.

**What did not.**

- **Roles arose from any link.** An owner who had guaranteed existing bank loans in person became a guarantor of the deal. An existing bond, recorded as a facility, was asked the 26 checks of a new loan.
- **The business was examined twice.** Of 630 open checks, 129 were asked of the borrower and again of the group it belongs to.
- **A person was asked what is asked of a company**, such as whether it is incorporated and whether its accounts are audited.
- **A project the loan would not pay for** brought 30 checks of its own.
- **Tests without a sense of size challenged trifles.** Currency risk went against its claim on one very small foreign loan, tax on a small incentive, and existing debt on a guarantee for a company inside the borrower's own group. Three of the fourteen challenges were overstated for this reason.
- **A test that was already decided stayed open.** Debt was far above the reference point before any new loan, and the test on leverage waited because it asks about debt "after this loan".
- **`OBS_RP_006` had no answer** for the main related-party fact of the deal: security and guarantees that the owners give for the company's debt.
- **Two notes disagreed** on a business that trades more than it makes. The sector went by revenue and the place in the value chain by profit.
- **Kinds of source were missing** for an annual report, a prospectus and a press article. An annual report that was not itself audited was filed as audited, and its facts counted as the best evidence.
- **Rigour without depth.** The pages were long and followed the checks. Nothing in the standard asked what the business is and what is particular about it.

**What changed.**

- **The loan under review.** A link type may carry `counts_for`. `borrows`, `guarantees`, `supports` and `secures` give their role, and are asked their checks, only when they point at a facility, and `completion_support` when it points at a facility or a project. A facility is a loan under review. Debt that already exists is a `lends_to` link with its terms, its security and its guarantors as facts about the link.
- **The perimeter.** Each pillar of the party layer carries `asked_of`. Environment, business, cash flow and debt, liquidity and financial risks, and environmental, social and impact are asked of the perimeter: a member of a group that is asked the same check is not asked. People and governance is asked of each legal entity, and never of a group. In the pillar Links, related parties and a guarantor's capacity follow the perimeter too: dealings between the companies inside it are examined with the tie between them.
- **A person** is a new kind of subject, with IDs that start with `N`. It is asked six indicators only: sanctions, political exposure, integrity record, source of funds, litigation and the guarantor's capacity. A party is now a company or a public body.
- **Checks follow the financing.** `finances` is a new kind of link, from the facility to the project or asset it pays for. The five indicators on a project (`CAS_FEASIBILITY_001` and the four on power) and the project part of the three on environment, social matters and land are asked of the financed project. `OBS_REQUEST_003` is new: does the money pay for a project or an asset that can be named.
- **Size.** `OBS_FX_008`, `OBS_TAX_008` and `OBS_DEBT_009` now ask about an amount that matters, with "about a tenth" as a guide in the question and a note that says so. `OBS_DEBT_009` no longer counts a guarantee for a member of the group that repayment relies on. The three keep their IDs.
- **Decided before the loan.** Eight tests that speak of this loan now say in their note that an answer which already goes against the assumption on today's debt is recorded at once: `OBS_DS_003`, `OBS_DS_004`, `OBS_DS_005`, `OBS_FX_008`, `OBS_FX_009`, `OBS_RATE_002`, `OBS_MARKET_004` and `OBS_REV_008`.
- **`OBS_RP_006`** has two new options: guarantees and security received, and pay and advances to insiders. Its note says to choose every kind that applies. A guarantee given for a related party no longer calls for a link.
- **One rule for a business that trades more than it makes.** `OBS_SECTOR_002` and `OBS_VALUE_CHAIN_001` both go by where the profit comes from.
- **Questions that ask for description.** How the business earns its money (`OBS_BUSINESS_MODEL_001`), what is particular about it (`OBS_BUSINESS_MODEL_002`), what the project is (`OBS_FEAS_008`), and, where the lender relies on cash from an owned company, what the owner owes on its own account and what cash it received (`OBS_GROUP_011`, `OBS_GROUP_012`). They test nothing. Their answers feed the wiki.
- **Kinds of source.** `annual_report`, `prospectus` and `press_article` are new. `audited_annual_report` is now titled "Audited financial statements". Wherever a check counts audited statements as its best evidence, an annual report and a prospectus count as supporting: 208 checks. Wherever a check lists a public source, a press article counts the same: 48 checks. The one exception is `OBS_SUPPLYCHAIN_004`, where the public source is the register of a certification scheme and counts as best evidence. A press article is supporting there.

No check was dropped and no ID changed. Six checks are new.

**A deal that runs on 4.0.1.** The tool's `upgrade` command puts 4.1.0 into the deal folder. Then look at these:

- An answer of yes to `OBS_FX_008`, `OBS_TAX_008` or `OBS_DEBT_009` that rests on a small amount is now a no.
- `OBS_SECTOR_002` goes by profit. An answer that went by revenue may change.
- A `guarantees`, `supports` or `secures` link that does not point at a facility gives no role any more. Record what it stood for as a fact about the `lends_to` link of that debt.
- Existing debt that was recorded as a facility or a contract is recorded again as a `lends_to` link.
- A natural person that was recorded as a party is recorded again as a person.
- A project is checked only once the facility `finances` it.
- Answers on the business and its money that were recorded for a member of the perimeter's group no longer count there. The tool lists them.

### What changed from version 3

- **Claims.** Every indicator is now one claim: what the lender relies on, in a sentence that can turn out false. There are 70 of them.
- **Three jobs.** A check is a question, a test or a mitigant. A test states its own assumption, and the assumption is always what the lender relies on, so an answer against it is bad news. The old standard tested assumptions nobody holds, such as "Entity is debt-free". Those are now plain questions, and the tests ask what matters: "The party has paid its lenders as agreed".
- **Nine pillars in four layers** replace the eight workstreams: the deal; then each party on its own (environment, business, people and governance, cash flow and debt, liquidity and financial risks, environmental, social and impact); then the links; then the facility. No pillar holds more than a fifth of the checks. In version 3 more than half were financial and commercial, and twelve were environmental and social.
- **Checks follow reliance.** A facility `relies_on` the party or group whose cash flow repays it, whoever signs the loan. That party gets the full view. A guarantor is asked whether it can pay and must pay, and no longer how it runs a factory.
- **Links have their own checks.** A guarantee, a support undertaking, an owner or a group, a key customer, a key supplier, a builder or an operator, another lender and an asset given as security are each examined where they exist.
- **Discovery opens what applies.** The kind of credit (`OBS_SECTOR_001`: corporate, project, financial institution or fund) decides which view of a party applies. The sector (`OBS_SECTOR_002`) switches on the checks for power and for agribusiness. Until discovery has answered, those checks wait.
- **Discovery calls for structure.** 60 answers mean that a party, a link, an asset, a project or a contract must be in the structure. The tool says so until it is there, or until a decision says why it is not needed.
- **Mitigants.** 67 checks are mitigants. Each is asked once a test it answers has gone against the claim. In version 3 two indicators had a mitigant.
- **Stages after due diligence.** 26 checks are due at approval, legal documentation, disbursement or monitoring. In version 3 none was.

### The numbers

| | Version 3.0.1 | Version 4.0.1 | Version 4.1.0 | Version 4.2.0 |
|---|---|---|---|---|
| Indicators | 50 | 70 | 70 | 70 |
| Checks | 267 | 544 | 550 | 551 |
| of which questions, tests, mitigants | | 112, 365, 67 | 118, 365, 67 | 119, 365, 67 |
| Checks due at screening, concept, due diligence, later | 76, 33, 158, 0 | 85, 148, 285, 26 | 88, 151, 285, 26 | 89, 151, 285, 26 |
| Reference points | 16 (11 on a number, 5 on a choice) | 51 (16 on a number, 35 on a choice), each with its reason | 51 | 51 |
| Kinds of source | 79 | 79 | 82 | 82 |
| Kinds of subject, kinds of link | 6, 19 | 6, 20 | 7, 21 | 7, 21 |

The rest of this section compares 4.0.1 with 3.0.1. 216 of the 267 checks keep their ID. Most were reworded. 328 checks are new. 49 of the 50 indicators keep their ID: `CAS_DISCOVERY_ESG_MANDATE_001` is gone and its checks are in `CAS_ES_SCREENING_001`. Titles changed.

### Checks that were dropped

An ID is never used again for another meaning. 51 checks of version 3 are gone.

**Replaced by a sharper check under a new ID**

| Dropped | Why | Now |
|---|---|---|
| `OBS_BORROWER_002` | Asked whether the borrower has employees | `OBS_BORROWER_004`: the borrower carries on the business itself |
| `OBS_SECTOR_CONFIRM_001`, `OBS_SECTOR_CONFIRM_002` | Cross-checked property businesses only | `OBS_SECTOR_CONFIRM_003`, `OBS_SECTOR_CONFIRM_004`: the accounts show the stated business |
| `OBS_INPUT_006` | "Remaining tenor below 5 years" means nothing without the loan | `OBS_SUPPLIER_004`, asked about each key supplier |
| `OBS_CONT_004` | Asked about expiry within twelve months | `OBS_CONT_005`: before the loan is repaid |
| `OBS_ERES_003` | Asked for two numbers in one answer | `OBS_ERES_007`: the P90 yield as a share of the P50 |
| `OBS_LIQ_001` | Yes or no on "cash reserves" | `OBS_LIQ_006`: the amount of free cash |
| `OBS_WC_003` | "Is inventory management documented" cannot fail in a way that matters | `OBS_WC_006`: stock is counted and valued by someone independent |
| `OBS_SECPKG_005` | "Consistent with the risk profile" names nothing to measure against | `OBS_SECPKG_006`: forced-sale value against the most that can be owed |
| `OBS_TS_003` | "Appropriate for the risk profile", likewise | `OBS_TS_007`, `OBS_TS_008`: timing of repayments, reliance on a refinancing |
| `OBS_OFFTAKER_003` | A customer rated single-B passed because its standing "is known" | `OBS_OFFTAKER_009`: a rating of B or below goes against the claim |
| `OBS_KYC_001` | Asked every company for a compliance officer | `OBS_KYC_009`: written rules against bribery, someone who answers for them, a way to report |
| `OBS_DEBT_003` | "Mostly short-term" is sound for seasonal stock | `OBS_DEBT_010`: short-term debt that finances fixed assets or losses |

**Asked in a better place: on the link, the asset, the contract or another indicator**

`OBS_SUPPORT_EVENTS_001` (on each support link). `OBS_KEY_CONTRACTS_001` (`OBS_CONT_002`, `OBS_CONT_005`). `OBS_ECON_002` (`OBS_BUILDOP_001`). `OBS_EGEN_006` (`OBS_FEAS_002`). `OBS_EREG_001` (`OBS_REG_002`). `OBS_SECPKG_002` (`OBS_SUPPORT_TOPOLOGY_001`). `OBS_SECPKG_003` (`OBS_SECASSET_006`, `OBS_SECPKG_007`). `OBS_TS_005` (`OBS_PROJ_006`). `OBS_COST_003` (`OBS_INPUT_001`). `OBS_COST_005` (`OBS_RP_002`). `OBS_OWN_001` (`OBS_BO_002`). `OBS_WC_004` (`OBS_CHG_003`). `OBS_LIT_005` (the checks on each authority: `OBS_REG_003`, `OBS_TAX_005`, `OBS_ENV_006`, `OBS_SOC_004`, `OBS_KYC_003`). `OBS_HEDGE_001`, `OBS_HEDGE_002` (`OBS_HEDGE_003`, `OBS_HEDGE_004`). `OBS_FIG_005` (`OBS_ACC_001`, `OBS_ACC_003`). `OBS_COMPSUPPORT_001` (the kind of link says it). `OBS_LIFECYCLE_CONFIRM_001` (`OBS_CAPEX_PLAN_001`). `OBS_TAX_001` (`OBS_TAX_004`). `OBS_DEBT_004` (`OBS_LENDER_001`). `OBS_DEBT_005` (`OBS_LENDER_006`). `OBS_DEBT_006` (`OBS_DS_005`).

**Questions whose answer nothing used**

`OBS_BOARD_002`, `OBS_AUTH_003`, `OBS_AUTH_005`, `OBS_LEGAL_005`, `OBS_LIQ_002`, `OBS_LIQ_005`, `OBS_ERES_004`, `OBS_ESG_MANDATE_002`, `OBS_REV_002`, `OBS_REV_006`, `OBS_TAX_002`, and `OBS_FX_TRANSLATION_001`, which moves reported equity and not cash.

**Repeated a neighbour**

`OBS_BO_003`, `OBS_OWN_002`, `OBS_LEGAL_004`, `OBS_INVESTOR_ROLE_004`.

### Answers that no longer fit

A deal that recorded answers under version 3 has to answer these again. The options changed:

- `OBS_SECTOR_001` (now the kind of credit), `OBS_SECTOR_002` (now eight sectors), `OBS_VALUE_CHAIN_001`, `OBS_LIFECYCLE_001`.
- `OBS_GUARANTEE_KIND_001`, `OBS_FX_003`, `OBS_INPUT_MIT_001`, `OBS_COV_001`, `OBS_COV_004`, `OBS_KYC_005`.
- `OBS_ESG_MANDATE_003` is now a text answer.

### The format

- An indicator has `pillar` and `claim`. `workstream`, `why_it_matters` and the two statement blocks `risk` and `mitigant` are gone.
- A check may have `mitigant: true` and `calls_for`.
- A condition may say `against: true`: the answer to that check goes against its own assumption.
- A reference point may name several options: `is poor or end_of_life`. Every reference point has its reason in `why`.
- An assumption needs an answer that can go against it (`disproved_by` or `flag_when`), and the other way round. The build refuses anything else.
- `look_again_when` names a kind of source or a check. The tool now acts on it.
- Kinds of link: `relies_on` is new and gives the role `repayment_source`. `controls` gives the role `controller`. `supports` and `completion_support` give the role `guarantor`, so that whoever promises support is examined for whether it can keep the promise.

### How it was made and checked

1. The framework was written first, from the first Bankability's method, from how the rating agencies build a credit view and from development-bank practice.
2. Eleven writers each rewrote one part against the framework and one common brief. A checker refused output that broke the format or the rules it can test. That was version 4.0.0, with 570 checks.
3. Every test and mitigant was judged blind: a judge saw the question and the assumption, not the answer the standard marks as going against it. No yes/no test and no test on a number had the wrong direction. Six tests on a choice differed on a middle option, and three were changed.
4. Two reviewers then read the whole standard, one for overlap between the parts and one as a credit practitioner. All but four of their 110 findings were applied. That is version 4.0.1. The 46 tests that were added or reworded were judged blind again by two judges, who agreed with the standard on every one.

Nobody who does credit work for a living has reviewed it yet.

### What the two reviews changed (4.0.1)

- **The financial core was thin.** New tests: leverage (`OBS_DS_005`, total debt above four times EBITDA), the lowest projected cover for a project or a new business (`OBS_DS_008`), a fall of the earning currency as deep as the worst of the last ten years (`OBS_FX_009`), short-term debt that finances fixed assets (`OBS_DEBT_010`), the auditor's standing (`OBS_ACC_010`), and revenue against tax returns and bank statements (`OBS_ACC_011`).
- **Some tests challenged almost every sound deal**, so that "challenged" said little. A share of revenue in foreign currency (`OBS_FX_002`), a largest input above 30 percent of cost (`OBS_INPUT_002`), a customer above a tenth of revenue (`OBS_BUYER_CONC_001`) and a board that never said no (`OBS_BOARD_007`) are now questions. The tests ask what matters instead: whether the margin held when the input price rose (`OBS_INPUT_010`), and whether the party could lose its largest customer for a year (`OBS_REV_008`). `OBS_LENDER_004`, `OBS_MARKET_004` and `OBS_TAX_005` were reworded for the same reason.
- **Agribusiness and customers.** Farm produce for added capacity (`OBS_AGRI_010`), collection and cooling on the way in (`OBS_AGRI_008`), and a large customer that cuts prices or lengthens payment terms without a contract (`OBS_OFFTAKER_010`).
- **Owners.** The owners' own cash in the plan (`OBS_USE_004`), an owner that needs the company's cash for its own debt (`OBS_GROUP_010`), the lender's right to leave when control changes (`OBS_COV_010`), and the party's place against its competitors (`OBS_MARKET_009`).
- **Banks.** The institution's record with its own lenders (`OBS_FIL_009`), loans in foreign currency to borrowers who do not earn it (`OBS_FIP_009`), and the screening of its own lending for environmental and social risk (`OBS_ES_006`).
- **Mitigants.** Business interruption insurance for a single plant (`OBS_OPS_MIT_002`), and a cash sweep where repayment depends on a refinancing (`OBS_TS_MIT_001`).
- **Overlap.** 47 checks went: 34 from version 3 and 13 that were new in 4.0.0. They are in the lists above.
- **Claims** of four indicators were rewritten to say what a lender relies on: projections, the board, political exposure, and the power tariff.

### For a credit reviewer

- **Reference points on a number.** `OBS_DS_003` and `OBS_DS_008` debt service cover below 1.2. `OBS_DS_005` total debt above 4 times EBITDA. `OBS_ACC_005` accounts older than 18 months. `OBS_FX_INPUT_001` imported inputs above 25 percent. `OBS_HEDGE_003` hedged share at most 50 percent. `OBS_INPUT_MIT_003` and `OBS_REC_SECURITY_001` below 50 percent. `OBS_REC_GOV_001` above 20 percent. `OBS_REV_004` revenue falling. `OBS_WC_005` overdue receivables above 10 percent. `OBS_RP_EXPOSURE_001` above 10 percent of equity. `OBS_RP_PEAK_001` above 1.5. `OBS_FIC_002` capital headroom below 2 points. `OBS_FIP_004` restructured loans above 5 percent. `OBS_SECPKG_006` cover below 100 percent. Each has its reason in `why`. An institution changes them in its own layer.
- **Tests that still go against the claim in many sound deals**, by design, so that the mitigant is asked: an unsecured loan (`OBS_COLLATERAL_001`), a refinancing (`OBS_USE_002`), more than about a tenth of the debt in a currency the party does not earn (`OBS_FX_008`), a price-taker (`OBS_MARKET_003`), a single plant (`OBS_OPS_003`), a subsidised tariff (`OBS_EREG_004`).
- **Sizes named in questions** ("about a tenth", "about a third", "three years") are guides and say so in their notes.
- **Words that carry a definition** in their note: `mixed` in `OBS_CASHFLOW_BASIS_001`, `blended` in `OBS_LIFECYCLE_CONFIRM_002`, the border between agribusiness and trade in `OBS_SECTOR_002`.
- **The four new checks with the most wording of their own**: `OBS_KYC_009`, `OBS_OFFTAKER_010`, `OBS_GROUP_010`, `OBS_ACC_010`.

### Known gaps

- **No module for funds or for real estate.** A fund gets the deal, the links and the facility, and nothing about its own repayment. `OBS_SECTOR_001` says so in its note.
- **The modules are uneven.** Power has four indicators, agribusiness one.
- **Banks.** The quality of capital and the use of the money by a bank that lends it on are not asked.
- **Projects.** Disbursement against an independent engineer's certificates is not asked.
- **Currency.** A rise of the local currency against foreign-currency revenue is not tested.
- **`lends_to` covers a loan received and a loan given.** The checks on another lender make no sense for a loan the party gave to an affiliate. The first check says so.
- **Kinds of source are missing** for a land title, a court search, an independent engineer's report, a certificate from a certification scheme and an impact report. The checks use the nearest kind.
- **A public body** does not fit every check on legal standing and authorisation. A person has had a kind of its own since 4.1.0.
- **A guarantee of existing debt has no record of its own.** It is a fact about that debt's `lends_to` link, so nothing examines the giver for it.

## Versions 3.0.0 and 3.0.1: the copy from the first Bankability

Version 3.0.0 was copied from version 2.0.0 in the `bankability` repository (`bankability-protocol/`) by a script, `docs/aissociate/convert_standard.py` in that repository. The script holds every table mentioned below. Version 3.0.1 corrected the copy after a review. Those corrections are marked.

### Repaired

1. **One list for evidence.** The checks named 160 kinds of evidence, and 24 of them existed in the list of 64 document types. There is now one list of 79 kinds of source: the 64 document types and 15 new ones, among them calls, notes by the analyst and internal memos. The other names were mapped onto that list.
2. **Who an indicator applies to.** Each indicator now says so in `applies_to`. Indicators about a party follow how far the old standard reached from the borrower: borrower only, borrower and guarantor, or borrower, guarantor and sponsor. Five were moved by judgement, because their questions are about the company and not about the facility or the transaction: debt, liquidity, projections, working capital and tax.
3. **Bank indicators.** The four indicators for financial institutions apply only when the borrower is one.
4. **Dead references removed.** Two pointers to indicators that do not exist, three conditions on a check that does not exist, one hint on an answer that is not an option, and 16 references to six data-room slots that do not exist. The three checks behind those conditions were never asked. They are asked now.
5. **Placeholders filled.** Seven questions contained `{asset}`.
6. **Addressee.** Four questions about the lender itself are marked `ask_whom: lender`.
7. **A choice without options** became a text answer (the country of the transaction).
8. **Conditions that could never hold** (3.0.1). 35 follow-up checks carried the condition that an earlier check is answered yes, where that earlier check asks for a number or a choice. The old engine read any answer as a yes. The copy took the condition literally, so these checks would have been marked not relevant. The condition is gone. They still wait for the earlier answer.
9. **Checks hidden in the normal case** (3.0.1). Fifteen checks were asked only when another check had an answer that has little to do with them, so they were hidden in the normal case. Fourteen are now always asked:
   - seasonality of revenue and contracted revenue (`OBS_REV_005`, `OBS_REV_006`, asked only when revenue was concentrated);
   - pending regulation (`OBS_REG_004`, only when the industry was not regulated);
   - disclosure of related-party transactions (`OBS_RP_005`, only when they were not at arm's length);
   - the share of imported inputs (`OBS_FX_INPUT_001`, only when debt was in another currency);
   - independent validation of feasibility (`OBS_FEAS_003`, only when technical risks were found);
   - cash flow shortfalls (`OBS_LIQ_004`, only when there were no cash reserves);
   - regulatory investigations (`OBS_LIT_004`, only when there was no litigation);
   - environmental liabilities, emissions reporting and climate risk (`OBS_ENV_002`, `OBS_ENV_004`, `OBS_ENV_005`, only when an impact assessment existed);
   - board minutes (`OBS_BOARD_005`, only when there were independent directors);
   - curtailment risk (`OBS_EGEN_005`, only when there was no grid connection);
   - whether the articles permit the transaction (`OBS_AUTH_004`, only when it was within signing limits).

   One was turned round: the debt-to-equity ratio (`OBS_DEBT_006`) was asked only of a company without debt, and is now asked of one with debt.
10. **Power checks** (3.0.1). The four indicators for power projects were asked about any project. They now apply only when the sector is renewable energy or conventional power.

### Restated

1. **Branching.** The old `depends_on`, `on_true`, `on_false` and `on_answer` became `after` and `when` on the check that follows. The meaning is the same, apart from repairs 8 and 9.
2. **Assumptions.** The old "why this matters" is now `assumption` where it states something a check can disprove (220 checks), and `why` where it explains the question (20 checks).
3. **Reference points.** The 16 thresholds are now `flag_when`, in the unit of the answer. Percentages are written as 20, not 0.20. One was widened in 3.0.1: `OBS_FX_PASSTHROUGH_001` now flags every answer but full pass-through.
4. **Strength of evidence.** Primary, secondary and fallback are now `best`, `supporting` and `stated`.
5. **Links.** The 22 relationship types became 19 kinds of link. A role is the end of a link: whoever `borrows` is the borrower.

### Added

- **`disproved_by`** on 162 yes/no checks: whether a yes or a no disproves the assumption. It was set by hand from the wording of each check. Two reviewers then judged all 165 again without seeing the values, and agreed with 162 (3.0.1). The other three lost the field, because the answer only casts doubt on the assumption or the question asks two things: `OBS_AUTH_003`, `OBS_CONT_003` and `OBS_SECPKG_002`. A review by someone who does credit work is still worthwhile.

### Left out

- **Five indicators that asked how the deal is structured**, with 10 checks, and one check on group membership. The graph of parties and links holds those answers.
- **Everything the old engine used to rank and weight:** weights and weight shifts, trust levels, minimum evidence quality, reliability damping, effort, and the report sections an indicator feeds. The reasons that came with the weights are kept as `matters_more_when` and `matters_less_when`.
- **Parts of the old standard that Bankability 2 does not use yet:** data-room profiles, sector lexicons, the ISIC list, financing types, entity types, ratios, document templates and the schemas for financial spreading.

### Licence

The first Bankability's standard was under Apache 2.0. Its licence holder released this version under MIT.
