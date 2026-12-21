#!/usr/bin/env python3
"""Build the French key pages under /fr/ from the English pages and a translation dictionary.

The English page is the source of truth. French pages are generated, so never edit them by hand:
change the English page or _notes/fr/strings.json, then run this tool.

  python3 tools/build_french_pages.py --extract   # list text not yet translated (writes _notes/fr/pending.json)
  python3 tools/build_french_pages.py             # build /fr pages and link them with hreflang
  python3 tools/build_french_pages.py --check     # report untranslated text without writing

Also adds <link rel="alternate" hreflang> pairs to the English pages (inside marked blocks, safe to re-run).
Translations are drafts: have a native French speaker review them before relying on them.
"""
import html, json, os, re, sys
from urllib.parse import urljoin, urlparse, quote, unquote

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SITE = 'https://greaterheight.tech'
DICT = os.path.join(ROOT, '_notes', 'fr', 'strings.json')
PENDING = os.path.join(ROOT, '_notes', 'fr', 'pending.json')

# English page (file) -> its URL path. French copy lives at /fr + path.
PAGES = {
    'index.html': '/',
    'about/index.html': '/about/',
    'contact/index.html': '/contact/',
    'what-we-do/index.html': '/what-we-do/',
    'services/index.html': '/services/',
    'who-we-are/index.html': '/who-we-are/',
}
FR_URL = {p: ('/fr' + p if p != '/' else '/fr/') for p in PAGES.values()}

NOTICE = ('<div class="gh-lang-notice" lang="fr">Cette page est disponible en français. '
          'Les pages détaillées du site sont, pour l’instant, en anglais. '
          '<a href="{en}" hreflang="en-GB" lang="en">Read this page in English</a></div>\n')

ATTR_RE = re.compile(r'\b(placeholder|aria-label|title|alt)="([^"]*)"')
META_RE = re.compile(r'(<meta\b[^>]*?\b(?:name|property)="(?:description|og:title|og:description|twitter:title|twitter:description|og:image:alt|twitter:image:alt)"[^>]*?\bcontent=")([^"]*)(")')
META_RE2 = re.compile(r'(<meta\b[^>]*?\bcontent=")([^"]*)("[^>]*?\b(?:name|property)="(?:description|og:title|og:description|twitter:title|twitter:description|og:image:alt|twitter:image:alt)")')
HEAD_BLOCK = re.compile(r'<!-- gh-hreflang -->.*?<!-- /gh-hreflang -->\n?', re.S)


def norm(t):
    return re.sub(r'\s+', ' ', html.unescape(t)).strip()


def load():
    return json.load(open(DICT, encoding='utf-8')) if os.path.exists(DICT) else {}


