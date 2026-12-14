#!/usr/bin/env python3
"""Rebuild /who-we-are/processes/: the old service-card classes had no CSS. Full-bleed hero, In short (kept), three styled
cards, six-phase strip, at-a-glance lists, FAQ, CTA. All facts come from the three process sub-pages and the engagement FAQ."""
import re, html
PAGE = 'who-we-are/processes/index.html'
d = open(PAGE, encoding='utf-8').read()
esc = lambda s: html.escape(s, quote=True)
ins = open('insights/index.html', encoding='utf-8').read()
HUBCSS = ins[ins.index('/* INSIGHTS HUB: cards'):]
HUBCSS = HUBCSS[:HUBCSS.index('</style>')].rstrip()
EXTRA = """
    /* PROCESSES HUB */
    .phase-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: var(--sp-5); margin-top: var(--sp-7); counter-reset: ph; }
    .phase-card { background: var(--white); border: 1px solid var(--border); border-radius: var(--r); padding: var(--sp-5) var(--sp-6); box-shadow: var(--sh-sm); }
    .phase-num { display: inline-flex; align-items: center; justify-content: center; width: 34px; height: 34px; border-radius: 50%; background: var(--forest-deep); color: #fff; font-size: var(--ts-sm); font-weight: 700; margin-bottom: var(--sp-3); }
    .phase-card h3 { font-size: var(--ts-md); color: var(--forest-deep); margin-bottom: var(--sp-2); }
    .phase-card p { font-size: var(--ts-sm); color: var(--txt-2); line-height: 1.65; margin: 0; }
    .glance-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: var(--sp-5); margin-top: var(--sp-7); }
    .glance-col h3 { font-size: var(--ts-md); color: var(--forest-deep); margin-bottom: var(--sp-2); }
    .glance-col p { font-size: var(--ts-sm); color: var(--txt-2); line-height: 1.65; }
    .pill-row { display: flex; flex-wrap: wrap; gap: 8px; margin-top: var(--sp-3); }
    .pill-row span { font-size: .78rem; font-weight: 600; color: var(--forest); background: rgba(0,90,60,.08); border: 1px solid rgba(0,90,60,.18); border-radius: 999px; padding: 5px 12px; }
    .section .hub-grid { grid-template-columns: repeat(3, 1fr); }
    @media (max-width: 960px) { .section .hub-grid { grid-template-columns: 1fr 1fr; } }
    @media (max-width: 640px) { .section .hub-grid { grid-template-columns: 1fr; } }
    @media (max-width: 960px) { .phase-grid, .glance-grid { grid-template-columns: 1fr 1fr; } }
    @media (max-width: 640px) { .phase-grid, .glance-grid { grid-template-columns: 1fr; } }
"""
ecm = open('products/ecertman/index.html', encoding='utf-8').read()
AF = re.search(r'<style id="gh-answer-faq">.*?</style>', ecm, re.S).group(0)
mk = d.find('/* INSIGHTS HUB: cards')
if mk >= 0:
    d = d[:mk].rstrip() + '\n  ' + d[d.find('</style>', mk):]
