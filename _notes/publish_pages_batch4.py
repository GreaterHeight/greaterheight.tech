#!/usr/bin/env python3
"""Batch 4 (approved 12 Dec 2026): 'In short' answer box on 59 pages that the keyword map says need one. Idempotent.
Boxes live in _notes/batch4_boxes.py (40-60 words each)."""
import re, html, os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, '_notes')
from batch4_boxes import B
src = open('_notes/publish_pages_batch3.py', encoding='utf-8').read()
CSS = re.search(r'CSS = """(.*?)"""', src, re.S).group(1)
def answer_section(text):
    return ('  <section class="gh-answer-sec">\n    <div class="gh-inner">\n      <div class="answer-box">\n        <p class="answer-box-label">In short</p>\n'
            f'        <p>{html.escape(text, quote=False)}</p>\n      </div>\n    </div>\n  </section>\n\n')
# Page-specific places for pages whose first block is not a <section class="...hero...">
SPECIAL = {'/what-we-do/digital-pr-communication/': '  <div class="stats-band">',
           '/what-we-do/digital-pr-communication/bundles/': '  <section>\n    <div class="wrap">\n      <div class="section-head reveal">'}
for url, text in B.items():
    assert 40 <= len(text.split()) <= 60, url
    path = url.strip('/') + '/index.html'
    s = open(path, encoding='utf-8').read()
    if 'answer-box' in s: print('skip', url); continue
    a = s.index('<main') if '<main' in s else s.index('<body'); b = s.index('</main>') if '</main>' in s else len(s)
    m = s[a:b]
    if url in SPECIAL:
        k = SPECIAL[url]; assert m.count(k) >= 1, url; i = m.index(k)
        m = m[:i] + answer_section(text) + m[i:]
        if url == '/what-we-do/digital-pr-communication/': m = m.replace('<section class="gh-answer-sec">', '<section class="gh-answer-sec" style="padding-bottom:2.5rem;">', 1)
    else:
        secs = list(re.finditer(r'<section[^>]*>', m)); assert 'hero' in secs[0].group(0), url
        e = m.index('</section>', secs[0].start()) + len('</section>\n')
        m = m[:e] + '\n' + answer_section(text) + m[e:]
    s = s[:a] + m + s[b:]
    if 'id="gh-answer-faq"' not in s: s = s.replace('</head>', CSS + '</head>', 1)
    open(path, 'w', encoding='utf-8').write(s); print('done', url)
