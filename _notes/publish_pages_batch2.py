#!/usr/bin/env python3
"""Batch 2 (approved 11 Dec 2026): answer box + FAQ on 17 pages (4 Digital PR, 13 marketing), and the approved
rewording of unverified statistics and commitments. Idempotent (skips pages that already have id="faq")."""
import re, html, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import csv
P = {}
def page(url, answer, faqs, checks=None):
    P[url] = (answer, faqs, checks or {})

# ---------- Digital PR ----------
page('/what-we-do/digital-pr-communication/blog-network/',
 "The Blog Network publishes your story on a curated network of Nigerian, African and global blogs. You choose a package of 10 to 100 platforms, and our writers produce the content for each platform. Pricing is a fixed one-time fee, and we track whether each placement is indexed by Google.",
 [("What is the GreaterHeight Blog Network?", "It is a curated network of more than 100 Nigerian, African and global micro-blog platforms. We publish your story on the platforms you choose, so your brand and message appear where people read and search."),
  ("What does each package include and cost?", "Every package includes writing, SEO-optimised placement, published coverage and indexing tracking. Packages run from ₦75,000 for 10 platforms to ₦450,000 for 100 platforms, each as a one-time fee. The larger packages also include a full coverage report."),
  ("Does GreaterHeight guarantee Google indexing?", "No. We track whether each placement has been indexed by Google and report the status, but indexing is decided by Google and cannot be guaranteed."),
  ("Do I have to write the content myself?", "No. You supply a brief or a draft, and our writers produce content tailored to each platform's audience and format at no extra charge.")],
 {1:"Check: '100+' platforms is taken from the page.", 2:"Check: prices are on the page today. The page lists the full coverage report under Authority and Dominator, but also says a report is included on completion. Confirm which is right.", 4:"Check: 'no extra charge' is on the page."})

page('/what-we-do/digital-pr-communication/media-placement/',
 "Media Placement lets you choose from more than 105 media outlets across five categories and order a placement online. Prices start from ₦20,000. You select your outlets, register or log in, review the total and pay, and your content is then submitted for publication to the outlets you chose.",
 [("How does media placement work?", "You browse the outlets and select the ones that suit your brand, budget and audience. You then register or log in, review the total and pay. Your content is submitted for publication, and you receive a coverage report."),
  ("Which outlets can I choose from?", "The catalogue has more than 105 outlets in five categories: Nigerian national news, tech outlets, lifestyle, African platforms, and music and entertainment."),
  ("How much does a placement cost?", "Prices start from ₦20,000 per placement. The total depends on the outlets you select, and a running total is shown before you proceed to order."),
  ("Do I need an account to order?", "Yes. A free account saves your selections and order history. There is no subscription, and you pay per placement by bank transfer or major card.")],
 {1:"Check: the page says you receive a coverage report 'within the outlet's delivery window'. I left the timing out. The page also says the content is 'confirmed as Google-indexed'; I left that out because indexing cannot be guaranteed.", 3:"Check: '105+' outlets and the five categories are from the page."})

page('/what-we-do/digital-pr-communication/quarterly-retainer/',
 "The Quarterly Retainer is a 12-week media coverage programme for brands that want consistent visibility in Nigerian outlets. You get a dedicated account manager, a monthly coverage plan and monthly reports. Pricing is custom, based on your outlet mix and coverage volume, and starts with a scoping call.",
 [("What is included in the Quarterly Retainer?", "It includes writing and editing, a monthly coverage plan with agreed outlets and placement targets, monthly analytics reports, and a dedicated account manager. Coverage in African regional outlets can be added alongside Nigerian national outlets."),
  ("How is the retainer priced?", "Pricing is custom and based on your outlet mix and coverage volume. A 30-minute scoping call outlines a 12-week plan before you commit."),
  ("Who is the retainer right for?", "It suits founders, marketing leads, executives and brands with news to share at least once a month, and who can give consistent input over 12 weeks. If you want to test the channel first, one-off bundles are a better start."),
  ("How is the retainer different from one-off bundles?", "Bundles are one-off placements. The retainer plans 12 weeks of stories, angles and outlets in advance, and one account manager who knows your brand handles the work from brief to report.")],
 {1:"Check: the page says writing is handled in-house with no outsourcing. I left that out. Confirm before we state it.", 2:"Check: the 30-minute scoping call and 12-week plan are on the page.", 3:"Check: 'at least once a month' is the page's own criterion."})

