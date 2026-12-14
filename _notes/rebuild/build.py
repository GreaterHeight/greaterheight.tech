#!/usr/bin/env python3
"""Build a rebuilt Insights article from the rag-pipelines-production template.
Usage: python3 _notes/rebuild/build.py <slug>
Reads _notes/rebuild/<slug>.json (metadata) and _notes/rebuild/<slug>.body.html (article body fragment).
Writes insights/blog/<slug>/index.html
"""
import html, json, os, re, sys
slug = sys.argv[1]
meta = json.load(open(f'_notes/rebuild/{slug}.json', encoding='utf-8'))

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', lambda m: f'<a href="{m.group(2)}" target="_blank" rel="noopener noreferrer">{m.group(1)}</a>', t)
    t = re.sub(r'\[([^\]]+)\]\((/[^)\s]*)\)', lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', t)
    t = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', t)
    return t

CHEV = '<svg viewBox="0 0 24 24" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg>'
def md2html(src):
    out = []; blocks = re.split(r'\n\s*\n', src.strip()); i = 0
    # re-join ::blocks that contain blank lines: parse line-wise instead
    lines = src.strip().split('\n'); n = len(lines); i = 0; para = []
    def flush():
        nonlocal para
        if para:
            txt = ' '.join(x.strip() for x in para)
            out.append(f'<p>{inline(txt)}</p>\n'); para = []
    while i < n:
        ln = lines[i]
        if not ln.strip(): flush(); i += 1; continue
        if ln.startswith('## '):
            flush(); hid, _, htxt = ln[3:].partition('|')
            out.append(f'<h2 id="{hid.strip()}">{inline(htxt.strip())}</h2>\n'); i += 1; continue
        if ln.startswith('::'):
            flush(); cmd = ln[2:].strip(); i += 1; blk = []
            if cmd.split()[0] in ('img', 'quote', 'meta-row') and cmd.split()[0] != 'quote':
                pass
            if cmd.startswith('img '):
                path, alt, cap = [x.strip() for x in cmd[4:].split('|', 2)]
                out.append(f'<figure class="inline-img">\n  <img src="{path}" alt="{html.escape(alt, quote=True)}" loading="lazy" width="800" height="450" onerror="this.closest(\'figure\').style.display=\'none\'">\n  <figcaption>{inline(cap)}</figcaption>\n</figure>\n'); continue
            if cmd.startswith('meta-row'):
                out.append('<!--META-ROW-->\n'); continue
            while i < n and lines[i].strip() != '::end': blk.append(lines[i]); i += 1
            i += 1
            if cmd.startswith('tldr'):
                lis = ''.join(f'    <li>{inline(x[2:].strip())}</li>\n' for x in blk if x.startswith('- '))
                out.append('<div class="tldr-box">\n  <div class="tldr-head">\n    <svg viewBox="0 0 24 24" aria-hidden="true" class="tldr-icon"><path d="M9 11l3 3 8-8"/><path d="M5 13l3 3 1-1"/></svg>\n    <span>The Short Version</span>\n  </div>\n  <ul class="tldr-list">\n' + lis + '  </ul>\n</div>\n')
            elif cmd.startswith('table'):
                cap = cmd[5:].strip(); rows = [[c.strip() for c in r.strip().strip('|').split('|')] for r in blk if r.strip().startswith('|')]
                head, body_ = rows[0], rows[1:]
                th = ''.join(f'<th scope="col">{inline(c)}</th>' for c in head)
                tr = ''.join('      <tr>' + ''.join((f'<td><strong>{inline(c)}</strong></td>' if j == 0 else f'<td>{inline(c)}</td>') for j, c in enumerate(r)) + '</tr>\n' for r in body_)
                out.append(f'<div class="table-wrap">\n  <table>\n    <caption>{inline(cap)}</caption>\n    <thead>\n      <tr>{th}</tr>\n    </thead>\n    <tbody>\n{tr}    </tbody>\n  </table>\n</div>\n')
            elif cmd.startswith('box'):
                _, kind, *lab = cmd.split(); label = ' '.join(lab)
                ps = ''.join(f'  <p>{inline(x.strip())}</p>\n' for x in ' '.join(blk).split('  ') if x.strip()) if False else f'  <p>{inline(" ".join(x.strip() for x in blk))}</p>\n'
                out.append(f'<div class="box {kind}">\n  <span class="box-label">{inline(label)}</span>\n{ps}</div>\n')
            elif cmd.startswith('steps'):
                items = []
                for x in blk:
                    if '::' in x:
                        t, _, d = x.partition('::'); items.append((t.strip(), d.strip()))
                st = ''.join(f'  <div class="step-item">\n    <div class="step-num">{k}</div>\n    <div class="step-body">\n      <h3>{inline(t)}</h3>\n      <p>{inline(d)}</p>\n    </div>\n  </div>\n' for k, (t, d) in enumerate(items, 1))
                out.append(f'<div class="steps-list">\n{st}</div>\n')
            elif cmd.startswith('quote'):
                out.append(f'<blockquote>{inline(" ".join(x.strip() for x in blk))}</blockquote>\n')
            elif cmd.startswith('list'):
                out.append('<ul>\n' + ''.join(f'  <li>{inline(x[2:].strip())}</li>\n' for x in blk if x.startswith('- ')) + '</ul>\n')
            elif cmd.startswith('faq'):
                qa = []; q = a = None
                for x in blk:
                    if x.startswith('Q: '):
                        if q: qa.append((q, a))
                        q, a = x[3:].strip(), ''
                    elif x.startswith('A: '): a = x[3:].strip()
                    elif x.strip(): a += ' ' + x.strip()
                if q: qa.append((q, a))
                items = ''.join(f'  <div class="faq-item">\n    <button class="faq-q" aria-expanded="false">{inline(q)}{CHEV}</button>\n    <div class="faq-a">{inline(a)}</div>\n  </div>\n' for q, a in qa)
                out.append(f'<h2 id="faqs">Frequently Asked Questions</h2>\n<div class="faq-list">\n{items}</div>\n')
            elif cmd.startswith('sources'):
                lis = ''.join(f'  <li>{inline(x[2:].strip())}</li>\n' for x in blk if x.startswith('- '))
                out.append(f'<div class="sources-block">\n  <h2>Sources &amp; Further Reading</h2>\n  <ul>\n{lis}  </ul>\n</div>\n')
            else:
                raise SystemExit('unknown block ' + cmd)
            continue
        if ln.startswith('- '):
            flush(); items = []
            while i < n and lines[i].startswith('- '): items.append(lines[i][2:].strip()); i += 1
            out.append('<ul>\n' + ''.join(f'  <li>{inline(x)}</li>\n' for x in items) + '</ul>\n'); continue
        para.append(ln); i += 1
    flush()
    return '\n'.join(out)

body = md2html(open(f'_notes/rebuild/{slug}.md', encoding='utf-8').read())
T = open('insights/blog/rag-pipelines-production/index.html', encoding='utf-8').read().split('\n')
L = lambda a, b: '\n'.join(T[a-1:b])          # 1-indexed inclusive
esc = lambda s: html.escape(s, quote=True)
SITE = 'https://greaterheight.tech'
url = f'{SITE}/insights/blog/{slug}/'
title = meta['title']; desc = meta['description']; h1 = meta['h1']
pub = meta['published']; mod = meta.get('modified', pub)
og = f'{SITE}/assets/images/og/{slug}.jpg'
hero = meta['hero']                       # path starting with /
d = __import__('datetime').date.fromisoformat(pub)
pub_h = f'{d.day} {d.strftime("%B %Y")}'

# word count and read time
txt = re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)\b.*?</\1>', '', body, flags=re.S))
words = len(html.unescape(txt).split())
mins = max(1, round(words / 230))

