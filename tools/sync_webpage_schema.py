#!/usr/bin/env python3
"""Add a WebPage node to the JSON-LD graph of every non-article page that has no page-level node
(WebPage, CollectionPage, AboutPage or ContactPage).

Node: @id <url>#webpage, url, name (title without the site suffix), description (meta description, plain text),
inLanguage en-GB, isPartOf the WebSite, publisher = the Organization (#organization), breadcrumb = the page's
BreadcrumbList (given the @id <url>#breadcrumb). Every page-level node also gets an `image` (the page's own
og:image, the share card that exists on disk) and an `author` (the Organization: service and company pages are written
by GreaterHeight; named bylines stay on articles). Existing values are never overwritten.
Idempotent. Run: python3 tools/sync_webpage_schema.py [--check]
"""
import glob, html, json, os, re, sys
CHECK = '--check' in sys.argv
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE = 'https://greaterheight.tech'
ORG = SITE + '/#organization'
ARTICLE = re.compile(r'^(insights/blog|what-we-do/digital-pr-communication/blog)/[^/]+/index\.html$')
LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
PAGE_TYPES = {'WebPage', 'CollectionPage', 'AboutPage', 'ContactPage', 'ProfilePage'}

def tys(n):
    t = n.get('@type'); return set(t if isinstance(t, list) else [t])

def meta(h, name):
    m = (re.search(r'<meta[^>]*\bname="%s"[^>]*\bcontent="([^"]*)"' % name, h) or
         re.search(r'<meta[^>]*\bcontent="([^"]*)"[^>]*\bname="%s"' % name, h))
    return html.unescape(m.group(1)) if m else ''

ORG_NODE = {'@type': 'Organization', 'name': 'GreaterHeight Technologies', 'url': SITE}
def og_image(h):
    m = (re.search(r'<meta[^>]*\bproperty="og:image"[^>]*\bcontent="([^"]*)"', h) or
         re.search(r'<meta[^>]*\bcontent="([^"]*)"[^>]*\bproperty="og:image"', h))
    return html.unescape(m.group(1)) if m else ''
def fill(n, img):
    """Add missing image/author to a page-level node. Returns True if it changed."""
    ch = False
    if img and 'image' not in n: n['image'] = img; ch = True
    if 'author' not in n: n['author'] = dict(ORG_NODE); ch = True
    return ch

changed = []
for f in sorted(glob.glob('**/*.html', recursive=True)):
    if f.startswith(('_', 'tools/', 'node_modules/', 'assets/', 'fr/')) or f in ('offline.html', '404.html') or ARTICLE.match(f):
        continue
    h = open(f, encoding='utf-8').read()
    if len(h) < 2500 and 'http-equiv="refresh"' in h.lower(): continue
    blocks = list(LD.finditer(h))
    parsed = []
    for m in blocks:
        try: parsed.append(json.loads(m.group(2)))
        except Exception: parsed.append(None)
    nodes = [n for j in parsed if j for n in (j.get('@graph', [j]) if isinstance(j, dict) else [])]
    if any(tys(n) & PAGE_TYPES for n in nodes): continue
    url = SITE + '/' + f.replace('index.html', '')
    title = html.unescape(re.search(r'<title>(.*?)</title>', h, re.S).group(1)).strip()
    name = re.sub(r'\s*\|\s*GreaterHeight( Technologies)?\s*$', '', title)
    wp = {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': name,
          'description': meta(h, 'description'), 'inLanguage': 'en-GB',
          'isPartOf': {'@type': 'WebSite', '@id': SITE + '/#website', 'name': 'GreaterHeight Technologies', 'url': SITE + '/'},
          'publisher': {'@id': ORG}}
    fill(wp, og_image(h))
    # attach to the block that holds the BreadcrumbList (or the first block that parses)
    target = None
    for i, j in enumerate(parsed):
        if isinstance(j, dict) and ('BreadcrumbList' in tys(j) or any('BreadcrumbList' in tys(n) for n in j.get('@graph', []))):
            target = i; break
    if target is None:
        target = next((i for i, j in enumerate(parsed) if isinstance(j, dict) and '@graph' in j), None)
    if target is None:
        continue
    j = parsed[target]
    if '@graph' not in j:
        j = {'@context': j.pop('@context', 'https://schema.org'), '@graph': [j]}
    for n in j['@graph']:
        if 'BreadcrumbList' in tys(n):
            n.setdefault('@id', url + '#breadcrumb'); wp['breadcrumb'] = {'@id': n['@id']}; break
    j['@graph'].append(wp)
    m = blocks[target]
    new = h[:m.start()] + m.group(1) + '\n' + json.dumps(j, ensure_ascii=False, indent=2) + '\n' + m.group(3) + h[m.end():]
    changed.append(f)
    if not CHECK: open(f, 'w', encoding='utf-8').write(new)

# Second pass: page-level nodes that already existed (hand-written or added earlier) get the missing image/author.
for f in sorted(glob.glob('**/*.html', recursive=True)):
    if f.startswith(('_', 'tools/', 'node_modules/', 'assets/', 'fr/')) or f in ('offline.html', '404.html') or ARTICLE.match(f):
        continue
    h = open(f, encoding='utf-8').read()
    if len(h) < 2500 and 'http-equiv="refresh"' in h.lower(): continue
    img = og_image(h); out = h; shift = 0; touched = False
    for m in list(LD.finditer(h)):
        try: j = json.loads(m.group(2))
        except Exception: continue
        if not isinstance(j, dict): continue
        nodes = j.get('@graph', [j])
        ch = False
        for n in nodes:
            if isinstance(n, dict) and tys(n) & PAGE_TYPES and fill(n, img): ch = True
        if ch:
            blk = m.group(1) + '\n' + json.dumps(j, ensure_ascii=False, indent=2) + '\n' + m.group(3)
            out = out[:m.start() + shift] + blk + out[m.end() + shift:]
            shift += len(blk) - (m.end() - m.start()); touched = True
    if touched:
        if f not in changed: changed.append(f)
        if not CHECK: open(f, 'w', encoding='utf-8').write(out)
print(('would change' if CHECK else 'changed'), len(changed), 'files')
sys.exit(1 if (CHECK and changed) else 0)
