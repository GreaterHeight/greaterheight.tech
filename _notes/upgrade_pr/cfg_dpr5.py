def faq(items):
    return [
        ['Which format gets the most editorial credibility?',
         'Earned coverage, whether a news story based on your press release or an accepted op-ed, usually carries more editorial credibility than a labelled sponsored post, because an editor has chosen to run it. An op-ed also gives you a byline and a platform for your own perspective, subject to the outlet\'s standards. Sponsored posts are paid content and are read as such.'],
        ['Can we use all three formats in the same communications strategy?',
         'Yes, and effective PR strategies often do. Press releases announce news. Sponsored posts guarantee placement for campaign messaging. Op-eds build thought leadership and credibility. Using all three in a coordinated campaign serves different communication objectives at the same time.'],
        ['Do press releases still work in the age of social media?',
         'Press releases work when they reach journalists who are actively covering your sector and when the news is genuinely newsworthy. They may be less effective as a broad distribution mechanism than they once were. As a formatted document that makes a journalist\'s job easier, they remain useful.'],
        ['How do sponsored posts affect SEO?',
         'Sponsored posts on reputable publications can raise visibility and bring referral traffic. Google\'s spam policies say it is not a violation to have paid links as long as they are qualified with rel="nofollow" or rel="sponsored", so you should not expect ranking credit from the link in a paid post. Ask the publication how it marks paid links before you buy.'],
    ]