head = f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#003020">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="{url}">

  <!-- Open Graph -->
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="GreaterHeight Technologies">
  <meta property="og:locale" content="en_GB">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:image" content="{og}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{esc(h1)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(desc)}">
  <meta name="twitter:image" content="{og}">
  <meta name="twitter:image:alt" content="{esc(h1)}">
  <meta name="article:published_time" content="{pub}">
  <meta name="article:modified_time" content="{mod}">
  <meta name="article:author" content="Segun Samuel">

  <!-- Favicon -->
  <link rel="icon" type="image/png" href="/assets/images/logo/favicon.png">
  <link rel="apple-touch-icon" href="/assets/images/icons/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">

  <!-- Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Lato:wght@100;300;400;700&display=swap" rel="stylesheet">

  <!-- Schema.org -->
'''
graph = {
  "@context": "https://schema.org",
  "@graph": [
    {"@type": "Organization", "@id": f"{SITE}/#organization", "name": "GreaterHeight Technologies Limited", "url": SITE,
     "logo": f"{SITE}/assets/images/logo/greaterheight-logo.png"},
    {"@type": "BreadcrumbList", "itemListElement": [
      {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
      {"@type": "ListItem", "position": 2, "name": "Insights", "item": SITE + "/insights/"},
      {"@type": "ListItem", "position": 3, "name": "Blog & Articles", "item": SITE + "/insights/blog/"},
      {"@type": "ListItem", "position": 4, "name": h1, "item": url}]},
    {"@type": "Article", "headline": h1, "datePublished": pub, "dateModified": mod,
     "author": {"@type": "Person", "name": "Segun Samuel", "jobTitle": "CEO, GreaterHeight Technologies", "url": SITE + "/about/"},
     "publisher": {"@id": f"{SITE}/#organization"},
     "image": SITE + hero, "description": desc, "mainEntityOfPage": url,
     "wordCount": words}
  ]
}
schema = '  <script type="application/ld+json">\n' + json.dumps(graph, indent=2, ensure_ascii=False) + '\n</script>\n'
style = L(105, 852)
faqschema = L(853, 900)    # replaced by sync_faq_schema.py from the visible FAQ
mid = L(901, 1284)

crumb = f'''  <!-- BREADCRUMB -->
  <nav class="breadcrumb" aria-label="Breadcrumb">
    <div class="container">
      <ol>
        <li><a href="/">Home</a></li>
        <li><a href="/insights/">Insights</a></li>
        <li><a href="/insights/blog/">Blog &amp; Articles</a></li>
        <li aria-current="page">{esc(h1)}</li>
      </ol>
    </div>
  </nav>

  <!-- ARTICLE HERO -->
  <div class="article-hero">
    <div class="container">
      <div class="article-hero-inner">
        <a href="/insights/blog/?cat={meta['cat_slug']}" class="article-category-link">{esc(meta['cat_label'])}</a>
        <h1>{esc(h1)}</h1>
        <p class="article-subtitle">{esc(meta['subtitle'])}</p>
        <div class="article-hero-meta">
          <span>By <strong style="color:rgba(255,255,255,.85);">Segun Samuel</strong></span>
          <span class="meta-sep">&middot;</span>
          <span class="article-date-published">
            <svg class="meta-icon" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="4" width="18" height="18" rx="2" ry="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg>
            Published {pub_h}
          </span>
          <span class="meta-sep">&middot;</span>
          <span>{mins} min read</span>
        </div>
      </div>
      <img
        src="{hero}"
        alt="{esc(meta['hero_alt'])}"
        width="1200"
        height="600"
        loading="eager"
        class="article-hero-img"
        onerror="this.onerror=null;this.src='/assets/images/insights/insights-hero.jpg'"
      >
    </div>
  </div>
