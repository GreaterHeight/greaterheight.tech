def faq(items):
    return [
        ['What is a realistic timeline for getting published in a major Nigerian publication?',
         'If you pitch a tier-one publication yourself, there is no standard timeline. It depends on the editor\'s interest and queue, and a story may not run at all, so plan in weeks rather than days. For a placement arranged through our service, editorial review takes up to 24 hours and distribution follows within 24 to 48 hours of your approval. For national outlets we plan for three to seven business days.'],
        ['Why do some press releases get published immediately while others wait weeks?',
         'Timing matters a great deal. A story tied to a current news cycle can be published within a day or two. A story that needs fact-checking, or that has to wait for space in an upcoming issue, will take longer. Managing lead time is a core PR skill.'],
        ['How many follow-ups should we send after pitching a story?',
         'A common guideline is one follow-up email after five to seven business days, and at most a second one a week later. Beyond that you risk damaging the relationship. If there is no response after two follow-ups, move on to the next outlet.'],
        ['Does having a PR agency speed up publication timelines?',
         'It can. An agency with established relationships at target publications can route pitches through contacts who already know it, and the quality of those relationships matters more than the agency\'s size. Ask any agency, including us, which outlets it places with and what turnaround it will commit to in writing.'],
    ]

CFG = dict(
    slug='how-long-does-it-take-to-get-published',
    subtitle='A realistic breakdown of how long it takes to get a press release published in Nigeria, what affects the timeline, and how to avoid the delays you can control.',
    tags=[('digital-pr', 'Digital PR'), ('media-relations', 'Media Relations'), ('nigerian-business', 'Nigerian Business'), ('founders', 'Founders')],
    related=['how-much-does-press-release-distribution-cost-in-nigeria', 'how-to-get-featured-in-nigerian-news-outlets', 'press-release-vs-sponsored-post-vs-oped'],
    tldr=[
        'With GreaterHeight, editorial review takes up to 24 hours and distribution follows within 24 to 48 hours of your approval. Most orders complete in three to five business days from brief submission.',
        'Outlet timelines differ. Blog network placements are fastest; national and international outlets take longer and depend on their editors.',
        'Incomplete briefs, unconfirmed quotes and late revisions cause most delays. A complete brief is the best way to save time.',
        'Plan around milestones. Brief us two to four weeks ahead for launches, and allow more time for embargoes, funding news and international angles.',
        'Publication is the start of the value. Share the live link, add it to your website and track indexing, which Google says can take anywhere from a few days to a few weeks.',
    ],
    sources=[
        ('Google Search Central, Ask Google to recrawl your URLs', 'https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl'),
        ('Google Search Central, Qualify your outbound links to Google', 'https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links'),
        ('Advertising Regulatory Council of Nigeria (ARCON), Who we are', 'https://advertcouncil.gov.ng/_who_we_are.php'),
        ('OpenAI Help Center, ChatGPT search', 'https://help.openai.com/en/articles/9237897-chatgpt-search'),
    ],
    method=('The timelines in this article describe GreaterHeight Technologies\' own process and our experience of placing stories with Nigerian publications. They are planning guides, not commitments from any outlet: each publication decides for itself whether and when to publish. '
            'Statements about how long Google takes to index a page come from Google Search Central, listed above. The legal and reputational checks we describe are editorial screening, not legal advice, and we are not your legal counsel. '
            'To see how our <a href="/what-we-do/digital-pr-communication/">digital PR</a> service works end to end, speak to our team.'),
    faq=faq,
    replace={
        0: None,
        4: '''<p>Time-sensitive announcements (a funding round, a product launch, an event) can qualify for same-day placement on selected outlets. If you need that, say so in your brief and we will confirm whether same-day is available for your chosen outlets.</p>''',
        18: '''<div class="box note">
<span class="box-label">Total typical timeline</span>
<p>Brief submission → editorial review (up to 24 hours) → content approval → distribution (24–48 hours) → links confirmed. Most orders complete within 3–5 business days from brief submission.</p>
</div>''',
        34: '''<p>Before any piece is submitted to an outlet, we check it against basic legal risk indicators: defamatory claims about competitors or individuals, unsubstantiated superlatives that could be challenged (claims such as "Nigeria's leading" or "Africa's first" should be backed by evidence you can produce), and content that makes financial or health claims that could create liability.</p>''',
        37: '''<p>Not all placements operate on the same schedule. The turnarounds below are the ones we plan for, based on our experience. They are not commitments from the outlets themselves.</p>''',
        38: '''<div class="table-wrap">
<table>
<thead>
<tr>
<th>Outlet Type</th>
<th>Typical Turnaround (Our Experience)</th>
<th>What Affects It</th>
</tr>
</thead>
<tbody>
<tr>
<td>National tier-one (Vanguard, BusinessDay, Punch)</td>
<td>3–7 business days</td>
<td>Editorial queue, story relevance, news cycle timing</td>
</tr>
<tr>
<td>Tech and business media (TechCabal, Nairametrics)</td>
<td>2–5 business days</td>
<td>Story angle, industry relevance, season</td>
</tr>
<tr>
<td>Blog network placements</td>
<td>24–48 hours</td>
<td>Brief completeness, content approval speed</td>
</tr>
<tr>
<td>International distribution (African Business, AllAfrica)</td>
<td>5–10 business days</td>
<td>Editorial standards, regional fit of the story</td>
</tr>
<tr>
<td>Expedited / same-day placement</td>
<td>Same business day</td>
<td>Outlet availability, premium placement fee, brief completeness</td>
</tr>
</tbody>
</table>
</div>''',
        43: '''<div class="box note">
<span class="box-label">Time-saving tip</span>
<p>The most common cause of brief-related delays is missing or unconfirmed quotes. Have your spokesperson approve their quote before you open the brief form, not after submission. This one step can save a full business day.</p>
</div>''',
        47: '''<ul>
<li><strong>Product or feature launches:</strong> Commission your press releases two to three weeks before the target date. This gives editorial teams time to review without rushing, and allows for one revision round if needed.</li>
<li><strong>Awards and rankings:</strong> If your company is shortlisted or wins a recognition, brief us immediately. These stories have a short newsworthy window, so waiting a week can mean the story is stale by the time it runs.</li>
<li><strong>Funding announcements:</strong> These often carry embargoes and require coordination between your investors, your legal team, and your PR team. Build at least two weeks of lead time into the process.</li>
<li><strong>Seasonal moments:</strong> End of year reviews, sector reports, Nigeria's Independence Day, annual industry conferences. Plan your commentary pieces around these two to three weeks in advance so editors have your expert perspective when they are commissioning related content.</li>
</ul>''',
        52: '''<ul>
<li>They appear in Google Search (we confirm the indexed URL)</li>
<li>We have checked whether they are discoverable on AI tools such as ChatGPT and Perplexity (appearance in AI answers cannot be guaranteed)</li>
<li>All links are confirmed as live and pointing to your specified URL</li>
</ul>''',
        55: '''<p>Most delays in the press release publication process are avoidable. From our experience of handling briefs for Nigerian businesses across fintech, healthcare, professional services, technology, and consumer goods, these are the patterns we see most often:</p>''',
        59: '''<p>Press releases fail editorial review when they are structured as company announcements rather than news stories. "Acme Ltd is proud to announce the launch of its new enterprise software platform" is a company announcement. "Nigerian enterprises now have access to a locally built compliance management platform designed to cut audit preparation time" is a news story. (Both are illustrative examples.) The same information is in both sentences, but only one of them gives a reader a reason to care.</p>''',
        60: '''<p>Our editorial team rewrites for news framing as standard, but clients who submit with a news frame already in place tend to move through review faster.</p>''',
        64: '''<p>Our editorial review runs on business days, and many newsroom desks are quieter at the end of the week and over weekends. A brief submitted at 3pm on a Friday is unlikely to start review until Monday morning. If your story has a time-sensitive element, Monday to Wednesday is the best submission window for the fastest turnaround. For announcements with hard embargo dates, submit at least five business days in advance regardless of which day the embargo lifts.</p>''',
        68: '''<p>Clients entering new markets or seeking to build credibility with international partners sometimes ask about placements outside Nigeria. Pan-African media outlets like African Business Magazine, Africa.com, and AllAfrica publish content covering Nigerian companies, and placements on these platforms reach a different audience from domestic Nigerian outlets.</p>''',
        69: '''<p>International placements usually take longer. In our experience, plan for five to ten business days. Editors at pan-African outlets may be in other time zones, and a story that is newsworthy in a Lagos context is not automatically newsworthy for a Nairobi or Johannesburg readership. The story needs a pan-African or global angle to pass editorial review.</p>''',
        71: '''<p>If international placements are part of your PR objectives, raise them at the brief stage so we can structure the story with the right angle. A press release written for a domestic Nigerian readership is unlikely to be accepted by a pan-African outlet's editorial team without meaningful revision. We handle that revision, but it needs to be planned for rather than bolted on after the domestic version is drafted.</p>''',
        77: '''<p>Each piece gives the next one something to build on, and a sequence gives readers more than one reason to notice your brand.</p>''',
        79: '''<p>When you purchase a bundle that combines multiple placements, we sequence them strategically rather than submitting everything simultaneously. Simultaneous submission to multiple outlets can raise editorial concern about exclusivity: some editors may decline a story if they believe it has gone to their competitors at the same time.</p>''',
        80: '''<p>Our editorial team determines the optimal submission sequence for your bundle, which typically means leading with the outlet most likely to accept and publishing that first, then submitting to others with the first placement cited as reference coverage. This "coverage creates coverage" dynamic can be a real advantage of a managed bundle over a DIY distribution campaign.</p>''',
        86: '''<p>When in doubt, check in with our team by email rather than submitting a new brief or contacting the outlets directly. Contacting outlet editors yourself can complicate the process, because it raises questions about who is managing the submission. The editorial relationship is ours to manage on your behalf: trust it to work.</p>''',
        90: '''<ul>
<li><strong>Share the original URL, not a screenshot.</strong> Linking to the live article on the outlet's site respects the publisher's traffic and keeps the credibility of the original source. Screenshots are common on social media but carry none of that credibility.</li>
<li><strong>Post across your company LinkedIn, X, and Facebook.</strong> Tag the publication and, if appropriate, the journalist. Some publications may re-share company posts that credit them directly.</li>
<li><strong>Add it to your CEO's or executive's LinkedIn profile under "Featured."</strong> For executives building personal authority, an editorial mention on a credible outlet is a credential that compounds over time.</li>
<li><strong>Email your existing clients and stakeholders.</strong> A brief note pointing them to the coverage reinforces confidence in the relationship. It is also a credible reason to reconnect with leads who have gone quiet.</li>
</ul>''',
        92: '''<ul>
<li><strong>Add a "Press" or "In the News" section to your website</strong> that links to all your media coverage. This helps visitors verify your coverage in one place.</li>
<li><strong>Use the coverage in your sales deck.</strong> "As covered in BusinessDay" or "As featured on TechCabal" is a trust accelerator in a pitch context.</li>
<li><strong>Commission a follow-up piece.</strong> A strong first placement can open the door to a bylined opinion piece, interview, or series. If an editor ran your story, there is a relationship worth building.</li>
</ul>''',
        93: '''<div class="box ok">
<span class="box-label">Why amplification matters</span>
<p>The outlet publishes the story. What happens next depends on you: coverage that is shared with the right people is more likely to lead to enquiries than coverage that is left sitting on the outlet's site. The outlet puts the story up. You put the story in front of the right people.</p>
</div>''',
        95: '''<p>Submitting your brief takes about ten minutes. Our editorial team will review it and come back to you with a placement plan before any payment is required.</p>''',
    },
    subs=[],
)
