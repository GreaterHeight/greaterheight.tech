#!/usr/bin/env python3
"""Publish gate for non-article pages. Run from the repo root: python3 tools/validate_pages.py
Articles (insights/blog/<slug>/ and what-we-do/digital-pr-communication/blog/<slug>/) are checked by
tools/validate_articles.py and are skipped here. Redirect stubs, offline.html and 404.html are skipped.

Reads the approved page map (_notes/keyword-map.csv) for which pages need a direct-answer box and a FAQ.

BLOCKING (exit code 1): title, meta description, canonical, one H1, og:title/description/image/url,
og:type=website, twitter:card + twitter:image, og:image file exists on disk, FAQ section + FAQPage
JSON-LD where the map says FAQ is "Has" or "Add" (legal and utility pages are exempt from the FAQ check).
WARNING (never blocks): title over 60 characters, description outside 150-160, no direct-answer box where
the map asks for one, FAQ JSON-LD that differs from the visible FAQ, images with no alt attribute,
HTML inside a meta description or JSON-LD text, no WebPage JSON-LD.

Options: --summary prints counts only; --warnings also lists warnings.
"""
import csv, glob, html, json, os, re, sys

SITE = 'https://greaterheight.tech'
ARTICLE = re.compile(r'^(insights/blog|what-we-do/digital-pr-communication/blog)/[^/]+/index\.html$')
SKIP = {'offline.html', '404.html'}
SHOW_WARN = '--warnings' in sys.argv
SUMMARY = '--summary' in sys.argv

MAP = {}
if os.path.exists('_notes/keyword-map.csv'):
    for r in csv.DictReader(open('_notes/keyword-map.csv', encoding='utf-8')):
        MAP[r['URL']] = r


def meta(h, attr, name):
    m = (re.search(r'<meta[^>]*\b%s="%s"[^>]*\bcontent="([^"]*)"' % (attr, re.escape(name)), h) or
         re.search(r'<meta[^>]*\bcontent="([^"]*)"[^>]*\b%s="%s"' % (attr, re.escape(name)), h))
    return html.unescape(m.group(1)) if m else None


def plain(x):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x or ''))).strip()


def jsonld(h):
    out = []
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
        try:
            out.append(json.loads(m.group(1)))
        except Exception:
            out.append(None)
    return out


def walk(o):
    if isinstance(o, dict):
        yield o
        for v in o.values():
            yield from walk(v)
    elif isinstance(o, list):
        for v in o:
            yield from walk(v)


def types(o):
    t = o.get('@type')
    return t if isinstance(t, list) else [t]


pages = []
for f in sorted(glob.glob('**/*.html', recursive=True)):
    if f.startswith(('_', 'tools/', 'node_modules/', 'assets/')) or os.path.basename(f) in SKIP and '/' not in f:
        continue
    if ARTICLE.match(f):
        continue
    h = open(f, encoding='utf-8').read()
    if len(h) < 2500 and 'http-equiv="refresh"' in h.lower():
        continue
    pages.append((f, h))

