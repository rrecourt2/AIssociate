---
title: The Methodology Behind the Bankability DDQ
about: paper
version: 76
date: 2026-11-28
---

> **About this page.** This is the methodology paper, working draft v76 of 28 November 2026, put into Markdown word for word. Its author writes the paper, and it is not edited here unless he asks. What the work on the list teaches about it goes to [paper-feedback.md](paper-feedback.md).

METHODOLOGY PAPER / WORKING DRAFT v76 / 28 NOVEMBER 2026 / RIK RECOURT

# The Methodology Behind the Bankability DDQ

*A bottom-up framework for knowledge discovery in investment due diligence*

## Executive summary

AI can draft a convincing investment memorandum without having investigated the risks that matter. Bankability proposes a different approach: build knowledge throughout due diligence, rather than reconstruct it for each new document. The Bankability Due Diligence Questionnaire (DDQ) is an adaptable standard of questions, tests and evidence. AIssociate is a small plugin (agent guidance and a record tool) that reads the DDQ and helps a large language model (LLM) maintain a record and wiki. The standard can be used without the plugin. This paper describes the intended design.

The DDQ guides the investigation as we learn how the business works and what it relies on, and as requirements become clear. It tests claims against evidence. A Bankability roadmap suggests what analysts, specialists and companies could investigate or improve next. The knowledge can support financial proposals, legal structuring and monitoring, complementing existing investment and risk systems. The DDQ is not a rating model or decision rule; people interpret findings and make decisions.

*I hope the detail in this paper does not obscure the simplicity of the underlying idea. You share whatever information you have. The AI organises it, tests hypotheses and helps you figure out what is worth investigating next.*

## 1. The knowledge problem in AI-assisted investment analysis

**Investment processes are largely organised around the production of conclusions, rather than the accumulation of knowledge.**

An investment memorandum records the conclusions of due diligence, not the full investigation behind them. It often leaves out risks found to be immaterial, rejected hypotheses, resolved inconsistencies and alternative structures. Knowing that someone looked for a problem and did not find it is different from not knowing whether anyone looked. The DDQ guides the investigation; the record preserves what was investigated, how and with what result.

**Credit memos alone cannot show AI how sound investment analysis is carried out.** Nor can AI reliably reconstruct an investigation from source documents. Analysts, including investment officers and specialists, gain knowledge through site visits, negotiations and experience. Much of this knowledge is specific to the deal [1]; some is tacit, difficult to put into words. [2] AI can therefore write a convincing analysis without recognising what is unusual about a business.

**A wiki gives the investigation a memory beyond any single AI conversation.** As drafts evolve, details and caveats can disappear, including what makes the business unusual. This is a form of context debt. Instead of reconstructing the analysis each time, AI maintains linked pages about the investment [3], updates them as evidence arrives and flags gaps or inconsistencies. Earlier work remains available to people and AI sessions. Reusing these pages may reduce token costs by avoiding repeated reading.

This makes it practical to retain more of what is learned during due diligence. Meeting transcripts, where permitted, can sit alongside emails, accounts and site-visit notes. A management explanation can be linked to the figures it concerns and checked against other sources. AIssociate helps retain this knowledge; the DDQ gives the investigation a common structure. Organising information is only the first step towards the understanding needed for sound human judgement.

**The aim is to build on what we learn, rather than repeatedly reconstruct it.**

## 2. Making AI-assisted analysis verifiable

**Citations alone do not make AI-assisted analysis verifiable.** A figure may be copied correctly from an unreliable source, or a contract may be quoted accurately but misunderstood. A shared record should let reviewers distinguish what the evidence establishes from what the analyst infers.

**The record and the wiki serve different purposes.** In the proposed design, facts, test results, contradictions and open checks belong in the record. AIssociate provides the program that checks and writes it; the wiki explains findings and links back to them. The wiki can retain hypotheses without treating them as established findings. The DDQ defines questions and tests, not how the plugin works. Be strict about what evidence establishes, while leaving people and AI free to investigate. A separate policy wiki could distinguish institutional requirements from findings.

![Figure 1. Proposed architecture.](methodology-figure-1.png)

*Figure 1. Proposed architecture. AIssociate is the plugin: agent guidance and the record program. It reads the separate Bankability DDQ. Agents investigate, maintain the wiki and prepare documents. Analysts can review the record directly (shown), as well as the wiki and sources.*

### How the architecture addresses concerns about AI

| Concern | How the DDQ and plugin help |
| --- | --- |
| **Hallucinations** | The tool rejects fact entries without a source, checks quotations against available source text and flags certain unsupported figures. |
| **Shallow analysis** | The DDQ identifies missing evidence and unresolved risks. The wiki explains findings linked to the record, including contradictions. |
| **Confidentiality and compliance** | The record tool itself makes no network calls. AI services and integrations may transfer data; use them only under approved institutional controls. |
| **Accountability** | The tool logs changes. Findings can be traced to evidence. People retain responsibility for judgments and decisions. |

**The analyst can work in a conversation.** They might share a document, explain a concern or correct a finding. The roles are complementary: **(I) the LLM** investigates, proposes findings and suggests next steps; **(II) the record tool** checks and maintains the record, links and applicable checks; and **(III) the analyst** contributes expertise, reviews findings and intervenes wherever useful. People need not file information or maintain the structure by hand. Authorised people remain responsible for decisions.

**The program checks consistency with explicit rules, not whether a finding is sound or obligations are met.** A quotation can be genuine without the source being correct or complete. Model inputs, results and model versions should be traceable, along with who reviewed them. Whether the approach improves analysis and saves work is something to test on actual investments, in an approved environment.

