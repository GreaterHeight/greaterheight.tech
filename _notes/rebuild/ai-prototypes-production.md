::tldr
- Four widely cited studies agree that many AI initiatives stall between proof of concept and production, but they measure different things, so no single failure percentage should be treated as settled.
- The pattern in the research is consistent: unclear problems, weak data, technology-first thinking and missing infrastructure cause more failures than model quality.
- A prototype proves that a model can do something once. Production has to prove it can do it reliably, safely, affordably and inside a real workflow.
- In Nigeria, data-protection rules, the absence of a standalone AI law, thin local AI infrastructure and a developing national AI strategy all shape what "production" requires.
- The most reliable route to production is small and measurable: one workflow, an evaluation set built before launch, a human fallback, and monitoring from day one.
::end

Every AI team has seen the same scene. A prototype built in a fortnight impresses a room. Budget is approved. Six months later the project is still "nearly there", the people who sponsored it have moved on to other priorities, and the demo is the only version anyone has seen working.

This article looks at why that happens, using research from Gartner, MIT's NANDA initiative, S&P Global Market Intelligence and RAND. It also reads those studies critically, because the headline numbers are quoted far more often than they are examined. Then it turns to what we recommend: a practical route from prototype to production, adapted to the conditions Nigerian organisations face.

## the-prototype-is-not-the-product | The Prototype Is Not the Product

A prototype answers one question: can this approach work on this example? It is built on a clean sample, run by the person who built it, judged by an audience that wants it to succeed, and allowed to fail quietly without consequences.

Production answers a different question: will this work every day, for people who did not build it, on data nobody has cleaned, inside processes that were not designed around it, with a bill that someone must justify? The two questions share a technology and little else. Teams that treat production as "the prototype, but bigger" tend to discover that most of the work was never in the prototype.

## what-the-evidence-says | What the Evidence Says

Four sources are quoted most often. They are worth reading side by side, because each studies a different population and defines "failure" differently.

