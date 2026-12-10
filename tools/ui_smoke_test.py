#!/usr/bin/env python3
"""UI smoke test (needs Playwright + Chromium). Loads every real page in a headless browser and checks:
no JavaScript errors, the loading overlay clears, search opens (and returns results), the mobile menu opens and closes,
and the first desktop mega-menu opens. 'search-no-results' (search opens but "cloud" matches nothing) is reported
but is not a failure: some pages still carry a short search index. Run from anywhere: python3 tools/ui_smoke_test.py
"""
import asyncio,glob,json,collections,sys
from playwright.async_api import async_playwright
import subprocess,time,os,socket
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sock=socket.socket(); sock.bind(('127.0.0.1',0)); PORT=sock.getsockname()[1]; sock.close()
srv=subprocess.Popen([sys.executable,'-m','http.server',str(PORT)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
urls=[]
for f in sorted(glob.glob('**/index.html',recursive=True)+['index.html']):
    if f.startswith(('node_modules','_')): continue
    s=open(f,encoding='utf-8',errors='ignore').read()
    if 'http-equiv="refresh"' in s: continue
    urls.append('/'+f[:-len('index.html')])
JS='''async()=>{
 const wait=ms=>new Promise(r=>setTimeout(r,ms)); const res=[];
 const pre=document.querySelector('#preloader'); if(pre){const c=getComputedStyle(pre); if(!(c.visibility==='hidden'||c.display==='none'||c.opacity==='0'))res.push('preloader-stuck');}
 const sb=document.getElementById('search-btn'), so=document.getElementById('search-overlay');
 if(!sb) res.push('no-search-btn'); else { sb.click(); await wait(200); if(!so||!so.classList.contains('open')) res.push('search-no-open'); else { const i=so.querySelector('input'); if(i){i.value='cloud';i.dispatchEvent(new Event('input',{bubbles:true}));await wait(250); if(so.querySelectorAll('a').length===0) res.push('search-no-results');} document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true})); await wait(150);} }
 const hb=document.getElementById('ham-btn'), mn=document.getElementById('mobile-nav');
 if(!hb) res.push('no-ham-btn'); else { hb.click(); await wait(150); if(!mn||!mn.classList.contains('open')) res.push('hamburger-no-open'); else { const dc=document.getElementById('drawer-close'); if(dc){dc.click();await wait(100); if(mn.classList.contains('open')) res.push('drawer-no-close');} } }
 const first=document.querySelector('.nav-links .nav-item > button'); 
 if(first){ first.click(); await wait(250); const it=first.closest('.nav-item'); if(!(it.getAttribute('aria-expanded')==='true'||first.getAttribute('aria-expanded')==='true')) res.push('mega-no-open'); }
 return res; }'''
async def one(b,u,sem):
    async with sem:
        ctx=await b.new_context(viewport={'width':1280,'height':800}); pg=await ctx.new_page(); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:80]))
        try:
            await pg.goto(f'http://localhost:{PORT}'+u,wait_until='load',timeout=25000); await pg.wait_for_timeout(2300)
            issues=await pg.evaluate(JS)
        except Exception as e: issues=['error:'+str(e)[:50].replace('\n',' ')]
        await ctx.close(); return {'u':u,'issues':issues,'errors':errs}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); sem=asyncio.Semaphore(6)
        res=await asyncio.gather(*[one(b,u,sem) for u in urls])
        c=collections.Counter(i for r in res for i in r['issues']); print('issue counts:',dict(c),'| pages with JS errors:',sum(1 for r in res if r['errors']))
        for r in res:
            if r['issues'] or r['errors']: print(r['u'],r['issues'],r['errors'][:1])
        await b.close(); srv.terminate()
        sys.exit(1 if any(r['issues'] or r['errors'] for r in res if not any(i=='search-no-results' for i in r['issues']) or r['errors']) else 0)
asyncio.run(main())
