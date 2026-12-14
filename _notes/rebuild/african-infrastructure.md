::tldr
- Africa needs roughly USD 155 billion a year in infrastructure investment until 2040, against about USD 83 billion a year invested in 2016 to 2020, according to the OECD and the African Union Commission.
- In Sub-Saharan Africa the bigger connectivity problem is now use, not coverage: the GSMA reports a 66% usage gap against a 9% coverage gap, and affordability sits behind much of it.
- Nigeria passed 50% broadband penetration in November 2025 (51.97% by December) but missed the 70% target in its national broadband plan.
- Published estimates of Nigeria's live data-centre capacity range from about 40 MW to about 86 MW, with most facilities in Lagos, and grid power remains the constraint underneath all of it.
- The Nigeria Data Protection Act 2023 and its 2025 implementation directive make data-location and transfer decisions an architecture question, not a hosting afterthought.
::end

Most conversations about African digital infrastructure are conducted at the wrong altitude. Policy papers talk in billions of dollars and decades. Product teams talk about latency and uptime this quarter. The useful work sits between the two: understanding which infrastructure constraints will still bind in three years, which are loosening, and what that means for the systems you are designing now.

This article takes that middle position. It draws on published figures from the OECD, the African Union Commission, the GSMA, the Nigerian Communications Commission (NCC), the World Bank, the Nigeria Data Protection Commission (NDPC) and industry analysts, and it separates what those sources say from what we conclude. Where published estimates disagree, as they do on data-centre capacity, we show the range and say why you should treat any single number with care.

## why-infrastructure-is-a-business-question | Why Infrastructure Is a Business Question, Not a Policy Topic

If you run a software product, a bank, a logistics operation or a hospital group in Nigeria, infrastructure is not background. It decides what you can promise customers. A mobile app that needs a constant connection will fail in places where coverage drops. A platform hosted in a single city will go down when that city loses connectivity or power. A system that moves customer records abroad may need regulatory approval before it can do so.

The practical consequence is that infrastructure facts belong in architecture decisions, budgets and risk registers. They should not wait for a quarterly strategy offsite. The rest of this article is organised around the layers that matter most: the investment picture, connectivity, subsea capacity, data centres, power, cloud location and data protection.

## the-investment-gap-in-numbers | The Investment Gap in Numbers

The most carefully constructed recent estimate comes from the OECD and the African Union Commission. Their report, *Africa's Development Dynamics 2025*, puts the average annual infrastructure investment need at [USD 155 billion until 2040](https://www.oecd.org/en/publications/2025/10/africa-s-development-dynamics-2025_d153f2a8/full-report/overview_91d1fe96.html), equal to 5.6% of the continent's GDP in 2024. The same report finds that investment averaged about USD 83 billion a year between 2016 and 2020, or 3% of GDP, and says that reaching the higher level could add 4.5 percentage points to annual growth and more than double Africa's GDP by 2040.

