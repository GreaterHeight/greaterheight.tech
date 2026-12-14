#!/usr/bin/env python3
"""Rebuild the /insights/ hub: styled cards (the old service-card classes had no CSS), In short, latest articles,
Lab spotlight, audience paths, FAQ, closing CTA. Articles are read from the blog index so nothing is invented."""
import re, html
PAGE = 'insights/index.html'
d = open(PAGE, encoding='utf-8').read()
esc = lambda s: html.escape(s, quote=True)

# ---- data from the blog index ----
b = open('insights/blog/index.html', encoding='utf-8').read()
cards = re.findall(r'<article class="article-card" data-cat="[^"]*" data-date="([^"]+)">(.*?)</article>', b, re.S)
cards.sort(key=lambda x: x[0], reverse=True)
latest = []
for date, c in cards[:3]:
    g = lambda p: re.search(p, c, re.S).group(1)
    latest.append(dict(date=date, href=g(r'<h2><a href="([^"]+)"'), title=g(r'<h2><a [^>]*>(.*?)</a></h2>'),
        text=g(r'</h2>\s*<p>(.*?)</p>'), img=g(r'<img src="([^"]+)"'), alt=g(r'<img [^>]*alt="([^"]*)"'),
        topic=g(r'article-topic-tag">(.*?)<'), mins=g(r'<span>(\d+ min)</span>'), shown=g(r'<div class="article-meta"><span>(.*?)</span>')))
n_articles = len(cards)
assert n_articles >= 3
cs = open('case-studies/index.html', encoding='utf-8').read()

faq_items = [
 ('What is in GreaterHeight Insights?', 'Insights is the firm\'s library of articles, case studies, white papers, webinars, client reviews, answers to common questions and a company brochure. It covers technology, AI, cloud, digital transformation and the African digital economy.'),
 ('Where can I see examples of your work?', 'The Case Studies section covers client engagements we have delivered, and GreaterHeight Lab concept platforms that we have prototyped and are ready to build with a founding client.'),
 ('How do I follow new articles?', 'Each new article is published to the blog, and an RSS feed is available at greaterheight.tech/feed.xml for any feed reader.'),
 ('How do I talk to the team about an article or a project?', 'Use the contact page or the WhatsApp button on any page, and tell us what you are working on.'),
]
rows = ''
for i, (q, a) in enumerate(faq_items, 1):
    rows += (f'          <div class="ghfaq-item">\n'
             f'            <button class="ghfaq-q" type="button" id="faq-q-{i}" aria-expanded="false" aria-controls="faq-a-{i}"><span>{esc(q)}</span><span class="ghfaq-icon" aria-hidden="true"></span></button>\n'
             f'            <div class="ghfaq-a" id="faq-a-{i}" role="region" aria-labelledby="faq-q-{i}"><p>{esc(a)}</p></div>\n          </div>\n')

ICONS = {
 'blog': '<path d="M4 4h16v16H4z"/><path d="M8 9h8M8 13h8M8 17h5"/>',
 'case': '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>',
 'paper': '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h6"/>',
 'web': '<rect x="3" y="5" width="18" height="12" rx="2"/><path d="M10 9l5 2.5-5 2.5zM8 21h8"/>',
 'quote': '<path d="M5 17c0-4 1-7 4-9M13 17c0-4 1-7 4-9"/><path d="M4 17h5v-5H4zM12 17h5v-5h-5z"/>',
 'faq': '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.7.4-1 .9-1 1.7M12 17h.01"/>',
 'brochure': '<path d="M3 5l6-2 6 2 6-2v16l-6 2-6-2-6 2z"/><path d="M9 3v16M15 5v16"/>',
 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
}
def ic(k): return f'<span class="hub-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[k]}</svg></span>'

