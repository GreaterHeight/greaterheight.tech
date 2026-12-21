#!/usr/bin/env python3
"""Keep sitemap.xml, llms.txt and llms-full.txt in step with the pages on disk.

- sitemap.xml: appends every real page that is missing (never lists redirect stubs, 404 or offline.html).
- llms.txt / llms-full.txt: fixes retired /what-we-do/processes/ links and adds a generated
  block per section (marked with BEGIN/END comments) for pages that those files do not yet list.
Titles and descriptions come from the pages themselves (H1 and meta description), never invented.
Run from the repo root; safe to re-run (generated blocks are replaced, sitemap only appends).
"""
import glob, html, json, os, re, datetime
BASE = 'https://greaterheight.tech'
TODAY = datetime.date.today().isoformat()

def read(p): return open(p, encoding='utf-8', errors='ignore').read()
def clean(s): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()

# Pages deliberately kept out of the sitemap and llms files until their content is settled
# (empty: the three legacy Insights articles were rebuilt under /insights/blog/ on 10 Dec 2026).
HOLD = set()

pages = {}
for f in sorted(glob.glob('**/index.html', recursive=True) + ['index.html']):
    if f.startswith(('node_modules', '_', 'fr/')): continue  # French pages are listed by build_french_pages.py
    s = read(f)
    if 'http-equiv="refresh"' in s: continue
    url = '/' if f == 'index.html' else '/' + f[:-len('index.html')]
    if url in HOLD: continue
    h1 = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
    d = re.search(r'<meta name="description" content="(.*?)"', s, re.S)
    t = re.search(r'<title>(.*?)</title>', s, re.S)
    dm = re.search(r'"dateModified"\s*:\s*"(\d{4}-\d{2}-\d{2})', s) or re.search(r'"datePublished"\s*:\s*"(\d{4}-\d{2}-\d{2})', s)
    pages[url] = dict(h1=clean(h1.group(1)) if h1 else '', desc=clean(d.group(1)) if d else '',
                      title=clean(t.group(1)).split(' | ')[0] if t else '', date=dm.group(1) if dm else TODAY,
                      article='/blog/' in url and url.count('/') > 4 or url.startswith('/insights/blog/') and url.count('/') == 4)

# ---------- sitemap ----------
sm = read('sitemap.xml')
listed = {re.sub(r'^https?://[^/]+', '', u).rstrip('/') + '/' for u in re.findall(r'<loc>([^<]+)</loc>', sm)}
listed = {('/' if u == '//' else u) for u in listed}
def prio(u, a):
    if a: return '0.6', 'monthly'
    if u.startswith('/legal/'): return '0.3', 'yearly'
    return ('0.8', 'monthly') if u.count('/') <= 3 else ('0.7', 'monthly')
# refresh lastmod on listed pages when the page's own dateModified is newer
def _bump(m):
    loc, old = m.group(1), m.group(2)
    u = re.sub(r'^https?://[^/]+', '', loc) or '/'
    pg = pages.get(u)
    if pg and pg['date'] != TODAY and pg['date'] > old:
        return m.group(0).replace(old, pg['date'])
    return m.group(0)
sm0 = sm
sm = re.sub(r'<loc>([^<]+)</loc>\s*<lastmod>(\d{4}-\d{2}-\d{2})</lastmod>', _bump, sm)
add = ''
n = 0
for u, p in pages.items():
    if u in listed: continue
    pr, cf = prio(u, p['article'])
    add += f'  <url>\n    <loc>{BASE}{u}</loc>\n    <lastmod>{p["date"]}</lastmod>\n    <changefreq>{cf}</changefreq>\n    <priority>{pr}</priority>\n  </url>\n'
    n += 1
if n or sm != sm0: open('sitemap.xml', 'w', encoding='utf-8').write(sm.replace('</urlset>', add + '</urlset>'))
print('sitemap: added', n)

