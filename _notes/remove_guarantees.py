import re,sys
B='/home/claude/greaterheight.tech/what-we-do/digital-pr-communication/'
bad=0
def run(f,subs,regex=()):
    global bad
    s=open(B+f,encoding='utf-8').read()
    for old,new,n in subs:
        c=s.count(old)
        if c!=n: print('COUNT',f,c,'exp',n,'::',old[:80]); bad+=1; continue
        s=s.replace(old,new)
    for pat,n in regex:
        m=re.findall(pat,s,flags=re.S|re.M)
        if len(m)!=n: print('REGEX',f,len(m),'exp',n,'::',pat[:60]); bad+=1; continue
        s=re.sub(pat,'',s,flags=re.S|re.M)
    return s
out={}
# ---------------- HUB
_x=run('index.html',[
 ("Google-indexed on every order, from ₦20,000.","from ₦20,000.",3),
 ("Once your brief passes editorial review, distribution begins within 24–48 hours. Time-sensitive announcements can qualify for same-day placement on selected outlets — mention this in your brief and our team will confirm availability.","Timing depends on the outlets and package you choose and on how quickly you approve the content. Mention any deadline in your brief and our team will tell you what is possible.",2),
 ("Every placement is Google-indexed, SEO-optimised, and delivered with a detailed analytics report.","Every placement is SEO-optimised, tracked for Google indexing, and delivered with a detailed analytics report.",1),
 ('<div class="stat-num">100%</div><div class="stat-label">Google &amp; AI<br>Indexed Placements</div>','<div class="stat-num">4</div><div class="stat-label">Press Release<br>Bundles</div>',1),
 ("consistent, guaranteed media placements","consistent media placements",1),
 (" Every placement is a published article on a curated platform, delivered in 12–48 hours."," Every placement is a published article on a curated platform.",1),
 ('        <div class="guarantee-item reveal"><span>⚡</span> Fast Distribution — 24hrs</div>\n','',1),
 ('<span>✅</span> Guaranteed Placement — 100+ Sites or Refund','<span>✅</span> 100+ Verified Outlets',1),
 ('<span>🤖</span> Google &amp; AI Indexed</div>\n      </div>\n    </div>\n  </div>','<span>🤖</span> Google &amp; AI Indexing Tracked</div>\n      </div>\n    </div>\n  </div>',1),
 ("verified outlets, confirmed indexing, and a report","verified outlets, indexing tracking, and a report",1),
 ("all editorially verified and Google-indexed.","all editorially verified.",1),
 ('<div class="why-title">24–48 Hour Distribution</div>\n          <p class="why-desc">Once editorial review is complete, your story goes live within 24–48 hours. Same-day placement is available on selected outlets for time-sensitive announcements.</p>','<div class="why-title">Time-Sensitive Stories</div>\n          <p class="why-desc">Mention any deadline in your brief and our team will tell you what is possible on your chosen outlets.</p>',1),
 ('<div class="why-title">Google &amp; AI Indexed</div>\n          <p class="why-desc">We track every placed article until it appears in Google Search and AI platforms. Confirmed indexing is documented as part of your completion report.</p>','<div class="why-title">Indexing Tracked</div>\n          <p class="why-desc">We track whether each placed article appears in Google Search and AI platforms, and record the indexing status in your completion report. Appearance in search or AI answers cannot be guaranteed.</p>',1),
 ("All-inclusive: writing, distribution, analytics, and confirmed indexing.","All-inclusive: writing, distribution, analytics, and indexing tracking.",1),
 ("<li>Google-indexed placement</li>","<li>Indexing tracked</li>",1),
 ('<div class="step-title">Google &amp; AI Indexed</div>\n          <p class="step-desc">Every placement is tracked until it appears in Google Search and AI platforms. We confirm indexing and record it in your completion report.</p>','<div class="step-title">Indexing Tracked</div>\n          <p class="step-desc">We track whether each placement appears in Google Search and AI platforms, and record the indexing status in your completion report.</p>',1),
 ('        <div class="cta-badge"><span>✅</span> 100% Placement Guaranteed</div>\n        <div class="cta-badge"><span>⚡</span> 24–48 hr Distribution</div>\n','',1),
 ('<span>🤖</span> AI &amp; Google Indexed</div>\n      </div>','<span>🤖</span> Google &amp; AI Indexing Tracked</div>\n      </div>',1),
],regex=[(r"        <div class=\"accordion-item\">\s*<button[^>]*>\s*<h4>What if my story isn't published on the outlets I selected\?</h4>.*?</div>\s*</div>\n",1)])
# ---------------- BUNDLES
out['bundles/index.html']=run('bundles/index.html',[
 ("Writing, distribution, analytics and indexing included.","Writing, distribution, analytics and indexing tracking included.",3),
 ("Basic bundle: 24 hours. Essential: 1–3 days. Authority: 3–5 days. Executive: 5–7 days. These timelines account for editorial review, writing (if included), and outlet submission processes. Actual publication times vary by outlet.","Timing depends on the bundle, the outlets you choose, and how quickly you approve the content. Mention any deadline in your brief and our team will tell you what is possible.",2),
 ("and guaranteed Google indexing.","and indexing tracking.",1),
 ('<div class="bundle-feat-title">AI &amp; Google Indexed</div><div class="bundle-feat-desc">Every placement confirmed indexed on Google and AI platforms</div>','<div class="bundle-feat-title">Indexing Tracked</div><div class="bundle-feat-desc">We track whether each placement appears on Google and AI platforms</div>',1),
 ('<div class="bundle-feat-icon">🛡️</div><div class="bundle-feat-title">Money-Back Guarantee</div><div class="bundle-feat-desc">Full refund if we cannot deliver your guaranteed placements</div>','<div class="bundle-feat-icon">🎧</div><div class="bundle-feat-title">Named Contact</div><div class="bundle-feat-desc">A named point of contact on every order</div>',1),
 ('<div class="price-feat">Google indexing confirmed</div>','<div class="price-feat">Indexing tracked</div>',1),
 ('            <div class="price-feat">24-hour delivery</div>\n','',1),
 ('            <div class="price-feat">1–3 day delivery</div>\n','',1),
 ('<div class="card-title">AI &amp; Google Indexed</div><p class="card-desc">Every placement is confirmed as indexed in both Google Search and major AI retrieval systems. We provide verified index confirmation links.</p>','<div class="card-title">Indexing Tracked</div><p class="card-desc">We track whether each placement appears in Google Search and major AI tools, and report the indexing status. Appearance cannot be guaranteed.</p>',1),
 ('<div class="card-icon teal">🛡️</div><div class="card-title">Money-Back Guarantee</div><p class="card-desc">If we fail to deliver your guaranteed placements, you get a full refund. No questions asked, no lengthy process.</p>','<div class="card-icon teal">🏷️</div><div class="card-title">Clear Pricing</div><p class="card-desc">Each bundle has one fixed price, and what is included is listed on the bundle card. No hidden fees.</p>',1),
 ("Your content goes live across the bundle's outlets within the agreed delivery window.","Your content goes live across the bundle's outlets.",1),
],regex=[(r'      <div class="guarantee-banner reveal">.*?</div>\n',1),
         (r'^[^\n]*<h4>What if an outlet refuses my content\?</h4>[^\n]*\n',1)])
