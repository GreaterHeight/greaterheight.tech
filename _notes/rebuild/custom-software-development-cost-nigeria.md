::tldr
- Planning bands for 2026 run from about ₦1.8 million for a focused internal tool or web MVP to more than ₦65 million for a large enterprise platform. They are planning figures, not quotes.
- Price follows work, not labels. Workflows, user roles, data, integrations, testing and support drive the cost far more than the number of screens.
- Budget separately for VAT (7.5% where chargeable), hosting, third-party services, data migration and maintenance. A planning allowance of 15% to 25% of build cost a year is a common starting point for maintenance.
- If the software issues invoices, check the NRS e-invoicing timetable for your turnover band before you commission it. If it holds personal data, design for the Nigeria Data Protection Act from the start.
- Compare quotations only when they cover the same scope, assumptions and exclusions.
::end

Ask two businesses what they want and you may get the same sentence: "an inventory system". One is a retailer whose staff need to record stock in and out and see a daily summary. The other is a multi-branch distributor that needs purchase approvals, warehouse transfers, barcode scanning, customer orders, accounting integration and stock updates that keep working during an internet outage. The label matches. The engineering does not, and neither should the budget.

That is the central problem with pricing custom software. A price band helps you plan, but only a written scope turns it into an estimate you can agree. This guide gives you planning bands for 2026, shows how a ₦10 million budget might break down, explains what pushes costs up, and covers the two Nigerian requirements that most often catch buyers out: e-invoicing and data protection.

::box note About the figures
The ranges below are planning figures set by the author for this guide. They are not a market survey, a statistical average or a quotation, and published provider price lists cannot settle the cost of your specific project. The ₦10 million allocation is an illustrative model, not a client case study.
::end

## price-overview | Custom software prices in Nigeria: the 2026 planning bands

::table Indicative development budgets by project category (planning figures, VAT excluded)
| Project category | Indicative development budget | Typical scope | Planning delivery period |
| Focused internal tool or web-based MVP | ₦1.8M to ₦6M | One main workflow, limited screens, a basic admin area | 6 to 12 weeks |
| Business web application | ₦6M to ₦22M | Customer and staff accounts, database, dashboards, reports, selected integrations | 3 to 6 months |
| Multi-module system or SaaS platform | ₦22M to ₦65M | Connected business functions, detailed permissions, reporting, subscriptions or multiple client organisations | 5 to 10 months |
| Large enterprise or heavily regulated platform | ₦65M and above | Business-critical software with heavy integration, availability, security and audit needs | 8 to 18 months or longer |
::end

These bands cover software built against an agreed scope. They leave out hosting, usage-based services, maintenance, extra features and taxes unless the proposal says otherwise. VAT on taxable services is 7.5% under the Nigeria Tax Act 2025, which took effect on 1 January 2026 and kept the rate unchanged.

## why-prices-vary | Why the same label can cost very different amounts

The important question is not which features are on the list. It is how much engineering and operational work it takes to make those features behave reliably together.

Go back to the two inventory projects. The retailer's version is a handful of screens and a report. The distributor's version needs approval rules, stock that cannot go negative when two people dispatch the same item, a barcode workflow, an accounting link and a way to keep working when the network drops. Each of those is a design decision, a build task and a set of tests.

::img /assets/images/insights/software-scope-to-price.jpg | A scope document on a desk beside a calculator and a laptop showing a project plan | Illustrative image: a written scope is what turns a price band into an estimate.

So treat a price band as a starting frame for the conversation. A written scope, with named users, workflows, integrations and exclusions, is what turns it into an estimate.

## four-categories | The four budget categories in plain terms

**Focused internal tools and MVPs (₦1.8 million to ₦6 million).** This suits a business solving one clearly defined, recurring problem: replacing a shared spreadsheet with a controlled record tool, or moving an approval process off paper forms. A startup uses this range to test one product idea with real users. "MVP" means limited scope, not low quality. Payment processing, several user roles, complex integrations and separate mobile apps do not become cheap because the product is called an MVP.

**Business web applications (₦6 million to ₦22 million).** This is the usual range when a system serves both customers and staff. A booking application, for example, lets customers pick appointments, staff manage availability and managers review payments and reports. The visible screens are the smaller part of the work. The system also needs rules that prevent double bookings, permissions that limit access, and a plan for payments that are interrupted halfway.

