# Bankability: the development wiki

How Bankability is built, and why. The pages below start from the problem, explain the approach with an example, and say what the framework and the tool do today and what is still open. This wiki is public and holds no deal: [How the wikis relate](explanations/how-the-wikis-relate.md) sets it beside the investment wiki of one deal. The reference pages, the assessment topics, the methodology paper and the decisions follow at the end. [README.md](README.md) says how the wiki is kept. The build writes this page.

## The problem

What an investment memorandum keeps and what it leaves out, and why that matters more once an AI assistant does the reading.

- [What an investment memorandum leaves out](explanations/the-problem.md): An investment team learns a great deal about a company before it decides whether to invest.

## How Bankability works

The framework, the record, the investment wiki and the next steps, and where people decide.

- [How Bankability works](explanations/how-bankability-works.md): An analyst shares what they have: a financing request, an extract from the annual report, the notes of a call.
- [What to investigate next](explanations/what-to-investigate-next.md): After each piece of work the useful question is what to find out next, and the answer depends on what has just been learned more than on any fixed order.
- [How the wikis relate](explanations/how-the-wikis-relate.md): Bankability involves four bodies of knowledge.

Reference: [Roadmap](reference/roadmap.md), [Stage](reference/stage.md), [Vocabulary](reference/vocabulary.md).

## Investigating investments

What has to be true, how an investigation develops, and what the evidence does and does not establish.

- [What needs to be true?](explanations/what-needs-to-be-true.md): A loan depends on several things being true at once, and they are not the same kind of statement.
- [How investigations develop](explanations/how-investigations-develop.md): An investigation starts from what is found and changes as more is learned: an answer decides which questions follow, a finding calls for a test, and an explanation from management raises questions of its own.
- [What does the evidence establish?](explanations/what-does-the-evidence-establish.md): A statement can be recorded accurately and still be unverified: the record shows that someone said it, where and when, and not that it is true.
- [From findings to decisions](explanations/from-findings-to-decisions.md): The assessment says what the evidence shows; a decision says what people do about it.

Reference: [Assessment and decision](reference/assessment-and-decision.md), [Assessment status](reference/assessment-status.md), [Discovery](reference/discovery.md), [Evidence quality](reference/evidence-quality.md), [Falsification](reference/falsification.md), [Human review](reference/human-review.md), [Information and inference](reference/information-and-inference.md), [Reassessment](reference/reassessment.md), [Reported only](reference/reported-only.md), [Risk signal](reference/risk-signal.md), [Source](reference/source.md), [Test](reference/test.md), [Test coverage](reference/test-coverage.md), [Testable statement](reference/testable-statement.md), [Types of check](reference/types-of-check.md).

## Understanding investments

Who and what is in a deal, how they relate, and what repayment depends on.

- [Understanding the investment](explanations/understanding-the-investment.md): Two companies in the same line of business can earn their cash, finance themselves and take on obligations quite differently, so the analysis starts by mapping this investment rather than by choosing a checklist for the type it appears to be.

Reference: [Analysis levels](reference/analysis-levels.md), [Analysis scope](reference/analysis-scope.md), [Entity](reference/entity.md), [Risk driver](reference/risk-driver.md), [Roles and relationships](reference/roles-and-relationships.md), [Sources of repayment](reference/sources-of-repayment.md).

## Due diligence framework

Assessment topics and checks, when a check is asked, how a risk is addressed, and how an institution adjusts the framework.

- [When is a check relevant?](explanations/when-is-a-check-relevant.md): A check applies to an investment for one of two reasons: something discovered about the business calls for it, or an applicable requirement does (paper, section 3).
- [Addressing risks](explanations/addressing-risks.md): Doing something about a risk changes what happens if things go wrong, and different measures change different things.
- [Adapting the framework](explanations/adapting-the-framework.md): Two lenders can agree on how to test whether a borrower survives a fall in its currency and still disagree on how deep a fall to assume, or on what they would do with the answer.

Reference: [Applicability](reference/applicability.md), [Assessment area](reference/assessment-area.md), [Check](reference/check.md), [Customising the framework](reference/customising-the-framework.md), [Data room](reference/data-room.md), [Dependencies between checks](reference/dependencies-between-checks.md), [Index and mapping](reference/index-and-mapping.md), [Initial screening](reference/initial-screening.md), [Materiality](reference/materiality.md), [Measurement](reference/measurement.md), [Mitigation measure](reference/mitigation-measure.md), [Requirement](reference/requirement.md), [Risk families](reference/risk-families.md).