## 3. A common risk framework for different investments

**A common risk framework should follow the investment, not the category it appears to fit.** Two companies in the same line of business may earn cash, finance their activities and take on obligations differently. The DDQ starts by mapping the actual investment rather than choosing a checklist for its apparent type.

| What to examine | What the DDQ needs to establish |
| --- | --- |
| **Investment and instrument** | Objectives, use of funds, terms, and sources of repayment, return or recovery. Development, environmental and social objectives matter in their own right. |
| **Business activity, project or site** | Where value and cash are generated, resources used and risks borne. Examine the relevant business, segment, project or site. |
| **Legal entities, people and assets** | Who owns or controls what, where obligations and assets sit, and who can make decisions. |
| **Relationships and contracts** | How parties, activities and assets depend on each other; how cash, obligations and risk move between them. |
| **External drivers** | Prices, rates, policies, hazards or other shared conditions. Link affected exposures to the same driver. |

**It matters where cash is earned, where assets are held and who is legally responsible.** The accounts of a group may show ample cash but conceal restrictions on moving it between companies or claims by creditors of subsidiaries. Environmental or social risks may arise at a single site. The DDQ should examine each risk where it arises and trace its consequences.

### What makes a check relevant?

**Checks apply for two reasons: (I) what we discover or (II) what applicable requirements call for.** A manufacturer that lends to customers needs some of the same checks as a bank. A lender may also require sanctions screening or an E&S assessment before an exposure is known. A sector suggests where to look, not what will be found.

| What is discovered | What to investigate |
| --- | --- |
| **A key customer or supplier** | Dependence, alternatives, contract terms and effects of disruption. |
| **A project under construction** | Cost, timing, technology, completion funding and effects of delays. |
| **Cash earned elsewhere in the group** | Ability to transfer cash, competing creditors and limits on distributions. |
| **Financing provided to customers or suppliers** | Loan quality, funding, liquidity and concentration, even within a non-financial company. |

Risks are not limited to what the investment finances. A working capital loan may be exposed to an unrelated construction project if both draw on the same cash flow. The DDQ follows economic and contractual dependencies beyond the immediate parties to an investment, recognising that risks can arise elsewhere in a network of interconnected balance sheets.

**Discovery continues throughout the investment.** A result needs revisiting when an input, assumption, definition or applicable requirement it relies on changes (Annex A.4). If we do not yet know whether a check applies, it stays open. Excluding a check or finding a risk immaterial requires evidence of its own, with the criteria and scope recorded.

**Use a common language for risks, without forcing investments into fixed categories.**

## 4. A risk index for discovery

**A risk index should guide discovery without defining its limits.** An exposure matters because it can affect an objective or obligation. A borrower may repay on time while breaching safety obligations. A profitable company may still deliver a poor equity return if exit proceeds are low or late. The DDQ records these links. The eight families below guide the search; they do not activate checks.

| Risk family | Questions that guide discovery |
| --- | --- |
| **Economic viability (business risk)** | Can the activity continue to create value? Demand, margins, competition and changes in the business model. |
| **Delivery and continuity (operational risk)** | What could prevent delivery? Resources, capacity, technology, construction and continuity. |
| **Reliance on others (counterparty risk)** | Whose performance matters? Ability, willingness and alternatives; customers, suppliers and guarantors. |
| **Funding and liquidity** | Can obligations be met when due? Cash access, leverage, funding, collateral calls and refinancing. |
| **Prices and valuation (market risk)** | Which prices, rates, currencies or asset values matter, and how sensitive is the investment to them? |
| **Rights and obligations (legal risk)** | Which rights, obligations or permissions may fail? Ownership, contracts, permits and law. |
| **Conduct and control (integrity risk)** | Who decides, and whose interests guide them? Governance, conflicts, misconduct and sanctions. |
| **People and environment (E&S risk)** | Who or what could be harmed? Workers, communities, climate, pollution and biodiversity. |

### Trace risks across categories and parties

**Risks may share a cause even when they fall under different labels.** Two suppliers may rely on the same scarce input. Testing them separately can miss what happens if both fail. The DDQ records common drivers, such as a commodity price or currency, so exposures to the same shock can be tested together.

**A mitigant changes what happens if things go wrong.** A remedy removes or reduces a weakness; a buffer absorbs a loss; a transfer shifts risk to someone else. An offtake contract can reduce demand risk but make the business reliant on the buyer. A contractual right to payment does not establish that the buyer will pay. Would the buyer still be able to pay under the same shock? Legal counsel confirms the effect of contractual rights and competing claims.

**The index must not become the boundary of the investigation.** One exposure can appear under several headings without being recorded several times. Familiar failure modes suggest where to look, not what to assume. Test development outcomes against dated targets. Additionality concerns what the investment adds compared with plausible alternatives.

**Index risks to find them; trace dependencies to understand them.**

Selected industry references (not a mapping): Basel Committee, Principles for the Management of Credit Risk; Principles for Sound Liquidity Risk Management and Supervision; Principles for the Sound Management of Operational Risk. IFC, Performance Standards on Environmental and Social Sustainability.

## 5. From the risk framework to the DDQ and wiki

**The DDQ turns broad risks and objectives into claims that can be tested.** An indicator groups a claim with its checks. The claim specifies an objective and the exposure or outcome in question, under defined conditions and at a given time. It may be a necessary condition, a robustness claim or an outcome target. Tests can use observations or models.