errors, warnings = {}, {}
for f, h in pages:
    url = '/' + f.replace('index.html', '')
    row = MAP.get(url, {})
    e, w = [], []
    t = re.search(r'<title>(.*?)</title>', h, re.S)
    tt = html.unescape(t.group(1).strip()) if t else ''
    if not tt: e.append('title missing')
    elif len(tt) > 60: w.append(f'title is {len(tt)} chars (max 60)')
    desc = meta(h, 'name', 'description')
    if not desc: e.append('meta description missing')
    else:
        if not 150 <= len(desc) <= 160: w.append(f'meta description is {len(desc)} chars (target 150-160)')
        if '<' in desc or 'href=' in desc: w.append('HTML inside meta description')
    if not re.search(r'<link rel="canonical" href="[^"]+"', h): e.append('canonical missing')
    if len(re.findall(r'<h1[\s>]', h)) != 1: e.append('page must have exactly one H1')
    for p in ('og:title', 'og:description', 'og:image', 'og:url'):
        if not meta(h, 'property', p): e.append(f'{p} missing')
    if meta(h, 'property', 'og:type') not in (None, 'website'): e.append('og:type must be website')
    if meta(h, 'name', 'twitter:card') != 'summary_large_image': e.append('twitter:card must be summary_large_image')
    if not meta(h, 'name', 'twitter:image'): e.append('twitter:image missing')
    oi = meta(h, 'property', 'og:image')
    if oi:
        path = oi.replace(SITE, '').lstrip('/')
        if not os.path.exists(path): e.append(f'og:image file not on disk: {oi}')

    faq_need = row.get('FAQ') in ('Has', 'Add')
    visible = re.findall(r'<div class="faq-q[^"]*"[^>]*>(.*?)</div>', h, re.S) or re.findall(r'<h[34][^>]*>(.*?)</h[34]>(?=\s*<(?:p|div)[^>]*>)', h[h.find('faq'):] if 'faq' in h.lower() else '', re.S)
    ld = jsonld(h)
    if any(x is None for x in ld): e.append('a JSON-LD block does not parse')
    nodes = [n for x in ld if x for n in walk(x)]
    faq_nodes = [n for n in nodes if 'FAQPage' in types(n)]
    if faq_need:
        if not re.search(r'class="[^"]*faq', h): e.append('FAQ section missing')
        if not faq_nodes: e.append('FAQPage JSON-LD missing')
    if faq_nodes:
        q = [plain(x.get('name', '')) for n in faq_nodes for x in n.get('mainEntity', [])]
        try:
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
            from sync_faq_schema import visible_faq
            vis = [plain(q) for q, _ in visible_faq(h)]
        except Exception:
            vis = [plain(x) for x in re.findall(r'class="faq-q[^"]*"[^>]*>(.*?)</(?:div|button|h\d)>', h, re.S)]
        if vis and sorted(q) != sorted(vis): w.append(f'FAQ JSON-LD ({len(q)}) differs from visible FAQ ({len(vis)})')
        if any('<' in x.get('acceptedAnswer', {}).get('text', '') for n in faq_nodes for x in n.get('mainEntity', [])):
            w.append('HTML inside FAQ JSON-LD text')
    if not any('WebPage' in types(n) or 'CollectionPage' in types(n) or 'AboutPage' in types(n) or 'ContactPage' in types(n) for n in nodes):
        w.append('no WebPage JSON-LD')
    if row.get('Direct-answer box') in ('Answer box', 'Result box') and 'answer-box' not in h:
        w.append(f'no direct-answer box ({row["Direct-answer box"]})')
    noalt = [i for i in re.findall(r'<img\b[^>]*>', h) if not re.search(r'\balt=', i)]
    if noalt: w.append(f'{len(noalt)} image(s) with no alt attribute')
    if url not in MAP: w.append('page not in _notes/keyword-map.csv')
    if e: errors[url] = e
    if w: warnings[url] = w

n = len(pages)
print(f'{n} pages checked ({len(MAP)} in the page map)')
bykind = {}
for d in (errors, warnings):
    for v in d.values():
        for m in v:
            k = re.sub(r'\d+', 'N', m.split(':')[0])
            bykind[(d is errors, k)] = bykind.get((d is errors, k), 0) + 1
print(f'\n{len(errors)} page(s) with BLOCKING errors:')
for (b, k), c in sorted(bykind.items(), key=lambda x: (not x[0][0], -x[1])):
    if b: print(f'  {c:4d}  {k}')
print(f'\n{len(warnings)} page(s) with warnings (non-blocking):')
for (b, k), c in sorted(bykind.items(), key=lambda x: -x[1]):
    if not b: print(f'  {c:4d}  {k}')
if not SUMMARY:
    for u, v in errors.items():
        print(f'\nERROR {u}')
        for m in v: print('   -', m)
    if SHOW_WARN:
        for u, v in warnings.items():
            print(f'\nWARN {u}')
            for m in v: print('   -', m)
sys.exit(1 if errors else 0)
