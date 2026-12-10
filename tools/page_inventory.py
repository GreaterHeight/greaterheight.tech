#!/usr/bin/env python3
"""Classify every HTML page on the site and flag structural problems.

Run from the repo root:  python3 tools/page_inventory.py [--list]

Types
  article  a blog post (insights/blog/<slug>/ or digital-pr-communication/blog/<slug>/)
  stub     a redirect page (meta refresh). Never gets images, FAQs or SEO copy.
  real     every other page.

Blocking (exit code 1):
  - a real page or article links to a stub (link the destination instead)
  - a stub's destination does not exist, is itself a stub, or the canonical differs
Warnings:
  - two real pages share a title (likely a legacy duplicate)
  - a real page is missing from sitemap.xml
"""
import glob, os, re, sys, html, collections

SKIP = ('assets/', 'tools/', 'node_modules/', '_site/')
ART = re.compile(r'(insights/blog|what-we-do/digital-pr-communication/blog)/[^/]+/index\.html$')


def read(p):
    return open(p, encoding='utf-8', errors='ignore').read()


def url_of(p):
    return '/' + p[:-10] if p.endswith('/index.html') else '/' + p


pages = sorted(p for p in glob.glob('**/*.html', recursive=True) if not p.startswith(SKIP))
info, stubs = {}, {}
for p in pages:
    s = read(p)
    if re.search(r'http-equiv=["\']refresh["\']', s, re.I):
        m = re.search(r'url=(?:https?://greaterheight\.tech)?([^"\'>\s]+)', s, re.I)
        c = re.search(r'rel="canonical" href="https?://greaterheight\.tech([^"]*)"', s)
        stubs[url_of(p)] = (m.group(1) if m else None, c.group(1) if c else None)
        info[p] = 'stub'
    elif ART.search(p):
        info[p] = 'article'
    else:
        info[p] = 'real'

errors, warns = [], []
norm = lambda u: (u or '').rstrip('/')
for u, (target, canon) in stubs.items():
    if not target or not os.path.isfile(target.strip('/') + '/index.html'):
        errors.append(f'stub {u} points to a missing page: {target}')
    elif norm(target) in {norm(x) for x in stubs}:
        errors.append(f'stub {u} points to another stub (redirect chain): {target}')
    if norm(canon) != norm(target):
        errors.append(f'stub {u}: canonical {canon} differs from its target {target}')

stub_set = {norm(u) for u in stubs}
stub_target = {norm(u): t for u, (t, _) in stubs.items()}
for p, kind in info.items():
    if kind == 'stub':
        continue
    s = read(p)
    for m in re.finditer(r'''["'](/[^"'#?\s]*)["'#?]''', s):
        if norm(m.group(1)) in stub_set and norm(m.group(1)):
            errors.append(f'{p} links to redirect {m.group(1)} (use {stub_target[norm(m.group(1))]})')
            break

titles = collections.defaultdict(list)
for p, kind in info.items():
    if kind != 'real':
        continue
    t = re.search(r'<title>(.*?)</title>', read(p), re.S)
    if t:
        titles[html.unescape(t.group(1).strip())].append(url_of(p))
for t, us in titles.items():
    if len(us) > 1:
        warns.append(f'duplicate title "{t}": {", ".join(us)}')

if os.path.isfile('sitemap.xml'):
    sm = read('sitemap.xml')
    listed = {norm(re.sub(r'^https?://[^/]+', '', u)) for u in re.findall(r'<loc>([^<]+)</loc>', sm)}
    for u in sorted(stub_set & listed):
        errors.append(f'sitemap.xml lists the redirect {u}/ (list its destination instead)')
    for p, kind in info.items():
        if kind in ('real', 'article') and norm(url_of(p)) not in listed and p != 'index.html' and p != '404.html':
            warns.append(f'not in sitemap.xml: {url_of(p)}')

# real pages nothing links to (home and the 404 page excepted)
linked = set()
for p, kind in info.items():
    if kind == 'stub':
        continue
    for m in re.finditer(r'''href=["'](/[^"'#?\s]*)["'#?]''', read(p)):
        if norm(m.group(1)) != norm(url_of(p)):
            linked.add(norm(m.group(1)))
for p, kind in info.items():
    if kind == 'real' and p not in ('index.html', '404.html', 'offline.html') and norm(url_of(p)) not in linked:
        warns.append(f'orphan page, no internal links: {url_of(p)}')

count = collections.Counter(info.values())
print(f"{len(pages)} HTML files: {count['real']} real, {count['article']} articles, {count['stub']} redirect stubs")
if '--list' in sys.argv:
    for p, kind in info.items():
        print(f'  {kind:8} {url_of(p)}')
if warns:
    print(f'\n{len(warns)} warnings (non-blocking):')
    for w in warns:
        print('  -', w)
if errors:
    print(f'\n{len(errors)} ERRORS:')
    for e in errors:
        print('  -', e)
sys.exit(1 if errors else 0)