CFG = dict(
    extra_css='@media(max-width:480px){.stat-tile-value{font-size:1.5rem;overflow-wrap:normal;}}',
    slug='press-release-vs-sponsored-post-vs-oped',
    subtitle='Three formats, three jobs. Learn what a press release, a sponsored post and an op-ed each do, what they cost, and how to choose between them.',
    tags=[('digital-pr', 'Digital PR'), ('media-relations', 'Media Relations'), ('nigerian-business', 'Nigerian Business'), ('founders', 'Founders')],
    related=['how-to-get-featured-in-nigerian-news-outlets', 'how-much-does-press-release-distribution-cost-in-nigeria', 'personal-branding-nigerian-ceos'],
    tldr=[
        'A press release announces something that has happened, a sponsored post lets you control a promotional message, and an op-ed builds personal authority through a point of view.',
        'Press releases and op-eds go through editorial review and are not guaranteed. A sponsored post is paid, clearly labelled content that is confirmed on payment.',
        'In Nigeria, sponsored content is treated as advertising by the Advertising Regulatory Council of Nigeria (ARCON), so label it and check current requirements.',
        'Google expects paid links to be marked nofollow or sponsored, so do not buy a sponsored post for its link alone.',
        'The formats work best in sequence: news first, perspective second, and paid promotion where you need to control the message.',
    ],
    sources=[
        ('Merriam-Webster, op-ed', 'https://www.merriam-webster.com/dictionary/op-ed'),
        ('Advertising Regulatory Council of Nigeria (ARCON), Who we are', 'https://advertcouncil.gov.ng/_who_we_are.php'),
        ('Techpoint Africa, ARCON and digital advertising in Nigeria', 'https://techpoint.africa/insight/arcon-fight-digital-advertising-nigeria/'),
        ('Google Search Central, Spam policies for Google web search', 'https://developers.google.com/search/docs/essentials/spam-policies'),
        ('Google Search Central, Qualify your outbound links to Google', 'https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links'),
    ],
    method=('GreaterHeight prices quoted in this article are from our own price list and can change. Sponsored post and op-ed prices vary by outlet and are set by the publication, so we do not publish market ranges. '
            'The definition of an op-ed comes from Merriam-Webster. The description of ARCON\'s role comes from ARCON\'s own website and reporting by Techpoint Africa, and statements about paid links come from Google Search Central. All are listed above. '
            'Advice on writing conventions reflects our own experience of working with Nigerian outlets and varies from publication to publication. Advertising rules can change, so check ARCON\'s current requirements. This article is general information, not legal advice.'),
    faq=faq,
    replace={
        0: None,
        5: '''<p><strong>What it costs:</strong> At GreaterHeight, press release distribution starts at ₦20,000 for a single micro-blog placement, up to ₦1,100,000 for the Executive bundle covering 10 premium outlets and 50 micro-blog platforms. <a href="/what-we-do/digital-pr-communication/media-placement/">See all outlet pricing</a>.</p>''',
        6: '''<p><strong>What it produces:</strong> An article on the outlet's site, usually matching or closely following the press release, and indexed by Google once the page is crawled. Links are included on some placements, and we confirm the link type for each. Because paid links are expected to be marked nofollow or sponsored under Google's guidelines, do not buy a placement for its link alone.</p>''',
        9: '''<p>A sponsored post is paid content that reputable outlets clearly label as "Sponsored" or "Advertisement". It gives you full creative control over the message. You can write what you want, include calls to action, and position your brand exactly as you choose.</p>''',
        11: '''<p><strong>What it costs:</strong> This varies by outlet and is agreed with the publication or its sales team. Ask for the outlet's rate card, because prices depend on audience size, placement and format.</p>''',
        12: '''<p><strong>What it produces:</strong> Confirmed publication of your approved content, sometimes with more prominent placement (homepage features, newsletter inclusion). Readers know it is paid content.</p>''',
        15: '''<p>An op-ed (short for "opposite editorial", because such pieces traditionally appeared opposite a newspaper's editorial page) is a bylined opinion piece written under your name or the name of a named executive at your organisation. It presents a point of view on a topic relevant to the outlet's audience. Done well, it establishes you or your leadership as a subject-matter authority.</p>''',
        16: '''<p><strong>When to use it:</strong> You have a distinctive, defensible perspective on an industry issue, policy question, or market trend. You want to build personal authority, for a founder, CEO, or sector expert, rather than brand awareness alone.</p>''',
        20: '''<div class="box note">
<span class="box-label">Quick decision guide</span>
<p>Something happened → Press release. You want to say something → Op-ed. You need to sell something → Sponsored post.</p>
</div>''',
        23: '''<p>Yes, and sophisticated brands do. A product launch might start with a press release (the news), followed by a founder op-ed in a business outlet (the why behind the product), and a sponsored post on a consumer platform (driving trial). These are not competing approaches; they are complementary layers of a media strategy.</p>''',
        40: '''<div class="box warn">
<span class="box-label">Transparency Requirement</span>
<p>The Advertising Regulatory Council of Nigeria (ARCON) regulates advertising practice in Nigeria, and sponsored content is treated as advertising. Label sponsored content clearly, and check ARCON's current vetting requirements before you run a campaign. If a provider offers to place promotional content without a "Sponsored" or "Advertorial" label, treat that as a warning sign about the outlet's standards. This is general information, not legal advice.</p>
</div>''',
        46: '''<p>Pricing across the three formats reflects the different production requirements, editorial involvement, and placement mechanisms involved. Here is how they compare:</p>''',
        47: '''<div class="table-wrap">
<table>
<thead>
<tr>
<th>Format</th>
<th>Writing</th>
<th>Editorial Filter</th>
<th>Guaranteed Placement</th>
<th>Cost</th>
</tr>
</thead>
<tbody>
<tr>
<td>Press Release</td>
<td>Required (can be client-supplied or produced by a distribution service)</td>
<td>Yes (editorial acceptance not guaranteed)</td>
<td>No (depends on editorial acceptance)</td>
<td>GreaterHeight bundles run from ₦100,000 to ₦1,100,000, and micro-blog placements start at ₦20,000</td>
</tr>
<tr>
<td>Sponsored Post</td>
<td>Required (produced by brand or service provider)</td>
<td>Minimal (style and advertising guidelines only)</td>
<td>Yes (confirmed on payment)</td>
<td>Set by each outlet; ask for its rate card</td>
</tr>
<tr>
<td>Op-Ed / Thought Leadership</td>
<td>Required (ghostwriting typically needed)</td>
<td>Yes (editorial review and acceptance required)</td>
<td>No (subject to editorial acceptance)</td>
<td>GreaterHeight Thought Leadership packages; varies by scope and outlet</td>
</tr>
</tbody>
</table>
</div>''',
        48: '''<p>The absence of a guaranteed placement for press releases and op-eds does not mean they are riskier investments. It means the placement can carry editorial credibility that guaranteed placement cannot replicate. When a Tier 1 outlet publishes your press release as a news story, it can carry a level of implied endorsement that a sponsored post on the same outlet, however clearly labelled, does not.</p>''',
        56: '''<ul>
<li><strong>Naira and dollar figures.</strong> For stories aimed at business publications or international-facing outlets, state significant financial figures in Naira with a USD equivalent, since readers often find the comparison useful.</li>
<li><strong>British spelling.</strong> Nigerian English follows British spelling conventions: "organisation" not "organization," "centre" not "center," "programme" not "program." A release with American spelling can signal that the content was not localised and may have been produced for a different market.</li>
<li><strong>A local dateline.</strong> A Lagos or Abuja dateline signals local relevance. If your announcement originates from outside Nigeria, the Nigerian angle should lead.</li>
<li><strong>No named competitors.</strong> Avoid naming competitors in a press release. Editors may remove such references or decline a story that positions itself against a named competitor.</li>
</ul>''',
        58: '''<ul>
<li><strong>Content must still provide value to the reader.</strong> Even a sponsored post that is openly promotional should give the reader something: information, context, a useful comparison, or a solution to a problem. Pure advertising copy rarely performs well on editorial platforms because readers expect substance from long-form content.</li>
<li><strong>Include relevant, locally sourced data.</strong> Readers tend to respond better to data about the Nigerian market than to global statistics. If you can cite a Nigerian market research figure, a Central Bank of Nigeria (CBN) statistic, or data from the National Bureau of Statistics (NBS), do so. This signals that the content was produced for them specifically, not repurposed from an international campaign.</li>
<li><strong>The headline should read as editorial, not as an advert.</strong> Even in a clearly sponsored post, a headline that reads like a banner ad ("Get 50% Off Today!") is less likely to be clicked than one that frames the same offer as useful information ("Why More Nigerian SMEs Are Switching to Annual Software Subscriptions"). Keep the "Sponsored" label visible whatever the headline.</li>
</ul>''',
        60: '''<ul>
<li><strong>Open with a provocation or a counter-intuitive claim.</strong> Opinion pieces that challenge a common assumption tend to hold attention better than ones that restate the obvious. "Nigeria's fintech boom is reaching urban users faster than rural ones" (an illustrative example) is more compelling than "Nigeria's fintech sector has grown rapidly."</li>
<li><strong>Build the argument in three to four distinct points.</strong> Op-eds that work well have a clear structure: an opening claim, three to four substantive supporting arguments each with evidence, and a conclusion that calls for a specific action or change. Rambling essays without a clear line of argument are rarely published by top-tier outlets.</li>
<li><strong>End with a specific, actionable recommendation.</strong> Opinion editors generally prefer op-eds that conclude with something concrete. Rather than ending with "we must do better," end with a recommendation such as "sector bodies should publish a shared standard for customer complaints within twelve months" (again, illustrative). Specific recommendations make the piece feel authoritative and useful.</li>
</ul>''',
        62: '''<p>Abstract principles are easier to apply when illustrated with concrete scenarios. The following illustrative examples show how the three formats work together and separately across common Nigerian business situations.</p>''',
    },
    subs=[
        ('there is no editorial gatekeeping of the content (though the outlet may have style guidelines)', 'there is little editorial gatekeeping of the content (though the outlet may apply style and advertising guidelines)'),
        ('Business and financial outlets in particular actively cover funding in the Nigerian startup ecosystem and are receptive to well-structured funding announcements.', 'Business and financial outlets often cover funding in the Nigerian startup ecosystem and are likely to be receptive to well-structured funding announcements.'),
        ('A sponsored post on BellaNaija reaches a specific urban female demographic that may be precisely your customer profile.', 'A sponsored post on a lifestyle platform reaches that platform\'s particular audience, which may be precisely your customer profile.'),
        ('are actively sought.', 'are more likely to be accepted.'),
        ('BusinessDay, The Guardian, and Nairametrics actively publish op-eds from credible sector voices on economic and business issues.', 'Some business and national outlets publish op-eds from credible sector voices on economic and business issues, so check each outlet\'s opinion submission guidelines.'),
        ('builds long-term authority that multiple press releases cannot replicate', 'can build long-term authority in a way that press releases rarely do'),
        ('but they produce high-impact placements because they ride an existing news wave', 'but they can produce high-impact placements because they ride an existing news wave'),
        ('creating speaking opportunities, interview requests, and investor interest that generic brand coverage does not', 'which can lead to speaking opportunities, interview requests, and investor interest'),
        ('significantly improves acceptance rates and publication quality', 'can improve acceptance rates and publication quality'),
    ],
)
