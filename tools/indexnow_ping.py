#!/usr/bin/env python3
"""Tell IndexNow-supporting search engines (Bing, Yandex, Naver, Seznam and others) about the URLs in sitemap.xml.
Google does not use IndexNow; submit the sitemap in Search Console for Google.
Run from anywhere with internet access after a deploy:  python3 tools/indexnow_ping.py
Pass --changed to send only URLs whose pages changed in the last commit."""
import re, sys, json, subprocess, urllib.request
HOST = 'greaterheight.tech'
KEY = '9b829a657133072428adc0d31472966d'
urls = re.findall(r'<loc>([^<]+)</loc>', open('sitemap.xml', encoding='utf-8').read())
if '--changed' in sys.argv:
    files = subprocess.run(['git', 'diff', '--name-only', 'HEAD~1', 'HEAD'], capture_output=True, text=True).stdout.split()
    keep = set()
    for f in files:
        if f.endswith('index.html'):
            keep.add(f'https://{HOST}/' + f[:-len('index.html')])
    urls = [u for u in urls if u in keep] or urls[:0]
    if not urls: print('nothing to ping'); sys.exit(0)
body = json.dumps({'host': HOST, 'key': KEY, 'keyLocation': f'https://{HOST}/{KEY}.txt', 'urlList': urls[:10000]}).encode()
req = urllib.request.Request('https://api.indexnow.org/indexnow', data=body, headers={'Content-Type': 'application/json; charset=utf-8'})
try:
    with urllib.request.urlopen(req, timeout=30) as r: print('IndexNow', r.status, len(urls), 'URLs')
except Exception as ex: print('IndexNow failed:', ex); sys.exit(1)
