import sys
B='/home/claude/greaterheight.tech/what-we-do/digital-pr-communication/'
E={}
def add(f,old,new,n=1): E.setdefault(f,[]).append((old,new,n))

# ---------- HUB
f='index.html'
add(f,"Once your brief passes editorial review (typically within 24 hours of submission), distribution begins within 24–48 hours.","Once your brief passes editorial review, distribution begins within 24–48 hours.",2)
add(f,"We offer a full refund or a replacement placement if we cannot deliver","We offer a full refund if we cannot deliver",2)
add(f,"Every placement includes dofollow backlinks and 12–48 hour delivery.","Every placement is a published article on a curated platform, delivered in 12–48 hours.")
add(f,"Detailed Analytics &amp; SEO Report","Detailed Analytics &amp; Coverage Report")
add(f,'<div class="why-title">SEO Backlinks Included</div>','<div class="why-title">Published Coverage</div>')
add(f,"Every placement comes with dofollow backlinks that build your domain authority over time. We track backlink status and include them in your analytics report.","Every placement puts your story and brand name on a published page that readers and search engines can find, so your visibility builds with each piece of coverage.")
add(f,"Every order closes with live links, estimated reach, backlink summary, and indexing status","Every order closes with estimated reach, a coverage summary, and indexing status")
add(f,"<li>SEO backlinks included</li>","<li>Published coverage on curated platforms</li>")
add(f,"You receive a full distribution report with live links, reach estimates, and an SEO backlink summary.","You receive a full distribution report with reach estimates and a coverage summary.")
add(f,"We confirm indexing and provide the final verified links as part of your completion report.","We confirm indexing and record it in your completion report.")
add(f,"Our editorial team will review your brief within 24 hours and confirm the placement plan before any payment is required.","Our editorial team will review your brief and confirm the placement plan before any payment is required.")

# ---------- BUNDLES
f='bundles/index.html'
add(f,"20 micro-blogs with backlinks","20 micro-blog placements")
add(f,"50 micro-blogs with backlinks","50 micro-blog placements")
add(f,"Full SEO &amp; backlink report","Full coverage report")
add(f,'<div class="card-title">Detailed SEO Report</div><p class="card-desc">On completion, you receive a full report listing every live placement, its domain authority, estimated reach, and backlink confirmation.</p>','<div class="card-title">Detailed Coverage Report</div><p class="card-desc">On completion, you receive a full report on your placements, estimated reach, and indexing status.</p>')
add(f,"from brief to live links — with a named point of contact","from brief to publication — with a named point of contact")
add(f,"You receive live links, the SEO report, and your As Seen On badge.","You receive the coverage report and your As Seen On badge.")
add(f,"and a detailed SEO report included.","and a detailed coverage report included.")

# ---------- BLOG NETWORK
f='blog-network/index.html'
add(f,"Dofollow backlinks, 12 to 48 hour delivery, writing included.","Published coverage, 12 to 48 hour delivery, writing included.",3)
add(f,"Every placement includes dofollow backlinks, Google indexing, and delivery in 12–48 hours.","Every placement includes publication on a curated platform, Google indexing, and delivery in 12–48 hours.")
add(f,'<div class="stat-num">100%</div><div class="stat-label">Dofollow<br>Backlinks</div>','<div class="stat-num">10–100</div><div class="stat-label">Platforms<br>per Order</div>')
add(f,"All packages include writing, dofollow backlinks, SEO-optimised placement, and Google indexing.","All packages include writing, SEO-optimised placement, and Google indexing.")
add(f,'<div class="price-feat">Dofollow backlinks</div>','<div class="price-feat">Published coverage</div>',4)
add(f,"Full backlink report","Full coverage report",2)
add(f,'<div class="feat-title">Dofollow Backlinks</div>','<div class="feat-title">Published Coverage</div>')
add(f,"Every placement includes dofollow links to your website or landing page — the kind that Google weighs when calculating domain authority and search rankings.","Every placement publishes your story on a curated platform, so your brand name and message appear where people read and search.")
add(f,'<div class="feat-title">Backlink Report Included</div>','<div class="feat-title">Coverage Report Included</div>')
add(f,"On completion, you receive a detailed report listing every live URL, the domain authority of each platform, and confirmation of indexing status.","On completion, you receive a report covering the platforms used, estimated reach, and indexing status.")
add(f,"Built for anyone who needs backlinks and reach","Built for anyone who needs coverage and reach")
add(f,"Businesses building domain authority to rank higher in search results and appear more credible to potential clients researching their services online.","Businesses that want to appear more credible to potential clients researching their services online.")
add(f,"Marketing teams running link-building campaigns for clients","Marketing teams running coverage campaigns for clients")
add(f,"amplifying new releases and building the backlink profile that drives algorithmic visibility.","amplifying new releases and widening their reach.")
add(f,"60+ dofollow backlinks in 48 hours","60 platforms in 48 hours")
add(f,"is our most popular entry point for SEO-focused clients. Submit your brief and our team will confirm the campaign plan within 24 hours.","is our most popular entry point. Submit your brief and our team will confirm the campaign plan.")