page('/what-we-do/digital-pr-communication/thought-leadership/',
 "Thought Leadership places expert articles and op-eds under your name in Nigerian national publications. Our writers handle strategy, ghostwriting and pitching, and you review and approve each draft before it is submitted. Pricing is custom and depends on the package and the outlets you choose.",
 [("What is the thought leadership service?", "It gets you published as a named expert in Nigerian print and digital outlets. Our team handles the strategy, writing and pitching, and you receive the byline."),
  ("Who writes the article?", "Our writers research and draft the article under your name, written to the outlet's editorial voice and length. You are credited as the author, and you review the draft and request changes before it is submitted."),
  ("What packages are available?", "There are three: a Single Placement (one op-ed or expert article), an Authority Series (three to five articles over four to eight weeks) and a Tier-1 Exclusive for placement in a leading national outlet. All three are priced as custom quotes."),
  ("How do I get started?", "You complete a seven-question brief covering your expertise, your position, your preferred tone and the outlets you want. It takes about 15 minutes, and our team then proposes the outlets, tone and angle for your first placement.")],
 {2:"Check: the page says unlimited revisions on Tier-1 and one or two rounds on other packages. I left revisions out.", 3:"Check: I left out the delivery time ('48 to 72 hours') and the named newspapers, which are unconfirmed commitments."})

# ---------- Marketing ----------
page('/what-we-do/marketing/content/',
 "GreaterHeight's content marketing service plans and produces articles, case studies, whitepapers and technical guides for technology and professional services brands. Every engagement starts with audience and competitor research and a content strategy, then moves to writing, distribution and monthly performance reporting.",
 [("What types of content do you produce?", "We produce articles, case studies, whitepapers, technical guides, thought leadership pieces and newsletter content, written by people with subject-matter knowledge."),
  ("Who is the content service for?", "It is for technology companies, IT consultancies and agencies, and professional services firms whose buyers research extensively before they decide."),
  ("How does a content engagement start?", "It starts with a strategy phase: audience and competitor research, then a topic cluster map, a priority content list and an editorial calendar. Writing begins only after that."),
  ("How is content performance reported?", "We publish with full SEO implementation and report monthly against metrics agreed with you, not just pageview counts.")],
 {})

page('/what-we-do/marketing/cro/',
 "Conversion rate optimisation finds out why visitors do not sign up, enquire or buy, and fixes it through testing. We start with an audit of your analytics, heatmaps and recordings, rank hypotheses by impact, run A/B and multivariate tests to statistical significance, then implement and monitor the winners.",
 [("What is conversion rate optimisation?", "CRO is the systematic process of increasing the share of your website visitors who take a desired action, such as signing up, getting in touch, buying or downloading."),
  ("Does CRO mean redesigning my website?", "No. It means finding out why visitors do not convert and removing those barriers one tested change at a time, based on data rather than opinion."),
  ("How do you decide what to test?", "Hypotheses come from behavioural data such as heatmaps, session recordings, funnel analysis and user research. They are ranked by likely impact and ease of implementation to give you a prioritised testing roadmap."),
  ("How do you know a test has worked?", "Tests run until they reach statistical significance before any conclusion is drawn. Winning variants are then implemented permanently, documented and monitored to check the gains hold.")],
 {})

page('/what-we-do/marketing/digital-reputation-services/',
 "Digital Reputation Services combine PR, search optimisation and content to shape what the internet says about you. Work starts with an audit of your search results, reviews and mentions, and can then cover search reputation, media relations, review management, crisis planning, thought leadership and Google and AI visibility.",
 [("What do digital reputation services include?", "They cover a digital footprint audit, search reputation management, PR and media relations, review and rating management, crisis planning, thought leadership, social media PR, personal and executive branding, Google and AI visibility, event PR and Knowledge Panel readiness."),
  ("Where does a reputation engagement start?", "It starts with an audit of your digital footprint across search, social, news and reviews. The audit ends in a gap analysis with a prioritised action plan and timeline."),
  ("Can negative search results be removed?", "We do not control other websites, so we cannot promise removal. The approach is to build positive, relevant content and profiles that rank for your name and brand, which reduces the visibility of damaging, outdated or misleading results."),
  ("Do you help with Google Knowledge Panels and AI search?", "Yes. We audit your entity and digital footprint, improve structured data and profile consistency, and work on how search engines and AI platforms understand who you are. Google decides whether to show a Knowledge Panel, so the work focuses on the signals that make you recognisable.")],
 {3:"Check: the page does not say whether removal is possible. I wrote that we cannot promise it. Confirm that matches how you work.", 4:"Check: 'Knowledge Panel submission' is listed on the page. I did not promise a panel."})

