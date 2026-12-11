#!/usr/bin/env python3
"""Batch 1 (approved 11 Dec 2026): answer box + FAQ on IT Consulting and AI Engineering, and the
approved rewording of the unverified headline statistics. Idempotent."""
import re, html, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

CSS = """
.answer-box{max-width:820px;margin:0 auto;padding:1.25rem 1.5rem;background:#fff;border:1px solid var(--border);border-left:4px solid var(--cr);border-radius:8px;}
.answer-box-label{font-size:.85rem;font-weight:700;color:var(--cr);margin-bottom:.4rem;}
.answer-box p:last-child{font-size:1.05rem;line-height:1.7;color:var(--txt);}
.stat-num.stat-word{font-size:1.3rem;line-height:1.25;}
.ghfaq-wrap{max-width:820px;margin:0 auto;}
.ghfaq-wrap h2{font-size:clamp(1.6rem,2.8vw,2.1rem);font-weight:700;color:var(--txt);line-height:1.2;margin-bottom:8px;}
.ghfaq-list{margin-top:1.5rem;border-top:1px solid var(--border);}
.ghfaq-item{border-bottom:1px solid var(--border);}
.ghfaq-q{display:flex;align-items:flex-start;justify-content:space-between;gap:1rem;width:100%;padding:1.25rem 0;background:none;border:none;cursor:pointer;text-align:left;font-family:var(--font);font-size:1.1rem;font-weight:700;color:var(--txt);line-height:1.4;}
.ghfaq-q:hover{color:var(--cr);}
.ghfaq-icon{flex-shrink:0;width:22px;height:22px;position:relative;margin-top:2px;}
.ghfaq-icon::before,.ghfaq-icon::after{content:'';position:absolute;left:50%;top:50%;width:14px;height:2px;margin:-1px 0 0 -7px;background:var(--cr);transition:transform .2s;}
.ghfaq-icon::after{transform:rotate(90deg);}
.ghfaq-q[aria-expanded="true"] .ghfaq-icon::after{transform:rotate(0deg);}
.ghfaq-a{padding:0 2rem 1.25rem 0;}
.ghfaq-a[hidden]{display:none;}
.ghfaq-a p{font-size:1rem;color:var(--txt-2);line-height:1.75;max-width:70ch;}
@media(max-width:640px){.ghfaq-a{padding-right:0;}.ghfaq-q{font-size:1rem;}}
"""

PAGES = {
 'services/it-consulting/index.html': {
  'answer': "GreaterHeight's IT consulting helps CEOs, CTOs and boards make technology decisions, from architecture review and vendor selection to technology roadmaps and fractional CTO support. Our consultants have built production systems themselves, and every engagement ends with concrete deliverables, not just a presentation.",
  'faq': [
   ("What does IT consulting from GreaterHeight include?", "The service covers architecture reviews of your existing stack, 12 to 36 month technology roadmaps, structured vendor selection, and CTO-as-a-Service for organisations without a full-time technology leader."),
   ("What is CTO-as-a-Service?", "CTO-as-a-Service is a fractional CTO engagement for organisations that do not have a full-time technology leader. It can range from part of the week to full-time, depending on what the organisation needs."),
   ("What will I receive at the end of an engagement?", "Each engagement produces concrete outputs such as a report, a roadmap or a decision framework. Where you want to act on the recommendations, GreaterHeight engineers can carry out the work."),
   ("Are your recommendations independent of vendors?", "Our advice is based on your needs and the trade-offs involved, and vendor selection is a structured evaluation of commercial terms, technical fit and long-term risk."),
  ],
  'stats': [
   ('<div class="stat-num">60+</div><div class="stat-label">Consulting Engagements Delivered</div>', '<div class="stat-num stat-word">Hands-on</div><div class="stat-label">Consultants who have built and run production systems</div>'),
   ('<div class="stat-num">15+</div><div class="stat-label">Years Advising C-Suite Technology Leaders</div>', '<div class="stat-num">15+</div><div class="stat-label">Years of Technology Experience</div>'),
   ('<div class="stat-num">8</div><div class="stat-label">Industry Verticals Covered</div>', '<div class="stat-num stat-word">Cross-sector</div><div class="stat-label">Experience across multiple industries</div>'),
   ('<div class="stat-num">90-day</div><div class="stat-label">Quick-Start Roadmap Available</div>', '<div class="stat-num stat-word">Quick-start</div><div class="stat-label">Roadmap option, scoped to your timeline</div>'),
  ],
  'other': [
   ('<strong style="color:var(--forest-deep);">Independent perspective:</strong> <span style="color:var(--txt-2);">We have no vendor relationships that bias our recommendations. Our only interest is your outcome.</span>',
    '<strong style="color:var(--forest-deep);">Needs-led advice:</strong> <span style="color:var(--txt-2);">Our advice is based on your needs and the trade-offs involved. Vendor selection is a structured evaluation of commercial terms, technical fit and long-term risk.</span>'),
  ],
 },
 'services/ai-engineering/index.html': {
  'answer': "The AI engineering service places dedicated ML engineers, data scientists and MLOps specialists inside your team to build, deploy and maintain AI systems that work in production. Knowledge transfer is built in, so your team can run what they build.",
  'faq': [
   ("What does the AI engineering service include?", "It places ML engineers, data scientists and MLOps specialists in your team to handle feature engineering, model training, evaluation, deployment and production monitoring. They follow CI/CD and infrastructure-as-code practices."),
   ("How is it different from an AI consultancy engagement?", "The engineers join your team's rituals, including standups, sprint planning, code review and retrospectives, rather than advising from outside. Their decisions are documented and your team is trained as they build."),
   ("What happens after an AI model is deployed?", "The engineers set up production monitoring with drift detection alerts, automated retraining pipelines and regular model performance reviews, so the system stays reliable after go-live."),
   ("Do I need to hire permanent AI staff?", "No. The service adds AI capacity without permanent hires, and capacity can be adjusted as your project phases change."),
  ],
  'stats': [
   ('<div class="stat-num">50+</div><div class="stat-label">AI Models Deployed to Production</div>', '<div class="stat-num stat-word">In production</div><div class="stat-label">AI systems built to run reliably, not just in demos</div>'),
   ('<div class="stat-num">87%</div><div class="stat-label">Average Triage Accuracy (Healthcare AI)</div>', '<div class="stat-num stat-word">Healthcare AI</div><div class="stat-label">Experience applying AI to triage use cases</div>'),
   ('<div class="stat-num">90</div><div class="stat-label">Days from Prototype to Go-Live</div>', '<div class="stat-num stat-word">Prototype to go-live</div><div class="stat-label">A defined path to production, scoped with you</div>'),
   ('<div class="stat-num">24/7</div><div class="stat-label">Model Monitoring &amp; Alerting</div>', '<div class="stat-num stat-word">Monitored</div><div class="stat-label">Production monitoring and alerting for deployed models</div>'),
  ],
  'other': [],
 },
}

