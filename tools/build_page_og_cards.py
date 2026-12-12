#!/usr/bin/env python3
"""Build a 1200x630 branded social card for every non-article page.

Run from the repo root:  python3 tools/build_page_og_cards.py
Output: /assets/images/og/pages/<page-slug>.jpg   (slug = URL path with "/" -> "-", home = "home")
Then run:  python3 tools/sync_page_social_tags.py

Layout matches the article cards (tools/build_og_cards.py): logo badge top-left, forest panel
with the page's H1 and the domain. Pages that have a conventional hero photo
(assets/images/<path>/hero-bg.jpg or hero.jpg) use it behind the panel; the rest get a
brand-colour field. Needs Pillow and the Carlito font. Safe to re-run.
"""
import glob, html, os, re, subprocess
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
CREAM, FOREST, MINT = (253, 250, 244), (13, 61, 40), (151, 239, 201)
CR, TEAL, DEEP = (140, 13, 12), (30, 180, 150), (0, 90, 60)
SKIP_PREFIX = ('node_modules', '_')
ARTICLE = re.compile(r'(insights/blog|what-we-do/digital-pr-communication/blog)/[^/]+/index\.html$')  # articles use tools/build_og_cards.py
SKIP_FILES = {'offline.html', '404.html'}
SECTIONS = {
    'what-we-do': 'What we do', 'who-we-are': 'Who we are', 'insights': 'Insights',
    'partners': 'Partners', 'culture': 'Our culture', 'industries': 'Industries',
    'services': 'Engagement models', 'products': 'Products', 'legal': 'Legal',
    'case-studies': 'Case studies', 'how-we-do-it': 'How we do it', 'about': 'About',
    'why-nigeria': 'Why Nigeria', 'contact': 'Contact', 'who-we-serve': 'Who we serve',
}


def font(bold, size):
    path = subprocess.check_output(['fc-match', '-f', '%{file}', 'Carlito:bold' if bold else 'Carlito']).decode()
    return ImageFont.truetype(path, size)


def wrap(draw, text, f, maxw):
    lines, cur = [], ''
    for word in text.split():
        t = (cur + ' ' + word).strip()
        if draw.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = word
    return lines + [cur]


def page_files():
    out = []
    for p in sorted(glob.glob('**/*.html', recursive=True)):
        if p in SKIP_FILES or p.startswith(SKIP_PREFIX) or ARTICLE.match(p):
            continue
        s = open(p, encoding='utf-8', errors='ignore').read()
        if 'http-equiv="refresh"' in s:
            continue
        if not re.search(r'<h1[^>]*>', s):
            continue
        out.append((p, s))
    return out


def slug_for(path):
    d = os.path.dirname(path)
    return d.replace('/', '-') if d else 'home'


def h1_text(s):
    """The page H1; if it is a long sentence (over 70 chars) use the first segment of <title> instead."""
    m = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
    t = re.sub(r'<br\s*/?>', ' ', m.group(1))
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', t))).strip()
    if len(t) > 70:
        tm = re.search(r'<title>(.*?)</title>', s, re.S)
        if tm:
            seg = re.split(r'\s[|\u2013\u2014-]\s', html.unescape(tm.group(1)).strip())[0].strip()
            if 8 <= len(seg) <= 70:
                return seg
    return t


def hero_photo(path, s=''):
    """The page's hero photo: the conventional assets/images/<page>/hero-bg.jpg or hero.jpg, else the first existing
    image the page itself references with 'hero' in its file name (screenshots are skipped)."""
    d = os.path.dirname(path) or 'home'  # the home page's photo lives in assets/images/home/
    for name in ('hero-bg.jpg', 'hero.jpg'):
        c = f'assets/images/{d}/{name}'
        if os.path.exists(c):
            return c
    for ref in dict.fromkeys(re.findall(r'/assets/images/[^\s"\')]+?\.(?:jpg|jpeg|png)', s)):
        if 'hero' in os.path.basename(ref).lower() and 'screenshot' not in ref and os.path.exists('.' + ref):
            return ref.lstrip('/')
    return None