page('/what-we-do/marketing/display/',
 "Our display advertising service plans, buys and optimises programmatic display, retargeting and brand awareness campaigns across Africa and globally. Campaigns combine audience targeting, tested creative and ongoing bid optimisation, with transparent reporting that shows every impression, click and conversion against your business objectives.",
 [("What does display advertising management include?", "It includes audience strategy, creative development, media planning and buying, and ongoing optimisation and reporting."),
  ("Where do my ads run?", "We buy programmatically across the Google Display Network, premium publishers and African digital media networks, chosen for the audience you want to reach."),
  ("Can you run brand awareness and retargeting together?", "Yes. Prospecting campaigns for awareness and retargeting campaigns for conversion are managed as one programme."),
  ("How is display performance reported?", "Reporting is tied to your business objectives and shows impressions, clicks and conversions. It is supported by daily bid adjustments and weekly creative refreshes.")],
 {4:"Check: 'daily bid adjustments and weekly creative refresh' is on the page. Confirm it is how you work.", 2:"Check: the page says the creative is built by your in-house creative team. I left that out."})

page('/what-we-do/marketing/lead-gen/',
 "GreaterHeight's B2B lead generation service combines content, LinkedIn outreach, SEO, paid media and marketing automation to deliver sales-ready prospects. It is built for long-cycle enterprise sales, optimises for sales-accepted leads rather than form fills, and passes leads to your CRM with source attribution.",
 [("What is B2B lead generation at GreaterHeight?", "It is a multi-channel programme for enterprise technology and professional services companies, where sales cycles are longer and buying committees are larger. It combines content, outreach, SEO, paid media and automation to build and nurture demand."),
  ("Which channels do you use?", "We use content and lead magnets, paid LinkedIn, email outreach, SEO-optimised long-form content and retargeting, run in coordination with each other."),
  ("Which CRMs do you work with?", "Leads flow directly to your CRM, including Salesforce, HubSpot and Zoho, with full source attribution."),
  ("How do you measure lead quality?", "We optimise for sales-accepted lead rate rather than raw form submissions. Leads are scored by engagement and intent, and handed to your sales team when they are ready.")],
 {})

page('/what-we-do/marketing/link-building/',
 "GreaterHeight's link building service earns editorial backlinks through digital PR, content-led outreach and guest articles on authoritative publications. We do not buy links or use private blog networks. Every link is reported with its live URL, domain rating, referring page and anchor text.",
 [("How do you build links?", "We use three methods: digital PR with original research and expert commentary, content-led outreach built around useful resources, and guest editorial placement on relevant publications. We also use broken link building and competitor gap analysis."),
  ("Do you buy links or use private blog networks?", "No. We do not buy links, use private blog networks or take part in link schemes. The links we build are editorially earned."),
  ("What will I see in your reports?", "Reporting is monthly and covers each link acquired with its live URL, domain rating, referring page and anchor text, plus estimated traffic value and ranking impact."),
  ("How does a link building campaign start?", "It starts with an audit of your existing backlink profile, including high-value links to replicate, toxic links to disavow and the gap against your competitors. A targeted acquisition strategy follows.")],
 {2:"Check: this statement sits next to our paid Blog Network and Media Placement services. Confirm the wording is accurate for how you work, since those services sell placements. Digital PR pages now describe them as coverage, not links.", 3:"Check: 'estimated traffic value' and 'ranking impact' are from the page."})

page('/what-we-do/marketing/online-reputation/',
 "Our online reputation management service monitors what people find when they search for your brand across reviews, social media, news and search results. We start with an audit, then manage review responses, build positive content and set up monitoring with escalation for negative sentiment or potential crises.",
 [("What is online reputation management?", "It is systematic, long-term brand stewardship across the channels where your audience forms opinions. It covers monitoring mentions, managing reviews and building positive content, rather than spin."),
  ("What does the reputation audit cover?", "The audit reviews your search results, review platforms, social mentions and news coverage, to show what people currently find when they look for your brand."),
  ("How do you handle negative reviews?", "We set up response frameworks, review solicitation programmes and conflict resolution protocols for Google, Trustpilot and industry-specific platforms."),
  ("Do you prepare for crises?", "Yes. Response playbooks and activation procedures are prepared before you need them, and monitoring includes escalation protocols for negative sentiment spikes and potential crises.")],
 {})

page('/what-we-do/marketing/personal-branding/',
 "GreaterHeight's personal branding service helps founders, executives, consultants and senior professionals make their expertise visible, mainly through LinkedIn. We define your positioning, rebuild your profile, produce content in your own voice for your review, and support speaking and media opportunities.",
 [("Who is personal branding for?", "It suits professionals who already have genuine expertise and credibility, and a commercial reason to make it visible: founders and CEOs, management consultants and senior executives."),
  ("What does the service include?", "It includes personal brand strategy, LinkedIn profile optimisation, a LinkedIn content programme, thought leadership content, speaker positioning and an online presence audit."),
  ("Will the content sound like me?", "We interview you, extract your ideas and write in your voice, and you review everything before it is published. Content is rooted in your real expertise and views, not positions you do not hold."),
  ("Why focus on LinkedIn?", "For founders, executives and professional service providers, LinkedIn is where buyers, peers, clients and the media go to assess credibility, so a strong profile and steady content matter most there.")],
 {})

