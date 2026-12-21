#!/usr/bin/env python3
"""Responsive images: measure, generate WebP width variants, and add srcset/sizes to <img> tags.

  python3 tools/build_responsive_images.py --measure   # render pages at 390 and 1366 wide, record each image's displayed width
  python3 tools/build_responsive_images.py --measure --only insights/blog/<slug>/index.html   # just the pages you changed (comma separated)
  python3 tools/build_responsive_images.py --build     # make variants under assets/images/r/ and patch the HTML
  python3 tools/build_responsive_images.py --check     # list <img> tags that should have srcset but do not

The measure step needs the site served locally (python3 -m http.server 8765 from the repo root) and Playwright.
Only JPG/PNG files at least 900 px wide get variants. Originals are never modified; the original stays as src
(the fallback) and as the largest srcset candidate. Safe to re-run: existing srcset/sizes are replaced.
Not covered: CSS background images and the Open Graph share cards.
"""
import asyncio, glob, json, os, re, sys
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SKIP_DIRS = ('_notes', 'tools', 'node_modules', '.git', '_includes')
MEASURE = os.path.join(ROOT, '_notes', 'responsive-measure.json')
OUT = os.path.join(ROOT, 'assets', 'images', 'r')
LADDER = [400, 640, 960, 1280, 1600]
MIN_NATURAL = 900
BASE = 'http://localhost:8765'
IMG_RE = re.compile(r'<img\b[^>]*>', re.I)


def page_files():
    out = []
    for p in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
        rel = os.path.relpath(p, ROOT)
        if rel.split(os.sep)[0] in SKIP_DIRS or rel == 'offline.html':
            continue
        h = open(p, encoding='utf-8', errors='ignore').read()
        if 'http-equiv="refresh"' in h.lower() and len(h) < 4000:
            continue
        out.append(p)
    return sorted(out)


def resolve(page, src):
    src = src.split('?')[0].split('#')[0]
    if src.startswith(('http:', 'https:', 'data:', '//')):
        return None
    if src.startswith('/'):
        return os.path.join(ROOT, src.lstrip('/'))
    return os.path.normpath(os.path.join(os.path.dirname(page), src))


def url_for(path):
    return '/' + os.path.relpath(path, ROOT).replace(os.sep, '/')


async def measure(only=None):
    from playwright.async_api import async_playwright
    pages = page_files()
    result = json.load(open(MEASURE)) if (only and os.path.exists(MEASURE)) else {}
    if only:
        wanted = {os.path.normpath(o) for o in only}
        pages = [p for p in pages if os.path.relpath(p, ROOT) in wanted]
        for p in pages:
            result.pop(os.path.relpath(p, ROOT).replace(os.sep, '/'), None)
    sem = asyncio.Semaphore(3)
    JS = """() => { document.querySelectorAll('img').forEach(i => { i.loading = 'eager'; });
      return [...document.querySelectorAll('img')].map(i => [i.getAttribute('src') || '', Math.round(i.getBoundingClientRect().width)]); }"""
    async with async_playwright() as p:
        b = await p.chromium.launch()

        async def one(page_path, width, ctx_cache):
            async with sem:
                ctx = await b.new_context(viewport={'width': width, 'height': 900})
                await ctx.add_init_script("try{localStorage.setItem('gh_cookies','accepted')}catch(e){}")
                await ctx.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
                pg = await ctx.new_page()
                rel = os.path.relpath(page_path, ROOT).replace(os.sep, '/')
                url = BASE + '/' + (rel[:-10] if rel.endswith('index.html') else rel)
                try:
                    await pg.goto(url, wait_until='load', timeout=30000)
                    await pg.wait_for_timeout(500)
                    await pg.evaluate("document.querySelectorAll('.reveal').forEach(e=>e.classList.add('visible'))")
                    data = await pg.evaluate(JS)
                    await pg.wait_for_timeout(300)
                    data = await pg.evaluate("() => [...document.querySelectorAll('img')].map(i => [i.getAttribute('src') || '', Math.round(i.getBoundingClientRect().width)])")
                except Exception as e:
                    print('measure failed', rel, e)
                    data = []
                await ctx.close()
                return rel, width, data

        tasks = [one(pp, w, None) for pp in pages for w in (390, 1366)]
        for i in range(0, len(tasks), 24):
            for rel, w, data in await asyncio.gather(*tasks[i:i + 24]):
                d = result.setdefault(rel, {})
                for src, wd in data:
                    cur = d.setdefault(src, {'390': 0, '1366': 0})
                    cur[str(w)] = max(cur[str(w)], wd)
            print(f'measured {min(i + 24, len(tasks))}/{len(tasks)}', flush=True)
        await b.close()
    os.makedirs(os.path.dirname(MEASURE), exist_ok=True)
    json.dump(result, open(MEASURE, 'w'), indent=0)
    print('saved', MEASURE)


