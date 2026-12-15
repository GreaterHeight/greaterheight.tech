::tldr
- As a planning range, a custom app from a Nigerian team starts around ₦2.5 million and can pass ₦60 million when it involves payments, marketplaces or regulated workflows. Template and no-code products start near ₦500,000.
- The build fee is only part of the cost. Over three years, an illustrative ₦8 million app costs about ₦18.9 million once VAT, maintenance, hosting and store fees are included.
- Plan 15% to 25% of the build cost each year for maintenance, and budget hosting, SMS, maps, identity checks and payment fees separately. Many of them are billed in US dollars.
- Register the Apple and Google developer accounts in the company's name, and insist on source-code handover.
- Two quotations that differ by a factor of ten almost always describe different products. Compare deliverables before you compare totals.
::end

Someone asks three agencies for a quote on "a delivery app like Chowdeck". One replies ₦600,000, another ₦6 million, the third ₦35 million. Nobody is lying. The first is quoting customer screens only. The second includes a backend and an admin dashboard. The third includes riders, live tracking, wallets and the operational tools to run the service.

This guide helps you read that spread. It gives planning ranges for 2026, shows what each part of a quotation should cover, adds up the costs that arrive after launch, and lists what to check before you sign. If you are also weighing web-based systems, our [custom software cost guide](/insights/blog/custom-software-development-cost-nigeria/) uses the same approach.

::box note About the figures
The build ranges and feature-effort figures below are planning figures set by the author for this guide, not a market survey or a quotation. Fees from Apple, Google, Paystack and similar providers, and the exchange rate, were checked on 14 December 2026 and change over time.
::end

## budget-picture | The 2026 budget picture

::table Indicative build budgets by app category (planning figures, VAT excluded)
| App category | Typical scope | Indicative build budget | Typical delivery period |
| Prototype, template or no-code app | Prebuilt screens, limited custom logic, often one platform | ₦500,000 to ₦2,500,000 | 2 to 8 weeks |
| Simple custom app or MVP | Registration and login, one main workflow, basic admin panel, Android and iPhone | ₦2,500,000 to ₦6,000,000 | 8 to 14 weeks |
| Mid-complexity business app | Payments, several user roles, notifications, integrations, full admin dashboard | ₦6,000,000 to ₦15,000,000 | 3 to 6 months |
| Marketplace or on-demand app | Separate customer and vendor or rider experiences, tracking, wallets, real-time updates | ₦15,000,000 to ₦35,000,000 | 5 to 9 months |
| Fintech, health or other regulated app | Identity verification, transaction records, audit trails, security testing, compliance work | ₦25,000,000 to ₦60,000,000 and above | 6 to 12 months |
::end

The ranges assume naira-priced Nigerian studios building for Android and iPhone, with the backend and admin dashboard included. They do not automatically include store accounts, hosting, maintenance or third-party services.

Within a category, the final price moves with the number of screens, the user roles, the systems the app must connect to and the level of design refinement. A booking app for one salon sits in the simple band. A booking platform for 200 salons, each with its own staff, schedules and payment arrangements, behaves like a marketplace and needs marketplace engineering.

## why-quotes-differ | Why quotations range from ₦500,000 to over ₦50 million

Three things explain most of the spread: the pricing model of the team, what the quotation includes, and how the team is built.

**Naira studios and dollar-priced teams.** Some Nigerian firms serve international clients and price in US dollars at international hourly rates. As an illustration, at a rate of ₦1,395 to the dollar, a US$40 hourly rate is about ₦55,800, and a 400-hour project is about ₦22 million. A Lagos studio pricing in naira may quote a comparable scope far lower, because its cost base and pricing model differ. Published estimates of ₦15 million or more for a simple app may well reflect dollar rates converted into naira.

**Different products under the same name.** A ₦600,000 quote and a ₦6 million quote for "a delivery app" can cover very different things. The cheaper one may leave out:

- the backend application and database;
- the admin dashboard the business uses to run the service;
- professional user-experience and interface design;
- testing on real devices and weak networks;
- submission and release through the app stores.

