#!/usr/bin/env python3
"""12 Dec 2026 (approved): client-country and office claims. Confirmed facts: two offices (Lagos, Nigeria and Sheridan,
Wyoming, USA; USA office opened 2020). Client geography is stated as 'Nigeria and internationally' unless countries are confirmed."""
import os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def edit(path, reps):
    s = open(path, encoding='utf-8').read(); ch = 0
    for old, new, n in reps:
        c = s.count(old)
        if c == 0 and new in s: continue
        assert c == n, (path, old[:70], c); s = s.replace(old, new); ch += 1
    open(path, 'w', encoding='utf-8').write(s); return ch
R = {
'index.html': [("Our primary delivery centres are Lagos (WAT, UTC+1) and Nairobi (EAT, UTC+3), with significant overlap with European and Middle Eastern business hours.",
  "Our primary delivery centre is Lagos (WAT, UTC+1), with working hours that overlap with European and North American business hours.", 2)],
'who-we-serve/index.html': [
 ('<span class="counter" data-target="4">0</span></div>\n        <div class="stat-label">Offices — Nigeria, USA,<br>UK, and Dubai</div>',
  '<span class="counter" data-target="2">0</span></div>\n        <div class="stat-label">Offices: Lagos and<br>Wyoming, USA</div>', 1)],
'who-we-are/our-team/index.html': [
 ('<p class="num">4</p>\n                <p class="lbl">Offices — Nigeria, USA, UK, and UAE</p>', '<p class="num">2</p>\n                <p class="lbl">Offices: Lagos, Nigeria and Sheridan, Wyoming</p>', 1)],
'who-we-are/company-overview/index.html': [
 ('From a single idea to a global practice', 'From a single idea to an international practice', 1),
 ('Today GreaterHeight operates from offices in <strong>Lagos, New York, London, and Dubai</strong>. The Lagos headquarters remains the heart of our engineering practice. Our international offices are not satellite branches; they are where our clients are.',
  'Today GreaterHeight operates from two offices: <strong>Lagos, Nigeria and Sheridan, Wyoming (USA)</strong>. The Lagos headquarters remains the heart of our engineering practice.', 1),
 ('<p class="timeline-year">2019</p>\n            <h3 class="timeline-title">International expansion begins</h3>\n            <p class="timeline-desc">Establishment of the London and New York offices extends GreaterHeight\'s reach to diaspora-connected African enterprises and international clients with African market ambitions.</p>',
  '<p class="timeline-year">2020</p>\n            <h3 class="timeline-title">International expansion begins</h3>\n            <p class="timeline-desc">Opening of the USA office in Sheridan, Wyoming brings delivery capability closer to diaspora and international clients.</p>', 1)],
'who-we-are/why-greaterheight/index.html': [
 ('              <li>Dedicated servers in the US and UK for redundancy and performance</li>\n', '', 1),
 ('Serving clients across Nigeria, Kenya, Ghana, South Africa and beyond', 'Serving clients in Nigeria and internationally', 1),
 ('Lagos HQ · New York · London · Dubai', 'Lagos HQ · Sheridan, Wyoming', 1)],
'who-we-are/our-approach/index.html': [('clients across West Africa, the United Kingdom, and North America', 'clients in Nigeria and internationally', 2)],
'insights/faq/index.html': [('We serve clients across Africa, the United Kingdom, Europe, North America, and the Middle East.', 'We serve clients in Nigeria and internationally.', 2)],
'what-we-do/engineering/custom-software/index.html': [
 ('<div class="proof-stat-num">3</div>\n            <span class="proof-stat-label">Continents Served</span>\n            <div class="proof-stat-desc">clients across Africa, Europe, and North America</div>',
  '<div class="proof-stat-num">2</div>\n            <span class="proof-stat-label">Offices</span>\n            <div class="proof-stat-desc">Lagos, Nigeria and Sheridan, Wyoming</div>', 1)],
'what-we-do/marketing/seo/index.html': [('Nigeria, UK, US, and international SEO — including local and market-specific strategies', 'Nigeria and international SEO, including local and market-specific strategies', 1)],
'contact/index.html': [('Serving clients across North America and the Americas.', 'Our US office, serving clients in the United States and internationally.', 1)],
'who-we-are/current-openings/index.html': [
 ('Lagos · London · New York · Dubai<br>Remote roles are clearly marked.', 'Lagos, Nigeria and Sheridan, Wyoming<br>Remote roles are clearly marked.', 1),
 ('Lagos / London &nbsp;·&nbsp; Full-time', 'Lagos &nbsp;·&nbsp; Full-time', 1)],
'who-we-are/our-culture/index.html': [('From Lagos to London, New York to Dubai, the same culture travels with us.', 'From Lagos to Sheridan, Wyoming, the same culture travels with us.', 1)],
'insights/testimonials/index.html': [
 ('''    <div class="trust-metric"><strong>94%</strong><span>On-Time Delivery</span></div>
    <div class="trust-metric"><strong>35+</strong><span>Projects Delivered</span></div>
    <div class="trust-metric"><strong>15+</strong><span>Years in Business</span></div>
    <div class="trust-metric"><strong>4.9/5</strong><span>Average Rating</span></div>
    <div class="trust-metric"><strong>100%</strong><span>Would Recommend</span></div>''',
  '''    <div class="trust-metric"><strong>15+</strong><span>Years in Technology</span></div>
    <div class="trust-metric"><strong>2</strong><span>Offices: Lagos and Wyoming</span></div>
    <div class="trust-metric"><strong>Multi-sector</strong><span>Client Work</span></div>''', 1)],
}
for p, reps in R.items(): print(p, edit(p, reps))
