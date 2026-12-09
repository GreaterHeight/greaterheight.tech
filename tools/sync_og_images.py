#!/usr/bin/env python3
"""Point every article's social image tags at the right file.

Run from the repo root:  python3 tools/sync_og_images.py
For each article, og:image and twitter:image are set to, in order of preference:
  1. its branded card   /assets/images/og/<slug>.jpg   (python3 tools/build_og_cards.py)
  2. its own hero image, if the file exists
  3. the default card   /assets/images/og/default-og.jpg
The Article JSON-LD "image" is always the clean hero photo (or the default card
while the hero is missing). Safe to run repeatedly.
"""
import glob, os, re

SITE = 'https://greaterheight.tech'
FALLBACK = SITE + '/assets/images/og/default-og.jpg'
FILES = sorted(glob.glob('insights/blog/*/index.html') +
               glob.glob('what-we-do/digital-pr-communication/blog/*/index.html'))
changed = 0
for f in FILES:
    h = open(f, encoding='utf-8').read(); orig = h
    slug = f.split('/')[-2]
    hero = re.search(r'<img[^>]*class="article-hero-img"[^>]*>', h, re.S)
    src = re.search(r'src="([^"]+)"', hero.group(0)).group(1) if hero else None
    if not src: print('SKIP (no hero image):', f); continue
    hero_url = SITE + src if os.path.exists('.' + src) else FALLBACK
    card_path = f'/assets/images/og/{slug}.jpg'
    share = SITE + card_path if os.path.exists('.' + card_path) else hero_url
    h = re.sub(r'(property="og:image" content=")[^"]*(")', lambda m: m.group(1) + share + m.group(2), h, count=1)
    h = re.sub(r'(name="twitter:image" content=")[^"]*(")', lambda m: m.group(1) + share + m.group(2), h, count=1)
    h = re.sub(r'("image"\s*:\s*")https://greaterheight\.tech/assets/images/[^"]*(")', lambda m: m.group(1) + hero_url + m.group(2), h, count=1)
    if h != orig:
        open(f, 'w', encoding='utf-8').write(h); changed += 1
print(f'{changed} article(s) updated')
