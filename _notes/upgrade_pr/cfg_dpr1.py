def faq(items):
    return [
        ['Does a press release itself improve Google rankings?',
         'Not directly. A release that is simply distributed does not improve rankings on its own. What can help is coverage on credible sites that real readers visit and, where an editor adds a normal link, a link back to yours. The coverage is the asset, not the release itself.'],
        ['What type of media coverage has the most SEO value?',
         'Coverage on credible news and industry sites that have a real readership, where the link to your site is a normal editorial link. Third-party measures such as Domain Authority or Domain Rating can help you compare outlets, but they are not Google metrics. Links in paid placements are expected to be marked nofollow or sponsored, so do not buy a placement for its link alone.'],
        ['Do paid press release placements break Google\'s rules?',
         'Not by themselves. Google\'s spam policies treat buying or selling links that pass ranking credit as link spam, and they say it is not a violation when paid links are qualified with rel="nofollow" or rel="sponsored". Ask any provider, including us, how the link in a placement will be marked, and judge the placement on reach and credibility first.'],
        ['Can negative PR coverage harm our search rankings?',
         'Negative coverage is first a reputation problem. In search, the practical effect is that a negative story can appear prominently when people search your name and can reduce clicks to your own pages. The sensible response is to publish accurate, credible coverage and keep your own pages strong, rather than trying to remove the story.'],
        ['How many press releases should we issue per month for SEO benefit?',
         'Quality matters far more than quantity. One story in a reputable publication is usually worth more than several releases pushed through a wire service. Pitch stories that journalists actually want to run rather than issuing frequent announcements.'],
    ]

