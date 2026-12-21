#!/usr/bin/env python3
"""Wire every page with a search overlay to the shared search (assets/js/site-search.js + search-index.js).

- strips the per-page inline SEARCH_INDEX arrays (they went stale and were different on every page)
- adds the two shared script tags before </body>
Idempotent. Run: python3 tools/sync_search.py [--check]
"""
import glob, os, re, sys
CHECK = '--check' in sys.argv
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TAGS = '<script src="/assets/js/search-index.js" defer></script>\n<script src="/assets/js/site-search.js" defer></script>\n'
ARR = re.compile(r'(var\s+SEARCH_INDEX\s*=\s*)\[.*?\n\s*\];', re.S)
todo = []
for f in sorted(glob.glob('**/*.html', recursive=True)):
    if f.startswith(('node_modules', '_', 'fr/')): continue
    s = open(f, encoding='utf-8', errors='ignore').read()
    if 'id="search-overlay"' not in s or 'http-equiv="refresh"' in s[:4000]: continue
    n = ARR.sub(r'\1[];', s)
    if '/assets/js/site-search.js' not in n:
        i = n.rfind('</body>')
        n = n[:i] + TAGS + n[i:]
    if n != s:
        todo.append(f)
        if not CHECK: open(f, 'w', encoding='utf-8').write(n)
print(('would change' if CHECK else 'changed'), len(todo), 'pages')
sys.exit(1 if (CHECK and todo) else 0)