d = d.replace('</style>', '    ' + HUBCSS + '\n' + EXTRA + '  </style>', 1)
if 'id="gh-answer-faq"' not in d: d = d.replace('</head>', AF + '\n</head>', 1)

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
def ic(p): return f'<span class="hub-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg></span>'
tiles = [
 ('<path d="M4 6h16M4 12h10M4 18h6"/><circle cx="18" cy="16" r="3"/>', 'Development Methodology', '/who-we-are/processes/methodology/', 'Six phases from discovery to support, governed by standards such as production first, security by design and honest status reporting.', 'See the methodology'),
 ('<circle cx="8" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20c0-3 2.5-5 5-5s5 2 5 5M14 20c0-2 1.5-4 4-4s3 1.5 3 4"/>', 'Delivery Models', '/who-we-are/processes/delivery-models/', 'How we structure and staff engagements, from dedicated teams and fixed-scope projects to staff augmentation, managed services and build-operate-transfer.', 'Compare delivery models'),
 ('<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18M7 15h3"/>', 'Pricing Models', '/who-we-are/processes/pricing-models/', 'Time and materials, fixed price, monthly retainer and milestone-based structures, and the Discovery Sprint that de-risks the decision.', 'Understand pricing'),
]
phases = [
 ('Discovery', 'Requirements, constraints and dependencies are mapped, producing a scope document and initial backlog before any code is written.'),
 ('Architecture', 'System design, technology selection, data modelling, infrastructure planning and a security framework, reviewed by a senior architect before sign-off.'),
 ('Development', 'Two-week sprints with agreed goals and acceptance criteria, code review before every merge, and a demo of working software at each sprint end.'),
 ('Quality Assurance', 'Unit, integration and user acceptance testing are part of the definition of done in every sprint, not a phase bolted on at the end.'),
 ('Deployment', 'Staged production deployment with a rollback plan, infrastructure as code, complete documentation and knowledge transfer to your team.'),
 ('Support &amp; Growth', 'Post-launch monitoring under an SLA, incident response and regular review cycles, closing with a formal retrospective.'),
]
glance = [
 ('Delivery models', 'Structures for working together at programme level.', ['Public-Private Partnership', 'Offsite Delivery', 'Co-Development', 'Vendor Financing', 'Social Responsibility', 'Build-Operate-Transfer']),
 ('Engagement types', 'How teams are set up for a project.', ['Dedicated Team', 'Fixed-Scope Project', 'Staff Augmentation', 'Managed Services', 'Advisory Retainer', 'Discovery Sprint']),
 ('Pricing structures', 'How the commercial terms are set.', ['Time and Materials', 'Fixed Price', 'Monthly Retainer', 'Milestone-Based']),
]
faqs = [
 ('What stages does a GreaterHeight project go through?', 'Every engagement runs through the same six phases: Discovery, Architecture, Development, Quality Assurance, Deployment, and Support and Growth. The depth and formality scale to the project, while the structure does not change.'),
 ('What pricing models do you offer?', 'We work with time and materials, fixed price, monthly retainer and milestone-based structures. A Discovery Sprint can come first to reduce risk before a larger commitment.'),
 ('How do I choose between delivery models?', 'The delivery models page explains each model and the situation it suits. If you are unsure, talk to us and we will help you compare them against your project.'),
 ('Where do I start?', 'Contact us to discuss your project. We can then agree the delivery model and pricing structure that fit it.'),
]
rows = ''
for i, (q, a) in enumerate(faqs, 1):
    rows += (f'          <div class="ghfaq-item">\n            <button class="ghfaq-q" type="button" id="faq-q-{i}" aria-expanded="false" aria-controls="faq-a-{i}"><span>{esc(q)}</span><span class="ghfaq-icon" aria-hidden="true"></span></button>\n'
             f'            <div class="ghfaq-a" id="faq-a-{i}" role="region" aria-labelledby="faq-q-{i}"><p>{esc(a)}</p></div>\n          </div>\n')