**A check tells us what we need to know, not what task to perform.** It says what needs to be established and what evidence would establish it. If the answer has already been found elsewhere, there is no need to ask the same question again. Annex A gives the design rules.

**Much of the information collected during due diligence is useful in more than one investigation.** A record of each loan’s amount, currency, maturity and lender can support both liquidity and currency tests. It should reconcile to reported debt. The DDQ also distinguishes facts from interpretations, such as whether cash is legally blocked, and records who made the interpretation and why.

### One indicator, several kinds of check

**Discovery, risk signals and tests serve different purposes.** Finding that a company lends to customers tells us which checks apply. Rising arrears give us a reason to look more closely. To establish a liquidity shortfall, we must compare scheduled loan receipts with funding payments under stated assumptions.

**The DDQ guides discovery but should never define its limits.** The standard sits outside the plugin’s code and can be read by other tools. An analyst can add a check on a contract; institutions can maintain their own versions. An open-source standard is intended, subject to ownership and licensing. It should evolve through use and discoveries that challenge its design.

**Several indexes make the same knowledge useful to different readers.** A data-room index locates evidence; risk and memo indexes link relevant claims. The Bankability roadmap suggests what to do next. The program identifies unresolved or outdated findings and applicable requirements. AI or people can suggest a few useful investigations or improvements, drawing on the record and wiki. Good advice groups related work and explains what it could establish or change. Failed necessary conditions and approaching deadlines remain visible even if other work comes first. The reader can change priorities in conversation. Neither the indexes nor the roadmap decides which checks apply (Annex A.4).

### Keep the assessment separate from the decision

**The DDQ should establish what the evidence shows, rather than whether the investment is acceptable.** A company with €10m cash, of which €7m is legally blocked, has €3m accessible. If €5m is due tomorrow and there are no other funds, the shortfall is €2m. Record the basis for treating cash as blocked.

**Institutions can share definitions and tests without sharing risk appetites, assumptions or policies.** If a dependency is too uncertain, an investor may change the financing structure to rely less on it. [4] The DDQ separates legal and policy requirements, and the choice of stress scenario, from the exposure and test result. A simple test can establish a finding early; quantify the margin and point of failure where useful and feasible.

A failed necessary condition means the objective cannot be met as specified unless the condition changes. A failed robustness test shows how the investment might fail under particular assumptions; it does not by itself rule out the investment.

**Standardise how knowledge is represented and shared, not how it is discovered or used.**

## 6. Falsification: rigour without fixed categories

**Falsification brings rigour to due diligence without relying on predefined categories.** Rather than infer what is true of a business from its category, we test claims about the business itself. The same checks can apply wherever we find the relevant activity or dependency.

**We look for what could show us to be wrong.** [5] Debt in a currency the company does not earn calls for a test of repayment after a devaluation; it does not establish a shortfall. AI makes detailed tests cheaper, allowing more precise claims and evidence requirements.

| Type of check | Illustration: currency mismatch |
| --- | --- |
| **Discovery** | In which currencies does the company earn, incur costs and borrow? |
| **Risk signal** | Debt in currencies other than those generating cash for debt service. Size guides priority, not exclusion. |
| **Claim test** | Can payments be met at the chosen depreciation and horizon? Record the result; quantify headroom and the point of failure where useful. |
| **Mitigant test** | Verify new hedge cash flows and timing; test counterparty exposure; recalculate. |
| **Reassessment** | Have payment dates, exchange rates, hedges or assumptions changed? |

### What a test can establish

**Patterns can suggest hypotheses, but cannot prove them.** People and AI may confuse what is typical with what is true here. Even valid reasoning needs true premises. One counterexample disproves a universal claim; repeated confirmations cannot prove an unbounded one. A claim about all members of a finite set can be verified with full coverage and reliable evidence. Not finding a problem counts only insofar as the test could have detected it.

| Dimension | States the DDQ keeps separate |
| --- | --- |
| **Applicability** | Relevant, excluded or open; evidence and coverage for exclusions. |
| **Test coverage** | Untested, partial or complete within scope; future tests not yet due. |
| **Basis and outcome** | Observed: verified, contradicted, no contradiction within scope or undetermined. Modelled: holds or fails under assumptions; margin where available. |
| **Evidence quality** | Source independence, scope, limitations, age and conflicts. |
| **Human review** | Author, review status, reviewer, date and scope; preserve reviewed answers when AI proposes changes. |
| **Materiality** | Material, immaterial or uncertain; evidence, scope and criteria. |
| **Mitigant status** | None, proposed, agreed or implemented; evidence of implementation. |
| **Mitigant effect** | Untested, effective, partly effective, ineffective or inconclusive under stated conditions. |
| **Decision status** | Open, deferred with action, accepted or not accepted; reasons. |

**Observations differ from model results.** One missing guard contradicts a claim about all guards even if others remain uninspected. A modelled shortfall shows fragility, not an actual default. Retain inputs, method, model version, results, sources, scope and date. Reconcile inventories and record searches so they can be repeated.

**Passing individual tests does not establish safety.** Several tests relying on the same source are not independent confirmations. Revisit findings that rely on a contradicted source. Joint tests can reveal risks missed in isolation but cannot cover undiscovered risks. Show a headline state for each check, with the supporting dimensions available (Annex A.1).

**We can simplify the questions we ask without oversimplifying the business we investigate.**

## Worked examples: how to write a DDQ check

**The examples distinguish what a test establishes from what we do about the result.** They illustrate the intended standard, not results from an actual investment.

### Example A — Customer dependence