def esc_text(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def esc_attr(s):
    return esc_text(s).replace('"', '&quot;')


def protect(h):
    """Replace script/style/noscript/comment bodies with placeholders so text passes skip them."""
    store = []

    def keep(m):
        store.append(m.group(0))
        return f'\x00{len(store) - 1}\x00'
    h = re.sub(r'<!--.*?-->|<(script|style)\b.*?</\1>', keep, h, flags=re.S)
    return h, store


def restore(h, store):
    return re.sub(r'\x00(\d+)\x00', lambda m: store[int(m.group(1))], h)


def absolutise(h, page_dir):
    """Make relative URLs root-relative so the page works from /fr/."""
    def fix(u):
        if not u or u.startswith(('/', '#', 'http:', 'https:', 'mailto:', 'tel:', 'data:', 'javascript:', '//')):
            return u
        return urljoin(page_dir, u)
    h = re.sub(r'\b(href|src|poster|action)="([^"]*)"', lambda m: f'{m.group(1)}="{fix(m.group(2))}"', h)
    h = re.sub(r"url\((['\"]?)([^)'\"]+)\1\)", lambda m: f'url({m.group(1)}{fix(m.group(2))}{m.group(1)})', h)
    return h


def map_links(h):
    def one(m):
        u = m.group(2)
        p = urlparse(u)
        if p.scheme in ('http', 'https') and p.netloc not in ('greaterheight.tech', 'www.greaterheight.tech'):
            return m.group(0)
        path = p.path if p.scheme or p.netloc else u.split('#')[0].split('?')[0]
        if not path:
            return m.group(0)
        key = path if path.endswith('/') else path + '/'
        if key in FR_URL:
            new = FR_URL[key] + (('?' + p.query) if p.query else '') + (('#' + p.fragment) if p.fragment else '')
            return f'{m.group(1)}"{new}"'
        return m.group(0)
    return re.sub(r'(\bhref=)"([^"]*)"', one, h)


def translate(src_html, d, miss, src_path):
    h, store = protect(src_html)

    def text(m):
        raw = m.group(0)
        n = norm(raw)
        if not n or not re.search(r'[A-Za-z]{2}', n):
            return raw
        fr = d.get(n)
        if fr is None:
            miss.setdefault(n, set()).add(src_path)
            return raw
        lead = raw[:len(raw) - len(raw.lstrip())]
        trail = raw[len(raw.rstrip()):]
        return lead + esc_text(fr) + trail
    parts = re.split(r'(<[^>]+>)', h)
    parts = [p if p.startswith('<') else re.sub(r'^[^<]+$', text, p, flags=re.S) for p in parts]
    h = ''.join(parts)

    def attr(m):
        v = norm(m.group(2))
        if not v or not re.search(r'[A-Za-z]{2}', v) or v.startswith(('/', 'http')):
            return m.group(0)
        fr = d.get(v)
        if fr is None:
            miss.setdefault(v, set()).add(src_path)
            return m.group(0)
        return f'{m.group(1)}="{esc_attr(fr)}"'
    parts = re.split(r'(<[^>]+>)', h)
    parts = [ATTR_RE.sub(attr, p) if p.startswith('<') else p for p in parts]
    h = ''.join(parts)

    def meta1(m):
        v = norm(m.group(2))
        fr = d.get(v)
        if fr is None:
            if v and not v.startswith(('/', 'http')):
                miss.setdefault(v, set()).add(src_path)
            return m.group(0)
        return m.group(1) + esc_attr(fr) + m.group(3)
    h = META_RE.sub(meta1, h)
    h = META_RE2.sub(meta1, h)
    return restore(h, store)


def jsonld(h, en_url, fr_url, d, miss=None, src_path=''):
    def fix(m):
        try:
            obj = json.loads(m.group(2))
        except Exception:
            return m.group(0)
        def walk(x, key=''):
            if isinstance(x, dict):
                out = {}
                for k, v in x.items():
                    if k in ('url', '@id', 'item', 'mainEntityOfPage') and isinstance(v, str):
                        out[k] = v.replace(SITE + en_url, SITE + fr_url) if v.rstrip('/') + '/' == SITE + en_url or v.startswith(SITE + en_url + '#') else _linkmap(v)
                    else:
                        out[k] = walk(v, k)
                if out.get('@type') == 'WebPage' or (isinstance(out.get('@type'), list) and 'WebPage' in out['@type']):
                    out['inLanguage'] = 'fr'
                return out
            if isinstance(x, list):
                return [walk(i, key) for i in x]
            if isinstance(x, str):
                n = norm(x)
                if n in d:
                    return d[n]
                if miss is not None and key in ('name', 'description', 'headline', 'text', 'alternateName', 'slogan') and len(n.split()) >= 3 and not n.startswith(('http', '/')):
                    miss.setdefault(n, set()).add(src_path + ' (structured data)')
                return x
            return x
        # same layout and plain spaces as tools/sync_faq_schema.py, so the two tools never undo each other
        out = json.dumps(walk(obj), ensure_ascii=False, indent=2).replace('\u00a0', ' ').replace('\u202f', ' ')
        return m.group(1) + '\n' + out + '\n</script>'
    return re.sub(r'(<script type="application/ld\+json"[^>]*>)(.*?)</script>', fix, h, flags=re.S)


def _linkmap(u):
    if u.startswith(SITE):
        p = u[len(SITE):] or '/'
        key = p.split('#')[0] if p.split('#')[0].endswith('/') else p.split('#')[0] + '/'
        if key in FR_URL:
            return SITE + FR_URL[key]
    return u


def head_alternates(en_url, fr_url):
    return ('<!-- gh-hreflang -->\n'
            f'<link rel="alternate" hreflang="en-GB" href="{SITE}{en_url}">\n'
            f'<link rel="alternate" hreflang="fr" href="{SITE}{fr_url}">\n'
            f'<link rel="alternate" hreflang="x-default" href="{SITE}{en_url}">\n'
            '<!-- /gh-hreflang -->\n')


def add_alternates(h, en_url, fr_url):
    h = HEAD_BLOCK.sub('', h)
    return h.replace('</head>', head_alternates(en_url, fr_url) + '</head>', 1)


def update_sitemap():
    path = os.path.join(ROOT, 'sitemap.xml')
    sm = open(path, encoding='utf-8').read()
    if 'xmlns:xhtml' not in sm:
        sm = sm.replace('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml"', 1)
    sm = re.sub(r'\s*<xhtml:link[^>]*/>', '', sm)
    # drop earlier French entries, then re-add
    sm = re.sub(r'\s*<url>\s*<loc>' + re.escape(SITE) + r'/fr/[^<]*</loc>.*?</url>', '', sm, flags=re.S)
    add = ''
    for en_url in PAGES.values():
        fr_url = FR_URL[en_url]
        alts = (f'\n    <xhtml:link rel="alternate" hreflang="en-GB" href="{SITE}{en_url}"/>'
                f'\n    <xhtml:link rel="alternate" hreflang="fr" href="{SITE}{fr_url}"/>'
                f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{en_url}"/>')
        m = re.search(r'(<url>\s*<loc>' + re.escape(SITE + en_url) + r'</loc>.*?)(\s*</url>)', sm, re.S)
        if not m:
            continue
        sm = sm.replace(m.group(0), m.group(1) + alts + m.group(2), 1)
        lm = re.search(r'<lastmod>([^<]+)</lastmod>', m.group(1))
        add += (f'  <url>\n    <loc>{SITE}{fr_url}</loc>\n    <lastmod>{lm.group(1) if lm else ""}</lastmod>\n'
                f'    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>{alts}\n  </url>\n')
    sm = sm.replace('</urlset>', add + '</urlset>')
    open(path, 'w', encoding='utf-8').write(sm)


def build(check=False):
    d = load()
    miss = {}
    wrote = 0
    for src, en_url in PAGES.items():
        sp = os.path.join(ROOT, src)
        en_html = open(sp, encoding='utf-8').read()
        en_html = HEAD_BLOCK.sub('', en_html)
        fr_url = FR_URL[en_url]
        page_dir = en_url if en_url.endswith('/') else en_url + '/'
        h = absolutise(en_html, page_dir)
        h = translate(h, d, miss, src)
        h = h.replace('<html lang="en-GB"', '<html lang="fr"', 1)
        h = re.sub(r'(<link rel="canonical" href=")[^"]*(")', lambda m: m.group(1) + SITE + fr_url + m.group(2), h, count=1)
        h = re.sub(r'(<meta property="og:url" content=")[^"]*(")', lambda m: m.group(1) + SITE + fr_url + m.group(2), h)
        h = re.sub(r'(<meta name="twitter:url" content=")[^"]*(")', lambda m: m.group(1) + SITE + fr_url + m.group(2), h)
        h = h.replace('content="en_GB"', 'content="fr_FR"')
        h = map_links(h)
        h = jsonld(h, en_url, fr_url, d, miss, src)
        h = add_alternates(h, en_url, fr_url)
        # script strings that are shown to visitors
        for en, fr in (("'See All Challenges'", "'Voir tous les défis'"), ("'Show Less'", "'Voir moins'")):
            h = h.replace(en, fr)
        # language notice before <main>
        notice = NOTICE.format(en=en_url)
        h = re.sub(r'(<main\b)', lambda m: notice + m.group(1), h, count=1)
        out = os.path.join(ROOT, fr_url.lstrip('/'), 'index.html')
        if not check:
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, 'w', encoding='utf-8').write(h)
            wrote += 1
            # English page gets the reciprocal alternates
            open(sp, 'w', encoding='utf-8').write(add_alternates(en_html, en_url, fr_url))
    if not check:
        update_sitemap()
    if miss:
        os.makedirs(os.path.dirname(PENDING), exist_ok=True)
        pend = {k: sorted(v) for k, v in miss.items()}
        json.dump(pend, open(PENDING, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print(f'pages written: {wrote} | untranslated strings: {len(miss)}')
    return miss


if __name__ == '__main__':
    if '--extract' in sys.argv:
        build(check=True)
    elif '--check' in sys.argv:
        m = build(check=True)
        sys.exit(1 if m else 0)
    else:
        build()
        # keep the FAQ structured data in the exact form tools/sync_faq_schema.py writes, so the two never fight
        import subprocess
        subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'sync_faq_schema.py')], check=False, stdout=subprocess.DEVNULL)
