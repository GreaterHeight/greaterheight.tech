#!/usr/bin/env python3
"""Apply a {path: {title, description}} map to pages.

Updates <title>, meta description, og:title/og:description and
twitter:title/twitter:description together so they never drift apart.
Usage: tools/apply_meta.py meta.json   (keys are page folders, '' = home)
Fails loudly if a tag it must rewrite is missing.
"""
import json, re, sys, html, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def esc(s): return html.escape(s, quote=True).replace('&#x27;', "'")
def sub_meta(s, attr, key, value):
    pat = re.compile(r'(<meta\s+%s="%s"\s+content=")(.*?)("\s*/?>)' % (attr, re.escape(key)), re.S)
    new, n = pat.subn(lambda m: m.group(1) + esc(value) + m.group(3), s, count=1)
    return new, n
def main(path):
    data = json.load(open(path, encoding='utf-8')); errors = []; changed = 0
    for folder, v in data.items():
        f = os.path.join(ROOT, folder, 'index.html') if folder else os.path.join(ROOT, 'index.html')
        s = open(f, encoding='utf-8').read(); o = s
        if 'title' in v:
            s, n = re.subn(r'<title>.*?</title>', lambda m: '<title>%s</title>' % esc(v['title']), s, count=1, flags=re.S)
            if not n: errors.append((folder, 'title'))
            for attr, key in (('property', 'og:title'), ('name', 'twitter:title')):
                s, n = sub_meta(s, attr, key, v['title'])
                if not n: errors.append((folder, key))
        if 'description' in v:
            for attr, key in (('name', 'description'), ('property', 'og:description'), ('name', 'twitter:description')):
                s, n = sub_meta(s, attr, key, v['description'])
                if not n: errors.append((folder, key))
        if s != o: open(f, 'w', encoding='utf-8').write(s); changed += 1
    print('pages changed:', changed, '| errors:', errors)
    return 1 if errors else 0
if __name__ == '__main__': sys.exit(main(sys.argv[1]))
