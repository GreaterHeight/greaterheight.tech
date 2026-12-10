#!/usr/bin/env python3
"""Keep one standard <footer> on every real page.

Canonical footer = the one on /culture/ (used by most pages), with the tagline written without an em dash.
Run: python3 tools/sync_footer.py [--check]   (--check changes nothing; exits 1 if any page differs)
Skips redirect stubs and pages without the footer CSS (offline.html, 404 use their own minimal footer).
"""
import glob, os, re, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CHECK = '--check' in sys.argv
FT = re.compile(r'<footer>.*?</footer>', re.S)
def tidy(f):  # one tagline form everywhere
    f = re.sub(r'Lagos, Nigeria\s*(?:—|:|,)?\s*,?\s*serving the world\.', 'Lagos, Nigeria, serving the world.', f)
    return f
canon = tidy(FT.search(open('culture/index.html', encoding='utf-8').read()).group(0))
changed, skipped = [], []
for f in sorted(glob.glob('**/index.html', recursive=True) + ['index.html']):
    if f.startswith(('_', 'node_modules', 'tools')): continue
    s = open(f, encoding='utf-8', errors='ignore').read()
    if 'http-equiv="refresh"' in s: continue
    m = FT.search(s)
    if not m: skipped.append((f, 'no footer')); continue
    if '.footer-main' not in s: skipped.append((f, 'no footer CSS')); continue
    if m.group(0) != canon:
        changed.append(f)
        if not CHECK: open(f, 'w', encoding='utf-8').write(s[:m.start()] + canon + s[m.end():])
print(('would change ' if CHECK else 'changed ') + str(len(changed)) + ' pages')
for f in changed: print('  ', f)
for f, why in skipped: print('  skipped', f, why)
sys.exit(1 if CHECK and changed else 0)