For an app that handles orders, bookings or payments, most of those are essential, so comparing totals without comparing deliverables misleads.

**Team shape.** A solo freelancer has lower overheads and suits a small, tightly defined project. A studio is more likely to include design, development, testing and coordination, which raises the price but reduces your coordination burden and your dependence on one person.

::img /assets/images/insights/mobile-quote-breakdown.jpg | A quotation split into design, app, backend, admin dashboard, testing and store release blocks | Illustrative image: what a complete app quotation covers.

## quotation-coverage | What a quotation should cover

The mobile screens are one part of the product. When two quotations differ a lot, one of them is leaving out work the other includes. A complete business-app proposal names these workstreams:

::steps
Discovery and scope :: Agree the problem, the users, the workflows, the project boundaries and the acceptance criteria.
User-experience and interface design :: Map user journeys and prepare screen designs for approval before development starts. Changes are cheaper at this stage than after they are in code.
Mobile app development :: Build the Android and iPhone experiences users will install.
Backend and database :: Build the server-side services that store data, enforce business rules, send notifications and connect to payment and messaging services.
Administration dashboard :: Provide the web tools staff use to manage users, orders, content and reports.
Quality assurance :: Test on a representative range of real devices and under realistic conditions, including slow or unstable connections.
Store preparation and release :: Prepare listings, screenshots, privacy information and the submissions Apple and Google require.
Handover and warranty :: Deliver source code, design files and documentation, with a clearly defined post-launch defect-fix period.
::end

The proposal should say which items are included, which are excluded and which depend on later decisions.

## feature-costs | What individual features add

Features add to the build and sometimes to what the app costs to run. The effort figures below are planning allowances for one experienced developer. They are not calendar guarantees, and they change with the design, the integration and the existing infrastructure.

::table Indicative effort and ongoing cost by feature (planning allowances)
| Feature | Additional engineering effort | Ongoing cost to consider |
| Phone-number registration with one-time password (OTP) | 1 to 2 weeks | SMS charge for each code sent |
| Card, bank-transfer and USSD payments through Paystack or Flutterwave | 1 to 2 weeks | Gateway charge per transaction |
| In-app wallet, split payments or vendor payouts | 3 to 6 weeks | Transfer fees and added regulatory questions |
| Push notifications | Under 1 week to 1 week | Often free at low volumes |
| Maps, delivery tracking and route display | 3 to 6 weeks | Map-service charges, often billed in US dollars |
| In-app messaging between users | 2 to 5 weeks | Messaging-service charges that grow with use |
| Offline operation with sync when connectivity returns | 2 to 6 weeks | None beyond ordinary hosting |
| Admin dashboard with reporting | 3 to 8 weeks | None beyond ordinary hosting |
| BVN or NIN verification through an identity provider | 1 to 3 weeks | Fee for each verification request |
| AI features such as natural-language search or a support assistant | 2 to 6 weeks | Usage charges from the AI provider |
::end

Keep the build cost and the operating cost apart in your head. Maps, identity checks and SMS keep generating charges after launch, so two apps with similar build prices can have very different monthly bills.

## platforms | Android, iPhone or both?

For many Nigerian businesses, one codebase covering both platforms is the practical balance between reach and cost. If the budget is tight, launching on Android first is reasonable provided your audience supports it.

StatCounter's October 2026 figures for Nigeria show [Android at 86.58% and iOS at 13.31% of mobile web usage](https://gs.statcounter.com/os-market-share/mobile/nigeria/%3E). Earlier months this year put iOS between about 15% and 18%, so treat the split as a range. These numbers count web page views. They do not tell you who owns which phone or what your own customers use.

**Android first** reaches the larger audience while keeping the first release small. The catch is the spread of devices: the app has to run on recent flagships and on older, low-memory phones, which takes deliberate performance work and testing on representative hardware.

**One codebase for both** using a framework such as Flutter or React Native cuts the cost of building and maintaining two separate apps. It suits booking, ordering, loyalty, field-service and customer-portal products. It does not mean every feature behaves identically on both platforms. Advanced device capabilities still need platform-specific work.