The composition of that spending matters for anyone selling or relying on infrastructure services. According to the [OECD press release](https://www.oecd.org/en/about/news/press-releases/2025/11/increasing-annual-investment-in-infrastructure-by-usd-155-billion-could-double-africa-s-gdp-by-2040.html), governments account for 41% of infrastructure spending, bilateral and multilateral development partners fund 48%, and private capital accounts for only 11%. The report's executive summary adds that Africa's cost of commercial debt is at least 2.5 times higher than in OECD countries, and its cost of equity at least 1.6 times higher, and that private capital deals in African infrastructure fell from USD 1.8 billion in 2023 to USD 1.2 billion in 2024.

::table What the OECD and African Union Commission report says about African infrastructure investment
| Measure | Figure | What it tells a technology leader |
| Annual investment need to 2040 | USD 155 billion (5.6% of 2024 GDP) | The scale is large enough that delivery will be phased and uneven |
| Average annual investment, 2016 to 2020 | About USD 83 billion (3% of GDP) | Current spending covers about half the stated need |
| Government share of spending | 41% | Public budgets and sovereign debt limits shape timelines |
| Development partners' share | 48% | Donor and development-bank priorities steer where projects land |
| Private share | 11% | Commercial operators carry little of the build so far, so costs stay high |
| New build versus maintenance | 58% new, 42% maintenance | Keeping existing assets running is almost as large as building new ones |
::end

The last row deserves attention. Maintenance is 42% of the stated need. For a business, that is a reminder that infrastructure which exists today is not guaranteed to perform tomorrow, and that resilience planning should assume degradation, not only expansion.

## connectivity-coverage-versus-usage | Connectivity: The Gap Has Moved From Coverage to Usage

For years the connectivity conversation was about towers and fibre. The newer data points somewhere else. The GSMA's 2025 report found that [4.7 billion people, 58% of the world's population, use mobile internet](https://gsma.com/newsroom/press-release/gsma-calls-for-renewed-focus-on-closing-the-usage-gap-as-more-than-3-billion-people-remain-offline-despite-available-mobile-internet-services/) on their own device, and that 3.4 billion people remained unconnected in 2024. Most of those are inside the footprint of a network but not using it. The 2025 edition reported that Sub-Saharan Africa had only 25% of its population using mobile internet and a coverage gap of 10%. A summary of the [2026 edition](https://www.telefonica.com/en/communication-room/blog/coverage-usage-gsma-state-mobile-connectivity-2026/) puts the region's usage gap at 66% and its coverage gap at 9%, compared with 21% and 1% in Europe and Central Asia.

In plain terms: building more towers will help at the edges, but the larger share of unconnected people already live where a signal exists. The barrier is cost and capability. The GSMA data reported by [BusinessDay](https://businessday.ng/technology/article/rising-smartphone-taxes-data-costs-threaten-300bn-opportunity/) says a basic internet-enabled device costs 87% of the average monthly income of the poorest 20% in Sub-Saharan Africa, and it identifies smartphone taxes, spectrum fees and data prices as drivers of the gap.

For Nigeria specifically, the GSMA analysis summarised by [The Guardian Nigeria](https://guardian.ng/technology/130m-nigerians-lack-mobile-internet-access/) ranks the country among the top 20 by absolute usage gap and reports that about 130 million Nigerians are not connected. That sits alongside a regulator figure of 112.67 million broadband subscriptions. The two are not contradictory, because subscriptions count connections, and one person can hold several, while the GSMA counts people. The distinction matters whenever you size a market from subscription data.

::box note What this means for product design
If a large share of your potential users sit inside coverage but outside usage, your product competes on data cost and device capability as much as on features. Lightweight pages, small payloads, resumable uploads and offline-tolerant flows are not a courtesy to rural users. They are how you reach the urban majority who ration data.
::end

## nigeria-broadband-progress-and-the-missed-target | Nigeria's Broadband Progress and the Missed Target

The NCC's December 2025 figures, reported by [BusinessDay](https://businessday.ng/?p=1081613), show 179.64 million active mobile subscriptions, 112.67 million broadband subscriptions and broadband penetration of 51.97%, up from 50.58% in November. Fourth-generation networks accounted for 52.95% of connections. [Nairametrics](https://nairametrics.com/2025/12/25/broadband-penetration-crosses-50-in-november-as-nigeria-misses-target/) reported that penetration crossed 50% for the first time in November 2025, up from 44.43% at the end of 2024, and that this still fell short of the 70% target in the National Broadband Plan 2020 to 2025.

Network operators also invested. The NCC chief executive said that more than USD 1 billion of industry investment in 2025 produced more than 2,850 new sites, and [Mobile Europe](https://www.mobileeurope.co.uk/?p=48535) reported 4G population coverage of around 85%. [BusinessDay](https://businessday.ng/technology/article/nigeria-telecom-investment-rebounds-in-2025-but-service-gaps-persist/) added that median 4G download speeds rose about 24% to roughly 20 megabits per second, while noting that service quality problems persist. Demand is rising faster than headline penetration: the [Guardian](https://guardian.ng/?p=2779014) reported that data consumption passed 13.2 million terabytes in 2025, about 35% more than in 2024.

Two readings of these numbers are both defensible. The optimistic reading is that penetration grew by about 7.5 percentage points during 2025 and investment returned. The cautious reading is that a national plan missed its headline target by roughly 18 percentage points, and that heavier data use on networks that are still being expanded means quality will vary by location and time of day. We plan on the cautious reading and are pleased when the optimistic one proves right.

## subsea-cables-and-international-capacity | Subsea Cables and International Capacity

International bandwidth reaches Nigeria through undersea cables landing at Lagos. The most significant recent change is the 2Africa system. [Meta announced in November 2025](https://engineering.fb.com/2025/11/17/connectivity/core-2africa-system-completion-future-connectivity/) that the core 2Africa infrastructure was complete, describing it as the world's longest open-access subsea cable system, with the Pearls extension scheduled for 2026 to bring the full system to 45,000 kilometres. On the West segment, which lands in Nigeria among other countries, Meta reports 21 terabits per second per fibre pair. [Vodafone](https://www.vodafone.com/news/newsroom/technology/2-africa-a-milestone-for-africa-and-for-global-connectivity) says the cable broadly doubles the internet capacity available to the continent, and [Data Center Dynamics](https://datacenterdynamics.com/en/news/2africa-cable-lands-in-nigeria) reported that it landed in the Lekki area of Lagos.

Capacity at the subsea layer is therefore less likely to be the binding constraint for Nigerian businesses over the next few years than it was a decade ago. The constraints sit further inland: the terrestrial networks that move traffic from the coast to users, the data centres that terminate and host it, and the power that runs both.

Two cautions apply. First, headline capacity figures differ by source and by what they measure (per fibre pair, per system, design capacity versus lit capacity), so avoid quoting a single number without its definition. Second, more cables improve resilience only if your own traffic is not routed through a single landing, a single carrier or a single data-centre campus. Subsea redundancy does not protect an application whose entire stack sits in one building.

::img /assets/images/enterprise/iot/iot-deployment.jpg | Two technicians fitting a wireless network unit to an exterior wall at an industrial site | Illustrative image: network equipment being installed on site. Capacity on the coast only helps users if the last kilometres of network are built and maintained.

## data-centres-how-much-capacity-exists | Data Centres: How Much Capacity Actually Exists

Ask five analysts how much data-centre capacity Nigeria has and you will receive five answers. That is not carelessness. Capacity can be counted as live or planned, as IT load or total facility power, and for colocation only or including enterprise and telecom-operator rooms. The published estimates we found are set out below.

::table Published estimates of Nigeria's data-centre capacity and concentration (as reported between September 2025 and February 2026)
| Source | Capacity figure | Concentration in Lagos | Note |
| [ResearchAndMarkets (October 2025)](https://www.businesswire.com/news/home/20251016429781/en) | About 86 MW existing; more than 320 MW upcoming | Over 85% of upcoming capacity | Describes almost a fourfold expansion if all projects complete |
| [TechCabal Insights (September 2025)](https://insights.techcabal.com/can-nigerias-data-centres-power-africas-ai-future/) | 26 verified facilities in five states; about 124 MW including design specifications | 77% of facilities | Includes 18 live colocation sites; the 124 MW figure adds design specifications for planned sites |
| [Estate Intel via Nairametrics (December 2025)](https://nairametrics.com/2025/12/16/data-centres-emerge-fastest-growing-real-estate-asset-in-lagos-report) | 78.6 MW in Lagos across 20+ facilities; 146.5 MW+ under development | Lagos only | Projects Lagos above 218 MW by 2030 |
| [Vanguard (December 2025)](https://www.vanguardngr.com/?p=2791123) | About 21 operational centres, around 40 MW against a stated need of 600 MW | Over 90% of facilities | Reports no AI-ready or hyperscale facilities yet |
::end

Read together, the estimates agree on three things. Capacity is small relative to the size of the economy. It is concentrated in Lagos. And a substantial pipeline is under construction. They disagree on the baseline by a factor of about two. For planning, we use "tens of megawatts, mostly in Lagos, growing quickly if projects complete".

A further point comes from the [Intelpoint](https://intelpoint.co/?p=8259) analysis of live capacity: a handful of operators hold a large share, with the leading provider at 13.5 MW across two facilities, followed by operators at 10 MW and 8.8 MW, while many other sites run below 2 MW. For an enterprise buyer, that means the number of genuinely large, carrier-neutral, resilient facilities is small, and your choices are fewer than the facility count suggests.

Pipelines are not capacity. Projects announced in a press release become live capacity only after finance closes, equipment arrives, power is secured and customers sign. We treat announced megawatts as an indicator of direction, not as inventory to plan against.

## power-the-constraint-underneath-everything | Power: The Constraint Underneath Everything

Every layer above depends on electricity. The World Bank states that [nearly 600 million people in Sub-Saharan Africa live without electricity](https://www.worldbank.org/en/programs/energizing-africa/faq), close to 83% of the world's unelectrified population, and describes Mission 300, the World Bank and African Development Bank initiative to connect 300 million people by 2030. The Bank's [March 2026 announcement](https://www.worldbank.org/en/news/press-release/2026/03/31/mission-300-launches-private-sector-council-to-boost-electricity-access-and-job-creation-in-africa) reported 44 million people connected since the launch in 2024, and [Daily Maverick](https://www.dailymaverick.co.za/article/2026-06-18-mission-300-flips-the-switch-for-50-million-africans-but-harder-work-lies-ahead/) later reported more than 50 million across 40 countries by June 2026.

Nigeria's grid illustrates the gap between nameplate and delivery. [AllAfrica](https://allafrica.com/stories/202511120059.html), citing the national grid operator, reported installed generation capacity of 13,625 MW with typically only about 5,200 MW available, and a record of 5,801 MW reached briefly in March 2025. Data-centre operators handle this with on-site generation, batteries and dedicated supply arrangements, which adds cost and complexity that customers eventually pay for.

For your own systems, power problems appear in three forms: complete outages, voltage instability that damages equipment, and the hidden cost of running backup generation. Each has a design response, from battery-backed edge devices to graceful degradation when a branch office loses power, and the next sections return to them.

## cloud-regions-and-where-your-data-lives | Cloud Regions and Where Your Data Actually Lives

Nigerian enterprises adopting cloud services must decide where workloads run. The [Vanguard](https://www.vanguardngr.com/?p=2791123) analysis reported hyperscale facilities in Nigeria as still two to three years away, and [Techpoint](https://techpoint.africa/guide/ai-infrastructure-in-nigeria-gpu-gap/) reported that until a 2026 launch Nigeria had one AI-capable data centre against five in South Africa. These two sources do not use identical definitions, so treat them as a direction of travel: local capacity for the heaviest cloud and AI workloads is thin, and large global cloud providers have so far served the continent from regions outside Nigeria. Check each provider's current region list before you commit, because it changes.

The decision therefore has three practical branches: host in a global cloud region outside Nigeria and accept the latency and legal consequences; host with a Nigerian colocation or cloud provider and accept a smaller service catalogue; or split by data class, with regulated or sensitive data kept local and elastic, non-sensitive workloads placed abroad. In our view, the third option is where most mature organisations end up, because it matches control to risk instead of treating all data alike. It is a view, not a rule.

## data-protection-and-residency-rules | Data Protection and Cross-Border Transfers

Where data lives is also a legal question. The Nigeria Data Protection Act 2023 is the primary statute, and the NDPC issued its General Application and Implementation Directive (GAID) on 20 March 2025. According to the [IAPP](https://iapp.org/news/a/from-principles-to-practice-operationalizing-nigerias-data-protection-act-through-the-gaid), the directive took effect on 19 September 2025 and expressly replaced the Nigeria Data Protection Regulation 2019.

On cross-border transfers, [DLA Piper](https://privacymatters.dlapiper.com/2025/06/nigeria-ndpc-issues-gaid-key-compliance-insights/) reports that the GAID sets out the factors the Commission considers for adequacy decisions but does not list approved countries, and that organisations relying on instruments such as binding corporate rules and standard contractual clauses must obtain the Commission's approval. The [Digital Policy Alert](https://digitalpolicyalert.org/event/33614-data-protection-commissions-general-application-and-implementation-directive-including-cross-border-data-transfer-regulation-ndpcndp-act-gaid012025-enters-into-force) summary states that transfers are permitted only under conditions such as adequacy decisions, approved transfer instruments or other lawful bases under sections 41 to 43 of the Act. The primary text is the [NDPC's published directive](https://ndpc.gov.ng/wp-content/uploads/2025/07/NDP-ACT-GAID-2025-MARCH-20TH.pdf), including its Schedule 5 guidance on cross-border transfer.

::box warn Not legal advice
We are technologists, not lawyers. The paragraphs above summarise published commentary on the law as of the date of this article, and the position can change as the NDPC issues further guidance. Before you move personal data of Nigerian data subjects outside the country, take advice from a qualified Nigerian data-protection lawyer and, where relevant, your sector regulator.
::end

From an engineering point of view, the safe habit is to classify data early. Know which datasets contain personal data, which are sensitive, where backups and analytics copies go, and which vendors process them. That inventory takes days when you do it at design time and months when a regulator asks for it.

## what-this-means-for-architecture-decisions | What This Means for Architecture Decisions

The infrastructure facts above translate into a short list of design stances. These are our views, formed through delivery work for Nigerian organisations. They are not universal rules, and your context may justify a different choice.

::table Infrastructure constraints and the design response we recommend most often
| Constraint | Evidence | Design response | Trade-off |
| Usage gap and data cost | 66% usage gap in the region; device cost 87% of income for the poorest fifth | Lean payloads, compression, resumable transfers, offline-first mobile flows | More engineering effort on sync and conflict handling |
| Quality variance on 4G | Penetration grew but service quality problems persist | Timeouts and retries designed for slow links; avoid chatty APIs | Slightly more complex client code |
| Concentration in Lagos | 77% to over 90% of facilities, depending on source | Secondary site or region; tested failover; avoid a single-city dependency | Added hosting cost and operational discipline |
| Grid availability | About 5,200 MW typically available of 13,625 MW installed | Battery-backed edge devices; graceful degradation; generator-aware runbooks | Capital and fuel cost at branches and offices |
| Thin local hyperscale capacity | No hyperscale facilities yet, per December 2025 reporting | Split by data class; keep regulated data local, elastic workloads elsewhere | Two environments to secure and monitor |
| Transfer rules | GAID in force since 19 September 2025 | Data inventory; transfer mechanism chosen before go-live | Legal review adds lead time |
::end

::box ok A useful test
For any system you are about to build, ask three questions. What happens when the connection drops for ten minutes? What happens when the facility hosting it loses power for an hour? Where would a regulator say the personal data is? If the answers are not written down, the design is not finished.
::end

## a-practical-sequence-for-technology-leaders | A Practical Sequence for Technology Leaders

The following sequence is the one we recommend to leaders who ask how to translate infrastructure realities into plans. It is deliberately modest, because the aim is a decision record that can be defended, not an impressive document.

::steps
Map your dependencies :: List every system that must stay available, then trace each to its network path, hosting site, power source and carrier. Most organisations find at least one hidden single point of failure in this exercise.
Classify your data :: Mark datasets as personal, sensitive, regulated or public, and record where each is stored, backed up and processed, including by vendors.
Set recovery targets in business terms :: Agree how long each service may be unavailable and how much data may be lost, then compare those targets with what your current hosting and connectivity can deliver.
Design for degraded modes :: Decide what each application does on a poor link or a power loss: queue, cache, switch to read-only or fail clearly. Test it with real throttling, not assumptions.
Choose hosting by data class :: Place regulated and sensitive data where you can demonstrate compliance, and place elastic workloads where capacity and cost serve you best.
Review quarterly :: Capacity, cable and regulatory facts here move faster than annual planning cycles. Put a short review in the calendar and assign an owner.
::end

GreaterHeight provides cloud, data and software engineering services, so we have an interest in the work this article describes. We have tried to separate what the published evidence shows from what we recommend, and you should test our suggestions against your own requirements and a second opinion.

::img /assets/images/cloud-solutions/architect-review.jpg | A technology architect sketching a cloud assessment diagram on paper at a desk | Illustrative image: an architecture review, where residency, latency and resilience choices are made.

## what-to-watch-over-the-next-24-months | What to Watch Over the Next 24 Months

Several indicators will tell you whether constraints are loosening faster than the cautious reading suggests. They are cheap to track and worth assigning to someone.

::table Indicators worth tracking and why each matters
| Indicator | Where to find it | Why it matters |
| Broadband penetration and 4G share | NCC monthly subscriber data | Shows whether the usage gap is closing in Nigeria |
| Live data-centre capacity, not announced capacity | Operator announcements verified by independent mapping | Separates delivered megawatts from press-release megawatts |
| Hyperscale or AI-capable facility launches in Nigeria | Provider announcements and independent reporting | Changes the local-versus-abroad hosting decision |
| Pearls extension and further cable landings | Consortium announcements | Affects international capacity and routing diversity |
| NDPC adequacy decisions and approved transfer instruments | NDPC publications | Determines how simple cross-border hosting becomes |
| Mission 300 connection progress | World Bank progress reporting | A proxy for broader electrification trends across the region |
::end

## what-we-would-not-conclude | What We Would Not Conclude From the Data

It is tempting to turn these figures into a single story, either of rapid transformation or of persistent failure. The evidence supports neither. Investment needs are large and spending has been below them. Connectivity is expanding, and most of the remaining gap is about affordability. Capacity in data centres is growing from a small base and is concentrated in one city. Power remains the weakest link. Regulation has become clearer and stricter.

We would also avoid two specific inferences. First, we would not infer that announced projects will be delivered on schedule, since the history of infrastructure programmes suggests slippage. Second, we would not infer that a global cloud provider's absence from Nigeria means local hosting is the better choice for every workload. The right answer depends on the data, the users and the risk.

::quote Infrastructure facts change slowly and then suddenly. The organisations that cope best are the ones that wrote down their assumptions, so they can see which assumption just moved.
::end

If you are planning a platform, a migration or an AI deployment and want these constraints reflected in the architecture from the start, our [cloud migration practice](/what-we-do/data/cloud-migration/) and [cloud solutions team](/what-we-do/data/cloud-solutions/) work through exactly this assessment with clients, and our article on [why cloud migrations fail](/insights/blog/why-cloud-migrations-fail/) covers the related delivery traps.

Unreliable power and connectivity also shape factory projects. Our guide to [industrial IoT for Nigerian manufacturing](/insights/blog/industrial-iot-nigerian-manufacturing/) shows how to design monitoring systems that keep collecting data through outages.

::meta-row

::faq
Q: How much does Africa need to invest in infrastructure each year?
A: The OECD and the African Union Commission estimate an average annual need of USD 155 billion until 2040, equal to 5.6% of Africa's GDP in 2024. Investment averaged about USD 83 billion a year, or 3% of GDP, between 2016 and 2020. The report says reaching the higher level could more than double Africa's GDP by 2040.
Q: Is the main barrier to internet use in Nigeria coverage or cost?
A: Evidence points more to use than coverage. The GSMA reports a 66% usage gap against a 9% coverage gap across Sub-Saharan Africa, and finds that a basic internet-enabled device costs 87% of average monthly income for the poorest 20% in the region. Nigeria is among the top 20 countries by absolute usage gap, so product and pricing decisions matter as much as network build-out.
Q: How big is Nigeria's data-centre capacity?
A: Published estimates differ because they count different things. Reports between September 2025 and February 2026 range from about 40 MW to about 86 MW of operational capacity, with 21 to 26 facilities depending on the source. Most facilities are in Lagos, and several analysts report a large pipeline of planned capacity that has not yet been delivered.
Q: Can a Nigerian company host personal data in a cloud region outside Nigeria?
A: Possibly, but transfers are regulated. The Nigeria Data Protection Act 2023 and the 2025 implementation directive permit cross-border transfers under conditions such as adequacy decisions, Commission-approved transfer instruments or other lawful bases. We are not lawyers, so take advice from a qualified Nigerian data-protection lawyer before moving personal data abroad.
Q: What should a technology leader do first about infrastructure risk?
A: Map every critical system to its network path, hosting site, power source and carrier, then classify the data it handles. That exercise usually exposes hidden single points of failure and clarifies which workloads can move and which must stay local. Everything else, from failover design to hosting choices, builds on it.
::end

::sources
- [OECD and African Union Commission, Africa's Development Dynamics 2025: overview](https://www.oecd.org/en/publications/2025/10/africa-s-development-dynamics-2025_d153f2a8/full-report/overview_91d1fe96.html)
- [OECD, press release on raising infrastructure investment to USD 155 billion](https://www.oecd.org/en/about/news/press-releases/2025/11/increasing-annual-investment-in-infrastructure-by-usd-155-billion-could-double-africa-s-gdp-by-2040.html)
- [OECD, Africa's Development Dynamics 2025: executive summary](https://www.oecd.org/en/publications/africa-s-development-dynamics-2025_c2b40285-en/full-report/executive-summary_f2b82b49.html)
- [GSMA, press release on the State of Mobile Internet Connectivity 2025 (9 September 2025)](https://gsma.com/newsroom/press-release/gsma-calls-for-renewed-focus-on-closing-the-usage-gap-as-more-than-3-billion-people-remain-offline-despite-available-mobile-internet-services/)
- [Telefonica, summary of the GSMA State of Mobile Internet Connectivity 2026](https://www.telefonica.com/en/communication-room/blog/coverage-usage-gsma-state-mobile-connectivity-2026/)
- [BusinessDay, report on GSMA findings on smartphone taxes and data costs](https://businessday.ng/technology/article/rising-smartphone-taxes-data-costs-threaten-300bn-opportunity/)
- [The Guardian Nigeria, report on the GSMA usage gap in Nigeria](https://guardian.ng/technology/130m-nigerians-lack-mobile-internet-access/)
- [BusinessDay, NCC December 2025 subscriber data and 2025 investment](https://businessday.ng/?p=1081613)
- [Nairametrics, broadband penetration crosses 50% as Nigeria misses target](https://nairametrics.com/2025/12/25/broadband-penetration-crosses-50-in-november-as-nigeria-misses-target/)
- [BusinessDay, Nigeria telecom investment rebounds in 2025 but service gaps persist](https://businessday.ng/technology/article/nigeria-telecom-investment-rebounds-in-2025-but-service-gaps-persist/)
- [Mobile Europe, report on NCC 2025 network figures](https://www.mobileeurope.co.uk/?p=48535)
- [The Guardian Nigeria, Nigeria connects 10.3m users and data consumption in 2025](https://guardian.ng/?p=2779014)
- [Meta Engineering, completion of the core 2Africa system](https://engineering.fb.com/2025/11/17/connectivity/core-2africa-system-completion-future-connectivity/)
- [Vodafone, 2Africa milestone announcement](https://www.vodafone.com/news/newsroom/technology/2-africa-a-milestone-for-africa-and-for-global-connectivity)
- [Data Center Dynamics, 2Africa cable lands in Nigeria](https://datacenterdynamics.com/en/news/2africa-cable-lands-in-nigeria)
- [TechCabal Insights, Can Nigeria's data centres power Africa's AI future?](https://insights.techcabal.com/can-nigerias-data-centres-power-africas-ai-future/)
- [ResearchAndMarkets via Business Wire, Nigeria colocation portfolio analysis (October 2025)](https://www.businesswire.com/news/home/20251016429781/en)
- [Nairametrics, data centres as the fastest-growing real estate asset in Lagos](https://nairametrics.com/2025/12/16/data-centres-emerge-fastest-growing-real-estate-asset-in-lagos-report)
- [Vanguard, Nigeria's digital public infrastructure hampered by data-centre shortage](https://www.vanguardngr.com/?p=2791123)
- [Intelpoint, live data-centre capacity in Nigeria](https://intelpoint.co/?p=8259)
- [Techpoint Africa, AI infrastructure in Nigeria and the GPU gap](https://techpoint.africa/guide/ai-infrastructure-in-nigeria-gpu-gap/)
- [AllAfrica, Nigeria's data-centre boom and grid capacity (November 2025)](https://allafrica.com/stories/202511120059.html)
- [World Bank, Mission 300 frequently asked questions](https://www.worldbank.org/en/programs/energizing-africa/faq)
- [World Bank, Mission 300 overview](https://www.worldbank.org/en/programs/energizing-africa/overview)
- [World Bank, Mission 300 Private Sector Council press release (31 March 2026)](https://www.worldbank.org/en/news/press-release/2026/03/31/mission-300-launches-private-sector-council-to-boost-electricity-access-and-job-creation-in-africa)
- [Daily Maverick, Mission 300 passes 50 million connections (June 2026)](https://www.dailymaverick.co.za/article/2026-06-18-mission-300-flips-the-switch-for-50-million-africans-but-harder-work-lies-ahead/)
- [IAPP, operationalising Nigeria's Data Protection Act through the GAID](https://iapp.org/news/a/from-principles-to-practice-operationalizing-nigerias-data-protection-act-through-the-gaid)
- [DLA Piper, NDPC issues the GAID: key compliance insights](https://privacymatters.dlapiper.com/2025/06/nigeria-ndpc-issues-gaid-key-compliance-insights/)
- [Digital Policy Alert, GAID enters into force on 19 September 2025](https://digitalpolicyalert.org/event/33614-data-protection-commissions-general-application-and-implementation-directive-including-cross-border-data-transfer-regulation-ndpcndp-act-gaid012025-enters-into-force)
- [Nigeria Data Protection Commission, GAID 2025 (primary text)](https://ndpc.gov.ng/wp-content/uploads/2025/07/NDP-ACT-GAID-2025-MARCH-20TH.pdf)
::end