CFG = dict(
    slug='does-pr-help-google-ranking',
    subtitle='Press coverage can support your search visibility, but not through the shortcuts many people expect. Here is what is worth planning for, and what is not.',
    tags=[('digital-pr', 'Digital PR'), ('seo', 'SEO'), ('nigerian-business', 'Nigerian Business'), ('visibility', 'Visibility')],
    related=['seo-vs-reputation-management', 'geo-ai-search-recommendations', 'press-release-vs-sponsored-post-vs-oped'],
    tldr=[
        'A press release does not lift rankings by itself. Coverage on credible sites can help through brand searches, referral traffic and, where editors add normal links, link signals.',
        'Google does not publish an "authority" score. Domain Authority and Domain Rating are third-party estimates, useful for comparing outlets, not Google ranking factors.',
        'Google treats links bought to pass ranking credit as link spam unless they are marked nofollow or sponsored, so judge a paid placement on reach and credibility, not on link equity.',
        'Brand searches usually benefit first. Competitive keywords need on-site SEO alongside PR and take months, and no one can promise a date.',
        'Track results in Search Console, Google Analytics 4 and a backlink tool, and report over quarters, not days.',
    ],
    sources=[
        ('Google Search Central, Spam policies for Google web search', 'https://developers.google.com/search/docs/essentials/spam-policies'),
        ('Google Search Central, Qualify your outbound links to Google', 'https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links'),
        ('Google Search Central, Creating helpful, reliable, people-first content', 'https://developers.google.com/search/docs/fundamentals/creating-helpful-content'),
        ('Google Search Central, Ask Google to recrawl your URLs', 'https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl'),
        ('Google Search Central, AI features and your website', 'https://developers.google.com/search/docs/appearance/ai-features'),
        ('Google Business Profile Help, Tips to improve your local ranking on Google', 'https://support.google.com/business/answer/7091'),
        ('HubSpot, What is Domain Authority?', 'https://blog.hubspot.com/marketing/domain-authority'),
        ('Search Engine Journal, Domain Authority', 'https://www.searchenginejournal.com/ranking-factors/domain-authority/'),
        ('OpenAI Help Center, ChatGPT search', 'https://help.openai.com/en/articles/9237897-chatgpt-search'),
    ],
    method=('This article draws on GreaterHeight Technologies\' experience of planning and placing <a href="/what-we-do/digital-pr-communication/">digital PR</a> for Nigerian businesses. '
            'Statements about Google\'s policies and features come from Google Search Central and Google Business Profile Help, listed above, and were checked in December 2026. Google updates these documents, so read the originals before relying on them. '
            'Domain Authority and Domain Rating are third-party metrics and are described as such. Observations about timing and results come from our own campaigns, are indicative only, and are not guarantees. '
            'This article is general information, not legal or financial advice.'),
    faq=faq,
    replace={
        0: None,
        3: '''<figure class="inline-img">
<img alt="Editorial placement on Nigerian digital media building brand authority for search performance" height="450" loading="lazy" src="/assets/images/digital-pr-blog/dpr-article-3-body-1.jpg" width="800"/>
<figcaption>Coverage on a trusted Nigerian outlet can bring referral traffic and brand searches, and a normal editorial link can add a ranking signal. None of these is guaranteed.</figcaption>
</figure>''',
        4: '''<p>When your story is published on a credible platform such as Vanguard, BusinessDay or TechCabal, it creates a mention of your brand on a site that readers and search engines already know. Links help search engines discover pages and understand how they relate to one another, which is why the quality of the sites that link to you matters more than the number of links. Google does not publish a score for "authority". What consistent coverage does is make your brand easier to find and easier to verify, which supports your search presence over time.</p>''',
        5: '''<p>This does not translate into an immediate rankings jump for your target keywords. What it can do is support your visibility over time, alongside the on-site work described later in this article.</p>''',
        7: '''<p>Not all press coverage creates the same SEO value. One variable is whether the outlet links to your website, and how that link is marked.</p>''',
        8: '''<ul>
<li>Normal editorial links are added by an editor or journalist on their own judgement. Search engines can treat them as a sign that another site considers your page worth citing.</li>
<li>Links marked rel="nofollow" or rel="sponsored" are qualified links. Google describes these markings as the way to flag paid or unendorsed links, so you should not expect ranking credit from them. They still bring brand mentions and referral traffic.</li>
</ul>''',
        9: '''<p>The link type varies from one placement to another. We confirm the link type for each placement and record every live link in your completion report, so you know exactly what you have received. Where a placement is paid for, Google expects links that could pass ranking credit to be qualified, so treat link equity as a possible extra and never as the reason to buy a placement.</p>''',
        11: '''<p>When your story goes live on a site that Google crawls regularly, the page can be indexed. Google says crawling can take anywhere from a few days to a few weeks, and it does not guarantee that every page will be indexed. Once indexed, the page can:</p>''',
        12: '''<ul>
<li>Appear in search results for queries related to your brand or story topic</li>
<li>Support your brand's visibility when it is mentioned consistently across several credible sites (whether Google shows a Knowledge Panel is Google's decision, and PR alone cannot request one)</li>
<li>Appear in news-style results for recent announcements, where the publication qualifies</li>
</ul>''',
        15: '''<p>This is an increasingly important dimension of digital PR. AI search tools, including Google's AI features and ChatGPT search, retrieve information from web pages when they answer questions about companies, brands and industries.</p>''',
        16: '''<p>If your story sits on a credible, crawlable page, it becomes one of the pages these tools can find and cite when someone asks about your company or sector. Nothing guarantees that it will be used, and answers vary by question and by tool. This is why we note AI discoverability in our completion reporting.</p>''',
        17: '''<div class="box note">
<span class="box-label">What you can control</span>
<p>No one can promise that an AI tool will mention your company. What you can control is whether accurate, credible pages about you exist and can be found.</p>
</div>''',
        19: '''<p>Honest disclaimer: press release distribution is not a shortcut to page one for competitive keywords. If you are trying to rank for "best bank in Nigeria" or "top Lagos tech company," you need a sustained content and SEO strategy alongside PR. What PR can do:</p>''',
        20: '''<ul>
<li>Supports your overall SEO effort through brand visibility and, where links are normal editorial links, link signals</li>
<li>Creates indexed pages that can appear for your brand name and story keywords</li>
<li>Generates referral traffic from people who read your story on the outlet</li>
<li>Establishes your brand in the public record, which is important for trust</li>
</ul>''',
        24: '''<ul>
<li>Include a clear link to a specific page on your site (not just the homepage) in every press release</li>
<li>Use your target keyword naturally in the headline and opening paragraph</li>
<li>Time announcements to coincide with existing search interest: a product launch, an industry event, a trending topic</li>
<li>Place consistently rather than in one burst, so your brand keeps appearing in credible sources</li>
</ul>''',
        28: '''<p>Wire distribution services push your release to many sites at once through automated syndication. The resulting placements often appear on aggregators and republication sites. They can give you a long list of live URLs, but the SEO value is usually small: the sites often have little readership of their own, and the same text appears on many pages. Note also that Google lists links with optimised anchor text in press releases distributed on other sites as a form of link spam, so keep any link in a release natural and relevant.</p>''',
        29: '''<p>Earned coverage is different. An editor at a publication such as Vanguard, BusinessDay, TechCabal or Nairametrics has decided independently that your story is worth publishing. That gives you credible visibility with real readers and, where the outlet adds a normal link, a stronger signal than an aggregator copy. Where an outlet rewrites your story rather than reprinting it, you also get original content rather than a duplicate.</p>''',
        30: '''<p>When evaluating any digital PR service, ask which specific outlets will publish, whether each placement is earned or paid, how the link will be marked, and what proof of publication you will receive. A single credible outlet is usually worth more to you than fifty aggregator copies on sites you have never heard of.</p>''',
        31: '<h2>Domain Authority: A Third-Party Metric, Not a Google Score</h2>',
        32: '''<p>Domain Authority (DA) is a score created by Moz that estimates how likely a site is to rank in search, based largely on its links. Ahrefs offers a similar measure called Domain Rating (DR). Neither is a Google ranking factor, and different tools often give different numbers for the same site. Use them to compare outlets with each other, not as a promise of what a placement will do for your rankings.</p>''',
        33: '''<p>Rather than relying on a single number, look at the outlet itself. Does it publish original reporting? Does it have a real readership in your target market? Does its content show up in Google for relevant topics? Do other credible sites cite it? A placement on a site that passes these checks is genuinely valuable, whatever a tool says.</p>''',
        34: '''<p>What this means in practice: several placements on credible outlets over a quarter can improve your brand's visibility and the number of referring domains that backlink tools report for your site. Treat that movement as a trend to watch, not a result to guarantee.</p>''',
        35: '''<p>Compare this with aggregator placements or sponsored posts on sites with minimal readership: the placement exists, but its contribution to your visibility is small.</p>''',
        36: '<h2>E-E-A-T and Credible Coverage</h2>',
        37: '''<p>Google's guidance on helpful content describes E-E-A-T (Experience, Expertise, Authoritativeness and Trustworthiness) as a way of thinking about content quality. Google also says E-E-A-T is not itself a specific ranking factor, and that trust is the most important of the four. So it would be wrong to claim that press coverage "builds an E-E-A-T score". The sensible reading is narrower: independent coverage is evidence that your business is real and that others will vouch for it.</p>''',
        38: '''<p>When a journalist at an established outlet writes about your company, readers see an independent party taking your business seriously. A copy of the same release on an aggregator carries little of that. This is first a trust benefit for people, and only possibly an indirect benefit for search.</p>''',
        39: '''<p>This helps explain why two companies can run similar campaigns and see different results. Coverage that real readers see and trust does more than copies that nobody reads.</p>''',
        41: '''<p>For businesses serving Nigerian markets, coverage in Nigerian publications can help with local visibility. Google says local results are based mainly on relevance, distance and prominence, and that prominence reflects what Google knows about a business from across the web, including links, articles and directories.</p>''',
        42: '''<p>Press coverage that mentions your company can support this in several ways:</p>''',
        43: '''<ul>
<li><strong>Google Business Profile:</strong> Your profile remains the main local ranking asset. Make sure the name, address and phone number in your press releases match your profile exactly.</li>
<li><strong>Local-intent searches:</strong> Searches such as "top fintech companies in Lagos" draw on many signals, and coverage in Nigerian publications adds to the evidence that you operate there.</li>
<li><strong>AI search for Nigerian context:</strong> When someone asks an AI tool about companies in a Nigerian sector, the tool retrieves pages from the web. Credible Nigerian coverage gives it something accurate to find.</li>
</ul>''',
        44: '''<p>Professional services, fintech and healthcare are sectors where trust is part of the buying decision. An investor, a procurement officer or a corporate buyer researching your company will often meet your press coverage before they meet your website, so accuracy and consistency matter.</p>''',
        45: '''<div class="table-wrap">
<table>
<thead>
<tr>
<th>Benefit</th>
<th>What coverage can contribute</th>
<th>How to check</th>
</tr>
</thead>
<tbody>
<tr>
<td>Brand search visibility</td>
<td>Coverage can appear when people search your company name</td>
<td>Search Console impressions for brand queries</td>
</tr>
<tr>
<td>Referral traffic</td>
<td>Readers click through from the outlet to your site</td>
<td>Referral report in Google Analytics 4</td>
</tr>
<tr>
<td>Link signals</td>
<td>Normal editorial links can support your site's standing</td>
<td>Referring domains in a backlink tool</td>
</tr>
<tr>
<td>Trust with buyers</td>
<td>Independent coverage you can point investors and clients to</td>
<td>Whether prospects mention it</td>
</tr>
<tr>
<td>AI and local visibility</td>
<td>Credible pages that AI tools and Google can find</td>
<td>Spot-check AI answers and your Business Profile insights</td>
</tr>
</tbody>
</table>
</div>''',
        49: '''<ul>
<li><strong>Google Search Console:</strong> Monitor impressions and clicks for your brand name queries in the weeks following a campaign. A rise in brand search impressions suggests that coverage is driving awareness and that people are looking you up.</li>
<li><strong>Google Analytics 4:</strong> Check referral traffic from each placed outlet. Even a small volume of referral clicks shows that readers engaged enough to visit your site.</li>
<li><strong>Ahrefs or Semrush (or Ubersuggest for a free option):</strong> Monitor your domain rating and the number of referring domains over time. Consistent coverage may show up as an upward trend in referring domains over a quarter.</li>
<li><strong>Google Alerts:</strong> Set an alert for your brand name to track organic pickup, where other sites reference your original coverage without direct commissioning.</li>
</ul>''',
        52: '''<div class="box note">
<span class="box-label">Important note on attribution</span>
<p>PR's contribution to SEO is rarely a straight line. A link from a credible outlet does not cause an instant keyword ranking jump. At best it contributes, alongside on-site SEO, to making your site more competitive across a range of queries over time. Measure over quarters, not days.</p>
</div>''',
        54: '''<p>This is the question most clients ask. The honest answer is that nobody can promise a date, because search engines decide when, and whether, to index and rank any page. As a guide, this is what we have seen in our own campaigns:</p>''',
        55: '''<ul>
<li><strong>Brand name searches:</strong> Coverage can begin to appear for searches of your company name once Google has indexed the page. Google says crawling can take anywhere from a few days to a few weeks. This is usually the fastest and most reliable SEO outcome from PR.</li>
<li><strong>Referral traffic:</strong> This begins at publication and is usually strongest while the story is fresh on the outlet and its social feeds, then tapers to a low steady trickle as the article ages.</li>
<li><strong>Authority and link metrics:</strong> Third-party metrics move slowly and respond to sustained coverage. A single placement rarely changes them, and a quarterly programme of consistent placements is more likely to show a trend.</li>
<li><strong>AI answers:</strong> These vary considerably by tool and by question, and cannot be promised. Treat any appearance as a bonus.</li>
<li><strong>Competitive keyword rankings:</strong> PR alone will not deliver these. Combined with on-site content that targets specific keywords, credible links can support a competitive ranking, but plan for months of sustained effort.</li>
</ul>''',
        56: '''<p>If you are running a one-off placement to test the channel, the most visible and attributable outcomes to look for are brand name search performance and referral traffic, not keyword rankings. Set expectations at that level and you will be able to judge the return accurately.</p>''',
        59: '''<p>The compound effect works because a steady pattern of coverage keeps your brand visible and gives people repeated, independent reasons to trust you. We cannot say how any search engine weighs such a pattern, but a brand that appears in credible sources every month is easier to find and verify than one that appears in a cluster once a year.</p>''',
        60: '''<p>Beyond search, AI tools that retrieve web pages can only cite what exists. A brand with steady, accurate, crawlable coverage gives them more to find than a brand that had one burst of activity and then disappeared from the record.</p>''',
        62: '''<p>Consistency does not require a press release every week. For most businesses, our guideline is three to four placements per month, structured around genuine announcements, thought leadership pieces and reactive commentary on sector news. Our quarterly retainer is structured around this cadence, with a planned content calendar that sequences coverage around your business milestones rather than inventing news for its own sake.</p>''',
        66: '''<p>In local SEO, a citation is any online mention of your business name, often with your address and phone number. Google says local ranking draws on relevance, distance and prominence, and that prominence includes information from across the web, such as links, articles and directories. Consistent mentions from credible Nigerian outlets help Google match your business to the right profile.</p>''',
        67: '''<p>This benefit is separate from the link benefit discussed earlier. Even when a placement does not link to your website, a mention of your business name together with your location and sector is useful context for readers and for search engines.</p>''',
        68: '''<p>To make the most of it, state your company's name, address and phone number consistently across your website, your Google Business Profile and your press releases. Inconsistencies, such as different spellings of your company name or "Street" in one place and "St." in another, make it harder to match mentions to the same business. Google also says there is no way to request or pay for a better local ranking, so keep your profile complete and accurate.</p>''',
        71: '''<ul>
<li><strong>Brief your content team on each placement.</strong> Every placement is a credible source you can reference in your own blog posts, social media content and email newsletters.</li>
<li><strong>Link to the coverage from your website.</strong> When you publish a blog post or update a service page, link to your press coverage where it is relevant. This helps visitors verify your claims and gives them a reason to trust you.</li>
<li><strong>Align PR topics with your keyword targets.</strong> If your SEO strategy targets the cluster "Lagos fintech compliance software", your PR stories should naturally cover the same subject. The coverage builds visibility, and your on-site content captures the search demand.</li>
<li><strong>Use your press coverage in your retargeting audiences.</strong> Visitors who arrive from an editorial referral have already met your brand in a credible context. Build an audience from that traffic and serve them more specific, conversion-oriented content.</li>
</ul>''',
        75: '''<p>When reporting to stakeholders on PR-driven SEO, track these leading indicators: growth in brand search impressions (via Google Search Console), growth in referring domains (via Ahrefs or similar), movement in third-party authority metrics over successive quarters (as indicators, not targets), and the appearance of your company in AI-generated answers about your sector. Keyword rankings and organic traffic, where they follow, tend to do so over quarters, not weeks.</p>''',
        77: '''<p>A question that comes up often: if the goal is SEO, should we spend on PR placements or on paid links and sponsored content?</p>''',
        78: '''<p>The distinction matters. Google's spam policies list buying or selling links for ranking purposes as link spam, including advertorials or native advertising where payment is received for articles that include links that pass ranking credit. They also say it is not a violation to have paid links as long as they are qualified with rel="nofollow" or rel="sponsored". Earned coverage, where an editor independently chooses to run your story and adds a link, is a different thing.</p>''',
        79: '''<p>A paid placement, including a sponsored post or a distributed press release, should be treated as advertising for SEO purposes. Reputable publications disclose paid content and mark paid links, and you should expect that. Be wary of any provider that promises ranking gains from purchased links: Google says sites that break its spam policies can rank lower or not appear in results.</p>''',
        80: '''<p>GreaterHeight's Digital PR service is a paid service. We submit and place your story with publications, confirm how each link is marked, and report the result. Treat what you receive as visibility and credibility, and treat any ranking benefit as a bonus rather than the thing you paid for. It is not a shortcut, and it is not a substitute for strong pages on your own site.</p>''',
    },
    subs=[
        ('this is significantly less effective than a steady', 'this is less effective than a steady'),
    ],
)
