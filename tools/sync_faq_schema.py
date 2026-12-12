#!/usr/bin/env python3
"""Keep FAQPage JSON-LD in step with the FAQ a visitor can actually see.

Rule: FAQPage markup may only describe questions and answers that are visible on the page.
For each real page this script reads the visible FAQ (accordion / faq-item patterns), then
  - rewrites the FAQPage block from it (or adds one if the page has a visible FAQ but no markup),
  - removes a FAQPage block when the page shows no FAQ (the removed Q&A is saved to _notes/ so it can be
    published as visible content later, then re-marked up by running this script again).
Run: python3 tools/sync_faq_schema.py [--check]   (--check changes nothing and exits 1 if anything is out of step)
"""
import glob, html, json, os, re, sys

CHECK = '--check' in sys.argv
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
LD = re.compile(r'(<script[^>]*application/ld\+json[^>]*>)(.*?)(</script>)', re.S)

def clean(x):
    x = re.sub(r'<svg.*?</svg>', '', x, flags=re.S)
    x = re.sub(r'<br\s*/?>', ' ', x)
    x = re.sub(r'<[^>]+>', ' ', x)
    return re.sub(r'\s+', ' ', html.unescape(x)).strip()

def visible_faq(s):
    """Read the FAQ a visitor can see: each question button paired with the answer panel that follows it."""
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(s, 'html.parser')
    for t in soup(['script', 'style', 'svg']): t.decompose()
    def cls(t, *names):
        c = ' '.join(t.get('class', []))
        return any(n in c for n in names)
    out, seen = [], set()
    # question element = a button inside a FAQ/accordion item; answer = the next sibling panel
    for btn in soup.find_all('button'):
        if not cls(btn, 'accordion-btn', 'faq-btn', 'faq-q'):
            continue
        for ic in btn.find_all(class_=re.compile('icon')): ic.decompose()
        q = re.sub(r'\s+', ' ', btn.get_text(' ')).strip().rstrip('+').strip()
        panel = btn.find_next_sibling(lambda t: t.name in ('div', 'section', 'p') and cls(t, 'accordion-body', 'faq-a', 'faq-panel', 'faq-body'))
        if not panel: continue
        a = re.sub(r'\s+', ' ', panel.get_text(' ')).strip()
        a = re.sub(r'\s+([.,;:!?])', r'\1', a)
        if q and a and q not in seen:
            seen.add(q); out.append((q, a))
    # native <details> accordions: <summary class="faq-q"> followed by a .faq-a panel
    for sm in soup.find_all('summary'):
        if not cls(sm, 'faq-q'):
            continue
        q = re.sub(r'\s+', ' ', sm.get_text(' ')).strip()
        panel = sm.find_next_sibling(lambda t: t.name in ('div', 'section', 'p') and cls(t, 'faq-a', 'faq-panel', 'faq-body'))
        if not panel: continue
        a = re.sub(r'\s+', ' ', panel.get_text(' ')).strip()
        a = re.sub(r'\s+([.,;:!?])', r'\1', a)
        if q and a and q not in seen:
            seen.add(q); out.append((q, a))
    return out

def faq_block(pairs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pairs]}

def find_faq_ld(s):
    """Return (match, parsed_json, item) for the block holding a FAQPage (standalone or inside @graph)."""
    for m in LD.finditer(s):
        try: j = json.loads(m.group(2))
        except Exception: continue
        items = j.get('@graph') if isinstance(j, dict) and '@graph' in j else [j]
        for it in items:
            if isinstance(it, dict) and it.get('@type') == 'FAQPage':
                return m, j, it
    return None, None, None

def dump(j):
    return json.dumps(j, ensure_ascii=False, indent=2)

def rewrite(s, m, j, it, want):
    """Replace (want dict) or remove (want None) the FAQPage item, keeping the rest of its block."""
    head, tail = m.group(1), m.group(3)
    if '@graph' in j:
        g = j['@graph']
        if want is None: g.remove(it)
        else:
            want = dict(want); want.pop('@context', None); g[g.index(it)] = want
        return s[:m.start()] + head + '\n' + dump(j) + '\n' + tail + s[m.end():]
    if want is None:
        return s[:m.start()].rstrip(' \t') + s[m.end():].lstrip('\n')
    return s[:m.start()] + head + '\n' + dump(want) + '\n' + tail + s[m.end():]

def main():
    global CHECK
    out_of_step = []
    removed = {}
    for f in sorted(glob.glob('**/index.html', recursive=True)) + ['index.html']:
        if f.startswith(('node_modules', '_')) or 'http-equiv="refresh"' in open(f, encoding='utf-8', errors='ignore').read(3000):
            continue
        s = open(f, encoding='utf-8').read()
        m, j, old = find_faq_ld(s)
        pairs = visible_faq(s)
        new = None
        if pairs:
            want = faq_block(pairs)
            cur = dict(old) if old else None
            cmp_want = dict(want); 
            if cur is not None: cur.pop('@context', None); cmp_want.pop('@context', None)
            if cur != cmp_want:
                out_of_step.append(f)
                if m: new = rewrite(s, m, j, old, want)
                else:
                    i = s.rfind('</head>')
                    new = s[:i] + '<script type="application/ld+json">\n' + dump(want) + '\n</script>\n' + s[i:]
        elif m:
            out_of_step.append(f)
            removed[f] = [(q['name'], q['acceptedAnswer']['text']) for q in old.get('mainEntity', [])]
            new = rewrite(s, m, j, old, None)
        if new is not None and not CHECK:
            open(f, 'w', encoding='utf-8').write(new)

    if removed and not CHECK:
        os.makedirs('_notes', exist_ok=True)
        p = '_notes/faq-markup-removed.json'
        prev = json.load(open(p)) if os.path.isfile(p) else {}
        prev.update({k: [{'q': q, 'a': a} for q, a in v] for k, v in removed.items()})
        json.dump(prev, open(p, 'w'), ensure_ascii=False, indent=1)
    print(('would change' if CHECK else 'changed'), len(out_of_step), 'pages;', len(removed), 'had markup without a visible FAQ')
    for f in out_of_step: print(' ', f)
    sys.exit(1 if (CHECK and out_of_step) else 0)


if __name__ == '__main__':
    main()
