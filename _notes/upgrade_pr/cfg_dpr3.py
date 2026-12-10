def faq(items):
    return [
        ['What is the average cost of a press release in Nigeria?',
         'There is no single average, and we have not found an independent published benchmark that we can cite. Cost depends on whether you distribute to journalists yourself (which costs your time), buy individual placements, or take a bundle. GreaterHeight bundles run from ₦100,000 (Basic) to ₦1,100,000 (Executive), and micro-blog placements start at ₦20,000 per site. Ask any provider for an itemised quote.'],
        ['What can I get for the smallest budget?',
         'A micro-blog placement starts at ₦20,000 per site. Our Basic bundle is ₦100,000 and covers 2 national outlets, 3 micro-blog platforms, Google-indexed placement and a basic analytics report. If any provider quotes far less than this for named outlets, ask what is being left out, such as editorial review, indexing checks or reporting.'],
        ['Can I negotiate press release distribution pricing?',
         'Outlets set their own rates, and whether they negotiate on a one-off placement is up to them. With a managed service you buy a package at a price the provider sets, so the useful questions are what is included, whether per-outlet pricing is available (ours is on the Media Placement page), and what the terms are if something is not published.'],
        ['Is it worth paying for placement on a micro-blog if I am not familiar with the site?',
         'Yes, with an important qualification. A micro-blog placement adds volume coverage and indexed brand mentions at modest cost, but the blog\'s own audience is usually small. Because the placement is paid, any link in it should be marked nofollow or sponsored under Google\'s guidelines, so do not count on ranking benefits. Before buying, check that the site is indexed by Google, publishes real content regularly, and is open about being a paid placement. Our micro-blog network consists of verified, indexed sites.'],
        ['Is it worth paying for a press release wire service in Nigeria?',
         'It depends on your audience. Services such as PR Newswire distribute releases to newsrooms and media sites through direct feeds, which suits international visibility. For reaching Nigerian journalists and readers, targeted placements and relationships usually matter more than a wire drop. Ask what a service will deliver for your specific audience before you pay.'],
        ['What should a press release distribution budget include beyond writing costs?',
         'Budget for distribution to a qualified journalist list, media monitoring to track coverage, and follow-up time to respond to journalist queries. Many businesses underestimate the follow-up cost and miss coverage opportunities because enquiries go unanswered.'],
        ['How long do published press releases stay online?',
         'That is up to each publisher. Many outlets keep their archives online for years, but some remove or restructure old pages, so keep your own record. Your completion report lists each live URL, and you can save a copy or an archive link for your files.'],
        ['What happens if my press release is not published after I pay for distribution?',
         'Get the terms in writing from every provider, including us, before you pay, because no provider can promise that a particular editor will publish. At GreaterHeight, if a placement in your package is not published, we place it on an equivalent outlet instead.'],
        ['Should I pay for writing or supply my own press release?',
         'If you have in-house staff who understand the inverted pyramid structure, Nigerian English conventions and what appeals to Nigerian editors, writing in-house and paying only for distribution can be cost-effective. If writing is not a core skill, paid writing is worth considering, because a poorly structured release reduces your chance of placement. Our Essential, Authority and Executive bundles include writing.'],
        ['Can a startup distribute press releases effectively without a PR agency?',
         'Yes, with an investment of time. Build a targeted list of journalists who cover your sector, write to their specific interests, and follow up personally. The relationship-building takes months but can produce better results than mass distribution, and it costs less than an agency retainer.'],
    ]

