#!/usr/bin/env python3
"""Batch 3 (approved 11 Dec 2026): answer box + FAQ on 30 pages (about, process, partners, products, audience and industry pages)
and the approved rewording of unverified statistics, guarantees and superlatives. Idempotent."""
import re, html, os, json
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W = json.load(open('_notes/batch3_wording.json', encoding='utf-8'))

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


WORD = 'font-size:1.5rem;color:var(--teal-glow);'
def si(num, label, word=False):
    if num.endswith('+') and num[:-1].isdigit(): num = num[:-1] + '<span class="stat-unit">+</span>'
    st = f' style="{WORD}"' if word else ''
    return f'<div class="stat-item"><span class="stat-number"{st}>{num}</span><span class="stat-label">{label}</span></div>\n          '
def set_items(s, items):
    pat = re.compile(r'(<div class="stats-row[^"]*">)\s*(?:<div class="stat-item">.*?</div>\s*){4}</div>', re.S)
    assert len(pat.findall(s)) == 1, 'stats-row'
    return pat.sub(lambda m: m.group(1) + '\n          ' + ''.join(si(*i) for i in items).rstrip() + '\n        </div>', s, count=1)
SW = 'font-size:1.3rem;line-height:1.25;'
def sbox(num, label): return f'<div class="stat-box"><div class="stat-num" style="{SW}">{num}</div><div class="stat-label">{label}</div></div>'
def set_boxes(s, boxes):
    pat = re.compile(r'(<div class="stats-row[^"]*">)\s*(?:<div class="stat-box">.*?</div></div>\s*)+</div>', re.S)
    assert len(pat.findall(s)) == 1, 'stat boxes'
    return pat.sub(lambda m: m.group(1) + '\n        ' + '\n        '.join(sbox(*b) for b in boxes) + '\n      </div>', s, count=1)
def badge(s, old_num, old_label, new_num, new_label, size=None):
    pat = re.compile(r'<(span|div) class="badge-num">' + re.escape(old_num) + r'(?:<span[^>]*>\+</span>)?</\1>\s*<(span|div) class="badge-label">' + re.escape(old_label) + r'</\2>')
    assert len(pat.findall(s)) == 1, ('badge', old_num)
    st = f' style="font-size:{size};"' if size else ''
    return pat.sub(lambda m: f'<{m.group(1)} class="badge-num"{st}>{new_num}</{m.group(1)}><{m.group(2)} class="badge-label">{new_label}</{m.group(2)}>' if m.group(1) == 'span' else f'<div class="badge-num"{st}>{new_num}</div>\n              <div class="badge-label">{new_label}</div>', s, count=1)
def sub(s, old, new, n=1):
    assert s.count(old) == n, (old[:70], s.count(old)); return s.replace(old, new)
def rx(s, pat, new, flags=re.S):
    assert len(re.findall(pat, s, flags)) == 1, pat[:70]; return re.sub(pat, lambda m: new, s, count=1, flags=flags)

