#!/usr/bin/env python3
"""Add a BreadcrumbList (JSON-LD) to every real page that lacks one, from the URL hierarchy.

Ancestor names reuse the names already used in existing breadcrumbs on the site, else the page's own title.
An ancestor folder with no real page of its own is skipped. The home page gets none. Idempotent.
Run: python3 tools/sync_breadcrumbs.py [--check]
"""
import glob, html, json, os, re, sys
CHECK = '--check' in sys.argv
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
BASE = 'https://greaterheight.tech'
LD = re.compile(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', re.S)

def real(p):
    if not os.path.isfile(p): return False
    return 'http-equiv="refresh"' not in open(p, encoding='utf-8', errors='ignore').read(4000)

def title_of(p):
    s = open(p, encoding='utf-8', errors='ignore').read()
    m = re.search(r'<title>(.*?)</title>', s, re.S)
    t = html.unescape(m.group(1)).strip() if m else ''
    return re.split(r'\s+\|\s+', t)[0].strip()

pages = [f for f in sorted(glob.glob('**/index.html', recursive=True)) if not f.startswith(('node_modules', '_', 'fr/')) and real(f)]
# short names for top-level sections whose page titles are long
known = {BASE + '/about/': 'About', BASE + '/contact/': 'Contact', BASE + '/how-we-do-it/': 'How We Do It',
         BASE + '/products/': 'Products', BASE + '/services/': 'Services', BASE + '/why-nigeria/': 'Why Nigeria',
         BASE + '/insights/': 'Insights', BASE + '/case-studies/': 'Case Studies'}
has = set()
for f in pages:
    s = open(f, encoding='utf-8', errors='ignore').read()
    for m in LD.finditer(s):
        try: j = json.loads(m.group(1))
        except Exception: continue
        for it in (j.get('@graph') if isinstance(j, dict) and '@graph' in j else [j]):
            if isinstance(it, dict) and it.get('@type') == 'BreadcrumbList':
                has.add(f)
                for e in it['itemListElement']:
                    known.setdefault(e['item'], html.unescape(e['name']))
todo = [f for f in pages if f not in has]
done = 0
for f in todo:
    folder = f[:-len('index.html')].strip('/')
    if folder == '': continue          # home page
    parts = folder.split('/')
    items = [('Home', BASE + '/')]
    for i in range(1, len(parts) + 1):
        sub = '/'.join(parts[:i]); url = f'{BASE}/{sub}/'
        pth = f'{sub}/index.html'
        if i < len(parts) and not real(pth): continue
        items.append((known.get(url) or title_of(pth), url))
    block = {"@context": "https://schema.org", "@type": "BreadcrumbList",
             "itemListElement": [{"@type": "ListItem", "position": n, "name": nm, "item": u} for n, (nm, u) in enumerate(items, 1)]}
    if not CHECK:
        s = open(f, encoding='utf-8').read()
        i = s.rfind('</head>')
        s = s[:i] + '<script type="application/ld+json">\n' + json.dumps(block, ensure_ascii=False, indent=2) + '\n</script>\n' + s[i:]
        open(f, 'w', encoding='utf-8').write(s)
    done += 1
    print(('would add' if CHECK else 'added'), f, '->', ' > '.join(n for n, _ in items))
print(done, 'pages', 'lack' if CHECK else 'updated')
sys.exit(1 if (CHECK and done) else 0)