tiles = [
 ('blog', 'Blog &amp; Articles', '/insights/blog/', f'{n_articles} articles on AI in production, cloud migration, data engineering, hiring and the African digital economy.', 'Read the articles'),
 ('case', 'Case Studies', '/case-studies/', 'Client engagements we have delivered, plus GreaterHeight Lab concept platforms that are prototyped and ready for a founding client.', 'See the work'),
 ('paper', 'White Papers', '/insights/white-papers/', 'In-depth research for technology leaders, including a playbook on engineering AI-ready teams in Africa.', 'Read the research'),
 ('web', 'Webinars &amp; Events', '/insights/webinars/', 'Recorded sessions and upcoming events on technology topics for African businesses and builders, such as AI governance in enterprises.', 'Watch and attend'),
 ('quote', 'Client Reviews &amp; Testimonials', '/insights/testimonials/', 'What clients say about working with GreaterHeight Technologies.', 'Hear from clients'),
 ('faq', 'FAQ', '/insights/faq/', 'How an engagement works, from first call to live delivery, including scoping, pricing and support.', 'Get answers'),
 ('brochure', 'Company Brochure', '/insights/brochure/', 'A concise overview of who we are, what we build and who we serve, with sections for different readers.', 'Open the brochure'),
]
paths = [
 ('For technology leaders', 'Deciding how to build, govern and scale technology teams and platforms.', [('White papers', '/insights/white-papers/'), ('Latest articles', '/insights/blog/')]),
 ('For founders and business owners', 'Working out what to build, what it costs and how an engagement runs.', [('How an engagement works', '/insights/faq/'), ('Case studies', '/case-studies/')]),
 ('For programme sponsors and partners', 'Looking for a delivery partner or a platform to pilot with.', [('GreaterHeight Lab concepts', '/case-studies/'), ('Company brochure', '/insights/brochure/')]),
]

