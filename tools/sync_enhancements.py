#!/usr/bin/env python3
"""Link the shared enhancements (dark mode, theme and language controls, print styles,
click-to-load maps and video) into every real page. Safe to run repeatedly.

Adds, per page:
  * in <head> (before </head>): an early theme script and the stylesheet link
  * before </body>: the shared script
Redirect stubs are skipped. Run with --check to list pages that are out of date without writing.
"""
import os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SKIP_DIRS = {'_notes', 'tools', 'node_modules', '.git', 'assets', '_includes', '_site'}

HEAD_MARK = '<!-- gh-enhancements:head -->'
BODY_MARK = '<!-- gh-enhancements:body -->'
HEAD_BLOCK = (
    HEAD_MARK + '\n'
    '<script>try{var t=localStorage.getItem("gh_theme");if(!t&&window.matchMedia&&matchMedia("(prefers-color-scheme: dark)").matches)t="dark";if(t==="dark"||t==="light")document.documentElement.setAttribute("data-theme",t);}catch(e){}</script>\n'
    '<link rel="stylesheet" href="/assets/css/enhancements.css">\n'
    '<!-- /gh-enhancements:head -->\n'
)
BODY_BLOCK = BODY_MARK + '\n<script src="/assets/js/enhancements.js"></script>\n<!-- /gh-enhancements:body -->\n'

HEAD_RE = re.compile(re.escape(HEAD_MARK) + r'.*?<!-- /gh-enhancements:head -->\n?', re.S)
BODY_RE = re.compile(re.escape(BODY_MARK) + r'.*?<!-- /gh-enhancements:body -->\n?', re.S)


def pages():
    for dp, dns, fns in os.walk(ROOT):
        dns[:] = [d for d in dns if d not in SKIP_DIRS and not d.startswith('.')]
        for fn in fns:
            if fn.endswith('.html'):
                yield os.path.join(dp, fn)


def is_stub(html):
    return 'http-equiv="refresh"' in html.lower() and len(html) < 4000


def process(path, write=True):
    with open(path, encoding='utf-8') as f:
        html = f.read()
    if is_stub(html) or '</head>' not in html or '</body>' not in html:
        return None
    if HEAD_BLOCK in html and BODY_BLOCK in html:
        return False  # already linked; leave other head blocks (such as hreflang) where they are
    new = HEAD_RE.sub('', html)
    new = BODY_RE.sub('', new)
    new = new.replace('</head>', HEAD_BLOCK + '</head>', 1)
    idx = new.rfind('</body>')
    new = new[:idx] + BODY_BLOCK + new[idx:]
    if new != html and write:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(new)
    return new != html


def main():
    check = '--check' in sys.argv
    changed = skipped = 0
    for p in pages():
        r = process(p, write=not check)
        if r is None:
            skipped += 1
        elif r:
            changed += 1
            if check:
                print('out of date:', os.path.relpath(p, ROOT))
    print(f'{"would change" if check else "changed"}: {changed} | skipped (stubs): {skipped}')
    return 1 if (check and changed) else 0


if __name__ == '__main__':
    sys.exit(main())