page('/what-we-do/marketing/ppc/',
 "GreaterHeight manages paid advertising across Google, Microsoft, YouTube, LinkedIn, Meta and TikTok with a focus on return on ad spend. You own your ad accounts, and we manage them with granted access. Monthly reports show cost per click, cost per lead, conversion rates and return on ad spend in plain language.",
 [("Which platforms do you manage?", "We manage Google Search, Shopping, Display and Performance Max, YouTube, Microsoft Ads, LinkedIn, Meta, Instagram and TikTok, chosen by where your buyers are."),
  ("Who owns the ad accounts?", "You do. Accounts are set up in your name with your payment method, and we manage them through granted access, so your data stays yours if the relationship ends."),
  ("Can you review my existing campaigns?", "Yes. A PPC audit of a Google Ads or Microsoft Ads account identifies wasted spend, structural problems and improvement opportunities, with a prioritised action plan."),
  ("When is PPC not the right answer?", "PPC alone is not enough when the offer does not convert, the landing page is not optimised, the budget is too thin to gather useful data, or paid traffic would be your only long-term acquisition channel.")],
 {2:"Check: the page says 'data portability guaranteed'. I wrote that your data stays yours, which follows from account ownership. Confirm.", 1:"Check: the page shows a 'Google Ads Partner' badge. Confirm GreaterHeight is a certified partner before we repeat it."})

page('/what-we-do/marketing/pr/',
 "Digital PR from GreaterHeight combines media relations with search-focused coverage tracking. We develop stories and data angles, pitch them to journalists at Nigerian, African and global publications, distribute press releases to relevant journalists and editors, and report coverage, backlinks and brand mention sentiment to you every month.",
 [("What is digital PR?", "It is media relations designed to earn editorial coverage that also has lasting value in search. We find the stories and data angles journalists want to cover, pitch them, and track the resulting coverage and backlinks."),
  ("How is it different from traditional PR?", "Traditional PR focuses on exposure. Digital PR also tracks the search value of coverage, such as the backlinks a placement earns and the domain rating of the publication."),
  ("How do you distribute press releases?", "We send them to relevant journalists and editors, rather than through broad wire services."),
  ("What do your monthly reports include?", "Reports cover coverage volume, the domain rating of placements, estimated search impact and brand mention sentiment.")],
 {2:"Check: the page says digital PR 'improves domain authority' and 'moves your website up the rankings'. I kept the wording neutral. Those lines still need rewording on the page.", 3:"Check: the page says journalists are chosen by relationships we hold at named outlets. Confirm before we state it."})

page('/what-we-do/marketing/reputation/',
 "GreaterHeight's reputation management service connects PR with search. We audit your digital footprint, then build and monitor the content, media coverage, profiles and reviews that shape what people find when they search for you or your brand. It is designed for founders, executives, professionals and trust-sensitive businesses.",
 [("What does the reputation service include?", "It follows six phases: understand (audit), position, build, amplify, monitor and strengthen. Together they cover content, media placements, profiles, review foundations, monitoring and ongoing optimisation."),
  ("Who is it for?", "It is for founders and entrepreneurs, CEOs and executives, consultants and advisors, public figures, high-trust businesses such as fintech, healthcare and legal firms, and African brands building their first serious digital presence."),
  ("What does the reputation audit cover?", "The audit looks at your search results, reviews, mentions, existing content and any narrative gaps that create vulnerability or missed opportunity."),
  ("How does PR connect to search?", "We treat media coverage, monitoring and search visibility as one system. The aim is for your story to be easy to find on Google and AI-powered search tools, and consistent wherever people look.")],
 {})

