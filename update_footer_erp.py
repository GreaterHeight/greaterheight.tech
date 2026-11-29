#!/usr/bin/env python3
"""Add e-RP & Communication column to all existing pages' footers."""
import os, glob

BASE = "/home/claude/greaterheight.tech"
all_html = glob.glob(f"{BASE}/**/*.html", recursive=True)
html_files = [f for f in all_html if "digital-pr-communication" not in f]
print(f"Found {len(html_files)} pages to update.")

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

OLD_COL5 = '      <!-- Col 5: Clients + Industries -->'

updated = 0
skipped = 0

for filepath in html_files:
    try:
        with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
            original = f.read()

        content = original

        # Add e-RP column if not already present
        if 'e-RP' not in content and OLD_COL5 in content:
            content = content.replace(OLD_COL5, NEW_ERP_COLUMN, 1)

        if content != original:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            updated += 1
        else:
            skipped += 1

    except Exception as e:
        print(f"ERROR: {filepath}: {e}")

print(f"\n✓ Updated: {updated} files")
print(f"  Skipped: {skipped} files")

# Verify home page
with open(f"{BASE}/index.html") as f:
    idx = f.read()
print(f"\nHome page — e-RP present: {'e-RP' in idx}")
print(f"Home page — digital-pr-communication in mega: {idx.count('digital-pr-communication') > 0}")
