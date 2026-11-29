#!/usr/bin/env python3
"""
fix_text.py — Apply 4 global text replacements across all HTML files:

1. e-RP &amp; Communication  →  e-PR &amp; Communication  (footer col-5 header)
2. >About e-RP<             →  >About e-PR<             (footer + drawer link text)
3. >Bundles<                →  >Package Bundles<         (footer link + service card title)
4. Digital PR</a>           →  Digital PR &amp; Communication</a>
   (specifically the footer Digital Marketing column link to /marketing/pr)
"""

import os

ROOT = '/home/claude/greaterheight.tech'

REPLACEMENTS = [
    # 1. Footer column-5 header (HTML entity version)
    ('e-RP &amp; Communication', 'e-PR &amp; Communication'),

    # 2. Any link/span text reading "About e-RP"
    ('>About e-RP<', '>About e-PR<'),

    # 3. Footer link reading "Bundles" (capital B); won't match "PR Bundles" or "bundles"
    ('>Bundles<', '>Package Bundles<'),

    # 4. Footer Digital Marketing column link to /marketing/pr
    ('<li><a href="/what-we-do/marketing/pr">Digital PR</a></li>',
     '<li><a href="/what-we-do/marketing/pr">Digital PR &amp; Communication</a></li>'),
]

updated = 0
total_files = 0

for dirpath, dirnames, filenames in os.walk(ROOT):
    for fname in filenames:
        if not fname.endswith('.html'):
            continue
        fpath = os.path.join(dirpath, fname)
        with open(fpath, 'r', encoding='utf-8') as f:
            content = f.read()

        new_content = content
        for old, new in REPLACEMENTS:
            new_content = new_content.replace(old, new)

        if new_content != content:
            with open(fpath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            updated += 1
        total_files += 1

print(f"Scanned {total_files} HTML files, updated {updated}.")

# Spot-check
checks = [
    '/home/claude/greaterheight.tech/index.html',
    '/home/claude/greaterheight.tech/what-we-do/digital-pr-communication/index.html',
    '/home/claude/greaterheight.tech/what-we-do/digital-pr-communication/bundles/index.html',
]
print()
for p in checks:
    with open(p) as f:
        txt = f.read()
    print(f"=== {p.replace(ROOT,'')} ===")
    for marker in ['e-PR &amp; Communication', '>About e-PR<', '>Package Bundles<',
                   'Digital PR &amp; Communication</a></li>']:
        found = marker in txt
        print(f"  {marker[:50]!r}: {'✅' if found else '❌ MISSING'}")
    for bad in ['e-RP &amp; Communication', '>About e-RP<', '>Bundles<',
                '>Digital PR</a>']:
        found = bad in txt
        print(f"  {bad!r}: {'❌ STILL PRESENT' if found else '✅ gone'}")