CSS = """
    /* INSIGHTS HUB: cards, latest articles, Lab spotlight, paths */
    .page-hero.ins-hero { position: relative; overflow: hidden; display: flex; align-items: center; min-height: clamp(460px, 62vh, 620px); padding: var(--sp-9) 0; background: var(--forest-deep); }
    .page-hero.ins-hero::before { display: none; }
    .ins-hero-bg { position: absolute; inset: 0; z-index: 0; }
    .ins-hero-bg img { width: 100%; height: 100%; object-fit: cover; object-position: 70% center; display: block; }
    .ins-hero-overlay { position: absolute; inset: 0; z-index: 1; background: linear-gradient(105deg, rgba(0,48,32,.94) 0%, rgba(13,61,40,.82) 46%, rgba(107,15,26,.6) 100%); }
    .page-hero.ins-hero .container { position: relative; z-index: 2; width: 100%; }
    .ins-hero .page-hero-content { max-width: 720px; }
    .ins-hero h1 { font-size: clamp(2.2rem, 5vw, 3.6rem); font-weight: 700; line-height: 1.1; letter-spacing: -.03em; margin-bottom: var(--sp-5); }
    .ins-hero .page-hero-lead { max-width: 600px; color: rgba(255,255,255,.82); margin-bottom: var(--sp-6); }
    @media (max-width: 640px) { .page-hero.ins-hero { min-height: 0; padding: var(--sp-8) 0; } .ins-hero-overlay { background: linear-gradient(180deg, rgba(0,48,32,.9) 0%, rgba(13,61,40,.82) 60%, rgba(107,15,26,.7) 100%); } }
    .hub-intro { padding: var(--sp-7) 0 0; }
    .hub-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(290px, 1fr)); gap: var(--sp-5); margin-top: var(--sp-7); }
    .hub-card { display: flex; flex-direction: column; background: var(--white); border: 1px solid var(--border); border-radius: var(--r); padding: var(--sp-6); box-shadow: var(--sh-sm); transition: transform var(--dur-fast), box-shadow var(--dur-fast), border-color var(--dur-fast); }
    .hub-card:hover, .hub-card:focus-within { transform: translateY(-3px); box-shadow: var(--sh-md); border-color: rgba(140,13,12,.35); }
    .hub-ic { width: 46px; height: 46px; border-radius: 12px; background: rgba(140,13,12,.08); color: var(--cr); display: flex; align-items: center; justify-content: center; margin-bottom: var(--sp-4); }
    .hub-ic svg { width: 24px; height: 24px; }
    .hub-card h3 { font-size: var(--ts-lg); font-weight: 700; line-height: 1.3; margin-bottom: var(--sp-2); }
    .hub-card h3 a { color: var(--forest-deep); }
    .hub-card h3 a::after { content: ''; position: absolute; inset: 0; }
    .hub-card { position: relative; }
    .hub-card p { font-size: var(--ts-sm); color: var(--txt-2); line-height: 1.7; margin-bottom: var(--sp-5); flex: 1; }
    .hub-link { display: inline-flex; align-items: center; gap: 6px; font-size: var(--ts-sm); font-weight: 700; color: var(--cr); }
    .hub-link svg { width: 16px; height: 16px; transition: transform var(--dur-fast); }
    .hub-card:hover .hub-link svg { transform: translateX(3px); }
    .latest-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: var(--sp-5); margin-top: var(--sp-7); }
    .latest-card { position: relative; background: var(--white); border: 1px solid var(--border); border-radius: var(--r); overflow: hidden; display: flex; flex-direction: column; box-shadow: var(--sh-sm); transition: transform var(--dur-fast), box-shadow var(--dur-fast); }
    .latest-card:hover, .latest-card:focus-within { transform: translateY(-3px); box-shadow: var(--sh-md); }
    .latest-card img { width: 100%; height: auto; aspect-ratio: 2 / 1; object-fit: cover; display: block; background: var(--bg-alt); }
    .latest-body { padding: var(--sp-5); display: flex; flex-direction: column; flex: 1; }
    .latest-meta { font-size: var(--ts-xs); color: var(--txt-3); margin-bottom: var(--sp-2); }
    .latest-card h3 { font-size: var(--ts-md); font-weight: 700; line-height: 1.35; margin-bottom: var(--sp-2); }
    .latest-card h3 a { color: var(--forest-deep); }
    .latest-card h3 a::after { content: ''; position: absolute; inset: 0; }
    .latest-card p { font-size: var(--ts-sm); color: var(--txt-2); line-height: 1.65; flex: 1; }
    .lab-split { display: grid; grid-template-columns: 1.1fr 1fr; gap: var(--sp-8); align-items: center; }
    .lab-pill { display: inline-flex; align-items: center; gap: 7px; background: var(--cr); color: #fff; border-radius: 20px; padding: 4px 12px; font-size: .68rem; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; margin-bottom: var(--sp-4); }
    .lab-split p { font-size: var(--ts-base); color: var(--txt-2); line-height: 1.75; margin-bottom: var(--sp-4); }
    .lab-links { display: flex; flex-wrap: wrap; gap: var(--sp-3); margin-top: var(--sp-5); }
    .btn-solid { display: inline-flex; align-items: center; padding: 14px 26px; background: var(--cr); color: #fff; border-radius: 8px; font-size: var(--ts-sm); font-weight: 700; }
    .btn-solid:hover { background: var(--wine, #6b0a09); }
    .btn-line { display: inline-flex; align-items: center; padding: 12px 24px; border: 2px solid var(--forest); color: var(--forest); border-radius: 8px; font-size: var(--ts-sm); font-weight: 700; }
    .btn-line:hover { background: var(--forest); color: #fff; }
    .lab-list { list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: var(--sp-3); }
    .lab-list li { background: var(--white); border: 1px solid var(--border); border-left: 4px solid var(--teal-glow, #1EB496); border-radius: 10px; padding: var(--sp-4) var(--sp-5); font-size: var(--ts-sm); color: var(--txt-2); }
    .lab-list b { display: block; color: var(--forest-deep); font-size: var(--ts-base); margin-bottom: 2px; }
    .paths-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: var(--sp-5); margin-top: var(--sp-7); }
    .path-card { background: var(--white); border: 1px solid var(--border); border-top: 4px solid var(--cr); border-radius: var(--r); padding: var(--sp-6); }
    .path-card h3 { font-size: var(--ts-lg); color: var(--forest-deep); margin-bottom: var(--sp-2); }
    .path-card p { font-size: var(--ts-sm); color: var(--txt-2); line-height: 1.7; margin-bottom: var(--sp-4); }
    .path-card ul { list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 8px; }
    .path-card a { font-size: var(--ts-sm); font-weight: 700; color: var(--cr); }
    .path-card a:hover { text-decoration: underline; }
    @media (max-width: 960px) { .latest-grid, .paths-grid { grid-template-columns: 1fr 1fr; } .lab-split { grid-template-columns: 1fr; gap: var(--sp-6); } }
    @media (max-width: 640px) { .latest-grid, .paths-grid { grid-template-columns: 1fr; } .hub-card, .path-card { padding: var(--sp-5); } .page-hero-inner { grid-template-columns: 1fr; } }
    @media (prefers-reduced-motion: reduce) { .hub-card, .latest-card { transition: none; } .hub-card:hover, .latest-card:hover { transform: none; } }
"""
ecm = open('products/ecertman/index.html', encoding='utf-8').read()
AF = re.search(r'<style id="gh-answer-faq">.*?</style>', ecm, re.S).group(0)
FAQ_CSS_PRESENT = '.ghfaq-q' in d
mk = d.find('/* INSIGHTS HUB: cards')
if mk >= 0:   # re-run: drop the previously injected block first
    end = d.find('</style>', mk)
    d = d[:mk].rstrip() + '\n  ' + d[end:]