IND = {  # four stat items per industry page, then the story badge
 '/industries/agriculture/': ([('Offline&#8209;First', 'By design', 1), ('Smallholder', 'Focus from the first design', 1), ('15+', 'Years of technology experience'), ('Value chain', 'Platforms for every layer', 1)], ('500M+', 'Smallholders to Reach', 'Smallholder', 'Farmers at the centre')),
 '/industries/automotive/': ([('Dealers', 'OEMs, dealers and fleets', 1), ('Digital', 'Marketplace and enquiry platforms', 1), ('15+', 'Years of technology experience'), ('6', 'Platform Areas We Cover')], ('3x', 'Digital Enquiry Growth', 'Digital', 'Buyers research online first')),
 '/industries/digital-marketing-agencies/': ([('White-Label', 'All Work Delivered Under Your Brand', 1), ('Multi-stack', 'We work in your technology stack', 1), ('15+', 'Years of technology experience'), ('NDA', 'Strict Confidentiality on Every Engagement')], None),
 '/industries/education-elearning/': ([('Offline-first', 'Built for variable bandwidth', 1), ('Local', 'Designed for shared devices and local content', 1), ('15+', 'Years of technology experience'), ('6', 'Education Platform Types')], ('20M+', 'Children without School Access', 'Access', 'Learning within reach')),
 '/industries/financial-technology/': ([('Regulated', 'Built with local compliance in mind', 1), ('Inclusion', 'The problem we build for', 1), ('15+', 'Years of technology experience'), ('6', 'FinTech Verticals Covered')], ('350M+', 'Unbanked Adults to Reach', 'Inclusion', 'Reaching the unbanked')),
 '/industries/healthcare/': ([('Clinical', 'Built around clinical workflows', 1), ('Low-power', 'Designed for intermittent power', 1), ('15+', 'Years of technology experience'), ('6', 'Core Health Platform Types')], ('1:5000', 'Doctor to Patient Ratio', 'Clinical', 'Workflows first')),
 '/industries/isvs-product-companies/': ([('Pre&#8209;MVP to Enterprise', 'Stages We Cover', 1), ('Multi-stack', 'Modern stacks across projects', 1), ('15+', 'Years of technology experience'), ('Open', 'Standards by default', 1)], ('20+', 'Tech Stacks We Work In', 'Multi-stack', 'We work in yours')),
 '/industries/logistics/': ([('Last-mile', 'Built for African operating conditions', 1), ('Real-time', 'Tracking customers expect', 1), ('15+', 'Years of technology experience'), ('6', 'Core Platform Areas')], ('40%', 'of Cost is Last-Mile', 'Last-mile', 'Built for local conditions')),
 '/industries/media-entertainment/': ([('Mobile-first', 'Built for on-demand audiences', 1), ('Streaming', 'Platforms and rights systems', 1), ('15+', 'Years of technology experience'), ('6', 'Media Verticals Covered')], ('70%', 'Mobile-First Audiences', 'Mobile-first', 'Audiences')),
 '/industries/oil-gas/': ([('Staged', 'Upgrades without halting production', 1), ('OT + IT', 'Integrated, securely', 1), ('15+', 'Years of Enterprise IT Experience'), ('Field-ready', 'Designed for constrained connectivity', 1)], ('99.9%', 'Uptime SLA', 'Staged', 'Upgrades')),
 '/industries/public-sector/': ([('Federal, state, local', 'Government bodies served', 1), ('Citizen-first', 'Low-bandwidth, any device', 1), ('15+', 'Years in Nigerian IT'), ('Standards', 'NITDA data guidelines considered in design', 1)], ('15+', 'Years in Nigerian IT', '15+', 'Years of technology experience')),
 '/industries/real-estate/': ([('Mobile-first', 'Buyers and renters on phones', 1), ('Local', 'Payment and title realities', 1), ('15+', 'Years of technology experience'), ('6', 'Platform Types We Build')], ('28M', 'Unit Housing Deficit', 'Mobile-first', 'Property buyers')),
 '/industries/retail-ecommerce/': ([('Omnichannel', 'Built for how Africa shops', 1), ('Local', 'Payments and logistics', 1), ('15+', 'Years of technology experience'), ('6', 'Platform Types We Build')], ('58%', 'Commerce via Mobile', 'Omnichannel', 'Shoppers')),
 '/industries/telecoms/': ([('BSS/OSS', 'Multi-vendor integration', 1), ('NCC', 'Regulatory reporting capability', 1), ('Operators', 'Nigerian networks served', 1), ('Resilient', 'Built for traffic spikes and bill runs', 1)], ('8+', 'Operator Engagements', 'Operators', 'Nigerian networks')),
 '/industries/travel-hospitality/': ([('Online', 'Guests discover and book digitally', 1), ('Reviews', 'Reputation built before check-out', 1), ('15+', 'Years of technology experience'), ('3', 'Hospitality Segments Covered')], ('72%', 'Bookings Made Online', 'Online', 'Guests book digitally')),
}

