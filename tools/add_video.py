#!/usr/bin/env python3
"""Turn a card on the Videos page into a click-to-load player, and add VideoObject schema.

Examples
  python3 tools/add_video.py --title "What is an AI-Augmented" --youtube dQw4w9WgXcQ \
      --poster /assets/images/insights/videos/ai-team.jpg --date 2026-11-02 --duration PT28M
  python3 tools/add_video.py --title "Discovery Sprints" --src /assets/videos/discovery.mp4 \
      --poster /assets/images/insights/videos/discovery.jpg --date 2026-11-09

--title    part of the card heading (must match exactly one card)
--youtube  the YouTube video ID (the part after v=). Played from youtube-nocookie.com only after a click.
--src      a video file on this site (MP4), played with the browser's own player after a click.
--poster   optional image on this site shown before play (never loaded from YouTube).
--date     upload date, YYYY-MM-DD. Needed, with --poster, for VideoObject schema.
--duration optional ISO 8601 duration, for example PT28M.
--page     page to edit (default insights/videos/index.html).
Run the usual sync tools afterwards (sync_enhancements.py is already linked on the page).
Never invent an ID or a date: use the real values from the video.
"""
import argparse, html as H, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SITE = 'https://greaterheight.tech'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--title', required=True)
    ap.add_argument('--youtube')
    ap.add_argument('--src')
    ap.add_argument('--poster')
    ap.add_argument('--date')
    ap.add_argument('--duration')
    ap.add_argument('--page', default='insights/videos/index.html')
    a = ap.parse_args()
    if bool(a.youtube) == bool(a.src):
        sys.exit('give exactly one of --youtube or --src')
    if a.youtube and not re.fullmatch(r'[A-Za-z0-9_-]{6,20}', a.youtube):
        sys.exit('that does not look like a YouTube video ID')
    if a.src and not (a.src.startswith('/') and os.path.exists(os.path.join(ROOT, a.src.lstrip('/')))):
        sys.exit('--src must be a path on this site that exists, such as /assets/videos/name.mp4')
    if a.poster and not os.path.exists(os.path.join(ROOT, a.poster.lstrip('/'))):
        sys.exit('--poster file not found')

    path = os.path.join(ROOT, a.page)
    page = open(path, encoding='utf-8').read()
    cards = list(re.finditer(r'<div class="video-card">.*?</div>\s*</div>', page, re.S))
    hit = [m for m in cards if a.title.lower() in re.sub(r'<[^>]+>', '', re.search(r'<h3>(.*?)</h3>', m.group(0), re.S).group(1)).lower()]
    if len(hit) != 1:
        sys.exit(f'{len(hit)} cards match "{a.title}"; make --title more specific')
    card = hit[0].group(0)
    title = H.unescape(re.sub(r'<[^>]+>', '', re.search(r'<h3>(.*?)</h3>', card, re.S).group(1))).strip()
    desc = H.unescape(re.sub(r'<[^>]+>', '', re.search(r'<p>(.*?)</p>', card, re.S).group(1))).strip()

    thumb = re.search(r'<a href="[^"]*"[^>]*class="video-thumb"([^>]*)>.*?</a>', card, re.S) or \
            re.search(r'<div class="[^"]*gh-video[^"]*"[^>]*>.*?</div>\s*(?=<div class="video-card-body">)', card, re.S)
    if not thumb:
        sys.exit('could not find the thumbnail block in that card')
    style = re.search(r'style="([^"]*)"', thumb.group(0))
    style_attr = f' style="{style.group(1)}"' if style else ''
    attrs = ' data-youtube="%s"' % a.youtube if a.youtube else ' data-src="%s"' % a.src
    if a.poster:
        attrs += f' data-poster="{a.poster}"'
    attrs += f' data-title="{H.escape(title, quote=True)}"'
    fallback = (f'https://www.youtube.com/watch?v={a.youtube}' if a.youtube else a.src)
    player = (f'<div class="video-thumb gh-video"{attrs}{style_attr}>\n'
              f'            <button type="button" class="gh-video-play" aria-label="Play video: {H.escape(title, quote=True)}">'
              f'<span class="gh-play-disc"><svg viewBox="0 0 24 24" aria-hidden="true"><polygon points="5,3 19,12 5,21"/></svg></span></button>\n'
              f'            <noscript><a href="{fallback}" rel="noopener">Watch: {H.escape(title)}</a></noscript>\n'
              f'          </div>')
    new_card = card.replace(thumb.group(0), player, 1)
    page = page.replace(card, new_card, 1)

    # VideoObject schema (needs poster and date; skipped otherwise)
    vid_id = a.youtube or os.path.splitext(os.path.basename(a.src))[0]
    page = re.sub(r'<script type="application/ld\+json" data-video="%s">.*?</script>\n?' % re.escape(vid_id), '', page, flags=re.S)
    if a.poster and a.date:
        obj = {'@context': 'https://schema.org', '@type': 'VideoObject', 'name': title, 'description': desc,
               'thumbnailUrl': SITE + a.poster, 'uploadDate': a.date,
               'publisher': {'@type': 'Organization', 'name': 'GreaterHeight Technologies Limited'}}
        if a.duration:
            obj['duration'] = a.duration
        if a.youtube:
            obj['embedUrl'] = f'https://www.youtube.com/embed/{a.youtube}'
        else:
            obj['contentUrl'] = SITE + a.src
        tag = f'<script type="application/ld+json" data-video="{vid_id}">{json.dumps(obj, ensure_ascii=False)}</script>\n'
        page = page.replace('</head>', tag + '</head>', 1)
        print('VideoObject schema added')
    else:
        print('note: schema skipped (needs both --poster and --date)')
    open(path, 'w', encoding='utf-8').write(page)
    print('player added to:', title)


if __name__ == '__main__':
    main()