page('/what-we-do/marketing/seo/',
 "GreaterHeight's SEO service builds organic search presence on three foundations: technical SEO, content written to E-E-A-T standards, and editorial link building. We do not promise page-one rankings on a timeline. Work runs from a technical audit through execution, with monthly reporting on rankings, traffic and conversions.",
 [("What does your SEO service include?", "It includes technical SEO, keyword research and strategy, on-page optimisation, SEO content production, link building and local SEO."),
  ("Do you guarantee page-one rankings?", "No. We do not promise rankings on a timeline. We build the technical and content foundations that make strong rankings achievable and defensible, and we show you the work."),
  ("Which markets do you work in?", "We work on SEO for Nigeria, the UK, the US and international markets, including local and market-specific strategies for businesses expanding into new geographies."),
  ("Who will work on my SEO and how is it reported?", "A dedicated senior SEO lead is responsible for your programme from strategy to execution. Reports are monthly, in plain language, covering rankings, traffic, clicks and conversions.")],
 {4:"Check: 'dedicated senior SEO lead' and 'the person who conducts your audit attends your monthly calls' are on the page. Confirm they are true for every client.", 2:"Check: the page frames return over a 12 to 18 month horizon. I left timing out."})

page('/what-we-do/marketing/social-media/',
 "GreaterHeight's social media service plans and manages your presence on the platforms where your buyers spend time, including LinkedIn, Instagram, X and Meta ads. It covers strategy, content creation, community management, paid social and monthly reporting, focusing on community quality and business outcomes rather than follower counts.",
 [("Which platforms do you manage?", "We manage LinkedIn, Instagram, X and Meta, and run paid campaigns on Meta, LinkedIn, TikTok and X. Platforms are chosen by where your buyers spend time."),
  ("What does the service include?", "It includes social media strategy, content creation, community management, LinkedIn marketing, paid social advertising, and analytics and reporting."),
  ("How do you choose which platforms to use?", "Platform choice is a strategic decision based on where your buyers spend time and which format suits your message, not on which platforms are easiest to fill."),
  ("How do you measure success?", "We report monthly against agreed KPIs, such as engagement rates, follower quality, reach and business outcomes like enquiries and demos booked. We also hold regular performance calls, not just emailed reports.")],
 {})


CSS = """<style id="gh-answer-faq">
.answer-box{max-width:820px;margin:0 auto;padding:1.25rem 1.5rem;background:#fff;border:1px solid var(--border,#E8E4DC);border-left:4px solid var(--cr,#8C0D0C);border-radius:8px;font-family:inherit;}
.answer-box-label{font-size:.85rem;font-weight:700;color:var(--cr,#8C0D0C);margin:0 0 .4rem;}
.answer-box p:last-child{font-size:1.05rem;line-height:1.7;color:var(--txt,#2E2E2C);margin:0;}
.gh-inner{max-width:880px;margin:0 auto;padding:0 24px;}
.gh-answer-sec{padding:2.5rem 0 0;}
.gh-faq-sec{padding:4rem 0;background:var(--bg-alt,#F7F3EC);}
.ghfaq-wrap{max-width:820px;margin:0 auto;}
.ghfaq-wrap h2{font-size:clamp(1.6rem,2.8vw,2.1rem);font-weight:700;color:var(--txt,#2E2E2C);line-height:1.2;margin:0 0 8px;}
.ghfaq-list{margin-top:1.5rem;border-top:1px solid var(--border,#E8E4DC);}
.ghfaq-item{border-bottom:1px solid var(--border,#E8E4DC);}
.ghfaq-q{display:flex;align-items:flex-start;justify-content:space-between;gap:1rem;width:100%;padding:1.25rem 0;background:none;border:none;cursor:pointer;text-align:left;font-family:inherit;font-size:1.1rem;font-weight:700;color:var(--txt,#2E2E2C);line-height:1.4;}
.ghfaq-q:hover{color:var(--cr,#8C0D0C);}
.ghfaq-icon{flex-shrink:0;width:22px;height:22px;position:relative;margin-top:2px;}
.ghfaq-icon::before,.ghfaq-icon::after{content:'';position:absolute;left:50%;top:50%;width:14px;height:2px;margin:-1px 0 0 -7px;background:var(--cr,#8C0D0C);transition:transform .2s;}
.ghfaq-icon::after{transform:rotate(90deg);}
.ghfaq-q[aria-expanded="true"] .ghfaq-icon::after{transform:rotate(0deg);}
.ghfaq-a{padding:0 2rem 1.25rem 0;}
.ghfaq-a[hidden]{display:none;}
.ghfaq-a p{font-size:1rem;color:var(--txt-2,#6A6A64);line-height:1.75;max-width:70ch;margin:0;}
@media(max-width:640px){.ghfaq-a{padding-right:0;}.ghfaq-q{font-size:1rem;}}
</style>
"""