**Multi-module systems and SaaS platforms (₦22 million to ₦65 million).** A project moves into this band when several business functions must run as one connected system, such as procurement, inventory, sales and finance sharing consistent records. A software-as-a-service product must also serve many customer organisations while keeping each one's users and data separate. That brings more demanding database design, subscriptions, access controls, audit logs and reporting. A small SaaS MVP costs less than this band, which describes a more developed platform.

**Large enterprise and heavily regulated platforms (₦65 million and above).** These systems handle high transaction volumes, connect to older applications, serve several departments or must meet strict availability, security and audit requirements. Healthcare and financial services add controls for sensitive data and regulated workflows. The industry label alone does not set the budget: a small administrative tool for a hospital does not automatically belong here. Scope, risk and integration needs do.

For a closer look at how GreaterHeight approaches this kind of work, see [custom software development](/what-we-do/engineering/custom-software/) and the [MVP service](/what-we-do/engineering/mvp/).

## worked-example | Worked example: what could a ₦10 million project include?

Take a Lagos distribution business that runs orders, stock records and monthly reporting through spreadsheets and WhatsApp. Staff check several records before they can say whether an item is available or an order has gone out.

The business wants a browser-based application for office and warehouse staff. The first release covers staff login and access levels, customer and product records, stock received and dispatched, order-status tracking, management reports, an admin area and one straightforward external integration. It does not cover separate Android and iPhone apps, delivery-route optimisation, a full accounting package or rollout across warehouses nationwide.

::table An illustrative allocation of a ₦10 million development budget (a model, not a client engagement or an offer)
| Workstream | Illustrative allocation |
| Discovery and requirements | ₦900,000 |
| User-experience and interface design | ₦1,100,000 |
| Frontend development | ₦2,000,000 |
| Backend, database and business rules | ₦2,900,000 |
| One supported external integration | ₦900,000 |
| Functional, device and security testing | ₦1,200,000 |
| Deployment and launch preparation | ₦500,000 |
| Documentation, handover and initial staff training | ₦500,000 |
| Total development budget | ₦10,000,000 |
::end

Now suppose the business adds offline stock updates for a second warehouse, a link to its accounting software and a mobile app for delivery staff. That is a different project. The extra workflows, interfaces and testing change the estimate, and they should be priced as a new phase, not squeezed into the first.

Then there is tax. If the ₦10 million fee excludes VAT and the 7.5% rate applies, VAT adds ₦750,000 and the development invoice comes to ₦10,750,000. Hosting, support and third-party usage charges still need their own budget lines.

## cost-drivers | What makes custom software more expensive

A project costs more when it has more work to do, harder operating conditions or more risk to manage. Look at these during discovery, before development is underway.

::img /assets/images/insights/software-requirements-workshop.jpg | Client and developer at a table mapping system integrations on sticky notes during a discovery session | Illustrative image: integrations and edge cases are settled in discovery, before they appear in a bill.

**Integrations.** Each external service the system talks to, whether Paystack, Flutterwave, accounting software, an SMS provider, WhatsApp Business Platform or a logistics company, needs its own integration. The work includes configuration, authentication, development, testing, error handling and sometimes approval from the provider. A standard payment-gateway integration is not the same thing as a direct connection to a bank's systems, which brings extra access requirements, security reviews and testing. Before pricing any integration, settle what data moves each way, how failures are handled, who does the provider onboarding and whether the service charges setup or usage fees.

**Offline operation.** A field agent who records a visit with no signal, or warehouse staff who receive stock during an outage and sync later, need more than a button that saves data locally. The build needs local storage, secure synchronisation, rules for resolving conflicting edits, and tests for the moment connectivity vanishes halfway through an action. Decide this at the start. Adding it just before launch hits architecture, testing and cost.

**Data migration.** Replacing an existing system means moving customers, products, balances and history into the new one. That involves removing duplicates, correcting inconsistent records, mapping old fields to the new structure and checking that what arrived is accurate. A product with few new screens can still carry a heavy migration job.

**Security, permissions and availability.** Payroll, healthcare, payments and other sensitive systems need detailed access controls, activity records, encryption, backups, monitoring and more extensive testing. Some organisations also want an independent security assessment before launch. Ask what controls the proposal includes and how each will be tested. "Secure" is not a specification.

