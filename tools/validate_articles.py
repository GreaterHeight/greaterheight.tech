#!/usr/bin/env python3
"""Publish gate for blog articles. Run from the repo root: python3 tools/validate_articles.py
Exit code 1 if any article fails a BLOCKING check. Warnings never block.

Not blocking: a missing hero file when the fallback card is in use (listed as pending).
Blocking: title, meta description, canonical, one H1, og:title/description/image/url,
og:type=article, twitter:card + twitter:image, og:image is the article's branded card (built from its hero), else its hero, else the default card,
og:image file exists on disk, FAQ section + FAQPage JSON-LD, Article JSON-LD.
Warning: meta description outside 150-160 characters.
"""
import glob, html, os, re, sys

FILES = sorted(glob.glob('insights/blog/*/index.html') +
               glob.glob('what-we-do/digital-pr-communication/blog/*/index.html'))
SITE = 'https://greaterheight.tech'

def meta(h, attr, name):
    m = (re.search(r'<meta[^>]*\b%s="%s"[^>]*\bcontent="([^"]*)"' % (attr, re.escape(name)), h) or
         re.search(r'<meta[^>]*\bcontent="([^"]*)"[^>]*\b%s="%s"' % (attr, re.escape(name)), h))
    return html.unescape(m.group(1)) if m else None

errors, warnings, pend = {}, {}, []
for f in FILES:
    h = open(f, encoding='utf-8').read()
    slug = f.split('/')[-2]
    e, w = [], []
    title = re.search(r'<title>(.*?)</title>', h, re.S)
    tt = html.unescape(title.group(1).strip()) if title else ''
    if not tt.endswith(('| GreaterHeight Technologies', '| GreaterHeight')):
        e.append('title missing or not "[Title] | GreaterHeight Technologies" (or the short "| GreaterHeight")')
    elif len(tt) > 60:
        e.append(f'title is {len(tt)} chars (max 60): {tt}')
    desc = meta(h, 'name', 'description')
    if not desc: e.append('meta description missing')
    elif not 150 <= len(desc) <= 160: w.append(f'meta description is {len(desc)} chars (target 150-160)')
    if not re.search(r'<link rel="canonical" href="[^"]+"', h): e.append('canonical missing')
    if len(re.findall(r'<h1[\s>]', h)) != 1: e.append('page must have exactly one H1')
    for p in ('og:title', 'og:description', 'og:image', 'og:url'):
        if not meta(h, 'property', p): e.append(f'{p} missing')
    if meta(h, 'property', 'og:type') != 'article': e.append('og:type must be article')
    if meta(h, 'name', 'twitter:card') != 'summary_large_image': e.append('twitter:card must be summary_large_image')
    og, tw = meta(h, 'property', 'og:image'), meta(h, 'name', 'twitter:image')
    if not tw: e.append('twitter:image missing')
    elif og and tw != og: e.append('twitter:image differs from og:image')
    hero = re.search(r'<img[^>]*class="article-hero-img"[^>]*>', h, re.S)
    hero_src = re.search(r'src="([^"]+)"', hero.group(0)).group(1) if hero else None
    FALLBACK = SITE + '/assets/images/og/default-og.jpg'
    card = f'/assets/images/og/{slug}.jpg'
    if not hero_src: e.append('no on-page hero image (article-hero-img)')
    else:
        hero_ok = os.path.exists('.' + hero_src)
        expected = SITE + card if os.path.exists('.' + card) else (SITE + hero_src if hero_ok else FALLBACK)
        if og != expected: e.append(f'og:image should be {expected[len(SITE):]}; run tools/sync_og_images.py')
        if not hero_ok: pend.append((slug, hero_src))
    if og and og.startswith(SITE) and not os.path.exists('.' + og[len(SITE):]):
        e.append(f'og:image file missing on disk: {og[len(SITE):]}')
    if '"@type": "FAQPage"' not in h and '"@type":"FAQPage"' not in h: e.append('FAQPage JSON-LD missing')
    if not re.search(r'"@type"\s*:\s*"Article"', h): e.append('Article JSON-LD missing')
    if not (re.search(r'<h2[^>]*>[^<]*(FAQ|Frequently|Common Questions)', h, re.I) or re.search(r'<h2[^>]*id="faq"', h)):
        e.append('visible FAQ section missing')
    prose = re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)\b.*?</\1>', '', h, flags=re.S | re.I))
    dashes = prose.count('—')
    if dashes: w.append(f'{dashes} em dash(es) in page text (house rule: use commas, colons or parentheses)')
    if e: errors[slug] = e
    if w: warnings[slug] = w

print(f'{len(FILES)} articles checked')
for s_, v in errors.items():
    print(f'\nFAIL {s_}'); [print('  -', x) for x in v]
if pend:
    print(f'\n{len(pend)} articles using the fallback OG card until their hero is generated (not blocking):')
    for s_, v in pend: print('  -', s_, '->', v)
if warnings:
    print(f'\n{len(warnings)} warnings (non-blocking):')
    for s, v in warnings.items():
        for x in v: print(f'  - {s}: {x}')
sys.exit(1 if errors else 0)