## Knowledge and collaboration

How what is learned stays traceable and builds up, and how objectives other than repayment fit in.

- [How knowledge accumulates](explanations/how-knowledge-accumulates.md): An investigation produces two kinds of knowledge that need different handling: exact, sourced information that later work will rely on, and an understanding of the business that is written, argued and revised.
- [Objectives beyond repayment](explanations/beyond-repayment.md): Not every issue in an investment is a threat to repayment: a borrower can repay on time while it breaches its obligations to the people who work for it (paper, section 4).

Reference: [Context budget](reference/context-budget.md), [Limits of inference](reference/limits-of-inference.md), [Objective](reference/objective.md), [Record and wiki](reference/record-and-wiki.md).

## System design

The record, the views the tool writes, the validation, and the limits that keep the tool small.

- [How the system is built](explanations/system-design.md): Bankability is data and a small program: a due diligence framework written as plain YAML files, built into one file that any tool can read, and AIssociate, a command-line tool and a guide that let an AI assistant keep the record and the wiki of one deal.

Reference: [Test case](reference/test-case.md).

## Research and development

What the trials showed, what is open and what is proposed. A comment on an open question is welcome.

- [Open questions](explanations/open-questions.md): Several questions of method are unresolved, and some of them have held back parts of the design that the paper describes.
- [What a trial on a listed company taught](research/a-trial-on-a-listed-company.md): On 1 December 2026 the guide, the tool and the list were tried on a real listed company, from three public documents and with an invented loan.
- [What four trials show side by side](research/four-trials-side-by-side.md): On 2 December 2026 the folder of the latest trial was held against the folders of three earlier trials, each on a real company with an invented loan, and against the methodology paper.
- [What the pages propose](research/proposals-by-theme.md): This page counts by theme the proposals that stood on the pages of the assessment topics and on the reference pages on 1 December 2026.
- [What the rebuild of version 5.0.0 changed](research/rebuild-5-0-0.md): Every change that the rebuild of version 5.0.0 made to the claims and checks of the Bankability DDQ, claim by claim, each with the reason its AI assistant gave.
- [Reference standards](research/reference-standards.md): The reference standards are the outside standards that the paper names as possible sources of definitions for the common model.

## Reference

One concept, one assessment topic or one decision to a page.

### Vocabulary and concepts