def faq_section(items):
    rows = ''
    for i, (q, a) in enumerate(items, 1):
        rows += (f'          <div class="ghfaq-item">\n'
                 f'            <button class="ghfaq-q" type="button" id="faq-q-{i}" aria-expanded="false" aria-controls="faq-a-{i}"><span>{html.escape(q, quote=False)}</span><span class="ghfaq-icon" aria-hidden="true"></span></button>\n'
                 f'            <div class="ghfaq-a" id="faq-a-{i}" role="region" aria-labelledby="faq-q-{i}"><p>{html.escape(a, quote=False)}</p></div>\n'
                 f'          </div>\n')
    return ('  <section class="gh-faq-sec" id="faq" aria-labelledby="faq-heading">\n    <div class="gh-inner">\n      <div class="ghfaq-wrap">\n'
            '        <h2 id="faq-heading">Frequently asked questions</h2>\n        <div class="ghfaq-list">\n' + rows +
            '        </div>\n      </div>\n    </div>\n'
            "    <script>document.querySelectorAll('.ghfaq-q').forEach(function(b){var a=document.getElementById(b.getAttribute('aria-controls'));a.hidden=true;b.addEventListener('click',function(){var o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',String(!o));a.hidden=o;});});</script>\n"
            '  </section>\n\n')

def answer_section(text):
    return ('  <section class="gh-answer-sec">\n    <div class="gh-inner">\n      <div class="answer-box">\n        <p class="answer-box-label">In short</p>\n'
            f'        <p>{html.escape(text, quote=False)}</p>\n      </div>\n    </div>\n  </section>\n\n')

SW = 'font-size:1.3rem;line-height:1.25;'
def sbox(num, label):  # stat-box (service pages)
    return f'<div class="stat-box"><div class="stat-num" style="{SW}">{num}</div><div class="stat-label">{label}</div></div>'
def sitem(num, label):  # stat-item (photo-hero pages)
    return f'          <div class="stat-item"><span class="stat-number" style="font-size:1.6rem;line-height:1.2;">{num}</span><span class="stat-label">{label}</span></div>\n'

def replace_stat_items(s, items):
    pat = re.compile(r'(?:[ \t]*<div class="stat-item"><span class="stat-number">.*?</span></div>\n){4}', re.S)
    assert len(pat.findall(s)) == 1, 'stat-item block'
    return pat.sub(''.join(sitem(n, l) for n, l in items), s, count=1)

EDITS = {}
def edit(url, *pairs): EDITS[url] = list(pairs)

D = '/what-we-do/digital-pr-communication/'
M = '/what-we-do/marketing/'
edit(D+'media-placement/',
 ('Starting from ₦20,000, with Google-indexed placements on every order.', 'Starting from ₦20,000, with Google indexing tracked on every order.'),
 ('<div class="stat-num">100%</div><div class="stat-label">Google Indexed</div>', '<div class="stat-num">Tracked</div><div class="stat-label">Google Indexing</div>'),
 ('<div class="step-title">Published &amp; Indexed</div><p class="step-desc">Your content is submitted, published, and confirmed as Google-indexed. You receive a coverage report within the outlet\'s delivery window.</p>',
  '<div class="step-title">Published &amp; Tracked</div><p class="step-desc">Your content is submitted and published. We track whether Google has indexed it, which Google decides and we cannot guarantee, and you receive a coverage report.</p>'))
edit(D+'thought-leadership/',
 ('<span class="tl-badge">Top Publications</span>', '<span class="tl-badge">National Outlets</span>'),
 ('<span class="tl-badge">48–72hr Delivery</span>', '<span class="tl-badge">Timing Agreed in Quote</span>'),
 ('<div class="price-feat">48–72hr delivery</div>', '<div class="price-feat">Timing agreed in your quote</div>'),
 ('Placement in Vanguard, Guardian, Punch, BusinessDay, or The Nation', 'Placement in a leading national outlet'),
 ('Unlimited revisions until approval', 'Revisions agreed in your quote'),
 ('<div class="pipe-title">Live &amp; Indexed</div>', '<div class="pipe-title">Live &amp; Tracked</div>'),
 ('You receive the live link, confirmation of Google indexing, and a performance summary within 7 days of publication.', 'You receive the live link, and we track whether Google has indexed it and report the status.'),
 ('<h2>Know what placement in each outlet costs</h2>', '<h2>Know what placement in each outlet tier costs</h2>'),
 ('Get published as a named expert in Vanguard, Guardian, BusinessDay and 20+ top outlets. Expert ghostwriting, strategic brief and guaranteed byline placement.',
  'Thought leadership PR in Nigeria: expert ghostwriting, a strategic brief and your byline in national publications. Custom quotes for single articles and series.'))
edit(D+'quarterly-retainer/',
 ('Twelve articles over twelve weeks keep your brand visible', 'A steady programme of coverage over twelve weeks keeps your brand visible'),
 ('All article writing, editing, and proofreading handled in-house. No outsourcing.', 'Article writing, editing, and proofreading are included.'))