def faq_section(items):
    rows = ''
    for i, (q, a) in enumerate(items, 1):
        rows += (f'          <div class="ghfaq-item">\n'
                 f'            <button class="ghfaq-q" type="button" id="faq-q-{i}" aria-expanded="false" aria-controls="faq-a-{i}"><span>{html.escape(q, quote=False)}</span><span class="ghfaq-icon" aria-hidden="true"></span></button>\n'
                 f'            <div class="ghfaq-a" id="faq-a-{i}" role="region" aria-labelledby="faq-q-{i}"><p>{html.escape(a, quote=False)}</p></div>\n'
                 f'          </div>\n')
    return ('  <section class="section section-alt" id="faq" aria-labelledby="faq-heading">\n    <div class="wrap">\n      <div class="ghfaq-wrap">\n'
            '        <h2 id="faq-heading">Frequently asked questions</h2>\n        <div class="ghfaq-list">\n' + rows +
            '        </div>\n      </div>\n    </div>\n'
            "    <script>document.querySelectorAll('.ghfaq-q').forEach(function(b){var a=document.getElementById(b.getAttribute('aria-controls'));a.hidden=true;b.addEventListener('click',function(){var o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',String(!o));a.hidden=o;});});</script>\n"
            '  </section>\n\n')

for path, spec in PAGES.items():
    s = open(path, encoding='utf-8').read()
    if 'id="faq"' in s:
        print('skip (already done):', path); continue
    for old, new in spec['stats'] + spec['other']:
        assert s.count(old) == 1, (path, old[:60]); s = s.replace(old, new)
    wc = len(spec['answer'].split()); assert 40 <= wc <= 60, (path, wc)
    box = ('  <section class="section" style="padding-bottom:0;">\n    <div class="wrap">\n      <div class="answer-box">\n'
           '        <p class="answer-box-label">In short</p>\n'
           f'        <p>{html.escape(spec["answer"], quote=False)}</p>\n      </div>\n    </div>\n  </section>\n\n')
    anchor = '  <section class="section">\n    <div class="wrap">\n      <div class="stats-row'
    assert s.count(anchor) == 1, path
    s = s.replace(anchor, box + anchor)
    a2 = '  <section class="cta-band reveal">'
    assert s.count(a2) == 1, path
    s = s.replace(a2, faq_section(spec['faq']) + a2)
    s = s.replace('</style>', CSS + '</style>', 1)
    open(path, 'w', encoding='utf-8').write(s)
    print(path, 'done; answer box words:', wc)
