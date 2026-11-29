#!/usr/bin/env python3
"""
Global updates to all existing pages (excluding the new Digital PR pages):
1. Add "Digital PR & Communication" to mega menu under Digital Marketing
2. Add "Digital PR & Communication" to mobile drawer under Digital Marketing
3. Add e-RP & Communication as 6th footer column
4. Update footer CSS to 6-column grid
"""
import os
import glob

BASE = "/home/claude/greaterheight.tech"

# ── TARGETS ──────────────────────────────────────────────────────────────────
all_html = glob.glob(f"{BASE}/**/*.html", recursive=True)
# Exclude the new Digital PR pages (they already have the updates)
html_files = [
    f for f in all_html
    if "digital-pr-communication" not in f
]

print(f"Found {len(html_files)} pages to update.")

# ── WHAT TO INSERT IN MEGA MENU ──────────────────────────────────────────────
# After the Personal Branding link in the mega panel
OLD_MEGA = '<li><a href="/what-we-do/marketing/personal-branding/">Personal Branding</a></li>'
NEW_MEGA = '''<li><a href="/what-we-do/marketing/personal-branding/">Personal Branding</a></li><li><a href="/what-we-do/digital-pr-communication/">Digital PR &amp; Communication</a></li>'''

# Some pages may use href without trailing slash
OLD_MEGA_NOSLASH = '<li><a href="/what-we-do/marketing/personal-branding">Personal Branding</a></li>'
NEW_MEGA_NOSLASH = '''<li><a href="/what-we-do/marketing/personal-branding">Personal Branding</a></li><li><a href="/what-we-do/digital-pr-communication/">Digital PR &amp; Communication</a></li>'''

# ── WHAT TO INSERT IN MOBILE DRAWER ─────────────────────────────────────────
# The mobile drawer has a Digital Marketing section. Let's add after the last
# Digital Marketing entry before the next drawer-sub-head or closing div.
# The pattern to find is in the drawer-sub div that contains "Digital Marketing"
# heading and "Personal Branding" link.
# We insert after the Personal Branding drawer link.
OLD_DRAWER = '''<a href="/what-we-do/marketing/personal-branding">Personal Branding</a>'''
NEW_DRAWER = '''<a href="/what-we-do/marketing/personal-branding">Personal Branding</a>
              <div class="drawer-sub-head">Digital PR &amp; Communication</div>
              <a href="/what-we-do/digital-pr-communication/">About e-RP</a>
              <a href="/what-we-do/digital-pr-communication/thought-leadership/">Thought Leadership</a>
              <a href="/what-we-do/digital-pr-communication/media-placement/">Media Placement</a>
              <a href="/what-we-do/digital-pr-communication/bundles/">PR Bundles</a>'''

# ── NEW e-RP FOOTER COLUMN ───────────────────────────────────────────────────
NEW_ERP_COLUMN = '''
      <!-- Col 5: e-RP & Communication -->
      <div>
        <div class="footer-col-head">e-RP &amp; Communication</div>
        <ul class="footer-col-list">
          <li><a href="/what-we-do/digital-pr-communication/">About e-RP</a></li>
          <li><a href="/what-we-do/digital-pr-communication/thought-leadership/">Thought Leadership</a></li>
          <li><a href="/what-we-do/digital-pr-communication/media-placement/">Media Placement &amp; Pricing</a></li>
          <li><a href="/what-we-do/digital-pr-communication/quarterly-retainer/">Quarterly Retainer</a></li>
          <li><a href="/what-we-do/digital-pr-communication/bundles/">Bundles</a></li>
          <li><a href="/what-we-do/digital-pr-communication/blog-network/">Blog Network</a></li>
          <li><a href="/what-we-do/digital-pr-communication/blog/">Blog and Articles</a></li>
        </ul>
      </div>

      <!-- Col 6: Clients + Industries -->'''

OLD_COL5 = '''      <!-- Col 5: Clients + Industries -->'''

# ── FOOTER CSS UPDATES ───────────────────────────────────────────────────────
# Multiple grid patterns exist — replace each with 6-col version
CSS_REPLACEMENTS = [
    # 5-col 190px variant (most common)
    (
        'grid-template-columns:190px 1fr 1.4fr 1.4fr 1fr;gap:2rem;',
        'grid-template-columns:190px 1fr 1.3fr 1.3fr 1fr 1fr;gap:1.5rem;'
    ),
    # 5-col variant with no space
    (
        'grid-template-columns:190px 1fr 1.4fr 1.4fr 1fr;gap:1.5rem;',
        'grid-template-columns:190px 1fr 1.3fr 1.3fr 1fr 1fr;gap:1.5rem;'
    ),
    # 5-col variant with 2rem gap only
    (
        '.footer-grid{display:grid;grid-template-columns:190px 1fr 1.4fr 1.4fr 1fr;gap:2rem;}',
        '.footer-grid{display:grid;grid-template-columns:190px 1fr 1.3fr 1.3fr 1fr 1fr;gap:1.5rem;}'
    ),
    # 1100px breakpoint — 5 col to 3 col → keep as 3 col (fine)
    (
        '@media(max-width:1100px){.footer-grid{grid-template-columns:1fr 1fr 1fr;}}',
        '@media(max-width:1200px){.footer-grid{grid-template-columns:1fr 1fr 1fr;}}'
    ),
]

# ── PROCESS FILES ─────────────────────────────────────────────────────────────
updated = 0
skipped = 0
errors = []

for filepath in html_files:
    try:
        with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
            original = f.read()

        content = original

        # --- MEGA MENU: Add Digital PR link ---
        if OLD_MEGA in content:
            content = content.replace(OLD_MEGA, NEW_MEGA, 1)
        elif OLD_MEGA_NOSLASH in content and 'digital-pr-communication' not in content:
            content = content.replace(OLD_MEGA_NOSLASH, NEW_MEGA_NOSLASH, 1)

        # --- MOBILE DRAWER: Add Digital PR section ---
        if OLD_DRAWER in content and 'digital-pr-communication' not in content:
            content = content.replace(OLD_DRAWER, NEW_DRAWER, 1)

        # --- FOOTER: Add e-RP column ---
        if OLD_COL5 in content and 'digital-pr-communication' not in content:
            content = content.replace(OLD_COL5, NEW_ERP_COLUMN, 1)

        # --- FOOTER CSS: 5-col → 6-col ---
        for old_css, new_css in CSS_REPLACEMENTS:
            if old_css in content:
                content = content.replace(old_css, new_css, 1)

        if content != original:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            updated += 1
        else:
            skipped += 1

    except Exception as e:
        errors.append((filepath, str(e)))

print(f"\n✓ Updated: {updated} files")
print(f"  Skipped (no match): {skipped} files")
if errors:
    print(f"\n✗ Errors ({len(errors)}):")
    for fp, err in errors[:10]:
        print(f"  {fp}: {err}")

# Quick spot check
print("\n── Spot check: home page mega menu ──")
with open(f"{BASE}/index.html") as f:
    idx = f.read()
print("  digital-pr-communication in mega:", 'digital-pr-communication' in idx)
print("  e-RP column in footer:", 'e-RP' in idx)
print("  6-col CSS:", '1.3fr 1fr 1fr' in idx or '1fr 1fr;gap:1.5rem' in idx or '1r 1fr 1fr;gap:1.5rem' in idx or '1.3fr 1.3fr 1fr 1fr' in idx)