def edits(url, s):
    if url in IND:
        items, bd = IND[url]
        s = set_items(s, items)
        if bd: s = badge(s, bd[0], bd[1], bd[2], bd[3], size='1.4rem' if len(bd[2]) > 4 else None)
    if url == '/industries/oil-gas/':
        s = sub(s, 'Redundant systems, automated failover, and 99.9% uptime SLAs for platforms supporting production operations.', 'Redundant systems and automated failover for platforms supporting production operations.')
    if url == '/industries/public-sector/':
        s = sub(s, 'GreaterHeight Technologies has worked with federal ministries, state agencies, and local government authorities since 2010. We know what NITDA data guidelines require, how BPP procurement works, how Remita integration is done, and why so many government IT projects stall at the integration phase. We build to avoid those failure modes from the start.',
                   'GreaterHeight Technologies builds for federal ministries, state agencies, and local government authorities. We design with NITDA data guidelines, BPP procurement and Remita integration in mind, and we plan for the integration phase where so many government IT projects stall, so those failure modes are avoided from the start.')
    if url == '/industries/telecoms/':
        s = sub(s, 'That means we understand Huawei OSS environments, Amdocs BSS stacks, Nigecomsat and IHS infrastructure constraints, and the QoS expectations that NCC regulatory reporting demands.',
                   'That means we design for multi-vendor operator environments, shared infrastructure constraints, and the QoS expectations that NCC regulatory reporting demands.')
        s = sub(s, 'from multiple vendors, including Huawei, Ericsson, and Amdocs environments common in Nigerian operators.', 'from multiple vendors, as found in the multi-vendor environments common in Nigerian operators.')
        s = rx(s, r'<h4>24/7 Support Engineering</h4>\s*<p>.*?</p>', '<h4>Support Engineering</h4>\n          <p>Critical telecoms systems cannot wait for business hours. Support terms, including out-of-hours cover, are agreed in each engagement.</p>')
    if url == '/about/':
        s = set_boxes(s, [('15+', 'Years Delivering Excellence'), ('Production-first', 'Software that runs in live use'), ('Agreed', 'Delivery dates set in each statement of work'), ('2', 'Offices: Lagos and Sheridan, Wyoming'), ('Multi-sector', 'Industries served, from fintech to the public sector')])
        s = sub(s, 'We serve clients across Nigeria, the United Kingdom, the United States, and the UAE, delivering', 'We serve clients in Nigeria and internationally, delivering')
        s = sub(s, 'in fintech systems processing millions of transactions daily, in healthcare platforms serving patients across Nigeria, in government systems that did not fail on go-live day.', 'in fintech, healthcare and government systems running in production.')
        s = sub(s, 'What every GreaterHeight engagement guarantees', 'What you can expect from every engagement')
        s = sub(s, 'These are not aspirations. They are contractual commitments built into every engagement from day one.', 'These are the standards we work to, set out in the terms of each engagement.')
        s = sub(s, '<strong style="color:var(--mint);">Engineer profiles in 48 hours.</strong> From your first brief to shortlisted candidates, not weeks.', '<strong style="color:var(--mint);">Engineer profiles shared quickly.</strong> From your first brief to shortlisted candidates, without long delays.')
        s = sub(s, '<strong style="color:var(--mint);">10-Day Replacement Guarantee.</strong> If an engineer is not right, we replace them within ten working days at no cost to you.', '<strong style="color:var(--mint);">Replacement if the fit is wrong.</strong> If an engineer is not the right fit, we arrange a replacement, on terms agreed in your contract.')
        s = sub(s, '<strong style="color:var(--mint);">SLA-backed delivery.</strong> Our 94% on-time delivery rate is a contractual commitment, not a marketing claim.', '<strong style="color:var(--mint);">Agreed delivery dates.</strong> Delivery dates are set in each statement of work.')
    if url == '/how-we-do-it/':
        s = sub(s, 'Post-launch SLA-backed monitoring, incident response,', 'Post-launch monitoring and support, on terms agreed per engagement, incident response,')
        s = sub(s, 'Coverage thresholds are enforced — builds below the minimum do not advance to review.', 'Coverage thresholds are set per project, and builds below the minimum do not advance to review.')
    if url == '/partners/':
        s = sub(s, '<div class="hero-stat"><span class="hs-val">19<em>+</em></span><span class="hs-label">Active clients</span></div>', '<div class="hero-stat"><span class="hs-val" style="font-size:1.3rem;">Many</span><span class="hs-label">Sectors served</span></div>')
        s = sub(s, '<div class="hero-stat"><span class="hs-val">12<em>+</em></span><span class="hs-label">Industries</span></div>', '<div class="hero-stat"><span class="hs-val" style="font-size:1.3rem;">Public + private</span><span class="hs-label">Organisations</span></div>')
        s = sub(s, '<div class="hero-stat"><span class="hs-val">94%</span><span class="hs-label">On-time delivery rate</span></div>', '<div class="hero-stat"><span class="hs-val" style="font-size:1.3rem;">Agreed</span><span class="hs-label">Delivery dates</span></div>')
        s = sub(s, "From Nigeria's largest telecoms to federal government agencies, our clients represent the full breadth of African and global enterprise.", 'From telecoms operators to government agencies, our clients represent the breadth of African and global enterprise.')
        s = sub(s, "for Nigeria's leading banks and fintech operators.", 'for banks and fintech operators.')
        s = sub(s, "for Africa's largest mobile network operators.", 'for mobile network operators.')
    if url == '/why-nigeria/':
        s = set_boxes(s, [('Most populous', "African country by population"), ('Deep', 'Engineering talent pool'), ('GMT+1', 'Compatible with European Working Hours'), ('Active', 'Startup ecosystem centred on Lagos'), ('Lower cost', 'Than comparable UK and US teams'), ('English', 'Official Language, No Translation Overhead')])
        s = sub(s, 'Nigeria produces over 50,000 software engineering graduates annually — a talent pool that is growing at over 20% per year.', 'Nigeria produces a large and growing number of software engineering graduates every year.')
        s = sub(s, 'Comparable engineering talent in Nigeria costs 40–60% less than equivalent talent in the UK, US, or Western Europe', 'Engineering talent in Nigeria typically costs less than equivalent talent in the UK, US, or Western Europe')
        s = sub(s, 'Lagos is home to the most active technology startup ecosystem in Africa', 'Lagos is home to one of the most active technology startup ecosystems in Africa')
        s = sub(s, 'and a venture capital community that invested over $1 billion in Nigerian startups in recent years.', 'and an active venture capital community.')
        s = sub(s, 'Our track record of shipping production systems for clients in the UK, US, and across Africa demonstrates', 'Our track record of shipping production systems for clients in Nigeria and internationally demonstrates')
    if url == '/products/digitalsiwes/':
        s = sub(s, 'Automated generation of ITF-compliant reports and allowance claim submissions. Verified log data feeds directly into ITF-required forms,', 'Automated generation of reports formatted for ITF submission, and allowance claim submissions. Verified log data feeds directly into the forms the ITF requires,')
        s = sub(s, 'provide an auditable record that cannot be falsified.', 'provide an auditable record of each log entry.')
        s = sub(s, 'reducing administrative overhead significantly.', 'reducing administrative overhead.')
    if url == '/products/greaterheight-academy/':
        s = sub(s, 'Our curriculum is mapped to recognised professional certifications where relevant — AWS, Azure, GCP, CompTIA, Cisco, Google Analytics — and our eCertMan-issued Academy certificates carry cryptographic verification that employers can check instantly.',
                   'Our curriculum is aligned to the skills that recognised professional certifications test where relevant, such as those from AWS, Azure, GCP, CompTIA, Cisco and Google Analytics, and our eCertMan-issued Academy certificates can be verified online by employers.')
    if url == '/products/searchartisans/':
        s = sub(s, 'The platform aggregates the first real-time, nationwide data picture of Nigeria&#8217;s artisan workforce', 'The platform aggregates a structured, nationwide data picture of Nigeria&#8217;s artisan workforce')
        s = sub(s, 'SearchArtisans is building the first structured national artisan census', 'SearchArtisans is building a structured national view of artisan work')
        s = sub(s, 'extend credit to self-employed artisans — unlocking capital that is otherwise inaccessible.', 'extend credit to self-employed artisans, a record that lenders can consider.')
    if url == '/what-we-do/data/analytics-bi/':
        s = rx(s, r'(<div class="stat-block">.*?</div>\s*){4}', '<div class="stat-block"><span class="stat-value" style="font-size:1.5rem;">Tested</span><span class="stat-label">Data Quality Checks in the Pipeline</span></div>\n          <div class="stat-block"><span class="stat-value" style="font-size:1.5rem;">Governed</span><span class="stat-label">Clear Ownership of Every Metric</span></div>\n          <div class="stat-block"><span class="stat-value" style="font-size:1.5rem;">Monitored</span><span class="stat-label">Pipelines with Alerting</span></div>\n          <div class="stat-block"><span class="stat-value" style="font-size:1.5rem;">Outcome-led</span><span class="stat-label">Built Around Business Decisions</span></div>\n          ')
        s = sub(s, '<p class="partners-label"><strong>Trusted by</strong> leading organisations across Africa and beyond</p>', '<p class="partners-label"><strong>Organisations</strong> we have worked with across Africa and beyond</p>')
        s = sub(s, 'Backed by 14+ years of technology delivery experience', 'Backed by 15+ years of technology experience')
        s = sub(s, '<h3>14+ Years of Delivery Track Record</h3>', '<h3>15+ Years of Technology Experience</h3>')
        s = rx(s, r'<div class="trust-stats">.*?</div>\s*</div>\s*(?=<div class="social-actions">)', '')
        s = sub(s, 'We respond within two business hours and can have a scoping call with you within 24 hours.', 'We respond promptly and can arrange a scoping call with you.')
        s = sub(s, '<section class="content-section bg-light" aria-labelledby="faq-heading">', '<section class="content-section bg-light" id="faq" aria-labelledby="faq-heading">')
    if url == '/what-we-do/enterprise/blockchain/':
        s = set_boxes(s, [('Enterprise', 'Use cases we build for'), ('3', 'Blockchain Platforms (Ethereum, Hyperledger, Solana)'), ('CBN', 'Built with Nigerian regulation in mind'), ('SEC', 'Nigeria frameworks considered in design')])
        s = sub(s, '<h2>Blockchain Use Cases We\'ve Built</h2>', '<h2>Blockchain Use Cases We Build For</h2>')
        s = sub(s, 'Solidity, Rust, and Go smart contracts — audited, tested, and deployed on', 'Solidity, Rust, and Go smart contracts, tested and deployed on')
    if url == '/who-we-are/processes/delivery-models/':
        s = sub(s, '<span class="stat-number">No</span><span class="stat-label">lock-in contracts: you are not penalised for outgrowing a model</span>', '<span class="stat-number" style="font-size:1.5rem;color:var(--teal-glow);">Clear</span><span class="stat-label">terms set out in each contract</span>')
        s = rx(s, r'<div class="badge-num">Zero</div>\s*<div class="badge-label">Lock-in</div>', '<div class="badge-num" style="font-size:1.6rem;">Clear</div>\n              <div class="badge-label">Contract terms</div>')
        s = sub(s, '<li>No long-term lock-in: monthly notice period</li>', '<li>Notice period agreed in your contract</li>')
        s = sub(s, 'GreaterHeight co-invests alongside government or international development bodies to finance, build, and operate', 'GreaterHeight can co-invest, subject to agreement, alongside government or international development bodies to finance, build, and operate')
    if url == '/who-we-are/processes/pricing-models/':
        s = sub(s, '<span class="stat-number" style="font-size:1.5rem;color:var(--teal-glow);">No&nbsp;Hidden</span><span class="stat-label">costs — estimates are transparent and explained line by line</span>', '<span class="stat-number" style="font-size:1.5rem;color:var(--teal-glow);">Explained</span><span class="stat-label">estimates are transparent and explained line by line</span>')
        s = rx(s, r'<div class="badge-num">Zero</div>\s*<div class="badge-label">Hidden Costs</div>', '<div class="badge-num" style="font-size:1.6rem;">Clear</div>\n              <div class="badge-label">Line-by-line estimates</div>')
        s = sub(s, 'Agreed day rates and team composition published upfront', 'Day rates and team composition agreed upfront')
        s = sub(s, 'No lock-in — pause or stop with appropriate notice', 'Pause or stop with the notice agreed in your contract')
    if url == '/who-we-serve/businesses/':
        s = set_items(s, [('15+', 'years of technology experience across Africa and global markets'), ('Multi-sector', 'from fintech to agriculture and healthcare', 1), ('3', 'stages of business growth served — startup to enterprise'), ('Production-first', 'we build things that actually run', 1)])
    if url == '/who-we-serve/individuals/':
        s = set_items(s, [('Visible', 'Make your expertise easy to find', 1), ('Credible', 'Positioning and proof that earn trust', 1), ('Converting', 'Websites built to turn interest into enquiries', 1), ('15+', 'years of technology experience')])
        s = rx(s, r'<div class="badge-num">20<span style="font-size:1.2rem">\+</span></div>\s*<div class="badge-label">Years of delivery</div>', '<div class="badge-num">15<span style="font-size:1.2rem">+</span></div>\n              <div class="badge-label">Years of technology experience</div>')
    if url == '/who-we-serve/nations/':
        s = set_items(s, [('15+', 'years of delivery experience across public and private sectors'), ('6', 'core public sector capability areas from e-government to data infrastructure'), ('WCAG<span class="stat-unit">2.2</span>', 'accessibility guidelines we design to for citizen services'), ('Open', 'standards by default, to avoid proprietary lock-in', 1)])
        s = sub(s, 'WCAG 2.2 AA as standard. Tested on low-bandwidth connections.', 'Designed to WCAG 2.2 AA guidelines, with low-bandwidth connections in mind.')
        s = sub(s, 'No vendor lock-in. Open standards and widely-supported technologies', 'Open standards and widely-supported technologies')
    if url == '/who-we-serve/organisations/':
        s = set_items(s, [('4+', 'Organisation types served — NGOs, faith bodies, associations, institutions'), ('Staff-ready', 'Built for non-technical staff to run', 1), ('Self-service', 'Portals for members and donors', 1), ('60<span class="stat-unit">min</span>', 'Free initial consultation for every mission-driven organisation')])
    return s