# ---------- MEDIA PLACEMENT
f='media-placement/index.html'
add(f,"You receive live links and an SEO report within the outlet's delivery window.","You receive a coverage report within the outlet's delivery window.")

# ---------- RETAINER
f='quarterly-retainer/index.html'
add(f,"<strong>No SEO compounding</strong> — a single article provides one backlink. Twelve articles over twelve weeks build a compounding SEO signal that rivals cannot easily replicate.","<strong>No momentum</strong> — a single article reaches one audience once. Twelve articles over twelve weeks keep your brand visible and build a familiarity that rivals cannot easily replicate.")
add(f,"An executive who needs consistent editorial backlinks for SEO authority","An executive who needs consistent editorial coverage")
add(f,"Monthly performance reports with live links, reach data, and backlink tracking.","Monthly performance reports with reach data and coverage tracking.")
add(f,'<div class="inclusion-title">SEO Backlinks</div><div class="inclusion-desc">Every placement includes at least one dofollow backlink to your preferred landing page.</div>','<div class="inclusion-title">Brand Visibility</div><div class="inclusion-desc">Each placement puts your name, story, and key messages in front of the outlet\'s readers.</div>')

# ---------- COST ARTICLE
f='blog/how-much-does-press-release-distribution-cost-in-nigeria/index.html'
add(f,"Your completion report lists each live URL, and you can save a copy or an archive link for your files.","Save a copy or an archive link of each published page for your files.",2)
add(f,"press release writing included, SEO backlinks, full analytics report.","press release writing included, full analytics report.")
add(f,"20 micro-blog platforms with backlinks,","20 micro-blog platforms,")
add(f,"confirmed indexing tracking and a completion report with live links.","confirmed indexing tracking and a completion report.")
add(f,"<li>A completion report with live links and reach estimates</li>","<li>A completion report with reach estimates</li>")
add(f,'<span class="stat-tile-value">Live links</span>\n<span class="stat-tile-label">Included in every completion report</span>','<span class="stat-tile-value">Report</span>\n<span class="stat-tile-label">Completion report included with every bundle</span>')
add(f,"and a completion report with live links. Each of those omissions","and a completion report. Each of those omissions")
add(f,"<td>Live links, reach estimates, indexing status</td>","<td>Reach estimates, indexing status</td>")
add(f,"<td>Delivered with live links and reach estimates</td>","<td>Delivered with reach estimates</td>")
add(f,"<h3>Ask for a completion report with live links</h3>","<h3>Ask for a completion report</h3>")
add(f,"should provide a completion report showing every published URL, the indexing status, and estimated reach.","should provide a completion report covering the placements, the indexing status, and estimated reach.")
add(f,"(c) a completion report with live links.","(c) a completion report.")

# ---------- HOW LONG ARTICLE
f='blog/how-long-does-it-take-to-get-published/index.html'
add(f,"editorial review takes up to 24 hours and distribution follows within 24 to 48 hours of your approval.","editorial review comes first and distribution then follows within 24 to 48 hours of your approval.",3)
add(f,"The editorial review itself typically takes up to 24 hours from when we receive your complete brief. So end-to-end, most clients see their story go live within two to three business days of submitting.","How long the editorial review takes depends on the completeness of your brief, so a complete brief moves fastest. End-to-end, most orders complete within three to five business days of submitting.")
add(f,"<h3>Step 2: Editorial Review (Up to 24 Hours)</h3>","<h3>Step 2: Editorial Review</h3>")
add(f,"we confirm the live link and begin tracking indexing. Once all placements are confirmed, you receive your full analytics report: live links, estimated reach, backlink summary, and indexing status.","we confirm publication and begin tracking indexing. Once all placements are confirmed, you receive your full analytics report: estimated reach, a coverage summary, and indexing status.")
add(f,"Brief submission → editorial review (up to 24 hours) → content approval → distribution (24–48 hours) → links confirmed.","Brief submission → editorial review → content approval → distribution (24–48 hours) → publication confirmed.")
add(f,"The 24-hour editorial review window is genuine editorial work,","The editorial review is genuine editorial work,")
add(f,"<li>All links are confirmed as live and pointing to your specified URL</li>\n","")

# ---------- DOES PR HELP ARTICLE
f='blog/does-pr-help-google-ranking/index.html'
add(f,"We confirm the link type for each placement and record every live link in your completion report, so you know exactly what you have received.","Check the link type on each placement, so you know exactly what you have received.")
add(f,"a completion report that documents: the live URLs of each placed article, the confirmed backlink type (dofollow or nofollow) for each placement, the estimated reach of each outlet, and the initial indexing status. This gives you a baseline from which to measure SEO movement over the following weeks and months.","a completion report that documents the estimated reach of each outlet and the initial indexing status. This gives you a baseline from which to measure movement in search over the following weeks and months.")

bad=0
for f,L in E.items():
    p=B+f; s=open(p,encoding='utf-8').read()
    for old,new,n in L:
        c=s.count(old)
        if c!=n:
            print('COUNT MISMATCH',f,c,'expected',n,'::',old[:80]); bad+=1; continue
        s=s.replace(old,new)
    if '--apply' in sys.argv and not bad: open(p,'w',encoding='utf-8').write(s)
print('problems:',bad)