'''
toc = ''.join(f'            <li><a href="#{i}" class="toc-link">{t}</a></li>\n'
              for i, t in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body) if i != 'faqs' or True)
side = f'''
  <!-- ARTICLE CONTENT -->
  <main id="main-content">
    <div class="container">
      <div class="article-wrap">

        <!-- SIDEBAR -->
        <aside class="article-sidebar" aria-label="Article navigation">
          <div class="toc-card">
            <div class="toc-head">
              <span>In this article</span>
              <button class="toc-toggle" id="toc-toggle-btn" aria-expanded="false" aria-label="Toggle table of contents">
                <svg viewBox="0 0 24 24" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg>
              </button>
            </div>
            <ul class="toc-list" id="toc-list">
{toc}            </ul>
          </div>

          <div class="sidebar-cta">
            <h3>{esc(meta['cta_h'])}</h3>
            <p>{esc(meta['cta_p'])}</p>
            <a href="/contact/" class="btn btn-primary" style="width:100%;justify-content:center;margin-top:4px;">Talk to Our Team</a>
          </div>
        </aside>

        <!-- ARTICLE BODY -->
        <article class="article-body" id="article-body">
'''
# tags + share row copied from the template
tmpl_meta_row = re.search(r'<div class="article-meta-row">.*?\n</div>\n', '\n'.join(T[1500:1700]) + '\n', re.S)
full = '\n'.join(T)
mrow = re.search(r'<div class="article-meta-row">.*?</div>\s*</div>\n', full, re.S).group(0)
tags = ' '.join(f'<span class="tag-pill">{esc(t)}</span>' for t in meta['tags'])
mrow = re.sub(r'(<span class="tag-label">Tagged:</span>).*?(</div>\n\s*<div class="share-row">)', lambda m: m.group(1) + ' ' + tags + m.group(2), mrow, flags=re.S)
byline = re.search(r'<div class="author-byline">.*?\n</div>\n', full, re.S).group(0)

def related_card(r):
    return f'''  <article class="related-card">
    <a href="{r['url']}" class="related-card-thumb" tabindex="-1" aria-hidden="true">
      <img src="{r['img']}" alt="{esc(r['title'])}" class="related-card-img" loading="lazy" width="400" height="225">
    </a>
    <div class="related-card-body">
      <span class="related-card-cat">{esc(r['cat'])}</span>
      <h3 class="related-card-title"><a href="{r['url']}">{esc(r['title'])}</a></h3>
      <p class="related-card-blurb">{esc(r['blurb'])}</p>
      <div class="related-card-meta">{esc(r['date'])}</div>
      <a href="{r['url']}" class="related-card-cta" tabindex="-1">Read article <span aria-hidden="true">&#8594;</span></a>
    </div>
  </article>