**Robustness claim · modelled.** The borrower can meet its payments if any one customer fails. Assume sales cannot be replaced for 12 months and outstanding invoices are lost. Test each customer against the same baseline, largest exposures first. Include only unrestricted cash and funding drawable when needed.

| Check (kind and answer type) | Evidence and interpretation |
| --- | --- |
| **Discovery · amounts (currency) By customer: sales, avoidable costs and outstanding invoices?** | Reconcile sales and receivables to accounts. Record amounts and dates. Record how avoidable costs were estimated and calculate contribution margin. |
| **Claim test · amount (currency) What is the lowest cash balance?** | Model dated cash flows with lost contribution and uncollected invoices when due. Report the lowest cash balance, positive or negative. Retain model version, inputs and result; incomplete data limit coverage. |
| **Mitigant test · amount What new funding is available?** | Verify draw conditions and capacity. Rerun the same scenario without double counting; reopen when sales, obligations or funding change. |

In the worst case, the customer accounts for 18% of revenue and 25% of contribution margin. Including €0.4m of unpaid invoices, the model shows a peak cash shortfall of €1.5m. A new €1m funding commitment, verified as drawable when needed, reduces the shortfall to €0.5m.

### Example B — Worker safety

**Necessary condition · observed.** All guards required by applicable safety rules are in place at the site on the inspection date. Verification requires a complete inventory and inspection. Worker safety matters regardless of its effect on returns.

| Check (kind and answer type) | Evidence and interpretation |
| --- | --- |
| **Discovery · list Which guards are required?** | Reconcile equipment inventory to site inspection. Identify each machine and guard, the applicable rule and who determined the requirement. |
| **Claim test · yes / no / unknown Was each required guard in place?** | Record dated evidence per guard. One absence contradicts the claim; full verification needs a complete inventory and inspection. |
| **Mitigant test · yes/no/unknown Is the guard in place now?** | Retest on a new date. Retain the earlier finding; investigate why the safety system failed, even after repair. |

Of 12 required guards, 10 are confirmed present, one is missing and one has not been inspected. The claim is contradicted, but coverage remains partial. Repair of the missing guard has not yet been verified.

### Example C — Integrity

**Necessary condition · observed.** For approval on the proposed terms, all related-party purchases must be disclosed. An analyst suspects a supplier is linked to management. Record the concern and its basis as judgement, not fact. Result: ownership and payment records reveal one undisclosed purchase. The claim is contradicted; review other representations. Coverage remains partial. A search cannot verify the absence of hidden parties beyond its scope.

### Example D — Resource efficiency

**Outcome target · observed.** A DFI aims to reduce electricity consumption per tonne of output by 20% within two years. At the end of year two, compare metered electricity use per tonne with the pre-investment baseline, measured on the same basis. A fall from 100 kWh/t to 85 kWh/t represents a 15% reduction, missing the target by five percentage points.

## 7. Using the DDQ throughout an investment

**The DDQ should guide work throughout an investment, not become another document to complete.** It can be used for one question or throughout the investment. Its use is optional; institutional requirements still apply. New facts may resolve several questions and raise others. Decision points tell us what we need to know, not the order in which to find it out. An open check is not necessarily a material risk.

| Use case | What the DDQ and wiki could support |
| --- | --- |
| **Origination and concept** | Build a first picture from available material. Identify what is unusual, potential fatal flaws and key dependencies; draft a concept note and targeted client questions. |
| **Financial proposal** | Review accounts and forecasts, test funding and downside scenarios; compare structures and draft a financial proposal and indicative term sheet. |
| **Due diligence and approval** | Guide site visits and specialist reviews; reconcile findings. Draft investment and credit memos, E&S and integrity assessments; answer reviewers from evidence. |
| **Legal structuring and closing** | Link findings to proposed terms, covenants and action plans. Compare drafts with approvals and signed agreements; track conditions, obligations and fulfilment. |
| **Monitoring and restructuring** | Update findings from accounts, certificates and events. Reopen affected tests; draft annual reviews, waivers and restructuring proposals, showing changes. |

**Document writing can be tailored to each institution.** With the right skills (reusable instructions, templates and examples), an LLM can draft a financial proposal from the deal record in the institution’s prescribed format and adapt the writing to the analyst’s preferences. The institution is responsible for developing, testing and approving these skills and reviewing their outputs. This is separate from the common DDQ standard.

### An evolving investigation, across tools and agents

**Agents can divide the work without dividing the record.** A financial analyst might discuss a forecast with one agent while counsel reviews a contract with another. The record retains human judgement, with its author, date and basis, even without documentary evidence. It is not a verified fact. Plugins and approved integrations can let agents read sources and work with the record.

**Companies could use the DDQ before approaching a lender.** Their roadmap can help prepare evidence, improve controls or explore alternative structures. Companies and lenders can use the same standard but keep separate records, policies and judgements. Each roadmap draws only on the information its reader is authorised to see. The company controls disclosure; the lender verifies independently.

**Legal safeguards apply to the investigation and the documents it produces.** Keep confidential and privileged material in appropriately restricted files. Record proposed terms, signed obligations and evidence of compliance separately. Counsel confirms legal effect and authorised people approve commitments and disclosures. Preserve findings and source versions used at approval; later changes must not rewrite that record.

**Each new document should draw on what we know and expose what we still need to learn.**

Implementation note: AIssociate is an early plugin designed for Microsoft Copilot Cowork, not a requirement for using the DDQ. Claude (including Cowork) and Model Context Protocol (MCP) connections are possible integrations; each host requires testing and approval.

## 8. From client knowledge to institutional opportunities