d = d.replace('</style>', CSS + '  </style>', 1)
if 'id="gh-answer-faq"' not in d:
    d = d.replace('</head>', AF + '\n</head>', 1)

short = ('<section class="gh-answer-sec"><div class="gh-inner"><div class="answer-box"><p class="answer-box-label">In short</p>'
         '<p>GreaterHeight Insights is the firm\'s library of articles, case studies, white papers, webinars, client reviews and answers to common questions on technology, AI, cloud and the African digital economy.</p></div></div></section>')

out = ['<main id="main-content">\n\n']
out.append('''    <section class="page-hero ins-hero" aria-labelledby="hero-heading">
      <div class="ins-hero-bg">
        <img src="/assets/images/insights/insights-hero.jpg" alt="" width="1920" height="1080" loading="eager" fetchpriority="high" decoding="async" onerror="this.onerror=function(){this.style.visibility='hidden'};this.src='/assets/images/insights/hero-bg.jpg'">
      </div>
      <div class="ins-hero-overlay" aria-hidden="true"></div>
      <div class="container">
        <div class="page-hero-inner" style="grid-template-columns:1fr;">
          <div class="page-hero-content">
            <div class="hero-eyebrow">GreaterHeight Insights</div>
            <h1 id="hero-heading">Practical technology thinking from people who build.</h1>
            <p class="page-hero-lead">Articles, case studies, white papers and webinars on technology, AI, cloud, digital transformation and the African tech ecosystem, from the GreaterHeight Technologies team.</p>
            <div class="cta-pair"><a href="/insights/blog/" class="btn btn-primary">Read the latest articles</a><a href="/case-studies/" class="btn btn-outline-white">See our work</a></div>
          </div>
        </div>
      </div>
    </section>

''')
out.append('    ' + short + '\n\n')
out.append('''    <section class="section" aria-labelledby="latest-heading">
      <div class="container">
        <div class="section-label reveal">Latest Articles</div>
        <h2 id="latest-heading" class="section-title reveal">New from the team</h2>
        <div class="latest-grid">
''')
for a in latest:
    out.append(f'''          <article class="latest-card reveal">
            <img src="{a['img']}" alt="{a['alt']}" width="420" height="210" loading="lazy" onerror="this.onerror=null;this.src='/assets/images/insights/insights-hero.jpg'">
            <div class="latest-body">
              <div class="latest-meta">{a['shown']} &middot; {a['topic']} &middot; {a['mins']} read</div>
              <h3><a href="{a['href']}">{a['title']}</a></h3>
              <p>{a['text']}</p>
            </div>
          </article>
''')
out.append('        </div>\n        <p style="margin-top:var(--sp-6);"><a class="hub-link" href="/insights/blog/">All ' + str(n_articles) + ' articles <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + ICONS['arrow'] + '</svg></a></p>\n      </div>\n    </section>\n\n')
out.append('''    <section class="section section-alt" aria-labelledby="explore-heading">
      <div class="container">
        <div class="section-label reveal">Explore</div>
        <h2 id="explore-heading" class="section-title reveal">Everything in Insights</h2>
        <div class="hub-grid">
''')
for k, t, href, txt, cta in tiles:
    out.append(f'''          <article class="hub-card reveal">
            {ic(k)}
            <h3><a href="{href}">{t}</a></h3>
            <p>{txt}</p>
            <span class="hub-link">{cta} <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS['arrow']}</svg></span>
          </article>
''')
out.append('        </div>\n      </div>\n    </section>\n\n')
out.append('''    <section class="section" aria-labelledby="lab-heading">
      <div class="container">
        <div class="lab-split">
          <div class="reveal">
            <span class="lab-pill">GreaterHeight Lab</span>
            <h2 id="lab-heading" class="section-title">Platforms we have prototyped and are ready to build.</h2>
            <p>Alongside client work, our Lab team designs and prototypes whole platforms. Each concept is complete as a prototype and is looking for a founding client to shape the first pilot.</p>
            <div class="lab-links"><a class="btn-solid" href="/case-studies/">See Lab concepts</a><a class="btn-line" href="/products/searchartisans/">SearchArtisans prototype</a></div>
          </div>
          <ul class="lab-list reveal">
            <li><b>Case Studies</b>Client engagements and Lab concept briefs, side by side.</li>
            <li><b>SearchArtisans</b>An artisan marketplace and business platform, with prototype screens and the full feature architecture.</li>
            <li><b>Founding client</b>A partner who shapes the first pilot with us.</li>
          </ul>
        </div>
      </div>
    </section>

''')
out.append('''    <section class="section section-alt" aria-labelledby="paths-heading">
      <div class="container">
        <div class="section-label reveal">Start Here</div>
        <h2 id="paths-heading" class="section-title reveal">Where to begin, depending on your role</h2>
        <div class="paths-grid">
''')
for t, p, links in paths:
    li = ''.join(f'<li><a href="{h}">{l} &rarr;</a></li>' for l, h in links)
    out.append(f'          <div class="path-card reveal"><h3>{t}</h3><p>{p}</p><ul>{li}</ul></div>\n')
out.append('        </div>\n      </div>\n    </section>\n\n')
out.append(f'''    <section class="gh-faq-sec" id="faq" aria-labelledby="faq-heading">
      <div class="gh-inner"><div class="ghfaq-wrap">
        <h2 id="faq-heading">Frequently asked questions</h2>
        <div class="ghfaq-list">
{rows}        </div>
      </div></div>
      <script>document.querySelectorAll('.ghfaq-q').forEach(function(b){{var a=document.getElementById(b.getAttribute('aria-controls'));a.hidden=true;b.addEventListener('click',function(){{var o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',String(!o));a.hidden=o;}});}});</script>
    </section>

    <section class="cta-band">
      <div class="cta-band-inner">
        <div>
          <h2>Have a technology challenge in mind?</h2>
          <p>Tell us what you are working on, and we will point you to the right people and the right reading.</p>
        </div>
        <div class="cta-pair"><a href="/contact/" class="btn btn-primary">Talk to us</a><a href="/insights/faq/" class="btn btn-outline-white">How we work</a></div>
      </div>
    </section>
  </main>''')
newmain = ''.join(out)
d = re.sub(r'<main id="main-content">.*?</main>', lambda m: newmain, d, count=1, flags=re.S)
open(PAGE, 'w', encoding='utf-8').write(d)
print('written', len(d), 'latest:', [a['title'][:40] for a in latest])