'''
related = '<section class="related-reads" aria-label="Related articles">\n  <h2>Continue Reading</h2>\n  <div class="related-grid">\n' + ''.join(related_card(r) for r in meta['related']) + '  </div>\n</section>\n'
method = f'''<div class="methodology-note">
  <h3>How this article was prepared</h3>
  <p>{meta['methodology']}</p>
</div>'''
tail = '        </article>\n\n      </div>\n    </div>\n  </main>\n\n' + L(1685, len(T))
out = head + schema + style + '\n' + faqschema + '\n' + mid + '\n' + crumb + side + body + '\n\n' + mrow.replace('\n\n','\n') + '\n\n' + byline + '\n' + related + '\n' + method + '\n' + tail
# the meta row sits before the FAQ in the template; keep FAQ+sources inside body fragment, so move meta row to just before FAQ if body has marker
if '<!--META-ROW-->' in body:
    out = out.replace(mrow.replace('\n\n','\n') + '\n\n', '')
    out = out.replace('<!--META-ROW-->', mrow.replace('\n\n','\n'))
os.makedirs(f'insights/blog/{slug}', exist_ok=True)
open(f'insights/blog/{slug}/index.html', 'w', encoding='utf-8').write(out)
print(slug, 'words', words, 'mins', mins, 'h2', len(re.findall(r'<h2 id', body)))