**Knowledge collected for one investment could help a bank manage risks and discover opportunities across its business.** When the same client returns for financing, the bank can build on earlier findings rather than start again. Across clients, comparable facts and linked dependencies could reveal patterns that individual investment teams cannot see.

### Build a living record of each client

**A bank could maintain a wiki for every client, not just every investment.** New accounts, meeting transcripts, contracts and monitoring reports could update the same record over time. An incoming analyst could build on earlier work, and teams considering new financing could see how the business and its risks have changed, including lessons from earlier investments and restructurings. Once validated, facts such as amounts, currencies and maturities could feed existing bank systems with their sources.

### Connect client knowledge across the bank

**Connected client wikis could change how a bank monitors its portfolio.** Where permitted, finding a weakness in an offtaker, supplier or guarantor could prompt a review of other clients relying on the same party. Common currency stress tests could compare remaining margins, shortfalls, mitigants and gaps in coverage. Linking records need not mean centralising them or replacing local understanding.

**The detailed data could also support more informed scenario analysis.** Currency-specific cash flows, debt maturities and hedges recorded through the DDQ could feed stress tests or Monte Carlo simulations. Loss estimates still depend on assumptions about default, recovery and shared risks. Results from selectively investigated clients should not be treated as representative of the whole portfolio.

### Discover opportunities from the bottom up

**The same knowledge could inform commercial and strategic initiatives.** Linking client wikis with sector, country and institutional policy wikis could help a bank identify recurring financing needs, underserved markets and potential new products. If processors in several countries struggle to finance their suppliers, for example, the bank could investigate a supply-chain financing or risk-sharing product. An origination team could identify clients with expansion plans or look across supply chains for investments that would address bottlenecks faced by existing clients. Recurring problems with energy or logistics could point to opportunities in other sectors. These patterns would be starting points for investigation, not conclusions.

**Law firms and other advisers could reuse the approach.** They could organise evidence, track open questions and retain the reasoning behind advice, subject to client permissions and duties of confidentiality.

**These are opportunities to explore, not established capabilities.** The current prototype works within a deal folder and relies on its access permissions. Use across investments and clients requires separate access rules, respecting confidentiality, NDAs and information barriers. A shared standard does not imply shared access. Value should emerge without extra reporting work for analysts.

**Knowledge acquired for one investment can become useful across the institution.**

References: [1] F. A. Hayek, The Use of Knowledge in Society (1945). [2] M. Polanyi, The Tacit Dimension (1966). [3] A. Karpathy, LLM Wiki (2026), https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f. [4] P. Aghion & P. Bolton, An Incomplete Contracts Approach to Financial Contracting (1992). [5] K. Popper, Conjectures and Refutations (1963). Design basis: Bankability DDQ v4.4.0; AIssociate prototype v0.10.0. Licence and ownership to be confirmed.

## Annex A.1 — Designing and improving indicators

**The methodology guides the standard, not the other way round.** The DDQ defines reusable checks; the common model gives them consistent meaning. Agent guidance explains how to work with them; software enforces only rules worth enforcing. AIssociate is one implementation. These layers can evolve at different speeds.

| Design element | Rule for developing the DDQ |
| --- | --- |
| **1. Claim and objective** | Name whose objective, the subject or exposure, the condition and date or period. State a testable proposition. Claim type: necessary condition, robustness claim or outcome target. Basis: observed or modelled. |
| **2. Subject and coverage** | Use the common model in Annex A.2. For claims about all members of a set, define its boundary and membership; test material exposures first. Reconcile to an independent total or register where possible; record gaps. |
| **3. Condition and drivers** | Start with a simple yes/no/unknown test where appropriate; record what it establishes. For scenarios, link driver, shock, horizon and assumptions; the institution sets severity. Quantify margins and joint effects when useful and feasible. |
| **4. Applicability and materiality** | Define activating features or applicable requirements, including baseline screening; allow multiple party roles and activities. Record evidence, criteria and coverage for exclusions and immateriality; leave uncertainty open. |
| **5. Questions and inputs** | Specify answer type, unit and period; retain client-facing wording, interpretative guidance and the meaning of unknown. Distinguish facts, classifications and judgements. A risk signal guides the search; it does not decide the claim. |
| **6. Evidence and result** | Keep sources, scope, method, inputs, model version, limits and date. Reconcile lists where possible; track review and common sources. Record the outcome and, where useful, headroom and failure threshold. Verify finite claims only with full coverage and reliable evidence. |
| **7. Next steps** | Remedy: retest with a new date. Buffer: rerun the scenario. Transfer: investigate new dependencies. Declare reopening triggers (A.4); review findings relying on contradicted sources. These are mitigant types, not separate check kinds. |
| **8. Keep the standard current** | Keep stable IDs and version definitions. Reuse facts; avoid duplicate tests. Allow new risks and deal-specific questions. Use the five check kinds in §6; review omissions rather than treat completion as assurance. |

One headline state per check is enough (e.g. contradicted, partial coverage). It should reflect the evidence and show adverse results and coverage limits, with details accessible. If AI disagrees with a reviewed answer, both versions are retained and the difference flagged for review.

### Learn by doing

**The standard should grow through small experiments.** Start with a real investment question and see what an improvement changes. Preserve useful checks and their history. Learn from varied deals, including live deals where permitted, and from analysts, specialists and companies.

Retesting earlier cases helps us see what improves. We want to keep sound findings, sources, review history and relevant checks without repeating known errors. Missed risks, unjustified challenges, unnecessary questions, analyst effort and cost tell us more than the completion rate.