edit(M+'content/',
 ('<div class="badge-num">16+</div>\n              <div class="badge-label">Years in content</div>', '<div class="badge-num">15+</div>\n              <div class="badge-label">Years in technology</div>'))
edit(M+'cro/',
 (sbox_old := '<div class="stat-box"><div class="stat-num">34%</div><div class="stat-label">Average Conversion Uplift</div></div>', sbox('Data-led', 'Every hypothesis comes from behavioural data')),
 ('<div class="stat-box"><div class="stat-num">2-week</div><div class="stat-label">First Test Cycle</div></div>', sbox('Prioritised', 'Testing roadmap ranked by impact and ease')))
edit(M+'display/',
 ('<div class="stat-box"><div class="stat-num">50M+</div><div class="stat-label">Monthly Impressions Managed</div></div>', sbox('Programmatic', 'Buying across Google Display and African publishers')),
 ('<div class="stat-box"><div class="stat-num">3.2×</div><div class="stat-label">Average ROAS on Retargeting</div></div>', sbox('Retargeting', 'Prospecting and retargeting managed together')))
edit(M+'lead-gen/',
 ('<div class="stat-box"><div class="stat-num">2.4×</div><div class="stat-label">Average Pipeline Value Increase</div></div>', sbox('Pipeline', 'Programmes built to feed your sales pipeline')),
 ('<div class="stat-box"><div class="stat-num">90-day</div><div class="stat-label">Quick-Start Programme</div></div>', sbox('Quick-start', 'Programme, scoped to your timeline')))
edit(M+'online-reputation/',
 ('<div class="stat-box"><div class="stat-num">24/7</div><div class="stat-label">Brand Monitoring</div></div>', sbox('Ongoing', 'Brand monitoring and alerting')),
 ('<div class="stat-box"><div class="stat-num">4.2★</div><div class="stat-label">Average Review Rating Achieved</div></div>', sbox('Reviews', 'Response and solicitation programmes')),
 ('<div class="stat-box"><div class="stat-num">48hrs</div><div class="stat-label">Crisis Response Activation</div></div>', sbox('Crisis-ready', 'Response playbooks prepared in advance')))
edit(M+'pr/',
 ('and earning the domain authority that moves your website up the rankings.', 'and earning coverage that carries lasting value in search.'),
 ('<div class="stat-box"><div class="stat-num">50+</div><div class="stat-label">Media Placements Per Year</div></div>', sbox('Story-led', 'Pitching built on data, angles and relevance')),
 ('<div class="stat-box"><div class="stat-num">DR 50+</div><div class="stat-label">Average Domain Rating of Placements</div></div>', sbox('Tracked', 'Coverage and backlinks reported monthly')),
 ('the coverage it generates has a measurable, lasting value in search. A placement in TechCabal, BusinessDay, or The Guardian builds brand credibility — and the backlink from that placement improves your domain authority for months and years afterwards.',
  'the coverage it generates can also carry lasting value in search. A placement in a respected publication builds brand credibility, and any backlink it earns is a signal that search engines can take into account.'),
 ('Link acquisition strategy aligned with your SEO keyword and domain authority targets.', 'Coverage and link strategy aligned with your SEO keyword targets.'),
 ('<strong style="color:var(--forest-deep);">Nigerian media expertise:</strong> <span style="color:var(--txt-2);">We know TechCabal, Nairametrics, BusinessDay, Punch Tech, and the journalists who cover the African technology story.</span>',
  '<strong style="color:var(--forest-deep);">Nigerian media focus:</strong> <span style="color:var(--txt-2);">We pitch to the technology, finance and business journalists who cover the African story, matching each story to the right publication.</span>'))
edit(M+'ppc/',
 ('<span class="hero-meta-label">Google Ads Partner</span>', '<span class="hero-meta-label">Google Ads Management</span>'),
 ('data portability guaranteed if the relationship ends.', 'your data stays with you if the relationship ends.'))
edit(M+'personal-branding/',
 ('<span class="hero-meta-value">100%</span><span class="hero-meta-label">Authentic Voice</span>', '<span class="hero-meta-value">Your</span><span class="hero-meta-label">Voice, Reviewed by You</span>'),
 ('<div class="badge-num">1bn+</div>\n              <div class="badge-label">LinkedIn users</div>', '<div class="badge-num" style="font-size:1.6rem;">LinkedIn</div>\n              <div class="badge-label">Where B2B authority is built</div>'))
edit(M+'seo/',
 ('Measurable return on investment over a 12–18 month horizon', 'Measurable return on investment, tracked in monthly reports'))
