#!/usr/bin/env python3
"""Build the dark-mode override block in assets/css/enhancements.css.

Pages carry their own inline <style>. Most colours use shared variables (flipped in
enhancements.css), but some rules hard-code light backgrounds or dark text. This tool scans
every real page, finds those rules, and writes matching dark-mode overrides between the
markers GENERATED-DARK-START / GENERATED-DARK-END. Re-run after changing page styles.
"""
import os, re, sys, glob

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CSS = os.path.join(ROOT, 'assets', 'css', 'enhancements.css')
START, END = '/* GENERATED-DARK-START */', '/* GENERATED-DARK-END */'
SKIP = ('_notes', 'tools', 'node_modules', '.git', 'assets', '_includes')

NAMED = {'white': (255, 255, 255)}


def parse_color(v):
    v = v.strip().lower()
    if v in NAMED:
        return NAMED[v], 1.0
    m = re.fullmatch(r'#([0-9a-f]{3}|[0-9a-f]{6})', v)
    if m:
        h = m.group(1)
        if len(h) == 3:
            h = ''.join(c * 2 for c in h)
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)), 1.0
    m = re.fullmatch(r'rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*([\d.]+)\s*)?\)', v)
    if m:
        return (int(m.group(1)), int(m.group(2)), int(m.group(3))), float(m.group(4) or 1)
    return None, None


def lum(rgb):
    r, g, b = [c / 255 for c in rgb]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


LIGHT_VARS = {'var(--white)', 'var(--cream)', 'var(--light)', 'var(--teal-lite)', 'var(--teal-pale)', 'var(--cr-lite)', 'var(--cr-pale)'}
DARK_TEXT_VARS = {'var(--forest)', 'var(--forest-deep)', 'var(--wine)', 'var(--bg-dark)'}


def blocks(css):
    """Yield (selector, declarations) for rules, descending into @media/@supports."""
    i, n = 0, len(css)
    while i < n:
        j = css.find('{', i)
        if j < 0:
            break
        head = css[i:j].strip()
        depth, k = 1, j + 1
        while k < n and depth:
            if css[k] == '{':
                depth += 1
            elif css[k] == '}':
                depth -= 1
            k += 1
        body = css[j + 1:k - 1]
        if head.startswith('@media') or head.startswith('@supports'):
            yield from blocks(body)
        elif not head.startswith('@'):
            yield head, body
        i = k


def decls(body):
    out = {}
    for part in body.split(';'):
        if ':' in part:
            k, v = part.split(':', 1)
            v = v.strip().replace('!important', '').strip()
            v = re.sub(r'var\((--[\w-]+)\s*,\s*(?:[^()]|\([^()]*\))*\)', r'var(\1)', v)
            out[k.strip().lower()] = v
    return out


def overrides_for(d):
    out = []
    bg = d.get('background-color') or d.get('background')
    if bg and 'gradient' not in bg and 'url(' not in bg:
        first = bg.split()[0] if bg.split() else bg
        cand = bg if bg.startswith('rgb') else first
        rgb, a = parse_color(cand)
        if (rgb and a >= 0.5 and lum(rgb) > 0.78) or cand in LIGHT_VARS:
            out.append('background:var(--bg-card)')
    col = d.get('color')
    if col:
        rgb, a = parse_color(col)
        if (rgb and a >= 0.7 and lum(rgb) < 0.4) or col in DARK_TEXT_VARS:
            out.append('color:var(--txt)')
    for prop in ('border-color', 'border', 'border-bottom', 'border-top', 'border-left', 'border-right'):
        v = d.get(prop)
        m = re.search(r'#[0-9a-fA-F]{3,6}\b', v or '')
        if m:
            rgb, _ = parse_color(m.group(0))
            if rgb and lum(rgb) > 0.8:
                out.append(prop + '-color:var(--border)' if prop != 'border-color' else 'border-color:var(--border)')
    return out


def overrides_for(d):
    out = []
    bg = d.get('background-color') or d.get('background')
    if bg and 'gradient' not in bg and 'url(' not in bg:
        first = bg.split()[0] if bg.split() else bg
        cand = bg if bg.startswith('rgb') else first
        rgb, a = parse_color(cand)
        if (rgb and a >= 0.5 and lum(rgb) > 0.78) or cand in LIGHT_VARS:
            out.append('background:var(--bg-card)')
    col = d.get('color')
    if col:
        rgb, a = parse_color(col)
        if (rgb and a >= 0.7 and lum(rgb) < 0.4) or col in DARK_TEXT_VARS:
            out.append('color:var(--txt)')
    for prop in ('border-color', 'border', 'border-bottom', 'border-top', 'border-left', 'border-right'):
        v = d.get(prop)
        if v:
            m = re.search(r'#[0-9a-fA-F]{3,6}\b', v)
            if m:
                rgb, _ = parse_color(m.group(0))
                if rgb and lum(rgb) > 0.8 and prop != 'border-color' and not v.startswith('0'):
                    out.append(prop.replace('border-color', 'border-color') + ':1px solid var(--border)' if prop != 'border-color' else 'border-color:var(--border)')
                elif rgb and lum(rgb) > 0.8:
                    out.append('border-color:var(--border)')
    return out


def main():
    rules = {}
    conflicts = {}
    pages = [p for p in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True)
             if not any(('/' + s + '/') in p.replace(ROOT, '') for s in SKIP)]
    for p in pages:
        html = open(p, encoding='utf-8', errors='ignore').read()
        if 'http-equiv="refresh"' in html.lower() and len(html) < 4000:
            continue
        css = '\n'.join(re.findall(r'<style[^>]*>(.*?)</style>', html, re.S))
        css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
        for sel, body in blocks(css):
            d = decls(body)
            ov = overrides_for(d)
            has_bg = any(k in d for k in ('background', 'background-color'))
            has_col = 'color' in d
            for s in [x.strip() for x in sel.split(',') if x.strip()]:
                # remember where the same selector sets a background/colour that must NOT flip
                if has_bg and not any(o.startswith('background') for o in ov):
                    conflicts.setdefault(s, set()).add('background')
                if has_col and not any(o.startswith('color') for o in ov):
                    conflicts.setdefault(s, set()).add('color')
            if not ov:
                continue
            for s in [x.strip() for x in sel.split(',') if x.strip()]:
                if s.startswith(('html', ':root', '@', '*', 'body')) or 'data-theme' in s:
                    if not s.startswith('body'):
                        continue
                key = s
                rules.setdefault(key, set()).update(ov)
    lines = []
    for sel in sorted(rules):
        keep = [o for o in rules[sel] if o.split(':')[0] not in conflicts.get(sel, ())]
        if not keep:
            continue
        props = ';'.join(sorted(keep))
        # one background and one colour per selector
        lines.append(f'html[data-theme="dark"] {sel}{{{props}}}')
    block = START + '\n' + '\n'.join(lines) + '\n' + END
    css = open(CSS, encoding='utf-8').read()
    if START in css:
        css = re.sub(re.escape(START) + r'.*?' + re.escape(END), lambda m: block, css, flags=re.S)
    else:
        marker = '/* ── Print'
        css = css.replace(marker, block + '\n\n' + marker, 1)
    open(CSS, 'w', encoding='utf-8').write(css)
    print(f'{len(lines)} dark overrides from {len(pages)} pages; css {len(css)//1024} KB')


if __name__ == '__main__':
    main()