**Separate native apps** make sense when the product leans on device hardware, advanced graphics or platform features a shared framework does not serve well. The price is two codebases to build, test and maintain.

**Do not decide on national averages alone.** A product aimed at corporate staff, higher-income consumers or Nigerians abroad can have a very different device profile. Use your own customer, website or sales data where you have it.

## approaches | Native, cross-platform, progressive web app or no-code?

The cheapest option that meets the real requirement, without a costly rebuild later, is the economical one. A fully native app is not always the right start.

::table Development approaches compared
| Approach | Relative cost | Suits | Main limitations |
| No-code or template app | Lowest | Quick idea validation, simple products with standard features | Limited custom logic, platform charges, ownership terms set by the provider |
| Progressive web app (PWA) | Low to medium | Customer portals, ordering and booking where an app-store listing is not essential | Narrower access to some device features and no App Store listing on iPhone |
| Cross-platform app (Flutter or React Native) | Medium | Most business apps that need Android and iPhone | Some advanced device features need native work |
| Separate native apps | Highest | Hardware-heavy, graphics-heavy or specialised high-scale products | Two codebases to build, test and maintain |
::end

No-code platforms work well for testing an idea, and some organisations keep using them beyond the prototype. The trade-off is less control over specialised functions and dependence on the provider's pricing, roadmap and terms. A progressive web app deserves a look too: it opens from a link, installs on the home screen and loads well on weak connections, so for some first releases it delivers most of the customer-facing convenience at lower cost and without app-store review. For related thinking, see our article on [mobile-first design for low-bandwidth users](/insights/blog/mobile-first-low-bandwidth/).

## publishing | What it costs to publish an app from Nigeria

The fees are small next to the build. The ownership and eligibility rules matter more.

::img /assets/images/insights/mobile-release-path.jpg | Four steps from build and testing to store review and release, ending at a phone showing a tick | Illustrative image: the route from a finished build to a published app.

**Apple.** The Apple Developer Program costs US$99 a year. A company enrolling as an organisation needs a D-U-N-S Number, which is free but can take time, so start early. If the membership lapses, the app can disappear from the App Store, so treat the account as a running cost, not a one-off.