**Artificial intelligence features.** A chatbot that answers questions from approved website content is a different job from an assistant that reads customer records, creates orders or changes data in another system. The second needs deeper integration, carefully defined permissions, limits on what it may do and much more testing. Building a custom model is a separate category again. There is no reliable percentage to add to a budget for AI. Define the task, the data the feature may see, the actions it may take and how you will judge its performance, and then estimate. AI is not a requirement for every project. A clearer workflow, a dependable dashboard or a simple integration between existing tools may solve the problem better.

## e-invoicing | NRS e-invoicing: check this before you commission invoicing software

If the software will issue invoices, the Nigeria Revenue Service (NRS), which replaced the Federal Inland Revenue Service, is rolling out a national e-invoicing and Electronic Fiscal System in phases. It is also called the Merchant Buyer Solution. The mandate rests on section 23 of the Nigeria Tax Administration Act and section 15B of the Nigeria Tax Act, according to [BusinessDay's report](https://businessday.ng/?p=1087766) on the February 2026 notice.

::table NRS e-invoicing phases by annual turnover (from the February 2026 timetable)
| Taxpayer group | Annual turnover | Go-live | Compliance enforcement |
| Large | Above ₦5 billion | Completed (rollout began November 2025) | April to June 2026 in the timetable; large taxpayers were later told to complete adoption by 31 July 2026 |
| Medium | ₦1 billion to ₦5 billion | 1 July 2026 | January to March 2027 |
| Emerging | Below ₦1 billion | 1 July 2027 | January to March 2028 |
::end

The medium and emerging dates come from the [KPMG summary of the NRS notice](https://kpmg.com/us/en/taxnewsflash/news/2026/02/nigeria-phased-rollout-e-invoicing-electronic-fiscal-system.html). The 31 July 2026 deadline for large taxpayers was reported by [AllAfrica](https://allafrica.com/stories/202607210770.html) after the NRS issued a notice in July 2026. Timetables change, so confirm the current position with the NRS and a tax adviser before you rely on any date.

Where the rules apply, an accounting or ERP application has to prepare invoice data in the required format, send it through an approved integration and support validation and reporting. If you are buying software, do not assume you must register as a service provider yourself just to use the system. Instead, ask the development team how the integration will work, who manages provider onboarding, which approvals are needed, and who maintains the integration when technical or regulatory requirements change. If you are below the threshold today, still ask whether the invoicing module can adopt the format later without a rebuild.

::box warn Not legal or tax advice
This section summarises published reporting for planning purposes. GreaterHeight is a software company, not a law or tax firm, and the wording here has not been reviewed by a lawyer or tax adviser. Confirm your obligations with the NRS and a qualified adviser.
::end

## data-protection | Data protection: design for the Nigeria Data Protection Act

The Nigeria Data Protection Act 2023 applies to organisations that collect, use, store or share personal information. In March 2025 the Nigeria Data Protection Commission issued the General Application and Implementation Directive (GAID), which took effect on 19 September 2025 and replaced the earlier Nigeria Data Protection Regulation, as summarised by [IAPP](https://iapp.org/news/a/from-principles-to-practice-operationalizing-nigerias-data-protection-act-through-the-gaid) and [DLA Piper](https://privacymatters.dlapiper.com/2025/06/nigeria-ndpc-issues-gaid-key-compliance-insights/).

For a software project the practical questions are about design. Which personal data does the system really need? Who should be able to see it? How long should it be kept? How will you handle a valid request from a person to see or correct their data? A basic customer list and a hospital records platform carry very different risks, so answer these before development starts, not after launch.

A software provider can build technical safeguards, but those safeguards do not by themselves make the organisation compliant with every legal duty. Take legal advice suited to your circumstances.

## by-product-type | What different kinds of product cost

The bands above cover several product types, and each has its own cost considerations.

- **Web applications and internal systems.** Customer portals, booking systems, dashboards and staff tools usually sit in the business web application band when they have several workflows and roles. A plain company website is a different, smaller kind of job. See [web application development](/what-we-do/engineering/web-application/).
- **Mobile apps.** A mobile product needs a backend, an admin dashboard, push notifications and testing on real devices. Supporting both Android and iOS affects the scope, although a cross-platform approach cuts duplicated work. Our [mobile app cost guide for Nigeria](/insights/blog/mobile-app-development-cost-nigeria/) goes deeper.
- **E-commerce and marketplaces.** A template shop, a custom store and a multi-vendor marketplace are three different projects. A marketplace needs seller accounts, commission rules, order tracking, delivery integrations, dispute handling and settlement workflows.
- **ERP and business-management platforms.** Price depends on the modules, approval rules, reporting needs, existing data and number of locations. An established off-the-shelf product is sometimes the better option than a custom build. See [enterprise services](/what-we-do/enterprise/).
- **AI chatbots and assistants.** A subscription chatbot, a contained addition to a website and a custom assistant connected to company records are three very different purchases.

## quotation-gaps | What is missing from your quotation?

A proposal should say what the price covers and what you must supply or pay for separately. Use this checklist before you sign.

::table Questions to settle before approving a quotation
| Area | What to ask |
| Discovery and requirements | Will the requirements and the contents of the first release be documented and agreed? |
| Product and interface design | Are user journeys, screen designs and review rounds included? |
| Data migration | Who cleans, imports and verifies the existing records? |
| Testing | Which browsers, devices, workflows and security checks are covered? |
| Integrations | Does the fee cover development, provider onboarding and any approvals? |
| Hosting and infrastructure | Who pays for servers, storage, backups, monitoring and domains? |
| Third-party services | Who pays for SMS, WhatsApp, maps, payment processing and AI usage? |
| Training and handover | Are staff training, documentation, credentials and source files delivered? |
| Maintenance | What support follows launch, and for how long? |
| Extra features | How is work outside the approved scope estimated and authorised? |
| Taxes | Is the quote inclusive or exclusive of VAT? |
::end

Two proposals can only be compared when they rest on much the same scope, assumptions and exclusions. A lower price is right for a smaller first release. The danger comes when you discover, after work has started, that something important was never included.

## maintenance | What maintenance costs after launch

Software needs looking after. Security patches, dependency updates, monitoring, backup checks and defect fixes continue long after go-live. A planning allowance of 15% to 25% of the original development cost per year is a common starting point. It is not an industry tariff. The real figure depends on system size, support hours, response commitments and the agreement with the provider.

::table Illustrative annual maintenance allowance for a system that cost ₦6 million to build
| Planning allowance | Annual maintenance budget |
| 15% of development cost | ₦900,000 |
| 25% of development cost | ₦1,500,000 |
::end

A good maintenance agreement names what is covered: defect correction, security patches, dependency updates, monitoring and backup checks. Hosting is in or out depending on the contract. New modules, major redesigns, extra infrastructure and usage-based third-party services are normally separate unless the agreement says otherwise. For ongoing support, see [maintenance](/what-we-do/engineering/maintenance/).

## pricing-models | Fixed price, time and materials, and milestones

**Fixed price** sets a total fee for an agreed scope. It works best when requirements, deliverables and acceptance criteria are clear. Extra features after approval go through a change process that adjusts cost or schedule.

::img /assets/images/insights/software-milestone-plan.jpg | A whiteboard with a project split into milestones, with a business owner and a project manager discussing it | Illustrative image: milestones tie each payment to something you can review.

**Time and materials** charges for work performed at agreed hourly or daily rates. It suits products still being explored or requirements that will change. Even so, agree progress reporting, approval steps and a budget ceiling.

**Milestone payments** are not a third pricing model. They are a way of scheduling payment under either of the first two, for example after design approval, working modules, testing and final handover. Each milestone should name its deliverables, the review process and the conditions for approval.

GreaterHeight's [pricing models](/who-we-are/processes/pricing-models/) and [delivery models](/who-we-are/processes/delivery-models/) pages describe the options in more detail.

## who-to-hire | Freelancer, Nigerian software company or offshore team?

A freelancer fits a small, well-defined task. A software company fits a project that needs several capabilities together: product design, engineering, quality assurance, project management and continuing support. An offshore team can also work well, especially if it has built this type of product before.

Decide on the people, the delivery process and who is accountable, not on location alone. Ask who will build and test the system, who answers for delivery dates, what happens if a key person leaves, and who supports the product after launch. For software involving local payment methods, Nigerian operating conditions or Nigerian regulation, local experience is worth weighing. Do not assume every Nigerian provider has it, or that a foreign one cannot.

::box note Disclosure
GreaterHeight Technologies builds custom software for Nigerian organisations, so we benefit when readers hire a software company. Use the questions in this guide on us as you would on any other provider.
::end

## judging-a-quote | How to judge whether a quotation is reasonable

Start with scope. A useful proposal names the features and user roles, the systems to integrate, the deliverables, the exclusions, the estimated schedule and the post-launch arrangements. Then test the provider with practical questions:

- What happens if approval from a payment provider takes longer than expected?
- Who checks that migrated records are accurate?
- How are changes to the approved scope estimated and authorised?
- Will you receive the source code and technical documentation?
- Could another competent team maintain the application later?
- What support exists if a critical issue appears after launch?

A quote below these bands is not automatically unreasonable. It may cover a smaller scope or use a different delivery model. Ask why it differs and whether the deliverables still meet the business need. If you want a second view, our [company overview](/who-we-are/company-overview/) explains who we are, and you can [talk to the team](/contact/) about your project.

## next-steps | Where to begin

You do not need to choose a programming language or an architecture before talking to a development team. Describe how your organisation works today, where delays and errors occur, and what you want people to be able to do. From that, a practical first release can be defined, scoped and priced. If an existing tool would solve the problem better than custom development, that is worth hearing before you spend.

::meta-row

::faq
Q: How much does custom software cost in Nigeria in 2026?
A: As a planning range, from about ₦1.8 million for a focused internal tool or web MVP to more than ₦65 million for a large enterprise platform. The cost depends on workflows, user roles, data, integrations, security and support, so treat any figure as a starting point until the scope is written down.
Q: How much should I budget for software maintenance?
A: A common planning allowance is 15% to 25% of the original development cost each year. The right figure depends on system size, support hours and the agreement. Hosting and usage-based services are usually budgeted separately.
Q: Does VAT apply to software development fees in Nigeria?
A: Where VAT is chargeable on the service, the standard rate under the Nigeria Tax Act 2025 is 7.5%. Check whether a quotation is inclusive or exclusive of VAT, and confirm your own position with a tax adviser.
Q: Do I need NRS e-invoicing in my new software?
A: It depends on your annual turnover band and the current NRS timetable. Large taxpayers (above ₦5 billion) were already live, medium taxpayers (₦1 billion to ₦5 billion) had a 1 July 2026 go-live, and emerging taxpayers (below ₦1 billion) follow in 2027. Confirm the current rules with the NRS and a tax adviser before commissioning an invoicing system.
Q: Should I choose fixed price or time and materials?
A: Fixed price suits a clearly defined scope with agreed acceptance criteria. Time and materials suits products that are still being explored. Milestone payments can be used with either one.
::end

::sources
- [KPMG, Nigeria: timeline for implementation of the e-invoicing and electronic fiscal system regime (18 February 2026)](https://kpmg.com/us/en/taxnewsflash/news/2026/02/nigeria-phased-rollout-e-invoicing-electronic-fiscal-system.html)
- [AllAfrica, NRS issues large taxpayers 31 July deadline for e-invoicing compliance (20 July 2026)](https://allafrica.com/stories/202607210770.html)
- [BusinessDay, large taxpayers face Q2 enforcement under the NRS e-invoicing timeline](https://businessday.ng/?p=1087766)
- [IAPP, operationalizing Nigeria's Data Protection Act through the GAID](https://iapp.org/news/a/from-principles-to-practice-operationalizing-nigerias-data-protection-act-through-the-gaid)
- [DLA Piper, Nigeria: NDPC issues GAID, key compliance insights (June 2025)](https://privacymatters.dlapiper.com/2025/06/nigeria-ndpc-issues-gaid-key-compliance-insights/)
- [BDO, Nigeria: new legislation includes important changes to VAT rules](https://www.bdo.global/en-gb/insights/tax/indirect-tax/nigeria-new-legislation-includes-important-changes-to-vat-rules)
- [Baker McKenzie Resource Hub, Nigeria VAT rates](https://resourcehub.bakermckenzie.com/en/resources/vatgst-rates--thresholds/emea-noneu/nigeria/topics/vat--gst)
::end