old = re.search(r'<main id="main-content">.*?</main>', d, re.S).group(0)
short = re.search(r'<section class="gh-answer-sec">.*?</section>', old, re.S).group(0)
o = ['<main id="main-content">\n\n']
o.append('''    <section class="page-hero ins-hero" aria-labelledby="hero-heading">
      <div class="ins-hero-bg">
        <img src="/assets/images/who-we-are/processes/processes-hero.jpg" alt="" width="1920" height="1080" loading="eager" fetchpriority="high" decoding="async" onerror="this.onerror=function(){this.style.visibility='hidden'};this.src='/assets/images/who-we-are/processes/hero-bg.jpg'">
      </div>
      <div class="ins-hero-overlay" aria-hidden="true"></div>
      <div class="container">
        <div class="page-hero-inner" style="grid-template-columns:1fr;">
          <div class="page-hero-content">
            <div class="hero-eyebrow">Our Processes</div>
            <h1 id="hero-heading">How we work, from first conversation to live delivery.</h1>
            <p class="page-hero-lead">The methodology, delivery models and commercial structures that shape every engagement we take on.</p>
            <div class="cta-pair"><a href="/contact/" class="btn btn-primary">Discuss an Engagement</a><a href="/who-we-are/processes/methodology/" class="btn btn-outline-white">See the methodology</a></div>
          </div>
        </div>
      </div>
    </section>

''')
o.append('  ' + short + '\n\n')
o.append('''    <section class="section" aria-labelledby="explore-heading">
      <div class="container">
        <div class="section-label reveal">Explore</div>
        <h2 id="explore-heading" class="section-title reveal">Three parts of how we work</h2>
        <div class="hub-grid">
''')
for p_, t, href, txt, cta in tiles:
    o.append(f'          <article class="hub-card reveal">{ic(p_)}<h3><a href="{href}">{t}</a></h3><p>{txt}</p><span class="hub-link">{cta} {ARROW}</span></article>\n')
o.append('        </div>\n      </div>\n    </section>\n\n')
o.append('''    <section class="section section-alt" aria-labelledby="phases-heading">
      <div class="container">
        <div class="section-label reveal">The Methodology</div>
        <h2 id="phases-heading" class="section-title reveal">Six phases. No surprises.</h2>
        <p class="section-lead reveal">Every engagement runs through the same six phases. The depth and formality scale to the project, and the structure does not change.</p>
        <div class="phase-grid">
''')
for i, (t, p_) in enumerate(phases, 1):
    o.append(f'          <div class="phase-card reveal"><span class="phase-num" aria-hidden="true">{i}</span><h3>{t}</h3><p>{p_}</p></div>\n')
o.append('        </div>\n        <p style="margin-top:var(--sp-6);"><a class="hub-link" href="/who-we-are/processes/methodology/">Read the full methodology ' + ARROW + '</a></p>\n      </div>\n    </section>\n\n')
o.append('''    <section class="section" aria-labelledby="glance-heading">
      <div class="container">
        <div class="section-label reveal">At a Glance</div>
        <h2 id="glance-heading" class="section-title reveal">Options for structuring an engagement</h2>
        <div class="glance-grid">
''')
for t, s_, pills in glance:
    pl = ''.join(f'<span>{x}</span>' for x in pills)
    o.append(f'          <div class="glance-col reveal"><h3>{t}</h3><p>{s_}</p><div class="pill-row">{pl}</div></div>\n')
o.append('''        </div>
        <div class="lab-links" style="margin-top:var(--sp-6);"><a class="btn-solid" href="/who-we-are/processes/delivery-models/">Compare delivery models</a><a class="btn-line" href="/who-we-are/processes/pricing-models/">See pricing models</a></div>
      </div>
    </section>

''')
o.append(f'''    <section class="gh-faq-sec" id="faq" aria-labelledby="faq-heading">
      <div class="gh-inner"><div class="ghfaq-wrap">
        <h2 id="faq-heading">Frequently asked questions</h2>
        <div class="ghfaq-list">
{rows}        </div>
      </div></div>
      <script>document.querySelectorAll('.ghfaq-q').forEach(function(b){{var a=document.getElementById(b.getAttribute('aria-controls'));a.hidden=true;b.addEventListener('click',function(){{var o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',String(!o));a.hidden=o;}});}});</script>
    </section>

    <section class="cta-band" aria-labelledby="proc-cta">
      <div class="cta-band-inner">
        <div>
          <h2 id="proc-cta">Ready to talk about working together?</h2>
          <p>Contact us to discuss which delivery model fits your project and how we typically structure engagements.</p>
        </div>
        <div class="cta-pair"><a href="/contact/" class="btn btn-primary">Get in Touch</a><a href="/insights/faq/" class="btn btn-outline-white">Read the FAQ</a></div>
      </div>
    </section>
  </main>''')
d = d.replace(old, ''.join(o), 1)
open(PAGE, 'w', encoding='utf-8').write(d)
print('written', len(d))