# ---------- llms ----------
def line(u, label=None, with_desc=True):
    p = pages[u]; label = label or p['h1'] or p['title']
    return f'- [{label}]({BASE}{u})' + (f': {p["desc"]}' if with_desc and p['desc'] else '')

def under(prefix, exclude=()):
    return sorted(u for u in pages if u.startswith(prefix) and u not in exclude)

ins_articles = [u for u in pages if pages[u]['article'] and u.startswith('/insights/')]
dpr_articles = [u for u in pages if u.startswith('/what-we-do/digital-pr-communication/blog/') and u.count('/') == 6]
dpr_pages = [u for u in pages if u.startswith('/what-we-do/digital-pr-communication/') and u.count('/') == 5 and u not in dpr_articles]
dpr_root = '/what-we-do/digital-pr-communication/'
cases = [u for u in pages if u.startswith('/case-studies/') and u != '/case-studies/']

def block(name, title, urls, level='##'):
    body = '\n'.join(line(u) for u in urls)
    return f'<!-- BEGIN {name} -->\n{level} {title}\n\n{body}\n<!-- END {name} -->\n'

def put(text, name, new):
    pat = re.compile(r'<!-- BEGIN %s -->.*?<!-- END %s -->\n' % (name, name), re.S)
    return pat.sub(lambda m: new, text) if pat.search(text) else text.rstrip('\n') + '\n\n' + new

def fix_links(t):
    return t.replace(BASE + '/what-we-do/processes/', BASE + '/who-we-are/processes/')

for fn in ('llms.txt', 'llms-full.txt'):
    t = fix_links(read(fn))
    t = put(t, 'DPR', block('DPR', 'Digital PR & Communication', [dpr_root] + sorted(u for u in dpr_pages if u != dpr_root) + ['/what-we-do/digital-pr-communication/blog/']))
    t = put(t, 'CASES', block('CASES', 'Case Studies', sorted(cases)))
    t = put(t, 'ART-INS', block('ART-INS', 'Articles: Technology and Engineering', sorted(ins_articles)))
    t = put(t, 'ART-DPR', block('ART-DPR', 'Articles: Digital PR, Reputation and AI Search', sorted(dpr_articles)))
    # pages not yet listed anywhere in the file (generated blocks count as listed; the MORE block is rebuilt)
    base_t = re.sub(r'<!-- BEGIN MORE -->.*?<!-- END MORE -->\n', '', t, flags=re.S)
    have = set(re.findall(r'\]\(https://greaterheight\.tech([^)\s]*)\)', base_t))
    curated = ('/industries/oil-gas/', '/industries/public-sector/', '/industries/telecoms/', '/products/matrimonyroll/',
               '/what-we-do/enterprise/blockchain/', '/what-we-do/marketing/cro/', '/what-we-do/marketing/display/', '/what-we-do/marketing/lead-gen/',
               '/what-we-do/marketing/online-reputation/', '/what-we-do/marketing/pr/', '/what-we-do/marketing/ppc/', '/why-nigeria/', '/culture/', '/partners/',
               '/who-we-are/processes/', '/who-we-are/processes/methodology/', '/who-we-are/processes/delivery-models/', '/who-we-are/processes/pricing-models/',
               '/legal/cookies/', '/legal/gdpr/', '/who-we-are/our-culture/', '/who-we-are/our-infrastructure/')
    if fn == 'llms-full.txt':   # the full index lists every real page
        want = [u for u in pages if u != '/']
    else:                       # the short index lists a curated set
        want = [u for u in curated if u in pages]
    extras = sorted(u for u in want if u not in have)
    if extras: t = put(t, 'MORE', block('MORE', 'More Pages', extras))
    open(fn, 'w', encoding='utf-8').write(t)
    allurls = set(re.findall(r'\]\(https://greaterheight\.tech([^)\s]*)\)', t))
    missing = [u for u in pages if u not in ('/',) and u not in allurls and u not in ('/offline.html', '/404.html')]
    print(fn, 'links:', len(allurls), '| real pages still unlisted:', len(missing), missing[:6])