As the standard matures, a governance body or working committee could steward the common definitions, review stakeholder feedback and approve versioned changes. Institutions remain free to adapt their own versions. Lessons and proposed improvements can be shared, not confidential deal records.

**Design the checks to support investigation, not to prescribe its sequence.**

## Annex A.2 — A common model for investment knowledge

**An ontology defines what things mean and how they relate.** The table is a conceptual model, not a list of mandatory fields. It grows from the needs of existing checks, investigations and consistency rules.

### A small common model

| Concept | What to represent |
| --- | --- |
| **Subjects, sets and roles** | Legal entities and people, defined groups and sets, activities, sites, assets, instruments, contracts, relationships, events and drivers. A party can hold several roles. Distinguish legal obligors from reporting groups. |
| **Relationships and obligations** | Identify the relationship, named participants, object, terms, effective period and evidence. Separate ownership, control, consolidation, contractual rights and economic reliance. |
| **Events and measurements** | Distinguish events, commitments and plans. For values, record subject, definition, unit, precision where known, date or period and reporting boundary. Separate stock/flow from actual, forecast, scenario or target. |
| **Objectives and exposures** | Whose objective or obligation is at stake; what it relies on; how a driver or event could affect it. Link exposures to identified drivers; define the set where a test concerns several members. |
| **Claims, checks and results** | Bind reusable definitions to the actual subject, objective, condition and time. Claim and check instances carry the assessment states. Link each dated result and mitigant to the claim or exposure it concerns. |
| **Definitions and test inputs** | Referenceable definitions, methods, applicable requirements, assumptions and scenarios, with versions where relevant. A result cites the exact inputs used, including the scope of any inventory or search. |
| **Evidence and assertions** | Retain sources, competing assertions, observations, interpretations and derived results. Record when information held and when it was recorded, review status and access restrictions. |

**Economic events tell us things that balances alone cannot.** A delivery and the obligation to pay for it connect buyer and seller. The Resource–Event–Agent approach [19] helps represent exchanges and commitments without forcing the parties’ reported values to agree.

**Some rules are worth stating.** A loan has a debtor and creditor; a guarantee refers to an obligation. Owning a company does not imply access to its cash. An existing input is reusable only if its definition, scope and date fit the test.

**Non-overlapping, complete categories (MECE) are useful within a defined boundary.** Non-overlapping debt maturity buckets should reconcile to total principal, with any unallocated balance retained. The set and evidence of completeness matter: unrecorded members or links may still exist. Businesses and risk families need not be exclusive classes.

**The right boundary depends on the claim.** A consolidated group, a legal obligor and an emissions or connected-client perimeter may differ. Consolidation eliminates internal claims, not their economic consequences. Joint effects and feedback are best investigated at the relevant system level. [10]

**The common model should help development finance institutions (DFIs) use their existing systems.** Mapping client and facility IDs and definitions lets us read approved data and return validated findings. A debt schedule could feed a rating model; signed terms could feed monitoring. Sources, dates and mapping versions are retained. Each institution decides which fields are authoritative and what may be updated. Ratings, approvals and booked exposures remain in its systems; the deal record retains the investigation behind them.

**Define what a relationship means without assuming it exists.**

## Annex A.3 — The grammar of the record

**The meaning of a concept needs to be stable; the vocabulary need not be fixed.** New types need not change past findings, but a change in meaning can require review. The rules below guide development and do not require a separate ontology service or a new database.

### Identity, relationships and evidence

**Identity is not a name.** Each object needs a stable ID with a defined scope. Legal entities can be matched using authoritative identifiers or corroborating evidence; contracts are distinct from their instruments and obligations. Amendments are versions, uncertain matches remain provisional, and merges and splits retain their history. Deal-local IDs can map to approved institutional IDs where useful. Measurements match by subject, definition, boundary and period, not by value. A shared counterparty is not established by a shared name.

**Relationships need their own identities.** A relationship definition says which types of participant can take part, in which named roles, what the link means, its direction where relevant and what inputs are needed. The record retains the applicable period, terms or quantities where needed, and supporting assertions. A guarantee can link a guarantor, creditor and underlying obligation; the debtor is identified through that obligation. The guarantee need only be recorded once, with links to its legal terms, mitigant and tests, rather than copying its terms into several objects.

**A small vocabulary is enough to start:** ownership and control, accounting consolidation, debt and payment obligations, guarantees, priority, supply, distributions, economic reliance and exposure to a driver. A documented link is different from an inferred dependency. Sharing a driver does not establish reliance between parties; owning shares does not establish control or cash access. Only inferences supported by the definition are valid. Unfamiliar relationships can be described and sourced rather than forced into a category. A partly known link can remain open until the inputs needed to test it are available.

**What is known is different from what exists.** A statement can be disputed or superseded without deleting its subject. A search that finds nothing is meaningful only with its scope, method, date and limits recorded; an unrecorded link remains unknown. Knowing when a fact held and when it was recorded lets us reconstruct earlier decisions. Derived findings and views must respect the restrictions on their sources; broader disclosure needs authorisation.

### Test the model before expanding it

The worked examples and representative cases offer a way to test expected results and prohibited inferences. A common name must not merge entities; missing facilities leave coverage incomplete; group cash does not imply borrower access. Tests should also cover reviewed answers, changed inputs, earlier adverse findings after a remedy and access restrictions. A new capability is warranted when an actual ambiguity or recurring error calls for it.

**There is value in keeping the program small.** It should protect the record: identities, sources, reviewed answers and explicit consistency rules. Agents can propose matches, track less formal dependencies, interpret evidence and suggest work. A rule is worth automating when it is stable, repeatable and useful to enforce. Until then, its basis and limits should remain visible. Definitions in use need versions, and migrations need testing. LinkML is one possible tool, not a requirement. [27]

