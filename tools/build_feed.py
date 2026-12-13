#!/usr/bin/env python3
"""Build /feed.xml (RSS 2.0) from every article, and add feed auto-discovery to the home page,
the Insights hub and each article. Safe to re-run."""
import glob, html, re, datetime, email.utils
BASE = 'https://greaterheight.tech'
FILES = sorted(glob.glob('insights/blog/*/index.html') +
               glob.glob('what-we-do/digital-pr-communication/blog/*/index.html'))
LINK = '<link rel="alternate" type="application/rss+xml" title="GreaterHeight Technologies Insights" href="/feed.xml">'

def rd(p): return open(p, encoding='utf-8').read()
def get(h, pat):
    m = re.search(pat, h, re.S); return html.unescape(m.group(1).strip()) if m else ''

items = []
for p in FILES:
    h = rd(p)
    url = get(h, r'rel="canonical" href="([^"]+)"')
    title = get(h, r'"headline"\s*:\s*"([^"]+)"') or get(h, r'<title>(.*?)</title>')
    desc = get(h, r'name="description" content="([^"]*)"')
    pub = get(h, r'"datePublished"\s*:\s*"(\d{4}-\d{2}-\d{2})')
    mod = get(h, r'"dateModified"\s*:\s*"(\d{4}-\d{2}-\d{2})') or pub
    if not (url and title and pub): print('skip', p); continue
    items.append((pub, mod, url, title, desc))
    if 'application/rss+xml' not in h:
        h2 = re.sub(r'(<link rel="canonical"[^>]*>)', r'\1\n  ' + LINK, h, count=1)
        if h2 != h: open(p, 'w', encoding='utf-8').write(h2)
items.sort(reverse=True)

def rfc(d):
    dt = datetime.datetime.strptime(d, '%Y-%m-%d').replace(hour=8, tzinfo=datetime.timezone(datetime.timedelta(hours=1)))
    return email.utils.format_datetime(dt)
e = lambda s: html.escape(s, quote=False)
out = ['<?xml version="1.0" encoding="UTF-8"?>',
 '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">', '<channel>',
 '  <title>GreaterHeight Technologies Insights</title>',
 f'  <link>{BASE}/insights/</link>',
 '  <description>Articles on software, data, AI, digital marketing and technology strategy for Nigerian and African businesses.</description>',
 '  <language>en-NG</language>',
 f'  <atom:link href="{BASE}/feed.xml" rel="self" type="application/rss+xml"/>',
 f'  <lastBuildDate>{rfc(max(i[1] for i in items))}</lastBuildDate>']
for pub, mod, url, title, desc in items:
    out += ['  <item>', f'    <title>{e(title)}</title>', f'    <link>{url}</link>',
            f'    <guid isPermaLink="true">{url}</guid>', f'    <pubDate>{rfc(pub)}</pubDate>',
            '    <dc:creator xmlns:dc="http://purl.org/dc/elements/1.1/">Segun Samuel</dc:creator>',
            f'    <description>{e(desc)}</description>', '  </item>']
out += ['</channel>', '</rss>', '']
open('feed.xml', 'w', encoding='utf-8').write('\n'.join(out))
print(len(items), 'articles in feed.xml')

for p in ['index.html', 'insights/index.html']:
    h = rd(p)
    if 'application/rss+xml' not in h:
        h2 = re.sub(r'(<link rel="canonical"[^>]*>)', r'\1\n' + LINK, h, count=1)
        assert h2 != h, p
        open(p, 'w', encoding='utf-8').write(h2)