CFG = dict(
    extra_css='@media(max-width:480px){.stat-tile-value{font-size:1.5rem;overflow-wrap:normal;}}',
    slug='how-much-does-press-release-distribution-cost-in-nigeria',
    naira=True,
    subtitle='What press release distribution costs in Nigeria, how per-outlet and bundle pricing work, and how to compare providers on what you actually receive.',
    tags=[('digital-pr', 'Digital PR'), ('nigerian-business', 'Nigerian Business'), ('media-relations', 'Media Relations'), ('pr', 'PR')],
    related=['press-release-vs-sponsored-post-vs-oped', 'how-long-does-it-take-to-get-published', 'how-to-get-featured-in-nigerian-news-outlets'],
    tldr=[
        'Pricing is either per outlet or by bundle. GreaterHeight bundles run from ₦100,000 (Basic) to ₦1,100,000 (Executive), and micro-blog placements start at ₦20,000 per site.',
        'The invoice price is only part of the cost. Writing, editorial review, submission, indexing checks and reporting are what separate a cheap quote from a useful one.',
        '"Wire distribution" can mean very different things. Ask any provider to name the outlets, show proof of past publication and explain how links are marked.',
        'Google expects paid links that could pass ranking credit to be marked nofollow or sponsored, so judge paid placements on reach and credibility, and treat links as a bonus.',
        'Measure results over time: referral traffic first, then brand searches, links and, if you track it, sales conversations.',
    ],
    sources=[
        ('PR Newswire, PR distribution and placement', 'https://www.prnewswire.com/me/products/pr-distribution-and-placement/'),
        ('Google Search Central, Spam policies for Google web search', 'https://developers.google.com/search/docs/essentials/spam-policies'),
        ('Google Search Central, Qualify your outbound links to Google', 'https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links'),
        ('Google Search Central, Ask Google to recrawl your URLs', 'https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl'),
        ('HubSpot, What is Domain Authority?', 'https://blog.hubspot.com/marketing/domain-authority'),
    ],
    method=('GreaterHeight bundle prices and the micro-blog starting price were confirmed by GreaterHeight in December 2026 and can change, so check the <a href="/what-we-do/digital-pr-communication/media-placement/">Media Placement</a> page for current figures. '
            'We have not found an independent published benchmark for press release prices in Nigeria, so statements about how providers differ reflect our own experience and are not market statistics. '
            'Statements about Google\'s link policies come from Google Search Central, and the description of wire services comes from PR Newswire\'s own product page, both listed above. '
            'This article is general information, not legal or financial advice.'),
    faq=faq,
    replace={
        0: None,
        1: '''<p>Press release distribution pricing in Nigeria can be inconsistent and opaque. Some services quote package prices without explaining what is included; others price by outlet but do not disclose the outlets. This article gives you a clear picture of what distribution costs, what determines the price, and how to get the best value for your budget.</p>''',
        9: '''<ul>
<li><strong>Tier 1, national newspapers (Vanguard, Punch, Guardian, The Nation, THISDAY):</strong> These are the highest-reach placements. Expect to pay at the premium end.</li>
<li><strong>Tier 2, business and finance outlets (BusinessDay, Nairametrics, Business Insider Africa):</strong> Specialist audiences and strong business credibility. Mid-to-premium range.</li>
<li><strong>Tier 3, digital and tech outlets (TechCabal, TechPoint Africa, Disrupt Africa):</strong> Engaged digital-native audiences. Competitive pricing.</li>
<li><strong>Tier 4, lifestyle and entertainment (BellaNaija, Pulse Nigeria):</strong> Consumer reach and strong social amplification. Variable pricing.</li>
<li><strong>Micro-blog network:</strong> Starting at ₦20,000 per site for independent blog placements. Best for volume coverage and indexed brand mentions. See the note on link types in the section on wire distribution below.</li>
</ul>''',
        12: '''<ul>
<li><strong>Basic (₦100,000):</strong> 2 national outlets, 3 micro-blog platforms, Google-indexed placement, basic analytics report. Best for small businesses making a first placement or testing a new message.</li>
<li><strong>Essential (₦200,000, most popular):</strong> 3 national outlets, 10 micro-blog platforms, press release writing included, SEO backlinks, full analytics report. Best for brands placing regularly who want writing handled for them.</li>
<li><strong>Authority (₦500,000):</strong> 6 national publications, 20 micro-blog platforms with backlinks, AI search visibility optimisation, priority editorial review. Best for brands building a consistent media presence or preparing for a significant announcement.</li>
<li><strong>Executive (₦1,100,000):</strong> 10 premium outlets, 50 micro-blog platforms, strategy call, media monitoring, full analytics. Best for high-stakes announcements, investor relations, or brands that need maximum coverage and documentation.</li>
</ul>''',
        16: '''<ol>
<li><strong>Outlet authority and audience size:</strong> Placing on Vanguard costs more than placing on a regional blog because its reach is far larger and its editorial standards are higher.</li>
<li><strong>Writing and production:</strong> If you supply ready-to-publish content, the cost is lower than if the service writes it for you. Good PR writing takes editorial skill and time.</li>
<li><strong>Number of outlets:</strong> Volume placements cost more in total but less per outlet, which is the economic logic behind bundle pricing.</li>
<li><strong>Speed:</strong> Same-day distribution, where available, typically carries a premium over standard 24–48 hour distribution.</li>
</ol>''',
        17: '''<div class="box note">
<span class="box-label">Compare like for like</span>
<p>Ask every provider for an itemised price per outlet and for a list of what is included and excluded. Our bundle prices are listed above, and per-outlet prices are on our Media Placement page. If a quote is far lower than the others, ask what has been left out.</p>
</div>''',
        21: '''<ul>
<li>Editorial review of your content before submission</li>
<li>Writing (on packages that include it)</li>
<li>Direct submission through our editorial contacts rather than cold email</li>
<li>Follow-up to confirm publication</li>
<li>Indexing tracking on every placed article</li>
<li>Link-type confirmation and documentation</li>
<li>A completion report with live links and reach estimates</li>
</ul>''',
        22: '''<p>Distribution services that quote very low prices may be cutting one or more of these steps. The most common omissions are editorial review, confirmed indexing, and post-publication reporting.</p>''',
        27: '''<p>Many brands price-shop press release distribution without understanding what actually varies between providers. When two packages differ greatly in price, the gap is not necessarily margin: it often reflects different levels of service, outlet quality and reporting.</p>''',
        28: '''<div class="stat-row">
<div class="stat-tile">
<span class="stat-tile-value">₦20,000</span>
<span class="stat-tile-label">Starting price per micro-blog placement</span>
</div>
<div class="stat-tile">
<span class="stat-tile-value">100+</span>
<span class="stat-tile-label">Verified outlets in the GreaterHeight network</span>
</div>
<div class="stat-tile">
<span class="stat-tile-value">24–48h</span>
<span class="stat-tile-label">Typical turnaround for blog network placements</span>
</div>
<div class="stat-tile">
<span class="stat-tile-value">Live links</span>
<span class="stat-tile-label">Included in every completion report</span>
</div>
</div>''',
        30: '''<div class="box note">
<span class="box-label">Important</span>
<p>A page that Google has not indexed cannot appear in search results. Always confirm whether indexing checks are included before you pay for any distribution package.</p>
</div>''',
        34: '''<p>Most effective distribution strategies combine tiers rather than focusing on a single one. A product launch might use two Tier 2 outlets for business credibility, one Tier 4 outlet for consumer reach, and a cluster of micro-blog placements for volume coverage. That layered approach is what the GreaterHeight bundle packages are designed to deliver.</p>''',
        37: '''<p>Wire distribution, as it is known in markets like the United States, involves services such as PR Newswire or Business Wire, which distribute press releases to newsrooms and media sites through direct feeds and media networks. When a local provider uses the term, it may mean something quite different. What some providers call "wire distribution" is often one of the following:</p>''',
        38: '''<ul>
<li><strong>A bulk email blast:</strong> Your release is emailed to a list of journalists or editors. Whether it is opened, read, or published is uncertain and largely untracked.</li>
<li><strong>A content syndication feed:</strong> Your release is published on a central site and potentially picked up by partner blogs. The partner blogs may not be verified, and the audience quality is variable.</li>
<li><strong>Direct relationship placement:</strong> Each outlet is contacted through an established relationship, and publication is confirmed individually. This is how our service works.</li>
</ul>''',
        39: '''<div class="box warn">
<span class="box-label">Watch Out For</span>
<p>Providers that promise to distribute your press release to "50 or more outlets" for ₦30,000 or less may be using bulk email or syndication rather than confirmed placements. Ask for a list of specific outlets and proof of past publication before paying. Also ask how links are marked: Google expects paid links that could pass ranking credit to be marked nofollow or sponsored.</p>
</div>''',
        41: '''<p>In our experience, direct placement tends to deliver more verifiable results than bulk distribution on the metrics that matter most to brands. Here is a comparison of the two approaches across key dimensions:</p>''',
        42: '''<div class="table-wrap">
<table>
<thead>
<tr>
<th>Dimension</th>
<th>Direct Pitch Distribution (How We Work)</th>
<th>Wire/Bulk Distribution</th>
</tr>
</thead>
<tbody>
<tr>
<td>Outlet quality</td>
<td>Pre-selected, verified outlets</td>
<td>Variable; may include low-authority or inactive sites</td>
</tr>
<tr>
<td>Publication confirmation</td>
<td>Each placement confirmed individually</td>
<td>Often unconfirmed; relies on monitoring tools</td>
</tr>
<tr>
<td>Editorial relationship</td>
<td>Submission through established contacts</td>
<td>Cold or automated submission; results vary</td>
</tr>
<tr>
<td>Indexing verification</td>
<td>Checked per placement; documented in report</td>
<td>Rarely verified; indexing not guaranteed</td>
</tr>
<tr>
<td>Link type</td>
<td>Confirmed per placement and documented</td>
<td>Often unknown or mixed</td>
</tr>
<tr>
<td>Cost transparency</td>
<td>Price per outlet is known in advance</td>
<td>Flat-fee "bundle" with unknown outlet breakdown</td>
</tr>
<tr>
<td>Reporting</td>
<td>Live links, reach estimates, indexing status</td>
<td>Often a simple "distributed to" list with no verification</td>
</tr>
</tbody>
</table>
</div>''',
        43: '''<p>The implication is straightforward: in our experience, direct placement through verified relationships delivers more verifiable outcomes than bulk distribution, even when the per-outlet cost is higher. The right comparison is not price per placement; it is verified result per naira spent.</p>''',
        46: '''<div class="table-wrap">
<table>
<thead>
<tr>
<th>Cost Component</th>
<th>DIY Approach</th>
<th>GreaterHeight Managed Service</th>
</tr>
</thead>
<tbody>
<tr>
<td>Press release writing</td>
<td>Internal staff time</td>
<td>Included in Essential, Authority, and Executive bundles</td>
</tr>
<tr>
<td>Outlet research</td>
<td>Time spent researching; often incomplete or outdated</td>
<td>Pre-verified network of 100+ outlets with current contacts</td>
</tr>
<tr>
<td>Editorial relationship building</td>
<td>Time and outreach before reliable publication</td>
<td>Existing relationships</td>
</tr>
<tr>
<td>Submission and follow-up</td>
<td>Individual emails to each outlet; chasing for confirmation</td>
<td>Handled by our team; each placement confirmed individually</td>
</tr>
<tr>
<td>Indexing verification</td>
<td>Manual Google checks for each URL</td>
<td>Tracked by our team and documented in the completion report</td>
</tr>
<tr>
<td>Completion reporting</td>
<td>Self-compiled; time-consuming</td>
<td>Delivered with live links and reach estimates</td>
</tr>
</tbody>
</table>
</div>''',
        47: '''<p>When you account for the full cost, managed distribution can represent better value than a DIY approach, particularly for organisations where the opportunity cost of senior staff time is high.</p>''',
        54: '''<p><strong>Choosing by price alone.</strong> Selecting the cheapest available option without understanding what is included is the most common mistake. A ₦30,000 "distribution package" that sends your release to 20 unverified blogs you have never heard of is closer to content dumping than to press release distribution. The placements may not index reliably, the audience quality is likely to be low, and there will be little editorial credibility attached. The cost is low because the value delivered is minimal.</p>''',
        55: '''<p><strong>Ordering without a strategy.</strong> Many brands place a single press release when their budget allows and then wait to see what happens. A single placement rarely builds lasting media visibility. Brands that appear consistently in Nigerian business and national media tend to place on a schedule rather than only responding to events. A quarterly or monthly placement calendar is usually more cost-effective per naira of cumulative value than episodic placements.</p>''',
        56: '''<p><strong>Dismissing the micro-blog tier without checking it.</strong> Many brands skip the micro-blog network because the outlet names are unfamiliar. That is understandable, but the layer can serve a purpose: placements at ₦20,000 per site add volume coverage and indexed brand mentions at modest cost, and a cluster of ten costs ₦200,000. Be realistic about what it delivers. Google expects paid links to be marked nofollow or sponsored, so do not buy this layer for ranking benefits, and ask any provider how its links are marked.</p>''',
        59: '''<div class="box warn">
<span class="box-label">Red Flags</span>
<p>Be cautious of any distribution provider that cannot give you: (a) a specific list of outlets where your release will appear; (b) clear written terms on what happens if a placement is not published; (c) a completion report with live links. These are baseline expectations, not premium features.</p>
</div>''',
        62: '''<p><strong>Direct referral traffic.</strong> Published articles on major Nigerian outlets can drive referral traffic to your website. Install Google Analytics or a similar tool and create a custom segment for traffic from media outlet domains. Referral spikes are often visible soon after publication. Measure the volume of this traffic and the conversion rate of referred visitors to leads or sales.</p>''',
        63: '''<p><strong>Links and search visibility.</strong> Links from credible outlets can support search visibility, but remember that links in paid placements are expected to be marked nofollow or sponsored. Track referring domains and your keyword rankings for target terms before and after a placement campaign. Ahrefs, Moz and Semrush can estimate these, although their authority scores are third-party metrics and not Google's. Search benefits, where they appear, build over months, so the measurement window should extend well past the publication date.</p>''',
        65: '''<p><strong>Credibility in sales processes.</strong> This is harder to measure but commercially significant. Prospects who have seen your brand in outlets they trust may arrive better informed and more willing to talk. Survey your sales team after a distribution campaign to understand whether media coverage is influencing prospect behaviour.</p>''',
        67: '''<div class="table-wrap">
<table>
<thead>
<tr>
<th>ROI Metric</th>
<th>Measurement Tool</th>
<th>Measurement Window</th>
<th>What Good Looks Like</th>
</tr>
</thead>
<tbody>
<tr>
<td>Referral traffic</td>
<td>Google Analytics</td>
<td>7 days post-publication</td>
<td>Measurable spike in sessions from outlet domain</td>
</tr>
<tr>
<td>Links and authority trends</td>
<td>Ahrefs, Moz, Semrush</td>
<td>3–6 months post-campaign</td>
<td>New referring domains; upward trend in third-party authority scores</td>
</tr>
<tr>
<td>Keyword rankings</td>
<td>Google Search Console</td>
<td>3–12 months</td>
<td>Target keywords moving up; branded terms appearing</td>
</tr>
<tr>
<td>Branded search volume</td>
<td>Google Search Console</td>
<td>30 days post-placement</td>
<td>Branded impressions increasing month over month</td>
</tr>
<tr>
<td>Sales cycle length</td>
<td>CRM data</td>
<td>Quarterly</td>
<td>Average days to close decreasing after the campaign</td>
</tr>
</tbody>
</table>
</div>''',
        68: '''<p>Tracking these metrics across placements lets you build a credible cost-per-outcome figure for press release distribution in your specific context, and compare it with your other marketing channels.</p>''',
        69: None, 70: None, 71: None, 72: None, 73: None, 74: None, 75: None,
    },
    subs=[
        ('is a reliable indicator that the coverage is driving awareness', 'is a useful indicator that the coverage may be driving awareness'),
        ('<h3>Include a micro-blog cluster for SEO value</h3>', '<h3>Consider a micro-blog cluster for volume coverage</h3>'),
        ('Even a small cluster of four to six micro-blog placements at ₦20,000 each adds meaningful backlink value to a placement strategy. These sites index quickly, pass link equity, and can sustain search visibility for months after publication. Do not neglect this layer in favour of prestige placements alone.',
         'A small cluster of four to six micro-blog placements at ₦20,000 each adds volume coverage and indexed brand mentions at modest cost. Treat any link as a bonus, because Google expects paid links to be qualified, and judge this layer on reach and visibility. Do not neglect it in favour of prestige placements alone, and do not rely on it for rankings.'),
        ('build cumulative search authority and editorial familiarity', 'build cumulative visibility and editorial familiarity'),
        ('the compound value of consistent placement is significantly higher', 'the compound value of consistent placement tends to be higher'),
        ('SEO backlinks, volume coverage, keyword targeting', 'Volume coverage, indexed brand mentions, niche audiences'),
    ],
)
