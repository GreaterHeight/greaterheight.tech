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

# search snippets: titles up to 60 chars, descriptions 120-160 (blocking only when they would be cut off or are absent)
for p, kind in info.items():
    if kind not in ('real', 'article') or p in ('404.html', 'offline.html'):
        continue
    s = read(p)
    t = re.search(r'<title>(.*?)</title>', s, re.S)
    d = re.search(r'<meta\s+name="description"\s+content="(.*?)"', s, re.S)
    tt = html.unescape(t.group(1).strip()) if t else ''
    dd = html.unescape(d.group(1).strip()) if d else ''
    if not tt:
        errors.append(f'{p}: missing <title>')
    elif len(tt) > 60:
        errors.append(f'{p}: title is {len(tt)} chars (max 60): {tt}')
    if not dd:
        errors.append(f'{p}: missing meta description')
    elif len(dd) > 160:
        errors.append(f'{p}: meta description is {len(dd)} chars (max 160)')
    elif len(dd) < 120:
        warns.append(f'{p}: meta description is only {len(dd)} chars (aim for 120-160)')
    for key, want in (('og:title', tt), ('twitter:title', tt)):
        m = re.search(r'<meta\s+(?:property|name)="%s"\s+content="(.*?)"' % re.escape(key), s, re.S)
        if m and html.unescape(m.group(1).strip()) != want:
            warns.append(f'{p}: {key} differs from the page title')

# image alt text: every <img> needs an alt attribute (empty is allowed for decorative images); long alts are cut off by screen readers
for p, kind in info.items():
    if kind not in ('real', 'article'):
        continue
    for m in re.finditer(r'<img\b[^>]*>', read(p)):
        tag = m.group(0)
        a = re.search(r'\balt="(.*?)"', tag, re.S)
        src = (re.search(r'\bsrc="(.*?)"', tag) or [None, '?'])[1]
        if a is None:
            errors.append(f'{p}: <img> without alt attribute: {src}')
        elif len(html.unescape(a.group(1)).strip()) > 125:
            errors.append(f'{p}: alt text over 125 chars ({len(a.group(1))}): {src}')

# llms files: every link must resolve to a real page (not missing, not a redirect stub)
for fn in ('llms.txt', 'llms-full.txt'):
    if os.path.isfile(fn):
        for u in sorted(set(re.findall(r'\]\(https://greaterheight\.tech([^)\s]*)\)', read(fn)))):
            target = 'index.html' if u in ('', '/') else u.strip('/') + '/index.html'
            if not (os.path.isfile(target) or os.path.isfile(u.strip('/'))):
                errors.append(f'{fn} links to a page that does not exist: {u}')
            elif os.path.isfile(target) and 'http-equiv="refresh"' in read(target):
                errors.append(f'{fn} links to a redirect stub: {u}')

# structured data: every JSON-LD block must parse, hold only data, and describe the page honestly
import json as _json, html as _html, subprocess as _sp, sys as _sys
_LD = re.compile(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', re.S)
for p, kind in info.items():
    if kind not in ('real', 'article'):
        continue
    blocks, types = [], set()
    for m in _LD.finditer(read(p)):
        try:
            j = _json.loads(m.group(1))
        except Exception as e:
            errors.append(f'{p}: JSON-LD does not parse ({e})')
            continue
        blocks.append(j)
        for it in (j.get('@graph') if isinstance(j, dict) and '@graph' in j else [j]):
            if isinstance(it, dict):
                t = it.get('@type'); types.update(t if isinstance(t, list) else [t])
        if re.search(r'&(#\d+|[a-z]+);', m.group(1), re.I):
            errors.append(f'{p}: JSON-LD text contains an HTML entity (write the plain character)')
        if re.search(r'\bdocument\.|function\s*\(|=>\s*\{|addEventListener', m.group(1)):
            errors.append(f'{p}: JavaScript inside a JSON-LD block')
    if p not in ('index.html', 'fr/index.html', '404.html', 'offline.html') and 'BreadcrumbList' not in types:
        errors.append(f'{p}: no BreadcrumbList')
    if '#org"' in read(p):
        errors.append(f'{p}: old Organization @id #org (use #organization)')
for _tool in ('sync_faq_schema.py', 'sync_breadcrumbs.py', 'sync_entity_schema.py', 'build_search_index.py', 'sync_search.py'):
    _r = _sp.run([_sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), _tool), '--check'], capture_output=True, text=True)
    if _r.returncode:
        errors.append(f'structured data out of step: run tools/{_tool} ({_r.stdout.strip().splitlines()[0] if _r.stdout.strip() else "see --check output"})')

# inline search index: every entry must point at a real page (a stale entry sends searchers to a 404)
for p, kind in info.items():
    if kind not in ('real', 'article'):
        continue
    m = re.search(r'var SEARCH_INDEX\s*=\s*\[(.*?)\n\s*\];', read(p), re.S)
    if not m:
        continue
    for u in sorted(set(re.findall(r"(?:path|url):\s*'([^']+)'", m.group(1)))):
        q = u.split('#')[0].split('?')[0].strip('/')
        target = 'index.html' if q == '' else q + '/index.html'
        if not os.path.isfile(target):
            errors.append(f'{p}: search index entry points at a missing page: {u}')
        elif 'http-equiv="refresh"' in read(target):
            errors.append(f'{p}: search index entry points at a redirect stub: {u}')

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

# social cards: every real page and article needs a full tag set pointing at an image file that exists
NEED = ['og:type', 'og:url', 'og:title', 'og:description', 'og:image', 'twitter:card', 'twitter:image']
for p, kind in info.items():
    if kind not in ('real', 'article') or p in ('404.html', 'offline.html'):
        continue
    s = read(p)
    tags = {}
    for m in re.finditer(r'<meta\s+(?:property|name)="((?:og|twitter):[^"]+)"\s+content="([^"]*)"', s):
        tags.setdefault(m.group(1), m.group(2))
    miss = [k for k in NEED if not tags.get(k)]
    if miss:
        errors.append(f'{p}: missing social tags {", ".join(miss)}')
    for k in ('og:image', 'twitter:image'):
        v = tags.get(k)
        if v:
            loc = re.sub(r'^https://greaterheight\.tech', '', v)
            if not v.startswith('https://greaterheight.tech/'):
                errors.append(f'{p}: {k} is not an absolute greaterheight.tech URL: {v}')
            elif not os.path.isfile(loc.lstrip('/')):
                errors.append(f'{p}: {k} file does not exist: {loc}')
            elif os.path.getsize(loc.lstrip('/')) > 1_500_000:
                warns.append(f'{p}: {k} is over 1.5 MB ({loc})')
    c = re.search(r'<link\s+rel="canonical"\s+href="([^"]*)"', s)
    if c and tags.get('og:url') and tags['og:url'] != c.group(1):
        errors.append(f'{p}: og:url {tags["og:url"]} differs from canonical {c.group(1)}')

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