edit(M+'social-media/',
 ('<div class="badge-num">12+</div>\n              <div class="badge-label">Platforms managed</div>', '<div class="badge-num">4</div>\n              <div class="badge-label">Core platforms managed</div>'))
edit(M+'reputation/',
 ('Within four months, we rebuilt the digital narrative', 'We rebuilt the digital narrative'),
 ('<div class="work-stat-num">4×</div>\n                <div class="work-stat-label">Search visibility</div>', '<div class="work-stat-num">Search</div>\n                <div class="work-stat-label">Presence rebuilt</div>'),
 ('<div class="work-stat-num">12</div>\n                <div class="work-stat-label">Media placements</div>', '<div class="work-stat-num">Media</div>\n                <div class="work-stat-label">Placements earned</div>'),
 ('<div class="work-stat-num">90d</div>\n                <div class="work-stat-label">Time to results</div>', '<div class="work-stat-num">Content</div>\n                <div class="work-stat-label">Programme delivered</div>'))

STATS = {
 M+'content/': [('Strategy first', 'Audience and search research before any writing'), ('SEO-led', 'Keyword and intent research informs every brief'), ('Expert-reviewed', 'Your subject experts are interviewed before writing'), ('15+', 'Years of technology experience')],
 M+'seo/': [('Technical', 'Crawlability, speed and structure fixed first'), ('Content', 'Written to E-E-A-T standards'), ('Authority', 'Editorial links, never link schemes'), ('Monthly', 'Plain-language reporting on rankings, traffic and conversions')],
 M+'social-media/': [('Platform fit', 'Channels chosen by where your buyers spend time'), ('Community', 'Quality of relationships over follower counts'), ('LinkedIn', 'The core channel for B2B brands'), ('Monthly', 'Performance reviews against agreed KPIs')],
 M+'ppc/': [('ROAS', 'Managed against return on ad spend, not clicks'), ('Intent', 'Search campaigns built around high-intent queries'), ('Audited', 'Accounts reviewed for wasted spend and structure'), ('Matched', 'Landing pages built for the specific ad')],
}

TL_OLD = re.compile(r'<thead><tr><th>Outlet</th><th>Tier</th>.*?</tbody>', re.S)
TL_NEW = ('<thead><tr><th>Outlet tier</th><th style="text-align:right;">Per Placement</th></tr></thead>\n        <tbody>\n'
 '          <tr><td>National News</td><td class="outlet-price" style="text-align:right;">₦50,000 to ₦100,000</td></tr>\n'
 '          <tr><td>Premium National</td><td class="outlet-price" style="text-align:right;">₦40,000 to ₦130,000</td></tr>\n'
 '          <tr><td>Tier-1 National</td><td class="outlet-price" style="text-align:right;">₦150,000</td></tr>\n'
 '          <tr><td>Tier-1 Business</td><td class="outlet-price" style="text-align:right;">₦150,000</td></tr>\n        </tbody>')

for url, (answer, faqs, _chk) in P.items():
    path = url.strip('/') + '/index.html'
    s = open(path, encoding='utf-8').read()
    if 'id="faq"' in s:
        print('skip (already done):', url); continue
    for old, new in EDITS.get(url, []):
        exp = 4 if old.startswith('Get published as a named expert') else 1
        assert s.count(old) == exp, (url, old[:70], s.count(old))
        s = s.replace(old, new)
    if url in STATS: s = replace_stat_items(s, STATS[url])
    if url.endswith('thought-leadership/'):
        assert len(TL_OLD.findall(s)) == 1; s = TL_OLD.sub(TL_NEW, s)
        # description also lives in og/twitter tags via the same string (handled above, count would be 3)
    wc = len(answer.split()); assert 40 <= wc <= 60, (url, wc)
    a = s.index('<main'); b = s.index('</main>')
    m = s[a:b]
    first = re.search(r'<section[^>]*>', m)
    if first and 'hero' in first.group(0):
        e = m.index('</section>', first.start()) + len('</section>\n')
        m = m[:e] + '\n' + answer_section(answer) + m[e:]
    else:  # Digital PR pages: hero is a div before the first section
        m = m[:first.start()] + answer_section(answer).lstrip() + '  ' + m[first.start():]
    cta = '  <div class="cta-band">' 
    if cta in m: i = m.index(cta)
    else:
        i = [x.start() for x in re.finditer(r'<section[^>]*>', m)][-1]
        i = m.rfind('\n', 0, i) + 1
    m = m[:i] + faq_section(faqs) + m[i:]
    s = s[:a] + m + s[b:]
    s = s.replace('</head>', CSS + '</head>', 1)
    open(path, 'w', encoding='utf-8').write(s)
    print(url, 'done')