**Fix the grammar; let the vocabulary grow through use.**

Additional design references: [21] ECB, AnaCredit Reporting Manual, Parts I–II (2nd ed., 2019; ecb.europa.eu/stats/ecb_statistics/anacredit/). [22] Beneficial Ownership Data Standard v0.4 (standard.openownership.org). [23] EU Delegated Regulation 2024/1728 (eur-lex.europa.eu/eli/reg_del/2024/1728/oj). [24] Valueflows (valueflo.ws/specification/). [25] MDB Harmonized Framework for Additionality (2018; ifc.org). [26] W3C Web Annotation Data Model (w3.org/TR/annotation-model/). [27] LinkML (linkml.io). [28] UCUM (ucum.org).

## Annex A.4 — Indexes, roadmap and dependencies

**An index is a way into the record, not another assessment.** Several indexes can point to the same knowledge [3]. The Bankability roadmap recommends useful work, not individual checks or stage targets. It may advise against optional work, with reasons and uncertainty visible. Neither an index nor the roadmap activates or closes checks.

### Proposed indexes and views

| Index or view · reader | What it organises |
| --- | --- |
| **Objectives · investment team** | Repayment, recovery, equity return and exit, development outcomes, and obligations to people and the environment. Map claims to whose objective is at stake. |
| **Subjects · analysts and specialists** | Navigate parties, defined groups and sets, activities, sites, assets, instruments, contracts, relationships, events and drivers through their actual economic and legal links. |
| **Conditions and drivers · risk analyst** | Observed conditions and external drivers, such as exchange rates or energy costs. Link exposures sharing a driver for joint tests. |
| **Risk families · all investigators** | Navigate claims through the eight families in chapter 4. A risk may span several families; labels suggest where to look. |
| **Evidence / data room · company and reviewer** | Build on the ten-folder data-room index in DDQ v4.4.0: business, corporate and governance, financials, financing, assets, contracts, regulatory and E&S, legal/tax/insurance, fund materials and monitoring. |
| **DFI memo · investment team and reviewer** | Map claims to a DFI memo: transaction, business and market, financials, structure and security, integrity and governance, E&S, impact and additionality, risks and mitigants, decision. Adapt to the institution’s template. |
| **Bankability roadmap · company, analysts and specialists** | Reasoned actions linked to findings or open questions; grouped by specialist or source. Refresh as knowledge changes; respect access permissions. |

**Indexes and mappings need versions of their own.** External frameworks and templates should be tied to specific versions. Coverage mappings link to claims and tests, not just discovery questions. A mapping does not establish compliance. Gaps and exclusions remain visible, and advice changes as knowledge does.

### Dependencies: constrain only what must be constrained

| Kind | Rule |
| --- | --- |
| **Logical · required** | Declare activating features or requirements and minimum inputs, including definitions and versions; link results to them. Record facts in any order, even while applicability is unresolved. Reuse inputs. |
| **Evidential · soft** | More complete or independent evidence strengthens a finding. Record missing evidence and limits rather than block investigation. |
| **Priority · advisory** | Flag failed necessary conditions and approaching deadlines. Suggest work by decision relevance, benefit and effort. No fixed weights; people can override. |
| **Procedural · none in the DDQ** | No check waits merely for another check, a stage or sign-off. Requirements can activate checks; mandatory approvals and legal conditions govern decisions and disbursements. |

**Evidence arrives in unpredictable order; late discoveries can invalidate earlier work.** We can avoid waiting if we keep track of what each finding relies on. Results link to inputs, assumptions, definitions and requirements by ID and version where supported. Reopening triggers cover new sources, links, members or review dates. Affected results are marked for review, by software where supported or by the analyst or agent otherwise. Earlier dated results are retained. Stages set evidence targets, not the order of work.

**Keep the order of investigation flexible; make the dependencies explicit.**

## Annex A.5 — Using the DDQ in AI-assisted analysis

**The ontology should help an LLM ask better questions, not just produce better search results.** Indexes help agents find claims, wiki pages and evidence, and follow relationships to other subjects. The record may be incomplete or wrong. The wiki is a starting point for understanding; when a conclusion matters, it is worth returning to the original evidence.

### How agents could work with the record

| Analytical operation | How the ontology and indexes help |
| --- | --- |
| **Find the right subject** | Resolve names and identifiers; distinguish the borrower, consolidated group and repayment source. Keep uncertain matches provisional rather than merge them. |
| **Retrieve the right context** | Use subject, objective and driver indexes to select claims, links, source passages, adverse findings, coverage and open questions. Search original text; treat automatically extracted graph links as proposals, not established findings. |
| **Discover and test** | Follow material economic and legal dependencies. Propose new links or checks; identify required inputs. Reuse existing facts where compatible; ask for missing inputs rather than guess. |
| **Calculate and challenge** | Use existing spreadsheets or approved models; retain inputs, result, margin and model version. Check reproducibility; agents interpret and specialists review. Do not build a new modelling engine by default. |
| **Update and revisit** | Record evidence and changes once; update views. Follow declared input and definition links and reopening triggers (A.4); retain previous dated results. |

**An LLM can move between the particular and the general.** It can bring knowledge from many fields to bear on a particular business and see connections a specialist might miss. This depends on the context it receives. The wiki retains local observations, unusual features and the reasoning behind findings, rather than just a generic summary. Agents can look beyond the immediate question as needed, within their access permissions.