for url, d in W.items():
    path = url.strip('/') + '/index.html'
    s = open(path, encoding='utf-8').read()
    if 'id="gh-answer-faq"' in s:
        print('skip (already done):', url); continue
    s = edits(url, s)
    ans = d['answer']; assert 40 <= len(ans.split()) <= 60, (url, len(ans.split()))
    a = s.index('<main') if '<main' in s else s.index('<body')
    b = s.index('</main>') if '</main>' in s else len(s)
    m = s[a:b]
    secs = list(re.finditer(r'<section[^>]*>', m))
    assert 'hero' in secs[0].group(0), (url, secs[0].group(0)[:60])
    e = m.index('</section>', secs[0].start()) + len('</section>\n')
    m = m[:e] + '\n' + answer_section(ans) + m[e:]
    if d['faqs']:
        assert len(d['faqs']) == 4
        secs = list(re.finditer(r'<section[^>]*>', m))
        last = secs[-1]; assert 'cta' in last.group(0), (url, last.group(0)[:60])
        i = m.rfind('\n', 0, last.start()) + 1
        m = m[:i] + faq_section([tuple(x) for x in d['faqs']]) + m[i:]
    s = s[:a] + m + s[b:]
    s = s.replace('</head>', CSS + '</head>', 1)
    open(path, 'w', encoding='utf-8').write(s)
    print(url, 'done')