::table Four widely cited studies on AI projects that do not reach production
| Source | What it studied | Headline finding | Caveat to keep in mind |
| [Gartner (July 2024)](https://www.gartner.com/en/newsroom/press-releases/2024-07-29-gartner-predicts-30-percent-of-generative-ai-projects-will-be-abandoned-after-proof-of-concept-by-end-of-2025) | Generative AI projects, as a forecast | At least 30% will be abandoned after proof of concept by the end of 2025, due to poor data quality, inadequate risk controls, escalating costs or unclear business value | A prediction, not a measured outcome |
| [MIT NANDA, The GenAI Divide (2025)](https://campustechnology.com/articles/2025/08/26/mit-report-most-organizations-see-no-business-return-on-gen-ai-investments.aspx) | Enterprise generative AI, from 150 interviews, a survey of 350 employees and 300 public deployments | About 95% of pilots show no measurable profit-and-loss impact; only 5% of custom enterprise AI tools reach production | Modest sample; its sponsor may have an interest in the conclusion |
| [S&P Global Market Intelligence (2025)](https://www.spglobal.com/market-intelligence/en/news-insights/research/2025/10/generative-ai-shows-rapid-growth-but-yields-mixed-results) | A survey of over 1,000 respondents in North America and Europe | The share of companies abandoning most AI initiatives before production rose from 17% to 42%; the average organisation scrapped 46% of proofs of concept | The 42% and 46% describe different things |
| [RAND (August 2024)](https://www.rand.org/pubs/research_reports/RRA2680-1.html) | Interviews with 65 experienced AI practitioners | By some estimates more than 80% of AI projects fail, about twice the rate of IT projects without AI | The 80% is cited from other estimates; RAND's own contribution is the root-cause analysis |
::end

## reading-the-statistics-carefully | Reading the Statistics Carefully

It is tempting to pick the most dramatic number and build an argument on it. We would advise against that, for three reasons.

First, the definitions differ. The S&P Global figures illustrate this well: 42% is the share of companies that abandoned most of their AI initiatives, while 46% is the average share of proofs of concept that organisations scrapped. They are not interchangeable failure rates. Gartner's figure is a forecast about generative AI specifically. MIT's figure is about measurable profit-and-loss impact, which is a high bar and one that many successful productivity tools would also fail within a year.

Second, the samples are limited. The MIT report rests on interviews, a modest survey and public deployments, and [Fortune noted](https://fortune.com/2025/08/21/an-mit-report-that-95-of-ai-pilots-fail-spooked-investors-but-the-reason-why-those-pilots-failed-is-what-should-make-the-c-suite-anxious/) that the initiative behind it could have an incentive to present current methods as inadequate. As far as we could determine, none of these studies reports results specific to Nigerian organisations, so none tells you your own failure rate.

Third, "fail" and "abandon" are not the same as "waste". Retiring a pilot that tested an idea and found it unviable can be a good outcome. The problem is not that experiments end. It is that organisations often cannot say what they learned, or that a project ends only because attention drifted.

::box note How we use these numbers
We cite them to show a consistent direction, not to claim a precise Nigerian failure rate. The direction is the useful part: across different methods and populations, a large share of AI initiatives do not make the journey from pilot to dependable use, and the reasons overlap.
::end

## why-prototypes-fail-to-ship | Why Prototypes Fail to Ship

RAND's interviews identified five root causes. They are the most useful part of the research because they describe what to fix.

The first is that stakeholders misunderstand or miscommunicate the problem the AI is meant to solve, which RAND found to be the most common reason. The second is a lack of the data needed to train or ground an effective system. The third is a focus on the latest technology instead of the problem users have. The fourth is inadequate infrastructure to manage data and deploy finished models. The fifth is that the problem is too difficult for current AI, which, as the authors put it, is not a magic wand.

Notice what is missing from that list: the quality of the model. Gartner's reasons point the same way, naming data quality, risk controls, cost and business value. S&P Global's respondents named [cost, data privacy and security risks](https://www.ciodive.com/news/ai-project-fail-data-SPGlobal/742590/) as top obstacles. The MIT authors attribute stalled pilots to brittle workflows, weak contextual learning and misalignment with day-to-day operations, not to the intelligence of the models.

For a business leader, that is an encouraging finding. It means the causes are mostly within the organisation's control. For an engineering team, it is a warning that the hard part is rarely the part everyone is excited about.

## the-demo-environment-versus-production | The Demo Environment Versus Production

The gap between a demonstration and a dependable system is easiest to see side by side.

::table What changes between a prototype and a production AI system
| Dimension | Prototype | Production |
| Data | A clean sample chosen by the builder | Live data with gaps, duplicates, mixed formats and access rules |
| Users | The team and friendly stakeholders | People who did not build it and will use it in ways you did not plan |
| Quality measure | "It looked right in the demo" | A written evaluation set, scored on every change |
| Failure behaviour | Someone re-runs it | Defined fallbacks, human escalation and clear error messages |
| Cost | A small experiment budget | Per-request cost, scaling cost and a named budget owner |
| Security and privacy | Often deferred | Access control, logging, retention and a lawful basis for personal data |
| Operations | The builder watches it | Monitoring, alerting, an on-call owner and a retraining or update plan |
| Integration | Standalone interface | Connected to the systems and approvals where work actually happens |
::end

Most stalled projects are strong in the left column and thin in the right. Closing the gap is mostly ordinary engineering, which is why teams with strong software delivery habits tend to do better than teams with only strong data-science habits. The skills are different.

## data-readiness | Data Readiness: The Most Common Quiet Blocker

AI features inherit the quality of the data they touch. In Nigerian organisations, the practical problems are familiar: documents held as scanned images instead of searchable text, customer records duplicated across departments, spreadsheets acting as systems of record, and naming conventions that vary by branch. None of that stops a prototype built on twenty well-chosen files. All of it affects a system serving the whole company.

A data-readiness check before building should answer five plain questions. Where does the data live, and who owns it? Is it complete enough for the task? Is it permitted to be used for this purpose? How often does it change? And can it be reached by the system through an interface, not through someone's laptop? If the answers are vague, the first deliverable is not an AI feature. It is a data foundation, and our article on [data engineering for African enterprises](/insights/blog/data-engineering-african-enterprises/) covers how to build one.

::img /assets/images/ai/consulting/assessment.jpg | An AI readiness assessment framework laid out on a table, covering data infrastructure, governance, talent and use cases | Illustrative image: a readiness assessment looks at data, governance, skills and use cases before any model is chosen.

## integration-and-workflow-fit | Integration and Workflow Fit

A tool that sits beside the workflow gets used less than a tool inside it. If staff must copy information into a separate AI interface, then copy the answer back into the system of record, adoption will fall to the enthusiasts. The MIT findings, as reported, point to misalignment with daily operations as a recurring cause of stalled pilots.

That has a design consequence. Choose the first use case where the AI's output lands in a system people already use, and where a person already reviews the result. Examples include drafting a response inside a support tool, extracting fields from a document into a form that an officer then approves, or summarising a case file for a reviewer. These share a feature: the AI assists a decision and does not make it alone.

## evaluation-before-launch | Evaluation Before Launch

The single most effective habit we know is to write the test before the system. Collect a set of real examples, with the answers a competent human would give, and score every version of the system against them. It need not be large to be useful. Fifty well-chosen cases covering common requests, edge cases and deliberately awkward inputs will expose more than a month of informal testing.

An evaluation set does three things. It gives the team an honest definition of "good enough" before enthusiasm distorts it. It lets you change prompts, models or retrieval settings and see immediately whether the change helped. And it provides evidence for the sceptical executive who asks how you know it works. Without one, every discussion about quality becomes an argument about impressions.

For generative systems, include checks that matter in your setting: whether answers cite the right source document, whether the system declines to answer when it should, and whether it handles Nigerian names, places, currencies and mixed-language input correctly. Our article on [RAG pipelines in production](/insights/blog/rag-pipelines-production/) goes deeper on evaluating retrieval-based systems.

## cost-reliability-and-monitoring | Cost, Reliability and Monitoring

Gartner lists escalating costs among the reasons projects are abandoned, and cost surprises usually come from the same sources: usage that grows once a tool is liked, requests that are longer than assumed, and retries that nobody counted. Production planning should include a cost per request, an expected monthly volume and a ceiling that triggers a review, with budget alerts set before launch.

Reliability needs the same treatment. Models and external services fail, slow down and change. Production systems therefore need timeouts, retries, a defined fallback when the AI service is unavailable, and a way to switch models without rewriting the application. Once live, monitor quality as well as uptime: a sample of outputs reviewed by a person each week, tracked complaints, and the rate at which users override or correct the system. A rising override rate is often the first sign that something has drifted.

::img /assets/images/ai/production-assurance/monitoring.jpg | A printed AI system health report with latency, error and throughput charts beside a laptop showing production logs | Illustrative image: monitoring a production AI system, which is the work that begins after the demonstration ends.

## security-privacy-and-nigerian-compliance | Security, Privacy and the Nigerian Rules

AI systems frequently process personal data, and Nigeria's data-protection framework applies to them as it does to any other system. The Nigeria Data Protection Act 2023 is the main statute, and the Nigeria Data Protection Commission's General Application and Implementation Directive, issued on 20 March 2025, took effect on 19 September 2025, according to the [IAPP](https://iapp.org/news/a/from-principles-to-practice-operationalizing-nigerias-data-protection-act-through-the-gaid). The directive also governs cross-border transfers, which matters if your AI service is hosted or processed outside Nigeria. [DLA Piper's summary](https://privacymatters.dlapiper.com/2025/06/nigeria-ndpc-issues-gaid-key-compliance-insights/) notes that transfer instruments such as binding corporate rules and standard contractual clauses require the Commission's approval.

On AI-specific regulation, the [Digital Policy Alert](https://digitalpolicyalert.org/report/nigeria-ai-governance-approach) analysis states that Nigeria has not enacted a standalone AI law, that several legislative proposals are under discussion in the National Assembly, and that the National AI Strategy and related policy documents are non-binding. It also records that, in February 2025, the National Information Technology Development Agency (NITDA) issued guidelines on clearing IT projects for federal public institutions. If you sell to federal agencies, confirm with NITDA how those guidelines apply to your project before you commit to a delivery date.

The Nigerian National AI Strategy was [published on 19 September 2025](https://oecd.ai/en/dashboards/policy-initiatives/national-artificial-intelligence-strategy-nais) for the period 2025 to 2029, with three broad goals: economic growth and competitiveness, social development and inclusion, and technological advancement and leadership. It signals policy direction and public-sector priorities, but it does not by itself create obligations for private firms.

::box warn Not legal advice
We are technologists, not lawyers. This section summarises published commentary and may be out of date by the time you read it. Before processing personal data in an AI system, or sending it abroad, take advice from a qualified Nigerian data-protection lawyer and, where relevant, your sector regulator.
::end

Beyond compliance, the engineering basics apply: least-privilege access to data, logging of what the system saw and produced, retention limits, and a way to delete or correct a person's data on request. For generative systems, add controls against prompt injection and against the model revealing information the user is not entitled to see.

## infrastructure-and-hosting-in-nigeria | Infrastructure and Hosting Realities

Where the model runs affects latency, cost and compliance. Local AI-capable infrastructure is limited: [Techpoint](https://techpoint.africa/guide/ai-infrastructure-in-nigeria-gpu-gap/) reported that, until a 2026 launch, Nigeria had one AI-capable data centre against five in South Africa, and a [December 2025 Vanguard analysis](https://www.vanguardngr.com/?p=2791123) described AI-ready and hyperscale facilities as not yet available. Definitions differ between these reports, but both indicate that the heaviest workloads are likely to run on infrastructure outside the country today.

That does not mean everything must be hosted abroad. Many useful systems call a hosted model through an interface while keeping the sensitive data, the business logic and the audit trail in an environment you control. Others use smaller models that run on modest hardware. The decision depends on data sensitivity, volume and latency tolerance. Our companion article on [Africa's digital infrastructure](/insights/blog/african-infrastructure/) sets out the capacity, power and transfer rules behind this choice.

## a-production-readiness-path | A Production-Readiness Path

This is the sequence we recommend for moving a promising prototype toward production. It is intentionally narrow. Each step produces something a sponsor can inspect.

::steps
State the problem and the measure :: Write one sentence describing the user, the task and the outcome, and agree a number that will show improvement, such as minutes saved per case or reduction in rework. If the team cannot agree on this, stop and resolve it first.
Check data and permissions :: Confirm the data exists, is accessible by the system, is complete enough and may lawfully be used for this purpose. Record gaps and owners.
Build the evaluation set :: Collect real examples with expected answers, including hard cases, and fix the pass mark before tuning the system.
Constrain the first release :: Limit scope to one workflow and one user group. Keep a person in the loop for decisions and define what the system does when it is unsure.
Engineer for operation :: Add authentication, logging, cost limits, timeouts, fallbacks, monitoring and an on-call owner. This is the step most prototypes skip.
Pilot, measure and decide :: Run with a small group for a fixed period, compare results with the agreed measure, and decide in writing whether to scale, change or stop.
::end

## build-buy-or-partner | Build, Buy or Partner

Not every AI capability should be built from scratch. The right choice depends on how central the capability is to your advantage, how sensitive your data is and what skills you have in-house.

::table Comparing the three ways to deliver an AI capability (our assessment, not a measured benchmark)
| Option | Works best when | Main risk | What to insist on |
| Buy a ready-made product | The task is common and your data is not unusual | The product fits the demo but not your workflow | A trial on your own data and a written exit plan |
| Build in-house | The capability is core and you have engineering and data skills | Prototype success without operational discipline | A named owner, an evaluation set and a budget for running costs |
| Partner with a delivery firm | You need speed or skills you lack, and want a working handover | Dependence on the partner after launch | Documentation, training, code and data ownership terms, and a handover plan |
::end

We provide delivery services, so we have an interest in the third row. The test above applies to us as much as to anyone: ask any partner, including GreaterHeight, to show an evaluation approach, a monitoring plan and a handover plan before signing.

## warning-signs-a-project-is-stalling | Warning Signs a Project Is Stalling

Some signals appear well before a project is formally abandoned. If several of these are true, pause and reset.

::box warn Signals worth acting on
Nobody can state the success measure in a sentence. The demo has been shown more times than the system has been tested. The data owner has never been in the room. Costs have not been estimated beyond the pilot. There is no plan for what happens when the model is wrong. The sponsor has changed and the new one has not been briefed.
::end

None of these requires a technical fix. They need a decision, usually a small one, made early.

## where-ai-in-nigeria-is-heading | Where This Leaves Nigerian Organisations

Nigerian organisations are adopting AI in a setting that is moving quickly. The National AI Strategy sets direction. Talent programmes aim to enlarge the pool: the Digital Policy Alert report records that the strategy aims to equip 70% of the youth workforce with foundational AI competencies and that the government launched the Three Million Technical Talent programme in November 2023. Infrastructure is improving but thin. Regulation is developing.

In that environment the winning move is rarely the biggest. It is the first deployment that works reliably, earns trust and funds the next. Organisations that treat early projects as learning engines, with clear measures and honest reviews, will compound their advantage. Those that chase impressive demonstrations will keep producing them.

::quote A prototype shows what is possible. Production shows what is dependable. The distance between them is mostly engineering discipline, and discipline can be hired, trained and managed.
::end

If you have a prototype that has stalled, our [AI consulting team](/what-we-do/ai/consulting/) and [production assurance practice](/what-we-do/ai/production-assurance/) work with organisations to assess readiness and put the operating foundations in place.

::meta-row

::faq
Q: What percentage of AI projects fail to reach production?
A: There is no single reliable figure. Gartner forecast that at least 30% of generative AI projects would be abandoned after proof of concept by the end of 2025. S&P Global found that 42% of companies abandoned most of their AI initiatives, and that the average organisation scrapped 46% of proofs of concept. RAND cites estimates above 80% for AI projects generally. The studies use different definitions and, as far as we could determine, none reports results specific to Nigerian organisations.
Q: What are the most common reasons AI pilots stall?
A: RAND's interviews found five root causes: misunderstanding the problem to be solved, lacking the data needed, focusing on technology instead of the problem, inadequate infrastructure to manage data and deploy models, and choosing problems too difficult for current AI. Gartner adds poor data quality, weak risk controls, escalating costs and unclear business value. Model quality rarely tops the list.
Q: Does Nigeria have an AI law that applies to my project?
A: Nigeria has not enacted a standalone AI law, according to the Digital Policy Alert analysis, although proposals are under discussion and a non-binding National AI Strategy was published in September 2025. The Nigeria Data Protection Act 2023 and the 2025 implementation directive apply to AI systems that process personal data. We are not lawyers, so take advice from a qualified Nigerian data-protection lawyer.
Q: How long does it take to move an AI prototype to production?
A: It depends on the data, the integration and the risk. We would not quote a universal timescale. A narrow use case with ready data and a clear workflow can move much faster than a broad one needing new data pipelines, so scope control is the biggest lever. Agree a pilot period and a written decision point at the start, not at the end.
Q: Should we build our own AI system or buy one?
A: Buy when the task is common and your data is not unusual, build when the capability is central to your advantage and you have the skills to operate it, and partner when you need speed or missing skills with a proper handover. Whichever route you take, test on your own data, set a success measure first and plan for monitoring and running costs.
::end

::sources
- [Gartner, Gartner Predicts 30% of Generative AI Projects Will Be Abandoned After Proof of Concept By End of 2025 (29 July 2024)](https://www.gartner.com/en/newsroom/press-releases/2024-07-29-gartner-predicts-30-percent-of-generative-ai-projects-will-be-abandoned-after-proof-of-concept-by-end-of-2025)
- [Campus Technology, MIT Report: Most Organizations See No Business Return on Gen AI Investments](https://campustechnology.com/articles/2025/08/26/mit-report-most-organizations-see-no-business-return-on-gen-ai-investments.aspx)
- [Fortune, MIT report: 95% of generative AI pilots at companies are failing](https://fortune.com/2025/08/18/mit-report-95-percent-generative-ai-pilots-at-companies-failing-cfo/)
- [Fortune, an MIT report that 95% of AI pilots fail spooked investors](https://fortune.com/2025/08/21/an-mit-report-that-95-of-ai-pilots-fail-spooked-investors-but-the-reason-why-those-pilots-failed-is-what-should-make-the-c-suite-anxious/)
- [Computing, MIT report: 95% of corporate generative AI pilots fail to deliver returns](https://www.computing.co.uk/news/2025/ai/mit-report-95pc-corporate-generative-ai-pilots-fail?itc=refresh)
- [S&P Global Market Intelligence, generative AI shows rapid growth but yields mixed results (27 October 2025)](https://www.spglobal.com/market-intelligence/en/news-insights/research/2025/10/generative-ai-shows-rapid-growth-but-yields-mixed-results)
- [Fortune, AI fatigue is settling in as companies' proofs of concept increasingly fail (11 June 2025)](https://fortune.com/2025/06/11/ai-companies-employee-fatigue-failure/)
- [CIO Dive, AI project failure data from S&P Global](https://www.ciodive.com/news/AI-project-fail-data-SPGlobal/742590/)
- [RAND, The Root Causes of Failure for Artificial Intelligence Projects and How They Can Succeed (13 August 2024)](https://www.rand.org/pubs/research_reports/RRA2680-1.html)
- [ITPro, why are so many AI projects destined for failure (on RAND's 65 interviews)](https://www.itpro.com/software/development/why-are-so-many-ai-projects-destined-for-failure-inexperienced-staff-poor-technology-and-a-shoehorned-approach-to-agile-development-is-stifling-innovation)
- [OECD.AI Policy Navigator, Nigeria's National Artificial Intelligence Strategy](https://oecd.ai/en/dashboards/policy-initiatives/national-artificial-intelligence-strategy-nais)
- [Digital Policy Alert, Nigeria's AI governance approach](https://digitalpolicyalert.org/report/nigeria-ai-governance-approach)
- [IAPP, operationalising Nigeria's Data Protection Act through the GAID](https://iapp.org/news/a/from-principles-to-practice-operationalizing-nigerias-data-protection-act-through-the-gaid)
- [DLA Piper, Nigeria NDPC issues the GAID: key compliance insights](https://privacymatters.dlapiper.com/2025/06/nigeria-ndpc-issues-gaid-key-compliance-insights/)
- [Techpoint Africa, AI infrastructure in Nigeria and the GPU gap](https://techpoint.africa/guide/ai-infrastructure-in-nigeria-gpu-gap/)
- [Vanguard, Nigeria's digital public infrastructure hampered by data-centre shortage (24 December 2025)](https://www.vanguardngr.com/?p=2791123)
::end