### Example — a guarantee that may fail when needed

A lender asks whether a parent guarantee would cover a borrower’s cash shortfall. The subject index locates the guarantee, parent and borrower; the evidence index locates the signed terms and both sets of accounts. The agent follows dividend and intercompany funding links. It discovers that the parent depends on the borrower for much of its liquidity.

The guarantee may be legally enforceable, yet a shock to the borrower’s sales could reduce both its own cash and the parent’s dividend income. This calls for a joint cash-flow test, including timing, other creditors and transfer restrictions. The dependency is not proof of joint failure. The roadmap can suggest obtaining a parent cash-flow schedule, consulting counsel or exploring independent support; none needs to wait for the others.

**Formal inference is different from forming a hypothesis.** Software can find recorded obligations due within a period or flag an inconsistent total. It cannot infer willingness to pay from a contract. An LLM can suggest new patterns and investigations, but familiarity is not evidence. Discoveries outside the ontology can be retained with sources. Comparing analyses on the same deals can reveal missed risks, false inferences, review effort and token cost.

**The wiki needs less structure than the record.** Findings should remain independent of the model that produced them. People can choose how much to delegate, intervene directly or redirect agents through ordinary prompts, including preferences for reasoning, writing and collaboration. These preferences need not be built into the software. Evidence and access safeguards still apply; changes to shared rules need separate review. A lesson from one deal need not become a universal rule.

**Use the structure to direct attention, not to decide what is true.**

## Annex B — Reference standards for development

**Existing standards can save us from reinventing useful ideas.** A definition is worth adopting when it resolves a concrete ambiguity or supports a useful test. These are possible references, not required dependencies or claims of compliance. The common model should be developed independently; third-party material may be reused only where rights permit its intended use and distribution, with required attribution. Adopted versions and original reporting bases should be retained.

### Sources for the common model

| Foundation or standard | Potential use |
| --- | --- |
| **Accounting: IFRS [6]; XBRL [11]** | Reporting boundaries and comparable measures. Use XBRL’s information model and precision; define separate rules for maturity buckets and roll-forwards. Reconcile house measures to reported subtotals, following the IFRS 18 pattern. |
| **Economic transactions: REA [19]; Valueflows [24]** | Distinguish planned, promised and realised exchanges, resources and commitments; preserve different parties’ perspectives. |
| **FIBO [7]; GLEIF [12]; BODS [22]** | Financial and legal concepts, identifiers, consolidation, and ownership and control assertions. Borrow patterns, not entire models. |
| **AnaCredit [21]; ACTUS [8]; FINOS CDM [13]** | Separate loan contracts, instruments, counterparties and protection. Model contractual cash flows with ACTUS; use CDM for supported capital-market products such as hedges. |
| **ISO 4217 / 8601 [14]; SDMX [15]; UCUM [28]** | Consistent currency, time and unit codes; identify external data series by provider and series key rather than label alone. |
| **ISIC and CPC [16]; EU 2024/1728 [23]** | Index activities and products, not exclusive company types. Use connected-client criteria as prompts for dependence, not universal definitions of economic risk. |
| **IFC PS; HIPSO / JII [17]; GHG Protocol [20]; MDB additionality [25]** | Map tests to requirements and outcome definitions; distinguish impact targets, attribution, additionality and compliance. Preserve inventory boundaries. |
| **W3C OWL, PROV-O, SKOS, SHACL [9]; Web Annotation [26]** | Definitions, derivation and revision, indexes, data validation and precise source passages. A missing field is a record gap, not evidence of absence. |
| **Graph-based retrieval [18]** | Use linked evidence and relationships alongside text search. Generated summaries and links help discovery; they do not replace the record. |

**The IFC Performance Standards can serve as a reference index.** Individual claims and tests can be mapped to specific requirements and editions. Example B provides evidence relevant to PS2 (2012) on worker safety, but does not establish compliance with PS2 as a whole. Applicable obligations activate checks even without a recorded exposure; index membership itself does not. Unmapped requirements and gaps should remain visible; specialists assess compliance.

**Actual investigations are the test of adopted definitions.** No particular database is required.

**Standardise the language of discovery, not the shape of the world being discovered.**

Design references: [6] IFRS Foundation, Conceptual Framework; IFRS Accounting Taxonomy 2025, including IFRS 18 (ifrs.org/issued-standards/ifrs-taxonomy/). [7] FIBO (spec.edmcouncil.org/fibo/). [8] ACTUS, Fundamentals (actusfrf.org/methodology). [9] W3C (w3.org/TR/owl2-primer/; /TR/prov-o/; /TR/skos-reference/; /TR/shacl/). [10] H. A. Simon, The Architecture of Complexity (1962). [11] XBRL Open Information Model; Calculations 1.1 (xbrl.org/guidance/adopting-calc1-1/). [12] GLEIF, Level 2 RR-CDF 2.1 (gleif.org). [13] FINOS CDM (cdm.finos.org). [14] ISO 4217 and ISO 8601 (iso.org). [15] SDMX (sdmx.org/standards-2/). [16] UN Statistics Division, ISIC and CPC (unstats.un.org/unsd/classifications/Econ/). [17] IFC, Performance Standards on Environmental and Social Sustainability (2012), ifc.org/en/insights-reports/2012/ifc-performance-standards; HIPSO / Joint Impact Indicators. [18] Microsoft GraphRAG (microsoft.github.io/graphrag/). [19] ISO/IEC 15944-4:2015, Accounting and economic ontology (iso.org/standard/67199.html). [20] GHG Protocol (ghgprotocol.org/standards).
