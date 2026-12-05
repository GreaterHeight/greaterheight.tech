#!/usr/bin/env python3
"""
add_pwa_tags.py — inject PWA head/body tags into every HTML page.

Changes made to each file:
  1. <link rel="manifest" href="/site.webmanifest"> — added if absent
  2. <meta name="theme-color" content="#003020"> — added if absent;
     updated if present with a different value
  3. <link rel="apple-touch-icon" href="/assets/images/icons/apple-touch-icon.png">
     — replaces any existing apple-touch-icon or adds if absent
  4. SW registration <script> — added before </body> if absent
"""

import os
import re
import sys

ROOT = '/home/claude/greaterheight.tech'

MANIFEST_TAG  = '<link rel="manifest" href="/site.webmanifest">'
THEME_TAG     = '<meta name="theme-color" content="#003020">'
TOUCH_TAG     = '<link rel="apple-touch-icon" href="/assets/images/icons/apple-touch-icon.png">'

SW_SCRIPT = """\
<script>
if ('serviceWorker' in navigator) {
  window.addEventListener('load', function () {
    navigator.serviceWorker.register('/sw.js');
  });
}
</script>"""

def process(path):
    with open(path, 'r', encoding='utf-8', errors='replace') as f:
        html = f.read()

    original = html
    changed  = False

    # ── 1. Manifest link ──────────────────────────────────────────
    if 'rel="manifest"' not in html:
        # Insert after <link rel="canonical"...> if present, else before </head>
        if '<link rel="canonical"' in html:
            html = re.sub(
                r'(<link rel="canonical"[^>]*>)',
                r'\1\n' + MANIFEST_TAG,
                html, count=1
            )
        else:
            html = html.replace('</head>', MANIFEST_TAG + '\n</head>', 1)
        changed = True

    # ── 2. Theme-color ────────────────────────────────────────────
    if 'name="theme-color"' not in html:
        # Insert right after <meta name="viewport"...> or before </head>
        if 'name="viewport"' in html:
            html = re.sub(
                r'(<meta name="viewport"[^>]*>)',
                r'\1\n' + THEME_TAG,
                html, count=1
            )
        else:
            html = html.replace('</head>', THEME_TAG + '\n</head>', 1)
        changed = True
    else:
        # Update any incorrect value
        html_new = re.sub(
            r'<meta name="theme-color" content="[^"]*"',
            '<meta name="theme-color" content="#003020"',
            html
        )
        if html_new != html:
            html = html_new
            changed = True

    # ── 3. Apple touch icon ───────────────────────────────────────
    if 'rel="apple-touch-icon"' in html:
        # Replace existing reference
        html_new = re.sub(
            r'<link rel="apple-touch-icon"[^>]*>',
            TOUCH_TAG,
            html
        )
        if html_new != html:
            html = html_new
            changed = True
    else:
        # Add after favicon link or before </head>
        if 'rel="icon"' in html:
            html = re.sub(
                r'(<link rel="(?:icon|shortcut icon)"[^>]*>)(?!\s*<link rel="apple-touch-icon")',
                lambda m: m.group(0),   # will add after last icon link below
                html, count=1
            )
            # Add after last <link rel="icon"...> or <link rel="shortcut icon"...>
            html = re.sub(
                r'(<link rel="(?:shortcut icon|icon)"[^>]*>)(?![\s\S]*<link rel="apple-touch-icon")',
                r'\1\n' + TOUCH_TAG,
                html, count=1
            )
        else:
            html = html.replace('</head>', TOUCH_TAG + '\n</head>', 1)
        changed = True

    # ── 4. SW registration ────────────────────────────────────────
    if 'serviceWorker' not in html:
        html = html.replace('</body>', SW_SCRIPT + '\n</body>', 1)
        changed = True

    if changed:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(html)
        return True
    return False

updated = 0
skipped = 0
errors  = []

for dirpath, dirnames, filenames in os.walk(ROOT):
    # Skip hidden dirs and node_modules
    dirnames[:] = [d for d in dirnames if not d.startswith('.') and d != 'node_modules']
    for fname in filenames:
        if not fname.endswith('.html'):
            continue
        path = os.path.join(dirpath, fname)
        try:
            if process(path):
                rel = os.path.relpath(path, ROOT)
                print(f'  updated  {rel}')
                updated += 1
            else:
                skipped += 1
        except Exception as e:
            errors.append((path, str(e)))

print(f'\nDone: {updated} updated, {skipped} already-current, {len(errors)} errors.')
if errors:
    for p, e in errors:
        print(f'  ERROR  {p}: {e}', file=sys.stderr)
