#!/usr/bin/env python3
"""Keep every article's og:image / twitter:image / JSON-LD image in step with its hero.

Run from the repo root:  python3 tools/sync_og_images.py
- If the article's hero image file exists on disk, the OG image is that hero.
- If it does not exist yet, the OG image is the default GreaterHeight card
  (/assets/images/og/default-og.jpg) so shares are never blank.
Safe to run repeatedly. Run it after saving newly generated hero images.
"""
import glob, re

SITE = 'https://greaterheight.tech'
FALLBACK = SITE + '/assets/images/og/default-og.jpg'
FILES = sorted(glob.glob('insights/blog/*/index.html') +
               glob.glob('what-we-do/digital-pr-communication/blog/*/index.html'))
import os
changed = 0
for f in FILES:
    h = open(f, encoding='utf-8').read()
    hero = re.search(r'<img[^>]*class="article-hero-img"[^>]*>', h, re.S)
    src = re.search(r'src="([^"]+)"', hero.group(0)).group(1) if hero else None
    if not src:
        print('SKIP (no hero image):', f); continue
    target = SITE + src if os.path.exists('.' + src) else FALLBACK
    cur = re.search(r'property="og:image" content="([^"]+)"', h).group(1)
    if cur == target: continue
    h = h.replace(cur, target)
    open(f, 'w', encoding='utf-8').write(h)
    changed += 1
    print(('hero  ' if target != FALLBACK else 'fallbk'), f.split('/')[-2])
print(f'{changed} article(s) updated')