def cover(img):
    scale = max(W / img.width, H / img.height)
    img = img.resize((round(img.width * scale), round(img.height * scale)), Image.LANCZOS)
    x, y = (img.width - W) // 2, (img.height - H) // 2
    return img.crop((x, y, x + W, y + H))


def brand_field():
    """Forest field with a soft diagonal teal glow; no photo needed."""
    base = Image.new('RGB', (W, H), FOREST)
    px = base.load()
    for y in range(H):
        for x in range(W):
            t = max(0.0, 1 - ((W - x) * 0.9 + y * 1.4) / 1500)  # glow from the top-right corner
            if t > 0:
                a = t * t * 0.55
                px[x, y] = tuple(int(FOREST[i] + (DEEP[i] - FOREST[i]) * a * 1.6) for i in range(3))
    return base


def fit(draw, title, maxlines, sizes):
    for size in sizes:
        tf = font(True, size)
        lines = wrap(draw, title, tf, W - 112)
        if len(lines) <= maxlines:
            return tf, lines, size
    return tf, lines, size


def build(path, s, logo):
    title = h1_text(s)
    photo = hero_photo(path, s)
    base = (cover(Image.open(photo).convert('RGB')) if photo else brand_field()).convert('RGBA')
    d = ImageDraw.Draw(base)
    if photo:
        tf, lines, size = fit(d, title, 3, (54, 50, 46, 42, 38, 34))
    else:  # brand field: no photo to share the space, so the type can be much larger
        avail = H - 150 - 34 - 40 - 12 - 56  # room for the title lines below the logo
        for size in (84, 78, 72, 66, 60, 54, 50, 46, 42):
            tf = font(True, size)
            lines = wrap(d, title, tf, W - 112)
            if len(lines) * round(size * 1.14) <= avail:
                break
    lh = round(size * 1.14)
    section = SECTIONS.get(path.split('/')[0]) if '/' in path else None
    label_h = 40 if section else 0
    ph = 34 + label_h + len(lines) * lh + 12 + 28 + 28
    top = H - ph if photo else max(150, 120 + (H - 120 - ph) // 2)  # photo: panel at the bottom; field: centred under the logo
    if photo:
        base.alpha_composite(Image.new('RGBA', (W, ph), FOREST + (245,)), (0, top))
    d = ImageDraw.Draw(base)
    for x in range(W):
        t = x / (W - 1)
        d.line([(x, top), (x, top + 5)], fill=tuple(int(CR[i] + (TEAL[i] - CR[i]) * t) for i in range(3)) + (255,))
    y = top + 34
    if section:
        d.text((56, y), section, font=font(True, 26), fill=MINT)
        y += label_h
    for ln in lines:
        d.text((56, y), ln, font=tf, fill=(255, 255, 255))
        y += lh
    d.text((56, y + 12), 'greaterheight.tech', font=font(True, 26), fill=MINT)
    lw = 250
    lg = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
    pill = Image.new('RGBA', (lw + 44, lg.height + 28), (0, 0, 0, 0))
    ImageDraw.Draw(pill).rounded_rectangle([0, 0, pill.width - 1, pill.height - 1], radius=18, fill=CREAM + (240,))
    pill.alpha_composite(lg, (22, 14))
    base.alpha_composite(pill, (36, 32))
    out = f'assets/images/og/pages/{slug_for(path)}.jpg'
    base.convert('RGB').save(out, quality=86, optimize=True)
    return out, title, len(lines), size, bool(photo)


if __name__ == '__main__':
    os.makedirs('assets/images/og/pages', exist_ok=True)
    logo = Image.open('assets/images/logo/greaterheight-logo.png').convert('RGBA')
    n = photos = 0
    for path, s in page_files():
        out, title, nl, size, ph = build(path, s, logo)
        n += 1
        photos += ph
        if nl > 3 or size < 38:
            print(f'check wrap: {path}  ({nl} lines, {size}px)  "{title}"')
    print(f'built {n} page cards ({photos} with hero photo, {n - photos} brand field)')