**Google Play.** Registration is a one-time US$25 fee. Organisation accounts also need a D-U-N-S Number. For personal accounts created after 13 November 2023, [Google requires a closed test with at least 12 testers opted in continuously for 14 days](https://support.google.com/googleplay/android-developer/answer/14151465) before you can apply for production access. Build that fortnight into the release plan.

**Keep the accounts in the company's name.** The publishing accounts control your store presence. If they sit under a developer's personal account and the relationship ends, getting control back can be slow, difficult or impossible in the way you expect.

**Store commissions.** Apple and Google can charge commissions on paid apps and on digital goods sold through their own billing, such as subscriptions, premium features and in-app credits. [Apple's Small Business Program](https://developer.apple.com/app-store/small-business-program/?page=2) charges 15% to developers with up to US$1 million in proceeds in the previous calendar year, and Google applies a 15% rate to the first US$1 million of annual earnings, as [RevenueCat's summary](https://www.revenuecat.com/blog/engineering/small-business-program) explains. Check current terms before you set prices. Physical goods and real-world services, such as food orders, rides and bookings, are normally paid through your own gateway, such as Paystack, and not through the stores' billing.

## running-costs | The annual cost of running and maintaining an app

The development invoice does not cover the life of the product. A planning allowance of 15% to 25% of the original build cost per year is a common starting point for maintenance. Everything else below is separate.

::table Recurring cost categories after launch
| Cost | What it covers | Watch for |
| Maintenance and updates | Bug fixes, security patches, minor improvements, compatibility work | A managed support plan can turn this into a predictable monthly fee |
| Platform requirements | Apple and Google periodically change technical requirements | Apps that fall behind can lose update or distribution rights |
| Hosting and infrastructure | Servers, databases, storage, backups | Often priced in US dollars, so the naira cost moves with the exchange rate |
| SMS and email | One-time codes, order notices, receipts | Charged per message and grows with activity |
| Payment processing | Paystack's local rate is 1.5% plus ₦100, with the ₦100 waived under ₦2,500 and fees capped at ₦2,000 | Build the fee into your pricing |
| External services | Maps, identity checks, analytics, AI | Usage-based, often in foreign currency |
| Data protection | Compliance duties under the Nigeria Data Protection Act | See below |
| Developer accounts | Apple US$99 a year; Google US$25 once | Keep both active |
::end

Paystack's local pricing is published on its [pricing page](https://paystack.com/pricing).

On data protection, any app that handles personal data falls under the Nigeria Data Protection Act 2023 and the General Application and Implementation Directive (GAID) 2025. Organisations that process the personal data of more than 200 people within six months can be classed as data controllers or processors of major importance, which brings registration and continuing duties with the Nigeria Data Protection Commission, according to its [published directive](https://ndpc.gov.ng/wp-content/uploads/2026/01/NDP-ACT-GAID-2025-MARCH-20-1.pdf). The Act sets maximum penalties at the higher of ₦10 million or 2% of the previous year's gross revenue for those organisations, and ₦2 million or 2% for others, as [Templars' analysis](https://www.templars-law.com/app/uploads/2023/11/Navigating-the-Enforcement-Framework-under-the-Data-Protection-Act-2023.pdf) sets out.

::box warn Not legal advice
GreaterHeight is a software company, not a law firm, and this summary has not been reviewed by a lawyer. Take advice on your own obligations under the Nigeria Data Protection Act before you launch.
::end

## ownership-example | A three-year cost-of-ownership example

This is an illustrative model, not a client engagement. It shows why the build fee should not be mistaken for the full investment. The assumptions are stated so you can swap in your own.

The model is a customer-ordering app for a Lagos business. It supports Android and iPhone, takes payments through Paystack, sends notifications and has an admin dashboard.

- Development fee: ₦8,000,000 excluding VAT, with VAT at 7.5% added once.
- Annual maintenance: 20% of the build fee.
- Hosting: US$100 a month.
- Exchange rate: ₦1,395 to US$1, roughly the [official NFEM close on 10 December 2026](https://msmeafricaonline.com/why-official-and-black-market-naira-dollar-rates-are-diverging-again/). Replace it with today's rate.
- SMS and other usage-based services: excluded, because they depend on volume.

::table Three-year cost of an app with an ₦8 million build (illustrative)
| Cost component | Year 1 | Year 2 | Year 3 |
| Initial development (one-time) | ₦8,000,000 | none | none |
| VAT on development at 7.5% (one-time) | ₦600,000 | none | none |
| Maintenance at 20% of build cost | ₦1,600,000 | ₦1,600,000 | ₦1,600,000 |
| Hosting at US$100 a month | ₦1,674,000 | ₦1,674,000 | ₦1,674,000 |
| Apple Developer Program (US$99 a year) | ₦138,000 | ₦138,000 | ₦138,000 |
| Google Play registration (US$25 once) | ₦35,000 | none | none |
| Annual total | ₦12,047,000 | ₦3,412,000 | ₦3,412,000 |
::end

The three-year total is about ₦18.9 million, roughly 2.4 times the build fee. The initial development is less than half of it.

Currency adds a second variable. If the naira cost of the dollar-priced items (hosting and the Apple fee) rose by 15% after the first year, the year-two bill would go from ₦3,412,000 to about ₦3,684,000. Paying hosting annually, or using providers that invoice in naira, reduces some of that exposure, but weigh service quality and contract terms too.

## nigerian-conditions | Nigerian conditions to budget for

Ignore these during development and they come back after launch as poor performance, abandoned installs or rework.

::img /assets/images/insights/mobile-device-testing.jpg | Four phones showing the same app screen: older, mid-range, recent and offline, with different signal strength | Illustrative image: the same app tested on different phones and signal conditions.

**A wide range of Android devices.** Many users rely on older phones with limited memory. An app that only runs well on a recent flagship excludes part of its audience, so include efficient engineering and testing on representative devices in the scope.

**Mobile data costs.** The NCC approved a tariff increase of up to 50% in early 2025, as [PwC Nigeria's tax-reform briefing](https://www.pwc.com/ng/en/publications/nigeria-tax-reform-2025.html) notes. Large downloads and auto-playing video impose avoidable costs on users. Compressed images, lean payloads and controlled background downloads help people on small data budgets.

**Uneven networks.** NCC data reported by [TechEconomy](https://techeconomy.ng/nigeria-broadband-penetration-crosses-60-percent-october-2026) show broadband penetration passing 60% in October 2026, with 130.25 million subscriptions. National figures do not mean every user has steady coverage. Where the workflow needs it, design the app to preserve work offline, handle interrupted requests and retry synchronisation safely.

**Bank transfers and USSD.** Many customers prefer transfers or USSD to cards. Choose payment options to suit your audience, and check whether they belong in checkout. Paystack supports both.

**Financial regulation.** An app that holds customer funds, lends money or runs wallets needs authorisation from the Central Bank of Nigeria or a partnership with a suitably licensed institution, depending on the model. That shapes architecture, operating procedures and timelines, so settle your regulatory position before design decisions are final.

**Dollar-priced infrastructure.** Cloud hosting, maps, AI services and many developer tools bill in dollars. Model them as recurring operating costs, not as something buried in the build estimate.

## timeline | How long does mobile app development take?

Plan on three to six months from agreed scope to launch for a mid-complexity business app. Simpler apps take 8 to 14 weeks, and marketplaces and regulated products take longer. The periods in the budget table are planning ranges, not delivery guarantees.

Three delays are underestimated again and again:

- Decisions and design feedback take longer than planned.
- Content, workflows or business rules are not ready when development starts.
- Store policies and release steps add time, including the 14-day closed test for affected personal Google Play accounts.

Staging delivery so you see working software early gives you time to test assumptions while they are still cheap to change.

## team-model | Freelancer, agency or in-house team?

::table Which delivery model suits which situation
| Consideration | Freelancer | Agency or studio | In-house team |
| Initial cost | Usually lowest | Medium to high | Recurring salaries and recruitment costs |
| Roles available | Often one developer, with specialists brought in when needed | Often design, development, testing and project coordination | Whatever you hire |
| Coordination | Usually managed by you | Usually handled by the agency | Managed internally or by a technical lead |
| Risk of work stopping | More dependent on one person | Lower with a defined scope and team continuity | Depends on retention and capacity |
| Best for | Small, clearly bounded apps | Business apps that need structured delivery and continuing support | Businesses where the app is the core product |
::end

The full cost of an in-house team is easy to underestimate. Beyond salaries you pay for equipment, software subscriptions, pension contributions, management time and cover for leave and turnover. Whichever route you pick, someone has to cover design, mobile development, backend engineering and testing.

::box note Disclosure
GreaterHeight Technologies builds [mobile apps](/what-we-do/engineering/mobile-app/) and [cross-platform products](/what-we-do/engineering/cross-platform/), so we have an interest in this topic. Apply the checklist in this guide to us as you would to any other provider.
::end

## reduce-costs | How to cut cost without cutting corners

Save money by controlling scope and picking the right approach, not by dropping engineering, testing or security.

::steps
Ship the smallest useful first version :: Solve the main user problem, put it in front of real users and let their behaviour guide the next features.
Use a shared codebase :: for Android and iPhone where the product allows it.
Consider a progressive web app :: if store distribution is not essential. It is a cheaper way to test demand.
Use proven services :: Paystack or Flutterwave, established SMS providers and mature admin frameworks cost less than building the same infrastructure yourself.
Approve designs before development :: Settling flows and interface decisions early avoids expensive changes later.
Phase the release :: Write down what belongs in version one and what can wait, so extra features do not quietly inflate the first release.
::end

## check-proposal | What to check before you sign, and how to get a better quote

Before committing money, confirm that the proposal covers these points:

- **Developer accounts** are registered in your company's name, not the developer's.
- **Handover** includes source code, design files and technical documentation.
- **Backend and admin tools** are listed as deliverables, not assumed.
- **Testing** names the devices, conditions and scenarios.
- **Store submission** says whether both stores are included and who answers review feedback or rejection.
- **Defect-fix period** is stated in writing, with its length and scope.
- **Hosting accounts** and payment arrangements stay under your control.
- **Third-party charges** for maps, SMS and identity checks say who pays.
- **Currency** is stated: priced in naira or dollars, and how exchange-rate movement is handled.
- **Payments** are tied to milestones, not the full fee upfront.

A single lump sum with no breakdown makes omissions hard to spot, and gaps turn into disputes or extra charges once work is underway.

You also get a more useful estimate by writing a concise brief. Say what problem the app solves and for whom. List each user type and what it needs to do. Separate must-have version-one features from later ideas. State the platforms, the integrations, the expected users at launch and in year one, your budget range and deadline, and who will maintain the app after release. "An app like Chowdeck" gives a developer a broad reference. "A food-ordering service for three branches, with Paystack checkout, rider-specific order assignment and branch-level sales reports" gives them something to price.

If you want to talk through a brief, you can [contact the GreaterHeight team](/contact/) or read how our [pricing models](/who-we-are/processes/pricing-models/) work.

::meta-row

::faq
Q: How much does it cost to build a mobile app in Nigeria in 2026?
A: As a planning range, a simple custom app or MVP costs about ₦2.5 million to ₦6 million, a mid-complexity business app ₦6 million to ₦15 million, and marketplaces and regulated apps ₦15 million to ₦60 million or more. Template and no-code products start near ₦500,000. These are planning figures, and a written scope is what turns them into a quote.
Q: How much does it cost to maintain an app each year?
A: A planning allowance of 15% to 25% of the original build cost per year is a common starting point. Hosting, SMS, maps, identity checks, payment fees and developer accounts are separate, and several are billed in US dollars.
Q: What does it cost to publish on the App Store and Google Play?
A: Apple's Developer Program is US$99 a year and Google Play charges a one-time US$25 registration. Organisation accounts need a D-U-N-S Number. Personal Google Play accounts created after 13 November 2023 must also complete a 14-day closed test with at least 12 testers before release.
Q: Should I build for Android, iPhone or both?
A: Many Nigerian businesses use one cross-platform codebase for both. If budget is tight, Android first is reasonable because it reaches the larger share of Nigerian mobile web users, but check your own customer data before deciding.
Q: Why do app quotations differ so much?
A: They usually describe different products. A low quote may leave out the backend, admin dashboard, design, device testing or store release, and dollar-priced teams charge differently from naira-priced studios. Compare deliverables before totals.
::end

::sources
- [StatCounter Global Stats, mobile operating system market share in Nigeria (October 2026)](https://gs.statcounter.com/os-market-share/mobile/nigeria/%3E)
- [Google Play Console Help, app testing requirements for new personal developer accounts](https://support.google.com/googleplay/android-developer/answer/14151465)
- [Apple Developer, App Store Small Business Program](https://developer.apple.com/app-store/small-business-program/?page=2)
- [RevenueCat, the Apple and Google 15% small-business fee programmes](https://www.revenuecat.com/blog/engineering/small-business-program)
- [Paystack, pricing for Nigeria](https://paystack.com/pricing)
- [Nigeria Data Protection Commission, NDPA General Application and Implementation Directive 2025](https://ndpc.gov.ng/wp-content/uploads/2026/01/NDP-ACT-GAID-2025-MARCH-20-1.pdf)
- [Templars, enforcement framework under the Data Protection Act 2023](https://www.templars-law.com/app/uploads/2023/11/Navigating-the-Enforcement-Framework-under-the-Data-Protection-Act-2023.pdf)
- [PwC Nigeria, tax insight series and sectoral analysis (NCC tariff increase)](https://www.pwc.com/ng/en/publications/nigeria-tax-reform-2025.html)
- [TechEconomy, NCC broadband penetration crosses 60% (2 December 2026)](https://techeconomy.ng/nigeria-broadband-penetration-crosses-60-percent-october-2026)
- [MSME Africa Online, official and parallel naira rates (10 December 2026)](https://msmeafricaonline.com/why-official-and-black-market-naira-dollar-rates-are-diverging-again/)
::end
