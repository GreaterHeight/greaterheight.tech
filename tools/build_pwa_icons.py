#!/usr/bin/env python3
"""Builds the app icons (PWA, home-screen, Apple touch) from the emblem.

Every icon gets a solid cream background (the site colour), so no phone fills a
transparent area with black. The emblem is scaled to leave a safe margin:
- icon-192/512.png        purpose "any"      emblem about 76% of the canvas
- icon-maskable-192/512   purpose "maskable" emblem about 56% (stays inside the 80% circle Android may crop to)
- apple-touch-icon.png    emblem about 70%, square and opaque (iOS rounds the corners itself)
Source: assets/images/logo/greaterheight-emblem.png (never modified).
Run: python3 tools/build_pwa_icons.py
"""
import os
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'assets/images/logo/greaterheight-emblem.png')
OUT = os.path.join(ROOT, 'assets/images/icons')
BG = (253, 250, 244, 255)  # #FDFAF4

def render(size, fill):
    em = Image.open(SRC).convert('RGBA')
    em = em.crop(em.getchannel('A').getbbox())
    scale = size * fill / max(em.size)
    em = em.resize((max(1, round(em.width * scale)), max(1, round(em.height * scale))), Image.LANCZOS)
    canvas = Image.new('RGBA', (size, size), BG)
    canvas.alpha_composite(em, ((size - em.width) // 2, (size - em.height) // 2))
    return canvas.convert('RGB')

JOBS = [('icon-192.png', 192, .76), ('icon-512.png', 512, .76),
        ('icon-maskable-192.png', 192, .56), ('icon-maskable-512.png', 512, .56),
        ('apple-touch-icon.png', 180, .70)]
for name, size, fill in JOBS:
    render(size, fill).save(os.path.join(OUT, name), optimize=True)
    print('wrote', name, size)
