#!/usr/bin/env python3
"""Give every non-article page one complete, consistent social-tag block.

Run from the repo root:  python3 tools/build_page_og_cards.py && python3 tools/sync_page_social_tags.py
Articles are handled by tools/sync_og_images.py and are skipped here.

For each page the og:* and twitter:* <meta> tags are rewritten as one block:
  kept as written (when present): og:type, og:title, og:description, og:site_name, og:locale,
                                  twitter:title, twitter:description
  filled in (when missing):       og:type=website, og:url=<canonical>, og:title=<title>,
                                  og:description=<meta description>, og:site_name, og:locale=en_GB,
                                  twitter:title / twitter:description = the og values, twitter:card
  always set:                     og:image, og:image:width/height/alt, twitter:image, twitter:image:alt
                                  -> /assets/images/og/pages/<slug>.jpg (built by build_page_og_cards.py)
Nothing outside the og:/twitter: meta tags is touched. Safe to run repeatedly.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_page_og_cards import page_files, slug_for, h1_text

SITE = 'https://greaterheight.tech'
META = re.compile(r'[ \t]*<meta\b[^>]*>[ \t]*\n?')
ATTR = lambda tag, a: (re.search(r'\b%s\s*=\s*"([^"]*)"' % a, tag) or [None, None])[1]
esc = lambda t: t.replace('"', '&quot;')


def social_key(tag):
    k = ATTR(tag, 'property') or ATTR(tag, 'name')
    return k if k and (k.startswith('og:') or k.startswith('twitter:')) else None


def rewrite(path, s):
    head_end = s.index('</head>')
    head, rest = s[:head_end], s[head_end:]
    have, first_pos = {}, None
    for m in META.finditer(head):
        k = social_key(m.group(0))
        if k:
            have.setdefault(k, ATTR(m.group(0), 'content'))
            first_pos = m.start() if first_pos is None else first_pos
    title = (re.search(r'<title>(.*?)</title>', head, re.S) or [None, ''])[1].strip()
    desc_m = re.search(r'<meta\s+name="description"\s+content="([^"]*)"', head)
    desc = desc_m.group(1) if desc_m else ''
    canon_m = re.search(r'<link\s+rel="canonical"\s+href="([^"]*)"', head)
    url = canon_m.group(1) if canon_m else SITE + '/' + os.path.dirname(path) + ('/' if os.path.dirname(path) else '')
    og_title = have.get('og:title') or title
    og_desc = have.get('og:description') or desc
    img = f'{SITE}/assets/images/og/pages/{slug_for(path)}.jpg'
    alt = 'GreaterHeight Technologies: ' + esc(h1_text(s))
    block = [
        ('property', 'og:type', have.get('og:type') or 'website'),
        ('property', 'og:url', have.get('og:url') or url),
        ('property', 'og:title', og_title),
        ('property', 'og:description', og_desc),
        ('property', 'og:image', img),
        ('property', 'og:image:width', '1200'),
        ('property', 'og:image:height', '630'),
        ('property', 'og:image:alt', alt),
        ('property', 'og:site_name', have.get('og:site_name') or 'GreaterHeight Technologies'),
        ('property', 'og:locale', have.get('og:locale') or 'en_GB'),
        ('name', 'twitter:card', 'summary_large_image'),
        ('name', 'twitter:title', have.get('twitter:title') or og_title),
        ('name', 'twitter:description', have.get('twitter:description') or og_desc),
        ('name', 'twitter:image', img),
        ('name', 'twitter:image:alt', alt),
    ]
    text = ''.join(f'  <meta {a}="{k}" content="{v}">\n' for a, k, v in block)
    stripped = META.sub(lambda m: '' if social_key(m.group(0)) else m.group(0), head)
    if first_pos is not None:
        # re-insert where the first social tag used to sit (position in the stripped text: count kept bytes before it)
        kept_before = META.sub(lambda m: '' if social_key(m.group(0)) else m.group(0), head[:first_pos])
        pos = len(kept_before)
    else:
        m = canon_m and re.search(r'<link\s+rel="canonical"[^>]*>[ \t]*\n?', stripped) or re.search(r'<meta\s+name="description"[^>]*>[ \t]*\n?', stripped)
        pos = m.end() if m else len(stripped)
    return stripped[:pos] + text + stripped[pos:] + rest


if __name__ == '__main__':
    changed = missing = 0
    for path, s in page_files():
        if not os.path.exists(f'assets/images/og/pages/{slug_for(path)}.jpg'):
            print('no card yet, skipped:', path); missing += 1; continue
        new = rewrite(path, s)
        if new != s:
            open(path, 'w', encoding='utf-8').write(new)
            changed += 1
    print(f'{changed} page(s) updated, {missing} skipped')