def make_variants(path, needed):
    """Create WebP variants up to the width the page needs (2x for sharp screens). Returns [(url, width)]."""
    im = Image.open(path)
    nat = im.size[0]
    rel = os.path.relpath(path, os.path.join(ROOT, 'assets', 'images'))
    stem = os.path.splitext(rel)[0]
    cands = []
    top = min(nat, needed * 2)
    for w in LADDER:
        if w >= nat * 0.95:
            break
        cands.append(w)
        if w >= top:
            break
    out = []
    for w in cands:
        dest = os.path.join(OUT, f'{stem}-{w}.webp')
        if not os.path.exists(dest):
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            h = round(im.size[1] * w / nat)
            r = im.convert('RGBA' if im.mode in ('RGBA', 'LA', 'P') else 'RGB').resize((w, h), Image.LANCZOS)
            r.save(dest, 'WEBP', quality=78, method=4)
        out.append((url_for(dest), w))
    return out, nat


def sizes_attr(w390, w1366):
    m = max(w390, 1)
    d = max(w1366, 1)
    mob = '100vw' if m >= 0.88 * 390 else f'{m}px'
    desk = '100vw' if d >= 0.9 * 1366 else f'{d}px'
    if mob == desk:
        return mob
    return f'(max-width: 700px) {mob}, {desk}'


def build():
    meas = json.load(open(MEASURE))
    pages = page_files()
    stats = {'tags': 0, 'patched': 0, 'files': 0}
    cache = {}
    for pp in pages:
        rel = os.path.relpath(pp, ROOT).replace(os.sep, '/')
        m = meas.get(rel, {})
        html = open(pp, encoding='utf-8').read()

        def patch(mt):
            tag = mt.group(0)
            stats['tags'] += 1
            s = re.search(r'\ssrc="([^"]+)"', tag)
            if not s:
                return tag
            tag = re.sub(r'\s(?:srcset|sizes)="[^"]*"', '', tag)
            src = s.group(1)
            path = resolve(pp, src)
            if not path or os.path.splitext(path)[1].lower() not in ('.jpg', '.jpeg', '.png') or not os.path.exists(path):
                return tag
            if os.sep + 'r' + os.sep in path and path.startswith(OUT):
                return tag
            w = m.get(src)
            if not w:
                return tag
            w390, w1366 = w['390'], w['1366']
            if w390 == 0 and w1366 == 0:
                return tag
            if w390 == 0:
                w390 = w1366
            if w1366 == 0:
                w1366 = w390
            key = (path, max(w390, w1366))
            if key not in cache:
                try:
                    if Image.open(path).size[0] < MIN_NATURAL:
                        cache[key] = None
                    else:
                        cache[key] = make_variants(path, max(w390, w1366))
                except Exception as e:
                    print('skip', src, e)
                    cache[key] = None
            res = cache[key]
            if not res or not res[0]:
                return tag
            variants, nat = res
            cand = [f'{u} {wd}w' for u, wd in variants] + [f'{url_for(path)} {nat}w']
            attrs = f' srcset="{", ".join(cand)}" sizes="{sizes_attr(w390, w1366)}"'
            stats['patched'] += 1
            return tag[:s.end()] + attrs + tag[s.end():]

        new = IMG_RE.sub(patch, html)
        if new != html:
            open(pp, 'w', encoding='utf-8').write(new)
            stats['files'] += 1
    nvar = len(glob.glob(os.path.join(OUT, '**', '*.webp'), recursive=True))
    mb = sum(os.path.getsize(f) for f in glob.glob(os.path.join(OUT, '**', '*.webp'), recursive=True)) / 1e6
    print(stats, f'| variants on disk: {nvar} ({mb:.1f} MB)')


def check():
    meas = json.load(open(MEASURE)) if os.path.exists(MEASURE) else {}
    missing = 0
    for pp in page_files():
        html = open(pp, encoding='utf-8', errors='ignore').read()
        for mt in IMG_RE.finditer(html):
            tag = mt.group(0)
            s = re.search(r'\ssrc="([^"]+)"', tag)
            if not s or 'srcset=' in tag:
                continue
            path = resolve(pp, s.group(1))
            if path and os.path.exists(path) and path.lower().endswith(('.jpg', '.jpeg', '.png')):
                try:
                    if Image.open(path).size[0] >= MIN_NATURAL:
                        missing += 1
                        if missing <= 25:
                            print('no srcset:', os.path.relpath(pp, ROOT), s.group(1))
                except Exception:
                    pass
    print('large images without srcset:', missing)


if __name__ == '__main__':
    if '--measure' in sys.argv:
        only = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else None
        asyncio.run(measure(only))
    elif '--build' in sys.argv:
        build()
    elif '--check' in sys.argv:
        check()
    else:
        print(__doc__)
