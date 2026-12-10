#!/usr/bin/env python3
"""Upgrade an older-template Digital PR article to the standard article template.

Usage: upgrade.py <slug>   (config in cfg_<name>.py next to this file)
The shell (head, header, footer, CSS, scripts) comes from the reference article
geo-ai-search-recommendations; the body is the old body, edited by index ops.
"""
import re, sys, html, importlib, os, json
from bs4 import BeautifulSoup

ROOT = '/home/claude/greaterheight.tech'
BLOG = ROOT + '/what-we-do/digital-pr-communication/blog'
REF = 'geo-ai-search-recommendations'
TODAY = '2026-12-10'
MONTHS = ['January','February','March','April','May','June','July','August','September','October','November','December']

def rd(slug):
    o = f'{ROOT}/_notes/upgrade_pr/orig/{slug}.orig'
    if os.path.exists(o):
        return open(o, encoding='utf-8').read()
    return open(f'{BLOG}/{slug}/index.html', encoding='utf-8').read()

def esc(s):
    return html.escape(s, quote=True).replace('&#x27;', '&#39;')

def esc_text(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def slugify(t):
    t = re.sub(r'<[^>]+>', '', t)
    t = re.sub(r'^Step \d+:\s*', '', t)
    t = t.lower().replace('&amp;', 'and').replace('&', 'and')
    t = re.sub(r'[^a-z0-9]+', '-', t).strip('-')
    return t[:60].strip('-')

# ---------- artefact + currency fixes ----------
AFTER_COMMA = re.compile(r'(for example|such as|including|typically|usually|which|and |or |but |often|rather|not |a |an |the |in |it |so |then )', re.I)

def fix_artefacts(s, report):
    """Replace ' ,  ' (left by an earlier dash replacement) sentence by sentence."""
    def fix_sentence(m):
        t = m.group(0)
        if ' ,  ' not in t:
            return t
        n = t.count(' ,  ')
        if n >= 2:
            out = t.replace(' ,  ', ', ')
        else:
            before, after = t.split(' ,  ')
            plain = re.sub(r'<[^>]+>', '', before)
            is_heading = False
            if re.match(r'(for example|such as|including|typically|usually|which|and |or |but |often|rather)', after, re.I):
                out = before + ', ' + after
            else:
                out = before + ': ' + after
        report.append((t[:160], out[:160]))
        return out
    # work per sentence-ish chunk (split on sentence end followed by space/tag)
    parts = re.split(r'(?<=[.!?])(\s+)', s)
    res = []
    for p in parts:
        res.append(re.sub(r'^.*$', fix_sentence, p, flags=re.S) if ' ,  ' in p else p)
    return ''.join(res)

def fix_naira(s):
    return re.sub(r'(?<![A-Za-z₦])N(?=\d)', '₦', s)

# ---------- FAQ ----------
FAQ_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg>'

def parse_faq(soup):
    items = []
    for it in soup.select('div.article-body div.faq-item'):
        q = it.select_one('button.faq-q')
        for s in q.find_all('svg'):
            s.decompose()
        a = it.select_one('div.faq-a')
        items.append([q.get_text(' ', strip=True), a.decode_contents().strip()])
    return items

def faq_html(items):
    out = ['<h2 id="faqs">Frequently Asked Questions</h2>', '<div class="faq-list">', '']
    for q, a in items:
        out.append('  <div class="faq-item">')
        out.append(f'    <button class="faq-q" aria-expanded="false">{q}{FAQ_SVG}</button>')
        out.append(f'    <div class="faq-a">{a}</div>')
        out.append('  </div>')
        out.append('')
    out.append('</div>')
    return '\n'.join(out)

# ---------- page metadata ----------
def page_meta(slug):
    s = rd(slug)
    soup = BeautifulSoup(s, 'html.parser')
    m = {}
    m['title'] = soup.find('h1').get_text(' ', strip=True)
    cl = soup.select_one('a.article-category-link')
    cat = cl.get_text(strip=True) if cl else soup.select_one('.article-category').get_text(strip=True)
    m['cat'] = cat
    img = soup.select_one('img.article-hero-img')
    m['img'] = img['src']
    mt = re.search(r'datePublished"\s*:\s*"([^"]+)"', s)
    m['date'] = mt.group(1) if mt else None
    m['head_title'] = soup.title.get_text()
    m['desc'] = soup.find('meta', attrs={'name': 'description'})['content']
    return m

def fmt_short(d):
    y, mo, da = d.split('-')
    return f'{int(da)} {MONTHS[int(mo)-1][:3]} {y}'

def fmt_long(d):
    y, mo, da = d.split('-')
    return f'{int(da)} {MONTHS[int(mo)-1]} {y}'

def blurb_from_index(slug):
    idx = open(f'{BLOG}/index.html', encoding='utf-8').read()
    m = re.search(r'<h2><a href="/what-we-do/digital-pr-communication/blog/' + re.escape(slug) + r'/">.*?</a></h2>\s*<p>(.*?)</p>', idx, re.S)
    return m.group(1).strip() if m else ''

CAT_SLUG = {'PR & Media Relations': 'pr-media-relations'}

def related_html(slugs):
    cards = []
    for sl in slugs:
        m = page_meta(sl)
        url = f'/what-we-do/digital-pr-communication/blog/{sl}/'
        t = esc_text(m['title'])
        cat = esc_text(m['cat'])
        cards.append(f'''  <article class="related-card">
    <a href="{url}" class="related-card-thumb" tabindex="-1" aria-hidden="true">
      <img src="{m['img']}" alt="{esc(m['title'])}" class="related-card-img" loading="lazy" width="400" height="225">
    </a>
    <div class="related-card-body">
      <span class="related-card-cat">{cat}</span>
      <h3 class="related-card-title"><a href="{url}">{t}</a></h3>
      <p class="related-card-blurb">{blurb_from_index(sl)}</p>
      <div class="related-card-meta">{fmt_short(m['date'])}</div>
      <a href="{url}" class="related-card-cta" tabindex="-1">Read article <span aria-hidden="true">→</span></a>
    </div>
  </article>''')
    return '<section class="related-reads" aria-label="Related articles">\n  <h2>Continue Reading</h2>\n  <div class="related-grid">\n' + '\n'.join(cards) + '\n  </div>\n</section>'

def sources_html(items):
    lis = '\n'.join(f'  <li><a href="{u}" target="_blank" rel="noopener noreferrer">{esc_text(t)}</a></li>' for t, u in items)
    return f'<div class="sources-block">\n  <h2>Sources &amp; Further Reading</h2>\n  <ul>\n{lis}\n  </ul>\n</div>'

def method_html(p):
    return f'<div class="methodology-note">\n  <h3>How this article was prepared</h3>\n  <p>{p}</p>\n</div>'

def tldr_html(bullets):
    lis = '\n'.join(f'<li>{b}</li>' for b in bullets)
    return ('<div class="tldr-box">\n  <div class="tldr-head">\n    <svg viewBox="0 0 24 24" aria-hidden="true" class="tldr-icon"><path d="M9 11l3 3 8-8"/><path d="M5 13l3 3 1-1"/></svg>\n'
            '    <span>The Short Version</span>\n  </div>\n  <ul class="tldr-list">\n' + lis + '\n  </ul>\n</div>')

def word_count(h):
    t = re.sub(r'<[^>]+>', ' ', h)
    return len(t.split())

# ---------- main build ----------
def build(slug, cfg):
    ref = rd(REF)
    old = rd(slug)
    soup = BeautifulSoup(old, 'html.parser')
    meta = page_meta(slug)
    title = meta['title']
    pub = meta['date']
    report = []

    # ----- body blocks -----
    ab = soup.select_one('div.article-body')
    children = [c for c in ab.find_all(recursive=False)]
    blocks = []
    faq_idx = None
    for i, c in enumerate(children):
        if c.name == 'section' and 'Frequently' in c.get_text()[:60]:
            blocks.append(None)
        else:
            blocks.append(str(c))
    # the in-body FAQ (cost article) is handled via cfg['faq']
    faq_items = parse_faq(soup)
    for i, c in enumerate(children):
        # collect in-body ghfaq style blocks if cfg says so
        pass
    ops = cfg.get('replace', {})
    inserts = cfg.get('insert_after', {})
    out = []
    for i, b in enumerate(blocks):
        if b is None:
            continue
        if i in ops:
            nb = ops[i]
            if nb is None:
                nb = ''
        else:
            nb = b
        if nb:
            out.append(nb)
        for extra in inserts.get(i, []):
            out.append(extra)
    body = '\n'.join(out)
    for old_s, new_s in cfg.get('subs', []):
        if old_s not in body:
            raise SystemExit(f'SUB NOT FOUND in body: {old_s[:80]!r}')
        body = body.replace(old_s, new_s)
    body = fix_artefacts(body, report)
    if cfg.get('naira'):
        body = fix_naira(body)
    # callout -> box note (callouts carried the older style)
    body = re.sub(r'<div class="callout">(.*?)</div>', lambda m: '<div class="box note">' + m.group(1) + '</div>', body, flags=re.S)

    # h2 ids + toc
    toc = []
    used = set()
    def add_id(m):
        inner = m.group(1)
        sid = slugify(inner) or 'section'
        base = sid; n = 2
        while sid in used:
            sid = f'{base}-{n}'; n += 1
        used.add(sid)
        toc.append((sid, inner))
        return f'<h2 id="{sid}">{inner}</h2>'
    body = re.sub(r'<h2>(.*?)</h2>', add_id, body, flags=re.S)

    # faq
    items = cfg['faq'](faq_items) if 'faq' in cfg else faq_items
    items = [[fix_artefacts(q, report), fix_artefacts(a, report)] for q, a in items]
    if cfg.get('naira'):
        items = [[fix_naira(q), fix_naira(a)] for q, a in items]
    for k in range(len(items)):
        for old_s, new_s in cfg.get('faq_subs', []):
            items[k][1] = items[k][1].replace(old_s, new_s)
    toc.append(('faqs', 'Frequently Asked Questions'))

    words = word_count(body) + word_count(' '.join(a for q, a in items))
    mins = max(3, round(words / 230))

    # ----- shell from reference -----
    shell = ref
    ref_meta = page_meta(REF)
    if cfg.get('extra_css'):
        i = shell.index('</style>')
        shell = shell[:i] + cfg['extra_css'] + '\n' + shell[i:]
    # head / schema string swaps (escaped forms first)
    def swap(s, a, b):
        return s.replace(a, b)
    ref_title_esc = esc(ref_meta['title'])
    ref_title_raw = ref_meta['title']
    s = shell
    s = swap(s, REF, slug)
    # head <title>, og/twitter titles
    s = swap(s, ref_meta['head_title'], cfg.get('head_title', meta['head_title']))
    s = swap(s, ref_meta['desc'], cfg.get('desc', meta['desc']))
    s = swap(s, ref_title_esc, esc(title))
    s = swap(s, ref_title_raw, title)
    s = swap(s, ref_meta['img'], meta['img'])
    s = s.replace('2026-11-06', pub)
    # dateModified and article:modified_time
    s = re.sub(r'("dateModified":\s*")[^"]+(")', r'\g<1>' + TODAY + r'\2', s)
    s = re.sub(r'(article:modified_time" content=")[^"]+(")', r'\g<1>' + TODAY + r'\2', s)
    s = s.replace('"jobTitle": "CEO, GreaterHeight Technologies"', '"jobTitle": "Founder & CEO, GreaterHeight Technologies"')
    # breadcrumb visible last item
    s = re.sub(r'(<li aria-current="page">).*?(</li>)', lambda m: m.group(1) + esc_text(title) + m.group(2), s, count=1)

    # hero
    hs = s.index('<div class="article-hero">')
    he = s.index('<main id="main-content">')
    hero_end = s.rfind('<!--', hs, he)
    cat_slug = CAT_SLUG.get(meta['cat']) or re.sub(r'[^a-z0-9]+', '-', meta['cat'].lower().replace('&', 'and')).strip('-')
    pub_long = fmt_long(pub)
    hero = f'''<div class="article-hero">
    <div class="container">
      <div class="article-hero-inner">
        <a href="/what-we-do/digital-pr-communication/blog/?cat={cat_slug}" class="article-category-link">{esc_text(meta['cat'])}</a>
        <h1>{esc_text(title)}</h1>
        <p class="article-subtitle">{cfg['subtitle']}</p>
        <div class="article-hero-meta">
          <span>By <strong style="color:rgba(255,255,255,.85);">Segun Samuel</strong>, Founder &amp; CEO</span>
          <span class="meta-sep">&middot;</span>
          <span class="article-date-published">
            <svg class="meta-icon" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="4" width="18" height="18" rx="2" ry="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg>
            Published {pub_long}
          </span>
          <span class="meta-sep">&middot;</span>
          <span class="article-date-published">Updated {fmt_long(TODAY)}</span>
          <span class="meta-sep">&middot;</span>
          <span>{mins} min read</span>
        </div>
      </div>
      <img
        src="{meta['img']}"
        alt="{esc(title)}"
        width="1200"
        height="600"
        loading="eager"
        class="article-hero-img"
      >
    </div>
  </div>

  '''
    s = s[:hs] + hero + s[hero_end:]

    # sidebar
    ss = s.index('<aside class="article-sidebar"')
    se = s.index('</aside>', ss) + len('</aside>')
    toc_li = '\n'.join(f'            <li><a href="#{i}" class="toc-link">{t}</a></li>' for i, t in toc)
    sidebar = f'''<aside class="article-sidebar" aria-label="Article navigation">
          <div class="toc-card">
            <div class="toc-head">
              <span>In this article</span>
              <button class="toc-toggle" id="toc-toggle-btn" aria-expanded="false" aria-label="Toggle table of contents">
                <svg viewBox="0 0 24 24" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg>
              </button>
            </div>
            <ul class="toc-list" id="toc-list">
{toc_li}
            </ul>
          </div>

          <div class="sidebar-cta">
            <h3>Build Your Digital PR Strategy</h3>
            <p>GreaterHeight Technologies helps Nigerian founders, executives, and businesses build credible, authoritative digital presences that work across traditional media and AI-powered search.</p>
            <a href="/contact/" class="btn btn-primary" style="width:100%;justify-content:center;margin-top:4px;">Talk to Our Team</a>
          </div>
        </aside>'''
    s = s[:ss] + sidebar + s[se:]

    # article body
    as_ = s.index('<article class="article-body" id="article-body">')
    ae = s.rindex('</article>', as_, s.index('</main>'))
    # re-use ref meta row + byline
    mr = ref[ref.index('<div class="article-meta-row">'):ref.index('<section class="related-reads"')]
    tags = cfg['tags']
    article = ('<article class="article-body" id="article-body">\n' + tldr_html(cfg['tldr']) + '\n\n' + body + '\n\n' + faq_html(items) + '\n\n' + mr
               + related_html(cfg['related']) + '\n' + sources_html(cfg['sources']) + '\n' + method_html(cfg['method']) + '\n        ')
    s = s[:as_] + article + s[ae:]

    # tags script
    tg = ''.join(f'<a href="/what-we-do/digital-pr-communication/blog/?tag={sl}" class="tag-pill">{lab}</a>' for sl, lab in tags)
    s = re.sub(r'(row\.innerHTML = \')[^\n]*(\';)', lambda m: m.group(1) + '<span class="tag-label">Tags:</span>' + tg.replace("'", "\\'") + m.group(2), s, count=1)

    open(f'{BLOG}/{slug}/index.html', 'w', encoding='utf-8').write(s)
    print(f'{slug}: {words} words, {mins} min, {len(items)} FAQs, {len(toc)} toc')
    for a, b in report:
        print('  FIX:', a, '\n   ->', b)
    return mins

if __name__ == '__main__':
    name = sys.argv[1]
    sys.path.insert(0, os.path.dirname(__file__))
    cfg = importlib.import_module('cfg_' + name).CFG
    build(cfg['slug'], cfg)