- [Vocabulary](reference/vocabulary.md): The words that the framework, the tool, the guide and this wiki use, each with its meaning, its name in the files and the earlier word it replaced.
- [Analysis levels](reference/analysis-levels.md): Every assessment topic belongs to one of four analysis levels that are kept apart: the deal, each party on its own, the relationships, and the facility.
- [Analysis scope](reference/analysis-scope.md): The analysis scope is the set of entities, relationships, period and assumptions to which a finding or a check applies.
- [Applicability](reference/applicability.md): Applicability says whether a check is relevant to an entity of the deal, excluded, or still unresolved, and why.
- [Assessment and decision](reference/assessment-and-decision.md): The assessment says what the evidence shows about a testable statement, and the decision says what people do about it.
- [Assessment area](reference/assessment-area.md): An assessment area is one of the nine groups into which the framework sorts its assessment topics, in the order of a credit analysis.
- [Assessment status](reference/assessment-status.md): An assessment status says where an assessment topic stands for one entity, on the answers recorded so far.
- [Check](reference/check.md): A check says what needs to be known to examine a testable statement, and what evidence would establish it.
- [Context budget](reference/context-budget.md): The context budget is how much an AI assistant has to read to work on a deal.
- [Customising the framework](reference/customising-the-framework.md): The framework is customised at three levels: the base framework for everyone, the institution's adjustments for all its deals, and the deal's adjustments for one deal.
- [Data room](reference/data-room.md): The data room is an index that says where a document of the client belongs, by folder, sub-folder and slot.
- [Dependencies between checks](reference/dependencies-between-checks.md): A dependency between checks says how one check bears on another: whether it decides that the other applies, strengthens its evidence, sets its priority, or makes it wait.
- [Discovery](reference/discovery.md): A discovery check finds out what is in the deal and which checks apply to it.
- [Entity](reference/entity.md): An entity is one of the things a deal is made of: a company or public body, a person, a loan under review, a contract, an asset, a project or a group.
- [Evidence quality](reference/evidence-quality.md): Evidence quality says how strong and how recent the evidence behind an answer is, against what is ideal at the stage of the deal.
- [Falsification](reference/falsification.md): Falsification is testing a condition, assumption or target about this business by looking for the evidence that would show it to be false, instead of inferring the truth from the category the business belongs to.
- [Human review](reference/human-review.md): Human review is the record of who checked an answer, when and on what scope, kept apart from who wrote it.
- [Index and mapping](reference/index-and-mapping.md): An index is a way into the record from where a reader starts, and not another assessment.
- [Information and inference](reference/information-and-inference.md): The record keeps what a source says apart from what someone concludes from it.
- [Initial screening](reference/initial-screening.md): Initial screening is the set of checks that carry no condition and are asked of every deal.
- [Limits of inference](reference/limits-of-inference.md): A limit of inference marks a conclusion that the record seems to invite but that its evidence does not support.
- [Materiality](reference/materiality.md): Materiality says whether a risk matters for this deal: material, immaterial or uncertain.
- [Measurement](reference/measurement.md): A measurement is a value with its entity, definition, unit, date or period and reporting boundary.
- [Mitigation measure](reference/mitigation-measure.md): A mitigation measure is an action or arrangement that limits the damage if a risk comes true.
- [Objective](reference/objective.md): The objective of a testable statement is the aim or the obligation the statement is about, and whose it is.
- [Reassessment](reference/reassessment.md): Reassessment is looking at a result again because something it depends on has changed.
- [Record and wiki](reference/record-and-wiki.md): The record holds what is known about a deal, and the investment wiki explains what is understood and cites the record.
- [Reported only](reference/reported-only.md): Reported only is the mark on a favourable answer to a test that rests only on what a party says of itself, or only on evidence the check lists as stated.
- [Requirement](reference/requirement.md): A requirement is a law, a policy or a standard that the lender must meet, and it is the second reason for a check to apply.
- [Risk driver](reference/risk-driver.md): A risk driver is a price, a rate, a policy, a hazard or another external condition that several exposures share.
- [Risk families](reference/risk-families.md): The risk families are the eight broad headings under which the paper guides the search for risks.
- [Risk signal](reference/risk-signal.md): A risk signal is an observation that gives a reason to look more closely at a testable statement, such as an exposure, a concentration or a mismatch.
- [Roadmap](reference/roadmap.md): The Bankability roadmap is advice on what to investigate or improve next on a deal, drawn from the record and the investment wiki.
- [Roles and relationships](reference/roles-and-relationships.md): A relationship records how two entities of a deal relate, and a role is the end of a relationship.
- [Source](reference/source.md): A source is a document, a call, an email or a note that recorded information comes from.
- [Sources of repayment](reference/sources-of-repayment.md): The sources of repayment are what repayment of the loan depends on: a primary and a secondary source of repayment, each pointing at something in the structure of the deal.
- [Stage](reference/stage.md): A stage is a point in the life of a deal, from the first lead to exit, that sets an evidence target.
- [Test](reference/test.md): A test is a check whose answer can show a testable statement to be false, or evaluate it under explicit assumptions.
- [Test case](reference/test-case.md): A test case is a deal with what the tool must report on it and what must not be inferred from it.
- [Test coverage](reference/test-coverage.md): Test coverage says how much of a set a test has examined.
- [Testable statement](reference/testable-statement.md): A testable statement defines a condition, assumption or target that evidence or a specified model can challenge.
- [Types of check](reference/types-of-check.md): The type of a check is the part it plays in testing a testable statement.

### Assessment topics

The page of a topic says what its testable statement means, how its checks test it, what they cannot establish, and what is open.

#### The opportunity

