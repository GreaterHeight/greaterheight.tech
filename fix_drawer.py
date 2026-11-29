#!/usr/bin/env python3
"""
fix_drawer.py — Add Digital PR & Communication section to mobile drawer
on all existing pages that are missing it.

Root cause of the original bug:
  update_global.py added 'digital-pr-communication' to content via the mega
  menu replacement, then blocked the drawer update with:
    'digital-pr-communication' not in content
  ...which was always False by that point. Every page got the desktop
  panel link but NOT the drawer section.

Fix: anchor on the last Digital Marketing item in the drawer
(Social Media Marketing), which is unambiguous and drawer-specific.
Check only for the drawer-sub-head string we're inserting.
"""

import os, re

ROOT = '/home/claude/greaterheight.tech'

# The last item in the drawer's Digital Marketing group, plus its closing tags
OLD = '          <a href="/what-we-do/marketing/social-media">Social Media Marketing</a>\n        </div>\n      </div>'

NEW = '''          <a href="/what-we-do/marketing/social-media">Social Media Marketing</a>
          <div class="drawer-sub-head">Digital PR &amp; Communication</div>
          <a href="/what-we-do/digital-pr-communication/">About e-RP</a>
          <a href="/what-we-do/digital-pr-communication/thought-leadership/">Thought Leadership</a>
          <a href="/what-we-do/digital-pr-communication/media-placement/">Media Placement</a>
          <a href="/what-we-do/digital-pr-communication/bundles/">PR Bundles</a>
        </div>
      </div>'''

ALREADY_DONE_MARKER = 'drawer-sub-head">Digital PR'

# Exclude the new Digital PR pages themselves (they were generated correctly)
EXCLUDE_PREFIX = os.path.join(ROOT, 'what-we-do', 'digital-pr-communication')

updated = []
skipped_done = []
skipped_no_anchor = []
skipped_redirect = []
skipped_dpr = []

for dirpath, dirnames, filenames in os.walk(ROOT):
    # Skip the new Digital PR pages
    if dirpath.startswith(EXCLUDE_PREFIX):
        skipped_dpr.append(dirpath)
        continue

    for fname in filenames:
        if fname != 'index.html':
            continue

        fpath = os.path.join(dirpath, fname)
        with open(fpath, 'r', encoding='utf-8') as f:
            content = f.read()

        # Skip redirect stubs (< 50 lines)
        if content.count('\n') < 50:
            skipped_redirect.append(fpath)
            continue

        # Already has Digital PR drawer section
        if ALREADY_DONE_MARKER in content:
            skipped_done.append(fpath)
            continue

        # Apply replacement
        if OLD in content:
            content = content.replace(OLD, NEW, 1)
            with open(fpath, 'w', encoding='utf-8') as f:
                f.write(content)
            updated.append(fpath)
        else:
            skipped_no_anchor.append(fpath)

print(f"\n✅ Updated:              {len(updated)}")
print(f"⏭  Already done:         {len(skipped_done)}")
print(f"⚠️  No anchor found:      {len(skipped_no_anchor)}")
print(f"↩️  Redirect stubs:       {len(skipped_redirect)}")
print(f"🆕 Digital PR pages:     {len(skipped_dpr)} dirs skipped")

if skipped_no_anchor:
    print("\nPages where anchor was not found:")
    for p in sorted(skipped_no_anchor):
        print(f"  {p.replace(ROOT, '')}")

# Spot-check
if updated:
    sample = updated[0]
    with open(sample, 'r', encoding='utf-8') as f:
        txt = f.read()
    ok = ALREADY_DONE_MARKER in txt
    print(f"\nSpot-check ({sample.replace(ROOT,'')}): Digital PR drawer present = {ok}")