# remove substitution FAQ from schema is done by sync_faq_schema after visible removal
# ---------------- BLOG NETWORK
_y=run('blog-network/index.html',[
 ("Published coverage, 12 to 48 hour delivery, writing included.","Published coverage, writing included.",3),
 ("publication on a curated platform, Google indexing, and delivery in 12–48 hours. We write it for you.","publication on a curated platform and indexing tracking. We write it for you.",1),
 ('<div class="stat-num">12–48hr</div><div class="stat-label">Delivery<br>Timeframe</div>','<div class="stat-num">Included</div><div class="stat-label">Writing on<br>Every Order</div>',1),
 ("SEO-optimised placement, and Google indexing.","SEO-optimised placement, and indexing tracking.",1),
 ('<div class="price-feat">Google indexed</div>','<div class="price-feat">Indexing tracked</div>',4),
 ('            <div class="price-feat">12–48hr delivery</div>\n','',4),
 ('<div class="feat-title">Google Indexable</div>\n            <p class="feat-desc">Every blog in our network is verified as Google-indexable. Your content is confirmed as crawled and indexed within the delivery window.</p>','<div class="feat-title">Indexing Tracked</div>\n            <p class="feat-desc">We track whether each placement has been indexed by Google and report the status. Indexing is decided by Google and cannot be guaranteed.</p>',1),
 ('<div class="feat-icon">⚡</div>\n          <div>\n            <div class="feat-title">12–48 Hour Delivery</div>\n            <p class="feat-desc">Blog network placements are our fastest service. Most orders go live within 24 hours of content approval, with the full batch completing within 48 hours.</p>','<div class="feat-icon">🏷️</div>\n          <div>\n            <div class="feat-title">Transparent Pricing</div>\n            <p class="feat-desc">One fixed price per package. Choose the number of platforms that fits your budget.</p>',1),
 ("<h2>60 platforms in 48 hours</h2>","<h2>60 platforms in one campaign</h2>",1),
])
for f,s in out.items(): pass
print('problems',bad)
if '--apply' in sys.argv:
    for f,s in out.items(): open(B+f,'w',encoding='utf-8').write(s)
    print('written')