- [Who is in the deal](assessment-topics/CAS_DISCOVERY_BORROWER_001.md): The lender relies on a map of the deal that leaves out no party, asset or contract that repayment depends on, and on a borrower that is the kind of party it is said to be.
- [The request](assessment-topics/CAS_DISCOVERY_INVESTOR_ROLE_001.md): The lender relies on a request it is allowed to meet, on uses it can check that pay out nobody already in the business, and on a fully funded plan.
- [Stage of the business](assessment-topics/CAS_DISCOVERY_LIFECYCLE_001.md): The lender relies on repayment that rests on the business as it runs today, or else on a planned step that is recorded and examined as a project.
- [Kind of business](assessment-topics/CAS_DISCOVERY_SECTOR_001.md): The lender relies on the business being what it is described as, because the description decides which checks apply and how every figure is read.
- [How the loan is repaid](assessment-topics/CAS_REPAYMENT_THESIS_001.md): The lender relies on knowing whose cash flow repays the loan, on a second source if it fails, and on the two not failing together.

#### Environment

- [Country](assessment-topics/CAS_COUNTRY_RISK_001.md): The lender relies on the country letting a sound business turn its earnings into payments to a lender abroad, and on the country's courts enforcing the lender's claim.
- [Power: tariff and regulation](assessment-topics/CAS_ENERGY_REGULATORY_001.md): The lender relies on a power project keeping the price it was granted for its electricity until the loan is repaid, or on being compensated when the tariff or the rules change.
- [Licences and regulation](assessment-topics/CAS_REGULATORY_001.md): The lender relies on the party having, in its own name, every licence, permit and concession its main business needs, for as long as the loan runs.
- [Sector and market](assessment-topics/CAS_SECTOR_MARKET_001.md): The lender relies on the party's market buying its output, through the life of the loan, at prices that still cover its cash costs and its debt service.

#### Business

- [Agribusiness: crop, supply and season](assessment-topics/CAS_AGRI_SUPPLY_001.md): The lender relies on an agribusiness still paying its debt through a poor harvest, produce that does not arrive, or a shipment that its market turns away.
- [Operating assets](assessment-topics/CAS_ASSET_CONDITION_001.md): The lender relies on each asset that carries repayment or secures the loan working until the last repayment, with its upkeep and replacement already in the projections.
- [Insurance](assessment-topics/CAS_COVERAGE_001.md): The lender relies on insurance to pay for a loss too large for the party to carry, such as the destruction of its plant or a large claim by others.
- [Construction](assessment-topics/CAS_ENERGY_CONSTRUCTION_001.md): The lender relies on the project that the loan pays for being built and working as designed before the first repayment, within the money already committed.
- [Power: generation and sale](assessment-topics/CAS_ENERGY_GENERATION_001.md): The lender relies on a power plant getting the energy the projections sell onto the grid, and on a buyer that must take that energy or pay for it.
- [Power: resource](assessment-topics/CAS_ENERGY_RESOURCE_001.md): The lender relies on a power project getting enough wind, sun, water or fuel to pay its debt service in full in every year of the loan, even in a year as poor as one in ten.
- [Feasibility](assessment-topics/CAS_FEASIBILITY_001.md): The lender relies on the project it pays for being built for its estimated cost and run as planned, with a technology that has already worked at that scale.
- [Inputs and suppliers](assessment-topics/CAS_INPUT_CONC_001.md): The lender relies on the party getting the inputs it cannot work without, at a price it can carry, until the loan is repaid.
- [Operations](assessment-topics/CAS_OPERATIONS_001.md): The lender relies on the party producing and delivering the volume, at the quality, that its projections assume.
- [Revenue and customers](assessment-topics/CAS_REVENUE_001.md): The lender relies on no one customer, contract or product carrying so much of the party's business that losing it, or not being paid by it, would stop debt service.

#### People and governance

