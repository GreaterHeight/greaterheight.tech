def faq(items):
    return [
        ['What makes a story newsworthy to Nigerian journalists?',
         'Nigerian journalists respond to stories with clear local relevance, concrete data, a specific human angle, or a connection to a current national conversation. Generic business announcements rarely gain traction. Stories that explain something happening in the Nigerian economy or society, or that challenge a common assumption, tend to perform best.'],
        ['Should we approach journalists or editors directly?',
         'Approach journalists directly for news stories and feature pitches. Approach editors for opinion pieces, columns, or high-level relationship building. Build the journalist relationship first; editorial goodwill follows from consistent, accurate, timely information.'],
        ['How do we build a media contact list for Nigerian outlets?',
         'Start by identifying the specific journalists who cover your sector in target publications. Follow them on X and LinkedIn, engage with their existing work genuinely before you pitch, and use their published byline email or social contact rather than generic newsroom addresses.'],
        ['Is it acceptable to offer payment for editorial coverage in Nigeria?',
         'No. Nigerian journalists\' code of ethics says a journalist should not solicit or accept a bribe or gratification, so offering payment for editorial coverage can damage your relationship with a journalist and is not standard practice at reputable publications. If you want a guaranteed placement, use sponsored content that is clearly labelled as such, and keep editorial and commercial relationships separate.'],
    ]

