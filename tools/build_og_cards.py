#!/usr/bin/env python3
"""Build a 1200x630 branded OG card for every article: its hero photo, the
GreaterHeight logo (transparent PNG on a cream badge), the article title and a brand rule.

Run from the repo root:  python3 tools/build_og_cards.py
Output: /assets/images/og/<article-slug>.jpg
Then run:  python3 tools/sync_og_images.py && python3 tools/validate_articles.py
Needs Pillow and the Carlito font (Lato-compatible).
"""
import glob, html, os, re, subprocess
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
CREAM, FOREST, MINT = (253, 250, 244), (13, 61, 40), (151, 239, 201)
CR, TEAL = (140, 13, 12), (30, 180, 150)
FILES = sorted(glob.glob('insights/blog/*/index.html') +
               glob.glob('what-we-do/digital-pr-communication/blog/*/index.html'))

def font(bold, size):
    path = subprocess.check_output(['fc-match', '-f', '%{file}', 'Carlito:bold' if bold else 'Carlito']).decode()
    return ImageFont.truetype(path, size)

def wrap(draw, text, f, maxw):
    lines, cur = [], ''
    for word in text.split():
        t = (cur + ' ' + word).strip()
        if draw.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = word
    return lines + [cur]

logo = Image.open('assets/images/logo/greaterheight-logo.png').convert('RGBA')
os.makedirs('assets/images/og', exist_ok=True)
for f in FILES:
    h = open(f, encoding='utf-8').read()
    slug = f.split('/')[-2]
    title = html.unescape(re.sub(r'<[^>]+>', '', re.search(r'<h1[^>]*>(.*?)</h1>', h, re.S).group(1))).strip()
    title = re.sub(r'\s+', ' ', title)
    src = re.search(r'src="([^"]+)"', re.search(r'<img[^>]*class="article-hero-img"[^>]*>', h, re.S).group(0)).group(1)
    base = Image.open('.' + src).convert('RGB')
    scale = max(W / base.width, H / base.height)
    base = base.resize((round(base.width * scale), round(base.height * scale)), Image.LANCZOS)
    base = base.crop(((base.width - W) // 2, (base.height - H) // 2, (base.width - W) // 2 + W, (base.height - H) // 2 + H)).convert('RGBA')
    d = ImageDraw.Draw(base)
    # fit the title in at most 3 lines
    for size in (50, 46, 42, 38, 34):
        tf = font(True, size); lines = wrap(d, title, tf, W - 112)
        if len(lines) <= 3: break
    lh = round(size * 1.16)
    ph = 34 + len(lines) * lh + 12 + 28 + 28
    top = H - ph
    panel = Image.new('RGBA', (W, ph), FOREST + (245,))
    base.alpha_composite(panel, (0, top))
    d = ImageDraw.Draw(base)
    for x in range(W):
        t = x / (W - 1); d.line([(x, top), (x, top + 5)], fill=tuple(int(CR[i] + (TEAL[i] - CR[i]) * t) for i in range(3)) + (255,))
    y = top + 34
    for ln in lines:
        d.text((56, y), ln, font=tf, fill=(255, 255, 255)); y += lh
    d.text((56, y + 12), 'greaterheight.tech', font=font(True, 26), fill=MINT)
    # logo badge (transparent logo on a cream pill)
    lw = 250; lg = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
    pill = Image.new('RGBA', (lw + 44, lg.height + 28), (0, 0, 0, 0))
    ImageDraw.Draw(pill).rounded_rectangle([0, 0, pill.width - 1, pill.height - 1], radius=18, fill=CREAM + (240,))
    pill.alpha_composite(lg, (22, 14))
    base.alpha_composite(pill, (36, 32))
    base.convert('RGB').save(f'assets/images/og/{slug}.jpg', quality=88, optimize=True)
    print('built', slug, f'({len(lines)} lines, {size}px)')