- [Owners and control](assessment-topics/CAS_BENEFICIAL_OWNERSHIP_001.md): The lender relies on knowing the natural persons who ultimately own and control the party, through every step of the chain above it.
- [Board](assessment-topics/CAS_BOARD_001.md): The lender relies on a body other than management that must approve the party's borrowing, large investments and dealings with its owners, has at least one independent member and sees the figures each quarter.
- [Bank: supervision and governance](assessment-topics/CAS_FI_GOVERNANCE_001.md): Where the party is a bank or another lending institution, the lender relies on two things: its supervisor has no unresolved concern about it, and its risk control can stop a loan that the people who make its loans, or its owners, want.
- [Internal controls](assessment-topics/CAS_INTERNAL_CONTROLS_001.md): The lender relies on the party's cash and books being safe from any one person acting alone and unnoticed.
- [Integrity record](assessment-topics/CAS_KYC_AML_001.md): The lender relies on the party and the people who direct and manage it having no record of financial crime, and on the party having rules against bribery.
- [Litigation and disputes](assessment-topics/CAS_LITIGATION_001.md): The lender relies on no court case, claim or inquiry being able to take the cash or the assets that repay it.
- [Shareholders](assessment-topics/CAS_OWNERSHIP_001.md): The lender relies on the party's shareholders staying in control for the life of the loan, deciding together, and leaving in the business what it earns.
- [Political exposure](assessment-topics/CAS_PEP_001.md): The lender relies on any politically exposed person behind the party having wealth that can be explained, and on the business not living on what that person's office can give or take away.
- [Sanctions](assessment-topics/CAS_SANCTIONS_001.md): The lender relies on not lending to anyone under sanctions, nor being repaid from business with anyone under sanctions.
- [Source of the owners' funds](assessment-topics/CAS_SOURCE_OF_FUNDS_001.md): The lender relies on the owners' money in the business being theirs, from a named and lawful source that could have produced it.
- [Management](assessment-topics/CAS_SUCCESSION_001.md): The lender relies on managers who have led a business like this one before, and on the business carrying on if any one of them leaves.

#### Cash flow and debt

- [The accounts](assessment-topics/CAS_ACCOUNTS_001.md): The lender relies on the party's accounts as the record of its past results: audited by an independent firm without reservation, drawn up for the companies whose cash repays the loan, and showing profit that came in as cash.
- [Changes that need a cause](assessment-topics/CAS_CHANGES_001.md): The lender relies on knowing why the party's figures moved: every large change over the last three years has a cause that a document bears out.
- [Profitability](assessment-topics/CAS_COST_001.md): The lender relies on the party earning its margin from its ordinary business, and on that margin having held through the bad years as well as the good.
- [Existing debt](assessment-topics/CAS_DEBT_001.md): The lender relies on the party having paid its lenders as agreed, and on knowing everything the party already owes.
- [Cash flow against debt service](assessment-topics/CAS_DEBT_SERVICE_001.md): The lender relies on the party's own cash flow to pay the interest and principal on all its debt, this loan included, with room left over in a bad year.
- [Bank: capital](assessment-topics/CAS_FI_CAPITAL_001.md): The lender relies on a lending institution having enough capital to take the losses its loans are likely to bring without falling below what its regulator requires.
- [Bank: earnings](assessment-topics/CAS_FI_EARNINGS_001.md): The lender relies on a lending institution earning enough, year after year, to pay for its loan losses, even in a bad year, and still keep a profit that adds to its capital.
- [Bank: loan quality](assessment-topics/CAS_FI_PORTFOLIO_001.md): The lender relies on a lending institution's accounts showing the full losses in its loan book, and on no single sector or group of borrowers being able to cause a loss larger than its capital.
- [Projections and downside](assessment-topics/CAS_PROJECTIONS_001.md): The lender relies on a forecast whose assumptions can be traced to the party's own past, and on debt service still being paid when revenue, margin and timing turn out as bad as the party has already seen.
- [Tax](assessment-topics/CAS_TAX_STRUCTURE_001.md): The lender relies on the party having no tax bill that it has neither paid nor provided for, and on its cash flow not resting on a tax break that may end or be withdrawn before the loan is repaid.

#### Liquidity and financial risks

- [Financing given to customers and suppliers](assessment-topics/CAS_CLIENT_FINANCE_001.md): The lender relies on a business that lends to its customers or pays its suppliers and farmers in advance still paying its own debts when those borrowers repay as badly as they already have once, and the one owing most pays nothing.
- [Bank: funding and liquidity](assessment-topics/CAS_FI_LIQUIDITY_001.md): The lender relies on a bank or other lending institution having enough liquid money to pay depositors and its own lenders as they leave or fall due, in each currency, without a forced sale of its assets.
- [Currency risk](assessment-topics/CAS_FX_001.md): The lender relies on the party still servicing its debt after the currency it earns falls against the currencies of its debt, its inputs and its committed purchases.
- [Liquidity](assessment-topics/CAS_LIQUIDITY_001.md): The lender relies on the party having the cash to pay all it owes over the next twelve months, month by month, without having to borrow again.
- [Interest rate and price risk](assessment-topics/CAS_RATE_PRICE_RISK_001.md): The lender relies on the party still servicing its debt if interest rates rise or if the price of a commodity it holds or has sold forward moves against it.
- [Working capital](assessment-topics/CAS_WORKING_CAP_001.md): The lender relies on the party's stock and receivables being real, worth their value in the accounts and collected in time, and on the credit lines that finance them lasting through the busiest month.

#### Environmental, social and impact

- [Environment](assessment-topics/CAS_ENVIRONMENTAL_001.md): The lender relies on the party's operations leaving no environmental harm unremedied, and on its environmental record and duties never turning into a closed site, an unfunded clean-up or a liability that reaches the lender.
- [E&S screening](assessment-topics/CAS_ES_SCREENING_001.md): The lender relies on the deal holding no activity that an exclusion list binding on it forbids, and on its environmental and social risk being one the lender may take on.
- [Impact and additionality](assessment-topics/CAS_IMPACT_001.md): The lender relies on the loan adding something that commercial money would not, on its benefits being measurable, and on nothing it pays for breaking the lender's climate commitment.
- [Land and supply chain](assessment-topics/CAS_LAND_SUPPLY_CHAIN_001.md): The lender relies on the party holding its land securely and having taken it fairly, and on neither the land nor the supply of its main raw materials and goods being tied to forest clearing or to forced or child labour.
- [Development outcomes reached](assessment-topics/CAS_OUTCOME_TARGET_001.md): The lender relies on each development outcome agreed for the loan reaching its target by its date, measured as its baseline was.
- [Labour and community](assessment-topics/CAS_SOCIAL_001.md): The lender relies on the party treating its workers lawfully and safely and being at peace with its neighbours.

#### Relationships

- [Builder and operator](assessment-topics/CAS_BUILDER_OPERATOR_001.md): The lender relies on the firm that builds or runs the project to have done such work before, to be bound to do it here, and to pay or be replaced if it fails.
- [Completion support](assessment-topics/CAS_COMPLETION_SUPPORT_001.md): The lender relies on a sponsor or another giver who has promised to pay or to act if the project runs late or over budget, until it is proved complete.
- [Material contract](assessment-topics/CAS_CONTRACT_REVIEW_001.md): The lender relies on a contract that the business cannot do without giving the party what the projections count on, for as long as the loan runs.
- [Owner and group](assessment-topics/CAS_GROUP_LINK_001.md): The lender relies on the tie between an owner and the company it owns or sponsors: money comes down when the company is short, or cash comes up to an owner whose debt needs it, and none is drained.
- [The guarantee](assessment-topics/CAS_GUARANTEE_001.md): The lender relies on being able to claim the guaranteed amount from the guarantor, in full, as soon as the borrower fails to pay.
- [The guarantor's capacity](assessment-topics/CAS_GUARANTOR_CAPACITY_001.md): The lender relies on the guarantor having means of its own to pay the guaranteed amount in time once the borrower has failed.
- [Key customer](assessment-topics/CAS_OFFTAKER_CREDIT_001.md): The lender relies on a large customer buying and paying until the loan is repaid, or on the seller finding other buyers if it stops.
- [Other lenders](assessment-topics/CAS_OTHER_LENDERS_001.md): The lender relies on no other creditor of a party it counts on being able to take that party's cash or assets first, or force it into default, without the lender having a voice.
- [Support between projects](assessment-topics/CAS_PORTFOLIO_SUPPORT_001.md): The lender to one project relies on cash from a second project to cover a shortfall, paid before the owners take any.
- [Related parties](assessment-topics/CAS_RELATED_PARTY_001.md): The lender relies on the party it counts on not to lose cash or value to its owners, its managers and the companies they control.
- [Key supplier](assessment-topics/CAS_SUPPLIER_LINK_001.md): The buyer's production, and so its cash for repayment, relies on a supplier that keeps delivering, or on another source that takes over before production stops.
- [Support undertaking](assessment-topics/CAS_SUPPORT_UNDERTAKING_001.md): A support undertaking that is not a guarantee counts as a secondary source of repayment only when it binds its giver to a definite act that the lender can enforce in its own name until the loan is repaid.

#### The facility

- [Authorisation](assessment-topics/CAS_AUTHORIZATION_001.md): The lender relies on the party having given every approval that its own rules and the law call for, so that what it signs binds it.
- [Conditions and follow-up](assessment-topics/CAS_CONDITIONS_001.md): The lender relies on every point left open at approval being tied to a condition, a covenant or a dated action, and on each being met before the money moves or by its date.
- [Covenants](assessment-topics/CAS_COVENANT_DESIGN_001.md): The lender relies on its covenants to warn it before cash runs short, to let it stop drawings and call the loan, and to keep cash and assets inside the borrower until then.
- [Legal standing](assessment-topics/CAS_LEGAL_CAPACITY_001.md): The lender relies on each borrower and guarantor being a legal person that exists, is kept in order at its registry, is not in insolvency and has the power to take on what it signs.
- [Asset given as security](assessment-topics/CAS_SECURITY_ASSET_001.md): The lender relies on each asset given as security being the giver's to give, worth in a forced sale what the lender counts on, and open to the lender to take and sell.
- [Security in law](assessment-topics/CAS_SECURITY_LEGAL_001.md): The lender relies on the law letting each kind of security in the package be created, made to hold against other creditors and enforced, and on lenders having in fact enforced such security there.
- [Security package](assessment-topics/CAS_SECURITY_PACKAGE_001.md): The lender relies on the security, sold under pressure, bringing in enough to repay all it can be owed under the loan under review if the borrower's own cash flow fails.
- [Terms](assessment-topics/CAS_TERM_SHEET_001.md): The lender relies on each instalment of the loan falling due after the cash to pay it has come in, and on the loan being paid off from that cash by its final maturity.

### The methodology paper

- [The Methodology Behind the Bankability DDQ](methodology.md): This is the methodology paper, working draft v76 of 28 November 2026, put into Markdown word for word.
- [Feedback on the methodology paper](paper-feedback.md): What the work on the framework and the tool teaches about the methodology paper: what held up in practice, what was unclear or hard to apply, and what the paper could say differently.

### Decisions

In the order they were taken. A decision keeps the words of its date.

- [A small tool](decisions/a-small-tool.md) (decided, 2026-11-29): The tool never passes 3,000 lines of Python, and ideally stays well under.
- [Earlier choices that stand](decisions/earlier-choices.md) (decided, 2026-11-29): Four choices from earlier rounds stand, and are not reopened unless the owner asks.
- [The work feeds back into the paper](decisions/feedback-on-the-paper.md) (decided, 2026-11-29): After each change to the Bankability DDQ, the owner gets feedback on the methodology paper: what held up in practice, what was unclear or hard to apply, and what the paper should say differently.
- [An index and a mapping are the same kind of thing, in one folder](decisions/indexes-and-mappings-in-one-folder.md) (proposed, 2026-11-29): A mapping is an index: a way into the same claims and tests from somewhere else, such as a data room, a memo template or an outside framework.
- [A limit on unconditional checks](decisions/limit-on-unconditional-checks.md) (proposed, 2026-11-29): At most 220 checks of the common list carry no condition, so that the list grows by conditional checks only.
- [Limits on the list](decisions/limits-on-the-list.md) (decided, 2026-11-29): The common list holds at most 1,200 checks in at most 100 claims.
- [Most checks are conditional](decisions/most-checks-are-conditional.md) (decided, 2026-11-29): Most checks of the list are conditional: a check is not put in front of the AI assistant until something calls for it.
- [Names](decisions/names.md) (decided, 2026-11-29): The product is the AIssociate plugin.
- [One repository with two parts](decisions/one-repository-two-parts.md) (decided, 2026-11-29): Bankability and AIssociate live in one repository, as two visible parts: `bankability/` on one side, and the tool, the guide and the examples on the other.
- [The ontology stays small, in one flat folder](decisions/ontology-one-flat-folder.md) (proposed, 2026-11-29): `bankability/ontology/` holds the part of the ontology that is written down as data, which today is three lists: the kinds of subject, the types of link between subjects, and the kinds of source.
- [Regression cases come in two sets](decisions/regression-cases-in-two-sets.md) (proposed, 2026-11-29): The public set is invented deals in `examples/`, each with what the tool must report and what must not be inferred.
- [Saving the AI assistant's context is a goal of the design](decisions/saving-context.md) (decided, 2026-11-29): What the AI assistant has to read depends on what the deal needs now, not on how large the list or the record has grown.
- [The stages and the pillars stay with the DDQ](decisions/stages-and-pillars-stay-with-the-ddq.md) (proposed, 2026-11-29): `stages.yaml` and `pillars.yaml` stay in `bankability/ddq/`, with the checks.
- [The wiki of a deal stays as it is](decisions/the-deal-wiki-stays.md) (decided, 2026-11-29): The wiki of a deal changes only when a trial shows a problem: its pages, their sections, the parts the tool writes, and the guide's rules for writing them.
- [The methodology leads](decisions/the-methodology-leads.md) (decided, 2026-11-29): The methodology paper guides the list, and the list does not narrow the paper.
- [The methodology develops the ontology](decisions/the-ontology-follows-the-methodology.md) (decided, 2026-11-29): The ontology is not a project of its own, and it must not be overdone.
- [The parts stay tied](decisions/the-parts-stay-tied.md) (proposed, 2026-11-29): Some fields in the three lists of the ontology point at checks and at the data room, and they stay as they are.
- [The trials stay private](decisions/trials-stay-private.md) (decided, 2026-11-29): The trials on real companies are never committed.
- [A wiki of the development, with a page for every claim](decisions/development-wiki.md) (decided, 2026-11-30): The development of Bankability has a wiki of its own, with a page for every indicator and for many of the concepts.
- [A contradicted source reopens what else rests on it](decisions/a-contradicted-source.md) (proposed, 2026-12-01): When a fact gives way to a fact from another source that answers a check differently, each claim with a test that rests on the first source is to look at again.
- [A risk signal names the test that settles it](decisions/a-risk-signal-names-its-test.md) (decided, 2026-12-01): A check of the list can be a risk signal.
- [A check opens on what is discovered, not on the kind of credit](decisions/activation-by-feature.md) (decided, 2026-12-01): The paper asks that checks follow what is found in the business, wherever it is found, and not the category the deal appears to fit.
- [Coverage of a set is not built yet](decisions/coverage-is-not-built-yet.md) (proposed, 2026-12-01): An answer carries no coverage.
- [Human review waits for three answers](decisions/human-review-waits-for-three-answers.md) (proposed, 2026-12-01): Human review as a state of its own is designed and not built.
- [No check waits merely for another check](decisions/no-check-waits-for-another.md) (proposed, 2026-12-01): The list uses no `after`, and a check that waits can always be answered.
- [No wholesale regeneration](decisions/no-wholesale-regeneration.md) (decided, 2026-12-01): The list is not written anew: a change keeps every check and every ID.
- [The list is rebuilt from the wiki](decisions/the-list-is-rebuilt-from-the-wiki.md) (decided, 2026-12-01): Version 5.0.0 rebuilt every claim of the Bankability DDQ from its page in this wiki, so that the list follows the methodology paper: checks were updated, and new checks and new claims were created.
- [The memo index shows a deal by the parts of a memo](decisions/the-memo-index-is-the-outline-of-a-draft.md) (decided, 2026-12-01): The list comes with an index that maps every claim to a part of a credit memo.
- [The methodology paper is in the wiki, as Markdown](decisions/the-paper-is-in-the-wiki.md) (decided, 2026-12-01): The methodology paper is public, and stands in this wiki as one page in Markdown.
- [The type of a claim is in the list](decisions/the-type-of-a-claim-stays-a-reading.md) (decided, 2026-12-01): Each claim records its type, which is a necessary condition, a robustness claim or an outcome target, and its basis, which is observed or modelled.
- [Who is asked stays with the pillar](decisions/who-is-asked-stays-with-the-pillar.md) (proposed, 2026-12-01): `asked_of` stays on the pillar: the business and its money are asked once, of the perimeter, and governance of each legal entity.
- [The knowledge is the product, and a draft tests it](decisions/a-draft-tests-the-knowledge.md) (decided, 2026-12-02): What the list, the tool and the guide produce on a deal is the knowledge that a concept note or a proposal needs: the record, the wiki and the state of the checks.
- [One vocabulary for the framework, the tool and the wiki](decisions/one-vocabulary.md) (decided, 2026-12-09): The framework, the tool, the record, the guide and this wiki use one set of words, which the page Vocabulary gives.
- [Financing alternatives and investigations](decisions/financing-alternatives-and-investigations.md) (proposed, 2026-12-10): A proposal, not built: one investment could hold several financing structures that are under consideration, and an inquiry that runs across parties could have a status of its own.