CFG = dict(
    extra_css='@media(max-width:480px){.stat-tile-value{font-size:1.5rem;overflow-wrap:normal;}}',
    slug='how-to-get-featured-in-nigerian-news-outlets',
    subtitle='A practical, step-by-step guide to earning coverage in Nigerian media: choosing outlets, writing for editors, timing your submission and following up well.',
    tags=[('media-relations', 'Media Relations'), ('nigerian-business', 'Nigerian Business'), ('founders', 'Founders'), ('digital-pr', 'Digital PR')],
    related=['press-release-vs-sponsored-post-vs-oped', 'how-long-does-it-take-to-get-published', 'how-much-does-press-release-distribution-cost-in-nigeria'],
    tldr=[
        'Match your story to the right outlet and beat. A good story sent to the wrong desk goes nowhere.',
        'Editors ask whether a story is new, relevant to their readers, credible and timely. Write like a journalist, not a marketer.',
        'Put the news in the first sentence of both the release and the pitch, and keep the release tight (our guideline is 400 to 600 words).',
        'Follow up once or twice, by email. Never offer money for editorial coverage: if you want guaranteed placement, buy clearly labelled sponsored content instead.',
        'Start with one outlet and one story. Use a distribution service when you need consistent, multi-outlet coverage.',
    ],
    sources=[
        ('World Bank via FRED, Population, total for Nigeria', 'https://fred.stlouisfed.org/series/POPTOTNGA647NWDB'),
        ('DataReportal, Digital 2027: Nigeria', 'https://datareportal.com/reports/digital-2027-nigeria'),
        ('Nigerian Press Council, Code of Ethics for Nigerian Journalists', 'https://presscouncil.gov.ng/page/11'),
        ('Pacesetter, Nigerian journalists adopt a revised code of ethics', 'https://news.pacesetterfrontier.com/?p=13864'),
        ('Techpoint Africa, ARCON and digital advertising in Nigeria', 'https://techpoint.africa/insight/arcon-fight-digital-advertising-nigeria/'),
    ],
    method=('The population and internet figures in this article come from the World Bank (via FRED) and DataReportal, listed above. The statement on journalists\' ethics comes from the Nigerian journalists\' code of ethics as published by the Nigerian Press Council and reported by Pacesetter. '
            'Advice on newsroom habits, timing and pitching reflects GreaterHeight Technologies\' own working guidelines and experience of placing stories with Nigerian outlets. Newsroom practices vary from outlet to outlet and change over time, so treat the timing guidance as a starting point and check each outlet\'s own submission guidance. '
            'Outlet names are examples, not endorsements or guarantees of coverage. This article is general information, not legal advice.'),
    faq=faq,
    replace={
        0: None,
        4: '''<ul>
<li><strong>National newspapers (Vanguard, The Guardian Nigeria, Punch, The Nation):</strong> Best for major announcements, policy commentary, and stories with broad national significance.</li>
<li><strong>Business and finance outlets (BusinessDay, Nairametrics, Business Insider Africa):</strong> Best for funding announcements, economic commentary, company milestones, and financial sector news.</li>
<li><strong>Tech publications (TechCabal, TechPoint Africa, Disrupt Africa):</strong> Best for product launches, startup stories, and anything in the tech and innovation space.</li>
<li><strong>Lifestyle and culture (BellaNaija, Pulse Nigeria):</strong> Best for brand stories with consumer relevance, celebrity connections, or cultural angles.</li>
<li><strong>Pan-African and international outlets (for example AllAfrica):</strong> Best for stories that need cross-border reach or international validation.</li>
</ul>''',
        14: '''<ol>
<li><strong>Headline:</strong> One sentence, active voice, most important fact first. "Lagos Fintech Closes ₦500M Series A to Expand Enterprise Software Platform" (an illustrative example), not "Acme Ltd Excited to Announce Exciting New Milestone."</li>
<li><strong>Dateline:</strong> City and date at the start of the first paragraph.</li>
<li><strong>Lead paragraph:</strong> Who, what, when, where and why, in the first two sentences. Editors often only read this far before deciding.</li>
<li><strong>Body paragraphs:</strong> Supporting detail, in descending order of importance. The least important information goes last.</li>
<li><strong>Quote:</strong> One quote from a named person at your organisation. Make it substantive: something only that person could say about this story.</li>
<li><strong>Boilerplate:</strong> Two to three sentences about your company, consistent across all releases.</li>
<li><strong>Contact information:</strong> Name, email, phone number for media enquiries.</li>
</ol>''',
        15: '''<p>Total length: our guideline is 400–600 words for a standard release. Longer is not better.</p>''',
        17: '''<p>Newsroom schedules differ from outlet to outlet. These timing rules are our working guidelines:</p>''',
        18: '''<ul>
<li>Submit on Tuesday, Wednesday, or Thursday where you can. Mondays tend to be busy, and stories sent late on Friday risk getting lost over the weekend.</li>
<li>Avoid submitting on public holidays or during major breaking news days, when your story is likely to be deprioritised.</li>
<li>For time-sensitive stories, submit at least 24 hours before you want publication.</li>
<li>For planned announcements, build in 48–72 hours of lead time.</li>
</ul>''',
        32: '''<p>Nigeria has a large and varied media landscape, with a mix of legacy print institutions, digital-native news platforms, business publications, and a growing network of niche blogs. For any brand seeking coverage, understanding how this ecosystem is structured is the essential starting point.</p>''',
        33: '''<div class="stat-row">
<div class="stat-tile"><span class="stat-tile-value">About 233M</span><span class="stat-tile-label">Nigeria's population in 2024, according to the World Bank</span></div>
<div class="stat-tile"><span class="stat-tile-value">116M</span><span class="stat-tile-label">Internet users in Nigeria at the end of 2026, according to DataReportal</span></div>
<div class="stat-tile"><span class="stat-tile-value">100+</span><span class="stat-tile-label">Verified outlets in the GreaterHeight placement network</span></div>
<div class="stat-tile"><span class="stat-tile-value">24–48h</span><span class="stat-tile-label">Typical turnaround for blog network placements</span></div>
</div>''',
        35: '''<ul>
<li><strong>National daily newspapers:</strong> Vanguard, Punch, Guardian, The Nation, THISDAY, and Daily Trust. These are among the most established titles and reach broad audiences. They tend to keep traditional editorial structures with section editors, beat reporters, and formal submission processes.</li>
<li><strong>Business and financial outlets:</strong> BusinessDay, Nairametrics, and Business Insider Africa serve professional and investor audiences. Stories must demonstrate clear business relevance or economic significance to be accepted.</li>
<li><strong>Digital-native and tech outlets:</strong> TechCabal, TechPoint Africa, and Disrupt Africa are influential within Nigeria's startup and tech ecosystem. They publish quickly and are active on social media, which can extend the reach of a story.</li>
<li><strong>Lifestyle and consumer platforms:</strong> BellaNaija, Pulse Nigeria, and YNaija have large social followings and cover consumer brands, entertainment, and culture. Coverage here can drive social amplification.</li>
<li><strong>Independent niche blogs:</strong> Many independent blogs cover specific niches including finance, real estate, healthcare, agriculture, and education. These can be useful for reaching niche audiences and for volume coverage.</li>
</ul>''',
        36: '''<div class="box note">
<span class="box-label">Editorial Reality</span>
<p>Journalists everywhere receive many unsolicited press releases. Without a clear news angle, a credible sender, and a well-structured submission, most releases go unpublished regardless of how significant the story seems to the sender.</p>
</div>''',
        43: '''<p>Nigerian newsrooms are commonly organised around beats, and placing your story with the right beat journalist improves the chance of publication. The table below shows common beats and the types of stories they cover. Outlet names are examples, and desks change over time, so check each outlet's current structure before you pitch.</p>''',
        44: '''<div class="table-wrap">
<table>
<thead>
<tr>
<th>Beat</th>
<th>Story Types</th>
<th>Example Outlets</th>
<th>Pitch Angle</th>
</tr>
</thead>
<tbody>
<tr>
<td><strong>Business and Economy</strong></td>
<td>Company news, market trends, economic data, sector analysis</td>
<td>BusinessDay, Vanguard, Punch</td>
<td>Economic impact, market share, growth metrics</td>
</tr>
<tr>
<td><strong>Technology</strong></td>
<td>Product launches, startup funding, tech partnerships, digital innovation</td>
<td>TechCabal, TechPoint Africa, Nairametrics</td>
<td>Problem being solved, scale, ecosystem impact</td>
</tr>
<tr>
<td><strong>Finance and Investment</strong></td>
<td>Funding rounds, IPOs, financial results, investment deals</td>
<td>Nairametrics, BusinessDay, Business Insider Africa</td>
<td>Investor details, valuation, use of funds</td>
</tr>
<tr>
<td><strong>Lifestyle and Entertainment</strong></td>
<td>Consumer brands, events, celebrity partnerships, lifestyle products</td>
<td>BellaNaija, Pulse Nigeria, YNaija</td>
<td>Human interest, social relevance, visual assets</td>
</tr>
<tr>
<td><strong>Energy and Infrastructure</strong></td>
<td>Power sector, oil and gas, construction, real estate</td>
<td>Vanguard, The Guardian Nigeria, BusinessDay, and specialist sector titles</td>
<td>Output numbers, job creation, national significance</td>
</tr>
<tr>
<td><strong>Health</strong></td>
<td>Healthcare services, pharmaceutical launches, public health</td>
<td>The Guardian Nigeria, Vanguard, The Nation, and specialist health titles</td>
<td>Patient outcomes, accessibility, regulatory approval</td>
</tr>
</tbody>
</table>
</div>''',
        45: '''<p>Identifying the specific reporter who covers your beat at a target outlet and addressing your submission to that person directly usually works better than submitting to a general editorial inbox.</p>''',
        62: '''<p><strong>The weekly cycle.</strong> Newsroom rhythms differ from one outlet to another, so observe each outlet's publishing pattern rather than assuming. As a working guideline, early in the week tends to be busy with planning, and weekend editions are put together towards the end of the week. For daily news items, our guideline is to submit early in the morning, before 9am, so that editors see your story before the day's queue builds. Check whether an outlet has a weekend edition and what its lead times are.</p>''',
        63: '''<p><strong>The monthly cycle.</strong> Some publications run themed issues or special supplements tied to sector calendars. Knowing when an outlet is planning a fintech supplement, a healthcare feature, or an infrastructure edition can allow you to time a press release to align with that theme, because your story then fills an editorial need rather than competing for general news space. Ask the outlet's editorial team about upcoming themed issues, and ask whether supplement content is editorial or sponsored, because sponsored content should be labelled as such.</p>''',
        64: '''<p><strong>News avoidance windows.</strong> Public holidays, election periods, and major national events can leave newsrooms short-staffed and shift editorial priorities to breaking news, so commercial press releases are less likely to receive attention. Examples include the months before a general election, the Christmas-to-New-Year period, and the days around major national events such as Independence Day. In our experience, submissions during these windows tend to get less attention.</p>''',
        68: '''<p>Many Nigerian organisations with genuinely newsworthy stories fail to achieve media coverage because of avoidable mistakes in how they approach the pitch process. These are the pitfalls we see most often in our own work.</p>''',
        73: '''<p><strong>Sending attachments without asking.</strong> Some newsroom email systems block or filter emails with large attachments. Sending a press release as a large PDF with embedded images can mean your email never reaches the editor's inbox. Submit the press release body in the email text, with images available as a link to a shared folder or on request. This is a small technical adjustment that can improve how often your email is opened and read.</p>''',
        74: '''<div class="box warn">
<span class="box-label">Avoid This</span>
<p>Never follow up a media pitch with a phone call asking "Did you see my email?" It tends to irritate busy journalists and rarely helps. If you need to follow up, do so by email, once, 48 hours after the original submission.</p>
</div>''',
    },
    subs=[
        ('Very high: timeliness dramatically increases editorial interest', 'Very high: timeliness increases editorial interest'),
        ('who knows us and responds', 'who knows us'),
        ('This typically results in faster responses and higher publication rates than individual cold follow-up by the brand.', 'This can result in faster responses than individual cold follow-up by the brand.'),
        ('Matching the story angle to the outlet\'s audience dramatically increases placement likelihood.', 'Matching the story angle to the outlet\'s audience improves your chances.'),
        ('derive substantially more value per naira', 'tend to get more value per naira'),
        ('provide immediate access that would take months or years to replicate from scratch', 'give you access that would take time to build from scratch'),
        ('<th>Impact on Placement</th>', '<th>Likely Impact (Our Assessment)</th>'),
        ('The most common reason Nigerian press releases are rejected or ignored is that they read as promotional content', 'A common reason press releases are rejected or ignored is that they read as promotional content'),
        ('a Lagos-based fintech that processed ₦45 billion in transactions in 2025', 'a Lagos-based fintech that processed ₦45 billion in transactions in 2025 (an illustrative figure)'),
    ],
)
