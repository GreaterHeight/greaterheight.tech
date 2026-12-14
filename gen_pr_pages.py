#!/usr/bin/env python3
"""Generate all 7 Digital PR & Communication pages for greaterheight.tech"""
import os

BASE = "/home/claude/greaterheight.tech"
PR = "/what-we-do/digital-pr-communication"

# ── SHARED CSS BASE ──────────────────────────────────────────────────────────
CSS_BASE = """:root{--forest:#0D3D28;--forest-deep:#003020;--teal:#005A3C;--teal-mid:#1A7A5E;--teal-glow:#1EB496;--mint:#97EFC9;--teal-lite:#EAF5F1;--teal-pale:#F4FBF8;--cr:#8C0D0C;--cr-mid:#B41414;--cr-lite:#F5EDED;--cr-pale:#FDF6F6;--wine:#6B0F1A;--cream:#FDFAF4;--light:#E8E4DC;--white:#FFFFFF;--gold:#C9A84C;--amber:#D4850A;--grad-hero:linear-gradient(180deg,rgba(0,30,15,.97) 0%,rgba(13,61,40,.9) 50%,rgba(0,48,32,.7) 100%);--grad-rule:linear-gradient(to right,#8C0D0C,#1EB496);--bg:#FDFAF4;--bg-alt:#F7F3EC;--bg-dark:#003020;--bg-card:#FFFFFF;--border:#E8E4DC;--txt:#2E2E2C;--txt-2:#6A6A64;--txt-3:#9A9A94;--font:"Lato",Arial,sans-serif;--r:12px;color-scheme:light;--sp-1:4px;--sp-2:8px;--sp-3:12px;--sp-4:16px;--sp-5:24px;--sp-6:32px;--sp-7:48px;--sp-8:64px;--sp-9:96px;--sp-10:128px;--ts-xs:.75rem;--ts-sm:.875rem;--ts-base:1rem;--ts-md:1.125rem;--ts-lg:1.25rem;--ts-xl:1.5rem;--ts-2xl:1.875rem;--ts-3xl:2.25rem;--ts-4xl:3rem;--ts-5xl:3.75rem;--sh-sm:0 1px 3px rgba(0,0,0,.06),0 1px 2px rgba(0,0,0,.04);--sh-md:0 4px 16px rgba(0,0,0,.07),0 2px 6px rgba(0,0,0,.04);--sh-lg:0 12px 40px rgba(0,0,0,.09),0 4px 12px rgba(0,0,0,.05);--ease-out:cubic-bezier(.16,1,.3,1);--dur-fast:220ms;--dur-med:380ms;--dur-slow:600ms;}
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0;}
html{scroll-behavior:smooth;font-size:16px;}
body{font-family:var(--font);background:var(--bg);color:var(--txt);line-height:1.6;-webkit-font-smoothing:antialiased;}
img{max-width:100%;height:auto;display:block;}
a{color:inherit;text-decoration:none;}
ul{list-style:none;}
::selection{background:var(--cr-mid);color:var(--white);}
:focus-visible{outline:2px solid var(--teal-glow);outline-offset:3px;}
.skip-link{position:absolute;top:-40px;left:16px;padding:8px 16px;background:var(--cr);color:var(--white);border-radius:0 0 8px 8px;font-size:var(--ts-sm);font-weight:700;z-index:9999;transition:top var(--dur-fast);}
.skip-link:focus{top:0;}
#scroll-progress{position:fixed;top:0;left:0;height:3px;width:0%;background:var(--grad-rule);z-index:9998;transition:width 80ms linear;}
#preloader{position:fixed;inset:0;background:var(--bg-dark);display:flex;align-items:center;justify-content:center;z-index:9999;transition:opacity var(--dur-slow) var(--ease-out),visibility var(--dur-slow);}
#preloader.hidden{opacity:0;visibility:hidden;pointer-events:none;}
.preloader-mark{width:52px;height:52px;background:var(--bg-dark);border-radius:10px;display:flex;align-items:center;justify-content:center;animation:preloaderPulse 1s ease-in-out infinite alternate;}
.preloader-mark img{width:38px;height:38px;object-fit:contain;}
@keyframes preloaderPulse{from{opacity:.5;transform:scale(.92);}to{opacity:1;transform:scale(1);}}
@media(prefers-reduced-motion:reduce){.preloader-mark{animation:none;}}
.site-header{position:sticky;top:0;z-index:900;background:rgba(253,250,244,.97);backdrop-filter:blur(12px);border-bottom:1px solid var(--border);transition:box-shadow var(--dur-fast);}
.site-header.scrolled{box-shadow:var(--sh-md);}
.header-inner{max-width:1400px;margin:0 auto;padding:0 var(--sp-6);height:72px;display:flex;align-items:center;gap:var(--sp-7);}
.header-logo{display:flex;align-items:center;flex-shrink:0;}
.logo-img{height:38px;width:auto;}
.nav-links{display:flex;align-items:center;gap:0;margin-left:auto;list-style:none;}
.nav-item{position:relative;}
.nav-item>button,.nav-item>a{display:flex;align-items:center;gap:5px;padding:10px 14px;font-size:.75rem;font-weight:600;text-transform:uppercase;letter-spacing:.06em;color:var(--txt);border-radius:6px;transition:color var(--dur-fast),background var(--dur-fast);white-space:nowrap;cursor:pointer;background:none;border:none;font-family:var(--font);}
.nav-item>button:hover,.nav-item>a:hover,.nav-item>button[aria-expanded="true"]{color:var(--cr);background:var(--cr-lite);}
.nav-item>button svg{width:14px;height:14px;transition:transform var(--dur-fast);stroke:currentColor;fill:none;stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round;}
.nav-item>button[aria-expanded="true"] svg{transform:rotate(180deg);}
.mega-panel{position:absolute;top:calc(100% + 8px);left:50%;transform:translateX(-50%) translateY(-8px);background:var(--white);border:1px solid var(--border);border-radius:16px;box-shadow:var(--sh-lg);padding:var(--sp-6);opacity:0;visibility:hidden;pointer-events:none;transition:opacity var(--dur-med) var(--ease-out),transform var(--dur-med) var(--ease-out),visibility var(--dur-med);min-width:520px;}
.mega-panel.wide{min-width:640px;}
.mega-panel.xxwide{min-width:1060px;}
.nav-item[aria-expanded="true"] .mega-panel{opacity:1;visibility:visible;pointer-events:all;transform:translateX(-50%) translateY(0);}
.mega-cols{display:grid;gap:var(--sp-4);}
.mega-cols.c4{grid-template-columns:repeat(4,1fr);}
.mega-cols.c3{grid-template-columns:repeat(3,1fr);}
.mega-col-head{font-size:var(--ts-xs);font-weight:700;text-transform:uppercase;letter-spacing:.08em;color:var(--txt-3);margin-bottom:var(--sp-3);padding-bottom:var(--sp-2);border-bottom:1px solid var(--border);}
.mega-col-subhead{font-size:var(--ts-xs);font-weight:700;text-transform:uppercase;letter-spacing:.08em;color:var(--txt-3);margin-top:var(--sp-5);margin-bottom:var(--sp-2);}
.mega-links li a{display:block;padding:6px 10px;border-radius:8px;font-size:var(--ts-sm);color:var(--txt-2);transition:color var(--dur-fast),background var(--dur-fast);}
.mega-links li a:hover{background:var(--teal-lite);color:var(--forest);}
.mega-links li a[aria-current="page"]{color:var(--cr);font-weight:700;}
.mega-panel-hd{margin-bottom:var(--sp-5);}
.mega-panel-eyebrow{font-size:var(--ts-xs);font-weight:700;text-transform:uppercase;letter-spacing:.1em;color:var(--cr);margin-bottom:4px;}
.mega-hdesc{font-size:var(--ts-sm);color:var(--txt-2);}
.mega-panel-ft{margin-top:var(--sp-5);padding-top:var(--sp-4);border-top:1px solid var(--border);display:flex;align-items:center;gap:var(--sp-6);font-size:var(--ts-sm);color:var(--txt-2);}
.mega-cta-link{font-weight:700;color:var(--cr);white-space:nowrap;}
.mega-cta-link:hover{text-decoration:underline;}
.nav-cta .btn-primary{display:inline-flex;align-items:center;gap:6px;padding:10px 22px;background:var(--cr);color:var(--white);border-radius:8px;font-size:var(--ts-sm);font-weight:700;transition:background var(--dur-fast),transform var(--dur-fast),box-shadow var(--dur-fast);border:none;cursor:pointer;font-family:var(--font);white-space:nowrap;}
.nav-cta .btn-primary:hover{background:var(--cr-mid);transform:translateY(-1px);box-shadow:0 4px 14px rgba(140,13,12,.3);}
.nav-search-trigger button{display:flex;align-items:center;justify-content:center;width:36px;height:36px;border:none;background:none;cursor:pointer;border-radius:6px;color:var(--txt-2);transition:color var(--dur-fast),background var(--dur-fast);}
.nav-search-trigger button:hover{color:var(--cr);background:var(--cr-pale);}
.ham-btn{display:none;background:none;border:none;cursor:pointer;padding:6px;}
.ham-btn svg{stroke:var(--txt);fill:none;stroke-width:2;stroke-linecap:round;}
#mobile-nav{display:none;position:fixed;inset:0;z-index:1000;background:rgba(0,0,0,.5);}
#mobile-nav.open{display:block;}
.mobile-drawer{position:absolute;right:0;top:0;bottom:0;width:min(360px,90vw);background:var(--white);overflow-y:auto;display:flex;flex-direction:column;}
.drawer-head{display:flex;align-items:center;justify-content:space-between;padding:var(--sp-5) var(--sp-6);border-bottom:1px solid var(--border);}
.drawer-close{background:none;border:none;cursor:pointer;padding:4px;}
.drawer-close svg{stroke:var(--txt);fill:none;stroke-width:2;stroke-linecap:round;width:20px;height:20px;}
.drawer-links{padding:var(--sp-4) var(--sp-6);}
.drawer-item{border-bottom:1px solid var(--border);}
.drawer-item>button,.drawer-item>a{display:flex;justify-content:space-between;align-items:center;width:100%;padding:14px 0;font-size:var(--ts-sm);font-weight:600;color:var(--txt);background:none;border:none;cursor:pointer;font-family:var(--font);}
.drawer-sub{display:none;padding-bottom:var(--sp-4);}
.drawer-sub.open{display:block;}
.drawer-sub-head{font-size:var(--ts-xs);font-weight:700;text-transform:uppercase;letter-spacing:.08em;color:var(--txt-3);margin:var(--sp-3) 0 var(--sp-2);}
.drawer-sub a{display:block;padding:6px 0;font-size:var(--ts-sm);color:var(--txt-2);}
.drawer-cta{padding:var(--sp-5) 0;}
.btn-primary{display:inline-flex;align-items:center;justify-content:center;gap:6px;padding:12px 28px;background:var(--cr);color:var(--white);border-radius:8px;font-size:var(--ts-sm);font-weight:700;transition:background var(--dur-fast),transform var(--dur-fast),box-shadow var(--dur-fast);cursor:pointer;font-family:var(--font);}
.btn-primary:hover{background:var(--cr-mid);transform:translateY(-1px);box-shadow:0 4px 14px rgba(140,13,12,.3);}
.btn-outline{display:inline-flex;align-items:center;gap:6px;padding:12px 28px;border:2px solid rgba(255,255,255,.5);color:var(--white);border-radius:8px;font-size:var(--ts-sm);font-weight:700;transition:border-color var(--dur-fast),background var(--dur-fast);}
.btn-outline:hover{border-color:var(--white);background:rgba(255,255,255,.12);}
.btn-teal{display:inline-flex;align-items:center;gap:6px;padding:12px 28px;background:var(--teal);color:var(--white);border-radius:8px;font-size:var(--ts-sm);font-weight:700;transition:background var(--dur-fast);}
.btn-teal:hover{background:var(--teal-mid);}
.btn-outline-dark{display:inline-flex;align-items:center;gap:6px;padding:12px 28px;border:2px solid var(--teal);color:var(--teal);border-radius:8px;font-size:var(--ts-sm);font-weight:700;transition:border-color var(--dur-fast),background var(--dur-fast),color var(--dur-fast);}
.btn-outline-dark:hover{background:var(--teal);color:var(--white);}
.wrap{max-width:1200px;margin:0 auto;padding:0 var(--sp-6);}
.reveal{opacity:0;transform:translateY(28px);transition:opacity var(--dur-slow) var(--ease-out),transform var(--dur-slow) var(--ease-out);}
.reveal.visible{opacity:1;transform:none;}
@media(prefers-reduced-motion:reduce){.reveal{opacity:1;transform:none;}}
.eyebrow{display:inline-block;font-size:var(--ts-xs);font-weight:700;text-transform:uppercase;letter-spacing:.1em;color:var(--cr);margin-bottom:var(--sp-3);}
.eyebrow-lt{color:var(--mint);}
.eyebrow-teal{color:var(--teal-glow);}
section{padding:var(--sp-10) 0;}
.section-head{text-align:center;max-width:700px;margin:0 auto var(--sp-8);}
.section-head h2{font-size:clamp(1.75rem,3vw,2.5rem);font-weight:700;color:var(--txt);line-height:1.25;margin-bottom:var(--sp-4);}
.section-head p{font-size:var(--ts-md);color:var(--txt-2);line-height:1.7;}
.section-head-lt h2{color:var(--white);}
.section-head-lt p{color:rgba(255,255,255,.7);}
.rule{height:3px;width:64px;background:var(--grad-rule);border-radius:2px;margin:var(--sp-5) auto 0;}
.breadcrumb{padding:var(--sp-5) 0;border-bottom:1px solid var(--border);}
.breadcrumb nav{font-size:var(--ts-sm);color:var(--txt-3);}
.breadcrumb a{color:var(--txt-2);}
.breadcrumb a:hover{color:var(--cr);}
.breadcrumb .sep{margin:0 6px;}
.cta-band{background:var(--forest-deep);padding:var(--sp-10) var(--sp-6);text-align:center;position:relative;overflow:hidden;}
.cta-band::before{content:'';position:absolute;top:-80px;left:-80px;width:360px;height:360px;background:radial-gradient(circle,rgba(140,13,12,.18) 0%,transparent 70%);pointer-events:none;}
.cta-band::after{content:'';position:absolute;bottom:-80px;right:-80px;width:360px;height:360px;background:radial-gradient(circle,rgba(30,180,150,.12) 0%,transparent 70%);pointer-events:none;}
.cta-band h2{font-size:clamp(1.75rem,3.5vw,2.6rem);font-weight:700;color:var(--white);margin-bottom:var(--sp-4);position:relative;z-index:1;}
.cta-band p{font-size:var(--ts-md);color:rgba(255,255,255,.7);max-width:560px;margin:0 auto var(--sp-7);position:relative;z-index:1;}
.cta-btns{display:flex;gap:var(--sp-4);justify-content:center;flex-wrap:wrap;position:relative;z-index:1;}
.accordion-item{border-bottom:1px solid var(--border);}
.accordion-btn{display:flex;align-items:center;justify-content:space-between;width:100%;padding:var(--sp-5) 0;background:none;border:none;cursor:pointer;text-align:left;gap:var(--sp-4);font-family:var(--font);}
.accordion-btn h4{font-size:var(--ts-md);font-weight:600;color:var(--txt);}
.accordion-icon{font-size:1.4rem;font-weight:300;color:var(--cr);transition:transform var(--dur-fast);flex-shrink:0;}
.accordion-item.open .accordion-icon{transform:rotate(45deg);}
.accordion-body{display:none;padding-bottom:var(--sp-5);}
.accordion-item.open .accordion-body{display:block;}
.accordion-body p{font-size:var(--ts-sm);color:var(--txt-2);line-height:1.7;}
.faq-wrap{max-width:720px;margin:0 auto;}
/* stats strip */
.stats-band{background:var(--cr);padding:var(--sp-7) 0;}
.stats-row{display:grid;grid-template-columns:repeat(4,1fr);gap:0;}
.stat-item{padding:var(--sp-5);text-align:center;border-right:1px solid rgba(255,255,255,.2);}
.stat-item:last-child{border-right:none;}
.stat-num{font-size:clamp(2rem,4vw,3rem);font-weight:700;color:var(--white);line-height:1;}
.stat-label{font-size:var(--ts-xs);color:rgba(255,255,255,.8);margin-top:var(--sp-2);line-height:1.5;}
/* hero */
.hero{position:relative;overflow:hidden;min-height:80vh;background:var(--forest-deep);}
.hero-img{position:absolute;inset:0;z-index:0;}
.hero-img img{width:100%;height:100%;object-fit:cover;object-position:60% center;opacity:.6;}
.hero-img::before{content:'';position:absolute;inset:0;background:linear-gradient(to right,rgba(0,30,15,.92) 0%,rgba(0,30,15,.55) 100%);z-index:1;}
.hero-content{position:relative;z-index:2;width:52%;min-height:80vh;padding:var(--sp-10) var(--sp-8) var(--sp-10) max(var(--sp-8),calc(50vw - 600px + var(--sp-6)));display:flex;flex-direction:column;justify-content:center;}
.hero-label{font-size:var(--ts-xs);font-weight:700;text-transform:uppercase;letter-spacing:.12em;color:var(--teal-glow);margin-bottom:var(--sp-5);}
.hero-h1{font-size:clamp(2rem,3.8vw,3.2rem);font-weight:700;color:var(--white);line-height:1.12;margin-bottom:var(--sp-5);}
.hero-h1 strong{color:var(--mint);}
.hero-desc{font-size:var(--ts-sm);color:rgba(255,255,255,.75);line-height:1.8;margin-bottom:var(--sp-7);max-width:480px;}
.hero-btns{display:flex;gap:var(--sp-4);flex-wrap:wrap;}
/* footer — 6-col */
footer{background:var(--wine);color:rgba(255,255,255,.88);}
.footer-main{padding:3.5rem 0 2.5rem;}
.footer-grid{display:grid;grid-template-columns:190px 1fr 1.3fr 1.3fr 1fr 1fr;gap:1.5rem;}
.footer-brand-logo{display:flex;align-items:center;gap:.6rem;text-decoration:none;margin-bottom:1.1rem;}
.footer-brand-tagline{font-style:italic;font-size:.7rem;color:var(--mint);margin-top:.15rem;letter-spacing:.02em;}
.footer-brand-p{font-size:.8rem;color:rgba(255,255,255,.68);line-height:1.8;margin-bottom:1rem;}
.footer-brand-addr{font-style:normal;font-size:.76rem;color:rgba(255,255,255,.58);line-height:2;}
.footer-brand-addr a{color:rgba(255,255,255,.65);text-decoration:none;transition:color .2s;}
.footer-brand-addr a:hover{color:var(--mint);}
.footer-col-head{font-size:.58rem;letter-spacing:.15em;text-transform:uppercase;font-weight:700;color:#fff;margin-bottom:.85rem;padding-bottom:.45rem;border-bottom:1px solid rgba(255,255,255,.14);}
.footer-col-list{list-style:none;padding:0;margin:0 0 .3rem;display:flex;flex-direction:column;gap:.32rem;}
.footer-col-list li{display:flex;align-items:baseline;gap:.32rem;font-size:.77rem;color:rgba(255,255,255,.75);}
.footer-col-list li::before{content:"✓";font-size:.6rem;color:var(--mint);flex-shrink:0;}
.footer-col-list a{color:inherit;text-decoration:none;transition:color .2s;}
.footer-col-list a:hover{color:var(--mint);}
.footer-col-subhead{font-size:.58rem;letter-spacing:.15em;text-transform:uppercase;font-weight:700;color:#fff;margin:1rem 0 .65rem;padding-bottom:.38rem;border-bottom:1px solid rgba(255,255,255,.1);}
.footer-lower{background:rgba(0,0,0,.28);padding:1.3rem 0;}
.footer-lower-inner{display:grid;grid-template-columns:auto 1fr;gap:3rem;align-items:start;}
.footer-follow-label,.footer-resources-label{font-size:.58rem;letter-spacing:.13em;text-transform:uppercase;font-weight:700;color:rgba(255,255,255,.65);margin-bottom:.6rem;}
.footer-social-row{display:flex;gap:.4rem;}
.footer-social-row a{width:33px;height:33px;border-radius:50%;border:1px solid rgba(255,255,255,.28);display:flex;align-items:center;justify-content:center;color:rgba(255,255,255,.65);transition:background .2s,border-color .2s,color .2s;text-decoration:none;}
.footer-social-row a:hover{background:var(--teal);border-color:var(--teal);color:#fff;}
.footer-social-row svg{width:13px;height:13px;fill:currentColor;}
.footer-resources-links{display:flex;flex-wrap:wrap;align-items:center;gap:.08rem;font-size:.75rem;line-height:2;}
.footer-resources-links a{color:rgba(255,255,255,.68);text-decoration:none;transition:color .2s;}
.footer-resources-links a:hover{color:var(--mint);}
.footer-resources-links .sep{color:rgba(255,255,255,.17);padding:0 .22rem;user-select:none;}
.footer-copyright{background:rgba(0,0,0,.4);padding:.85rem 0;}
.footer-copyright-inner{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:.55rem;font-size:.71rem;color:rgba(255,255,255,.52);}
.footer-copyright-inner a{color:rgba(255,255,255,.65);text-decoration:none;transition:color .2s;}
.footer-copyright-inner a:hover{color:var(--mint);}
.footer-copyright-policy{display:flex;flex-wrap:wrap;gap:0;}
.footer-copyright-policy a{padding:0 .35rem;}
.footer-copyright-policy a+a::before{content:"·";color:rgba(255,255,255,.18);}
.wa-float{position:fixed;bottom:84px;right:24px;z-index:800;width:48px;height:48px;background:#25D366;border-radius:50%;display:flex;align-items:center;justify-content:center;box-shadow:0 4px 16px rgba(37,211,102,.4);transition:transform var(--dur-fast),box-shadow var(--dur-fast);}
.wa-float:hover{transform:scale(1.08);box-shadow:0 6px 24px rgba(37,211,102,.5);}
.wa-float svg{fill:var(--white);width:26px;height:26px;}
#back-top{position:fixed;bottom:24px;right:24px;z-index:800;width:44px;height:44px;background:var(--cr);color:var(--white);border-radius:50%;border:none;cursor:pointer;display:flex;align-items:center;justify-content:center;opacity:0;visibility:hidden;transform:translateY(10px);transition:opacity var(--dur-fast),visibility var(--dur-fast),transform var(--dur-fast),background var(--dur-fast);}
#back-top.visible{opacity:1;visibility:visible;transform:none;}
#back-top:hover{background:var(--cr-mid);}
#back-top svg{stroke:var(--white);fill:none;stroke-width:2.5;stroke-linecap:round;width:18px;height:18px;}
/* cards */
.card-grid{display:grid;gap:var(--sp-5);}
.card-grid.g2{grid-template-columns:repeat(2,1fr);}
.card-grid.g3{grid-template-columns:repeat(3,1fr);}
.card-grid.g4{grid-template-columns:repeat(4,1fr);}
.card{background:var(--white);border:1px solid var(--border);border-radius:var(--r);padding:var(--sp-6);box-shadow:var(--sh-sm);transition:box-shadow var(--dur-fast),transform var(--dur-fast);}
.card:hover{box-shadow:var(--sh-md);transform:translateY(-2px);}
.card-icon{width:48px;height:48px;border-radius:10px;background:var(--cr-pale);display:flex;align-items:center;justify-content:center;font-size:1.4rem;margin-bottom:var(--sp-4);}
.card-icon.teal{background:var(--teal-pale);}
.card-icon.mint{background:rgba(151,239,201,.15);}
.card-title{font-size:var(--ts-lg);font-weight:700;color:var(--txt);margin-bottom:var(--sp-3);}
.card-desc{font-size:var(--ts-sm);color:var(--txt-2);line-height:1.7;}
.card-link{display:inline-flex;align-items:center;gap:6px;margin-top:var(--sp-4);font-size:var(--ts-sm);font-weight:700;color:var(--cr);}
.card-link:hover{text-decoration:underline;}
/* pricing */
.pricing-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:var(--sp-5);}
.price-card{background:var(--white);border:2px solid var(--border);border-radius:var(--r);padding:var(--sp-6);position:relative;transition:box-shadow var(--dur-fast),border-color var(--dur-fast);}
.price-card:hover{box-shadow:var(--sh-md);}
.price-card.featured{border-color:var(--cr);box-shadow:0 0 0 1px var(--cr),var(--sh-md);}
.price-badge{position:absolute;top:-12px;left:50%;transform:translateX(-50%);background:var(--cr);color:var(--white);font-size:var(--ts-xs);font-weight:700;padding:3px 14px;border-radius:20px;white-space:nowrap;}
.price-tier{font-size:var(--ts-xs);font-weight:700;text-transform:uppercase;letter-spacing:.1em;color:var(--txt-3);margin-bottom:var(--sp-3);}
.price-amount{font-size:clamp(1.5rem,2.5vw,2rem);font-weight:700;color:var(--txt);line-height:1;margin-bottom:var(--sp-5);}
.price-amount small{font-size:var(--ts-sm);font-weight:400;color:var(--txt-2);}
.price-features{display:flex;flex-direction:column;gap:var(--sp-2);margin-bottom:var(--sp-6);}
.price-feat{display:flex;gap:var(--sp-2);font-size:var(--ts-sm);color:var(--txt-2);align-items:flex-start;}
.price-feat::before{content:"✓";color:var(--teal-glow);font-weight:700;flex-shrink:0;margin-top:1px;}
/* steps */
.steps-row{display:grid;grid-template-columns:repeat(4,1fr);gap:var(--sp-5);}
.step{text-align:center;padding:var(--sp-5);}
.step-num{width:48px;height:48px;border-radius:50%;background:var(--cr);color:var(--white);font-size:var(--ts-lg);font-weight:700;display:flex;align-items:center;justify-content:center;margin:0 auto var(--sp-4);}
.step-title{font-size:var(--ts-md);font-weight:700;color:var(--txt);margin-bottom:var(--sp-3);}
.step-desc{font-size:var(--ts-sm);color:var(--txt-2);line-height:1.7;}
/* feature strip */
.feat-strip{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--sp-5);}
.feat-item{display:flex;gap:var(--sp-4);align-items:flex-start;}
.feat-icon{width:48px;height:48px;border-radius:10px;background:var(--teal-pale);display:flex;align-items:center;justify-content:center;font-size:1.3rem;flex-shrink:0;}
.feat-title{font-size:var(--ts-md);font-weight:700;color:var(--txt);margin-bottom:var(--sp-2);}
.feat-desc{font-size:var(--ts-sm);color:var(--txt-2);line-height:1.6;}
/* media partners */
.partners-grid{display:flex;flex-wrap:wrap;gap:var(--sp-3);justify-content:center;align-items:center;}
.partner-pill{padding:8px 18px;border:1px solid var(--border);border-radius:20px;font-size:var(--ts-sm);font-weight:600;color:var(--txt-2);background:var(--white);}
/* responsive */
@media(max-width:1024px){.pricing-grid{grid-template-columns:1fr 1fr;}.steps-row{grid-template-columns:1fr 1fr;}.feat-strip{grid-template-columns:1fr;}.card-grid.g4{grid-template-columns:1fr 1fr;}.card-grid.g3{grid-template-columns:1fr;}}
@media(max-width:900px){.nav-links{display:none;}.ham-btn{display:flex;}.hero-content{width:100%;min-height:60vh;padding:var(--sp-8) var(--sp-5);}.hero{min-height:60vh;}.card-grid.g2{grid-template-columns:1fr;}.stats-row{grid-template-columns:1fr 1fr;}.stat-item:nth-child(2){border-right:none;}}
@media(max-width:640px){.pricing-grid{grid-template-columns:1fr;}.steps-row{grid-template-columns:1fr;}.stats-row{grid-template-columns:1fr;}.stat-item{border-right:none;border-bottom:1px solid rgba(255,255,255,.2);}.stat-item:last-child{border-bottom:none;}}
@media(max-width:1200px){.footer-grid{grid-template-columns:1fr 1fr 1fr;}}
@media(max-width:900px){.footer-grid{grid-template-columns:1fr 1fr;}.footer-lower-inner{grid-template-columns:1fr;}}
@media(max-width:540px){.footer-grid{grid-template-columns:1fr;}.footer-copyright-inner{flex-direction:column;text-align:center;}}"""

# ── HEADER (mega menu with Digital PR added) ─────────────────────────────────
def header(current_dpr=False):
    dpr_attr = ' aria-current="page"' if current_dpr else ''
    return f"""<header class="site-header" id="site-header">
  <div class="header-inner">
    <div class="header-logo"><a href="/" aria-label="GreaterHeight Technologies home"><img src="/assets/images/logo/greaterheight-logo.png" alt="GreaterHeight Technologies" width="160" height="40" class="logo-img"></a></div>
    <nav id="main-nav" role="navigation" aria-label="Main navigation">
      <ul class="nav-links" role="list">
        <li class="nav-item" id="nav-who-we-are"><button aria-haspopup="true" aria-expanded="false" aria-controls="panel-who-we-are">Who We Are<svg viewBox="0 0 24 24"><polyline points="6 9 12 15 18 9"/></svg></button><div class="mega-panel xxwide" id="panel-who-we-are"><div class="mega-panel-hd"><div class="mega-panel-eyebrow">Who We Are</div><div class="mega-hdesc">Over two decades of IT Consulting and Software Development</div></div><div class="mega-cols c4"><div><div class="mega-col-head">About Us</div><ul class="mega-links"><li><a href="/who-we-are/company-overview/">Company Overview</a></li><li><a href="/who-we-are/core-purpose-mission/">Core Purpose &amp; Mission</a></li><li><a href="/who-we-are/our-values/">Our Values</a></li><li><a href="/who-we-are/why-greaterheight/">Why GreaterHeight</a></li><li><a href="/who-we-are/our-team/">Our Team</a></li><li><a href="/who-we-are/our-approach/">Our Approach</a></li></ul></div><div><div class="mega-col-head">Insights</div><ul class="mega-links"><li><a href="/insights/brochure/">Brochure</a></li><li><a href="/insights/webinars/">Webinars</a></li><li><a href="/case-studies/">Case Studies</a></li><li><a href="/insights/faq/">FAQ</a></li><li><a href="/insights/white-papers/">White Papers</a></li><li><a href="/insights/testimonials/">Client Reviews &amp; Testimonials</a></li><li><a href="/insights/blog/">Blog &amp; Articles</a></li></ul></div><div><div class="mega-col-head">Become a Partner</div><ul class="mega-links"><li><a href="/partners/strategic/">Strategic Partnership</a></li><li><a href="/partners/affiliate/">Affiliate Partnership</a></li><li><a href="/partners/referral/">Referral Partnership</a></li></ul></div><div><div class="mega-col-head">Our Culture</div><ul class="mega-links"><li><a href="/culture/career-overview/">Career Overview</a></li><li><a href="/culture/career-opportunities/">Career Opportunities</a></li><li><a href="/culture/csr/">Corporate Social Responsibility</a></li></ul></div></div><div class="mega-panel-ft"><a href="/contact/" class="mega-cta-link">Talk to Us &#8594;</a></div></div></li>
        <li class="nav-item" id="nav-what-we-do"><button aria-haspopup="true" aria-expanded="false" aria-controls="panel-what-we-do">What We Do<svg viewBox="0 0 24 24"><polyline points="6 9 12 15 18 9"/></svg></button><div class="mega-panel xxwide" id="panel-what-we-do"><div class="mega-panel-hd"><div class="mega-panel-eyebrow">What We Do</div><div class="mega-hdesc">Governed delivery in the AI era.</div></div><div class="mega-cols c4"><div><div class="mega-col-head">Products &amp; Solutions</div><ul class="mega-links"><li><a href="/products/digitalsiwes/">DigitalSIWES</a></li><li><a href="/products/searchartisans/">SearchArtisans</a></li><li><a href="/products/ecertman/">eCertMan</a></li><li><a href="/products/matrimonyroll/">MatrimonyRoll</a></li><li><a href="/products/greaterheight-academy/">GreaterHeight Academy</a></li></ul><div class="mega-col-subhead">AI &amp; Automation</div><ul class="mega-links"><li><a href="/what-we-do/ai/consulting/">AI Consulting</a></li><li><a href="/what-we-do/ai/augmented-development/">AI-Augmented Development</a></li><li><a href="/what-we-do/ai/generative-ai-llms/">Generative AI &amp; LLMs</a></li><li><a href="/what-we-do/ai/agents-automation/">AI Agents &amp; Automation</a></li><li><a href="/what-we-do/ai/production-assurance/">Production Assurance</a></li></ul></div><div><div class="mega-col-head">Product Engineering</div><ul class="mega-links"><li><a href="/what-we-do/engineering/custom-software/">Custom Software Development</a></li><li><a href="/what-we-do/engineering/cross-platform/">Cross Platform App Development</a></li><li><a href="/what-we-do/engineering/web-application/">Web Application Development</a></li><li><a href="/what-we-do/engineering/mobile-app/">Mobile App Development</a></li><li><a href="/what-we-do/engineering/mvp/">MVP Development</a></li><li><a href="/what-we-do/engineering/saas/">SaaS Development</a></li><li><a href="/what-we-do/engineering/maintenance/">Software App Maintenance</a></li><li><a href="/what-we-do/engineering/qa/">Quality Assurance &amp; Testing</a></li><li><a href="/what-we-do/engineering/support/">Product Maintenance &amp; Support</a></li><li><a href="/what-we-do/engineering/prototyping/">Product Prototyping</a></li></ul></div><div><div class="mega-col-head">Data &amp; Cloud</div><ul class="mega-links"><li><a href="/what-we-do/data/engineering/">Data Engineering</a></li><li><a href="/what-we-do/data/analytics-bi/">Analytics &amp; BI</a></li><li><a href="/what-we-do/data/warehouse/">Data Warehouse</a></li><li><a href="/what-we-do/data/cloud-migration/">Cloud Migration</a></li><li><a href="/what-we-do/data/cloud-devops/">Cloud &amp; DevOps</a></li><li><a href="/what-we-do/data/devops-solutions/">DevOps Solutions</a></li><li><a href="/what-we-do/data/cloud-solutions/">Cloud Solutions</a></li></ul><div class="mega-col-subhead">Enterprise &amp; Advisory</div><ul class="mega-links"><li><a href="/what-we-do/enterprise/legacy-modernisation/">Legacy Modernisation</a></li><li><a href="/what-we-do/enterprise/digital-transformation/">Digital Transformation</a></li><li><a href="/what-we-do/enterprise/consulting/">Business / Technology Consulting</a></li><li><a href="/what-we-do/enterprise/it-strategy/">IT Strategy &amp; Consulting</a></li><li><a href="/what-we-do/enterprise/iot/">Internet of Things (IoT)</a></li></ul></div><div><div class="mega-col-head">Digital Marketing</div><ul class="mega-links"><li><a href="/what-we-do/marketing/content/">Content Development Services</a></li><li><a href="/what-we-do/marketing/social-media/">Social Media Marketing</a></li><li><a href="/what-we-do/marketing/reputation/">Online Reputation Management</a></li><li><a href="/what-we-do/marketing/seo/">Search Engine Optimisation</a></li><li><a href="/what-we-do/marketing/ppc/">Pay Per Click</a></li><li><a href="/what-we-do/marketing/link-building/">Link Building Service</a></li><li><a href="/what-we-do/marketing/personal-branding/">Personal Branding</a></li><li><a href="/what-we-do/digital-pr-communication/"{dpr_attr}>Digital PR &amp; Communication</a></li></ul><div class="mega-col-subhead">Processes</div><ul class="mega-links"><li><a href="/who-we-are/processes/methodology/">Development Methodology</a></li><li><a href="/who-we-are/processes/delivery-models/">Delivery Models</a></li><li><a href="/who-we-are/processes/pricing-models/">Pricing Models</a></li></ul></div></div><div class="mega-panel-ft"><p>Not sure where to start? Project Scoping is a fixed-fee 2&#8211;4 week engagement that de-risks any build.</p><a href="/contact/" class="mega-cta-link">Scope Your Project &#8594;</a></div></div></li>
        <li class="nav-item"><a href="/how-we-do-it/">How We Do It</a></li>
        <li class="nav-item" id="nav-who-we-serve"><button aria-haspopup="true" aria-expanded="false" aria-controls="panel-who-we-serve">Who We Serve<svg viewBox="0 0 24 24"><polyline points="6 9 12 15 18 9"/></svg></button><div class="mega-panel" id="panel-who-we-serve"><div class="mega-cols"><ul class="mega-links"><li><a href="/who-we-serve/individuals">Individuals</a></li><li><a href="/who-we-serve/businesses">Businesses</a></li><li><a href="/who-we-serve/organisations">Organisations</a></li><li><a href="/who-we-serve/nations">Nations</a></li></ul></div></div></li>
        <li class="nav-item" id="nav-industries"><button aria-haspopup="true" aria-expanded="false" aria-controls="panel-industries">Industries<svg viewBox="0 0 24 24"><polyline points="6 9 12 15 18 9"/></svg></button><div class="mega-panel wide" id="panel-industries"><div class="mega-cols c3"><div><ul class="mega-links"><li><a href="/industries/agriculture">Agriculture</a></li><li><a href="/industries/media-entertainment">Media &amp; Entertainment</a></li><li><a href="/industries/education-elearning">Education &amp; eLearning</a></li><li><a href="/industries/travel-hospitality">Travel &amp; Hospitality</a></li></ul></div><div><ul class="mega-links"><li><a href="/industries/logistics">Logistics</a></li><li><a href="/industries/financial-technology">Financial Technology</a></li><li><a href="/industries/retail-ecommerce">Retail &amp; eCommerce</a></li><li><a href="/industries/healthcare">HealthCare</a></li></ul></div><div><ul class="mega-links"><li><a href="/industries/automotive">Automotive</a></li><li><a href="/industries/isvs-product-companies">ISVs &amp; Product Companies</a></li><li><a href="/industries/digital-marketing-agencies">Digital &amp; Marketing Agencies</a></li><li><a href="/industries/real-estate">Real Estate</a></li></ul></div></div></div></li>
        <li class="nav-item"><a href="/contact/">Where We Are</a></li>
        <li class="nav-item nav-search-trigger"><button id="search-btn" aria-label="Search site"><svg viewBox="0 0 24 24" width="18" height="18" stroke="currentColor" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><path d="M21 21l-4.35-4.35"/></svg></button></li>
        <li class="nav-item nav-cta"><a href="/contact" class="btn-primary">Start a Project</a></li>
      </ul>
    </nav>
    <button class="ham-btn" id="ham-btn" aria-label="Open navigation menu" aria-expanded="false" aria-controls="mobile-nav"><svg viewBox="0 0 24 24" width="24" height="24"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg></button>
  </div>
</header>
<div id="mobile-nav" role="dialog" aria-modal="true" aria-label="Navigation menu">
  <div class="mobile-drawer">
    <div class="drawer-head"><a href="/" aria-label="GreaterHeight home"><img src="/assets/images/logo/greaterheight-logo.png" alt="GreaterHeight Technologies" width="140" height="38" class="logo-img"></a><button class="drawer-close" id="drawer-close" aria-label="Close navigation"><svg viewBox="0 0 24 24"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg></button></div>
    <nav class="drawer-links" aria-label="Mobile navigation">
      <div class="drawer-item"><button onclick="toggleDrawer(this)">Who We Are <span>+</span></button><div class="drawer-sub"><div class="drawer-sub-head">About Us</div><a href="/who-we-are/company-overview">Company Overview</a><a href="/who-we-are/our-team">Our Team</a></div></div>
      <div class="drawer-item"><button onclick="toggleDrawer(this)">What We Do <span>+</span></button><div class="drawer-sub"><div class="drawer-sub-head">AI &amp; Automation</div><a href="/what-we-do/ai/consulting/">AI Consulting</a><a href="/what-we-do/ai/augmented-development/">AI-Augmented Dev</a><div class="drawer-sub-head">Product Engineering</div><a href="/what-we-do/engineering/custom-software">Custom Software</a><a href="/what-we-do/engineering/mobile-app">Mobile App Dev</a><div class="drawer-sub-head">Digital Marketing</div><a href="/what-we-do/marketing/seo">SEO</a><a href="/what-we-do/marketing/social-media">Social Media</a><div class="drawer-sub-head">Digital PR &amp; Comms</div><a href="/what-we-do/digital-pr-communication/"{dpr_attr}>About e-RP</a><a href="/what-we-do/digital-pr-communication/thought-leadership/">Thought Leadership</a><a href="/what-we-do/digital-pr-communication/media-placement/">Media Placement</a><a href="/what-we-do/digital-pr-communication/bundles/">PR Bundles</a><a href="/what-we-do/digital-pr-communication/blog-network/">Blog Network</a></div></div>
      <div class="drawer-item"><a href="/how-we-do-it/">How We Do It</a></div>
      <div class="drawer-item"><a href="/contact/">Where We Are</a></div>
      <div class="drawer-cta"><a href="/contact" class="btn-primary" style="width:100%;">Start a Project</a></div>
    </nav>
  </div>
</div>"""

# ── SHARED FOOTER (6-column with e-RP column) ────────────────────────────────
FOOTER = """<footer>
  <div class="footer-main">
    <div class="wrap footer-grid">
      <div>
        <a href="/" class="footer-brand-logo" aria-label="GreaterHeight home"><img src="/assets/images/logo/greaterheight-logo.png" alt="GreaterHeight Technologies" width="160" height="44" class="logo-img"></a>
        <div class="footer-brand-tagline">...helping you succeed</div>
        <p class="footer-brand-p">AI-augmented engineering teams that ship production software. Lagos, Nigeria — serving the world.</p>
        <address class="footer-brand-addr">17B Debo Aina Street, Omole Phase 1<br>Ikeja, Lagos, Nigeria<br><a href="tel:+2349139999700">+234 913 999 9700</a><br><a href="mailto:info@mail.greaterheight.tech">info@mail.greaterheight.tech</a></address>
      </div>
      <div>
        <div class="footer-col-head">Company</div>
        <ul class="footer-col-list">
          <li><a href="/who-we-are/company-overview">Who We Are</a></li>
          <li><a href="/who-we-are/core-purpose-mission">Purpose &amp; Mission</a></li>
          <li><a href="/who-we-are/our-team">Leadership Team</a></li>
          <li><a href="/case-studies/">Case Studies</a></li>
          <li><a href="/insights">Insights</a></li>
          <li><a href="/culture/career-opportunities">Careers</a></li>
          <li><a href="/insights/testimonials">Clients &amp; Testimonials</a></li>
        </ul>
      </div>
      <div>
        <div class="footer-col-head">Our Expertise</div>
        <ul class="footer-col-list">
          <li><a href="/what-we-do/engineering/custom-software">Software Product Engineering</a></li>
          <li><a href="/what-we-do/engineering/mobile-app">Application Development</a></li>
          <li><a href="/what-we-do/engineering/web-application">Web Application Development</a></li>
          <li><a href="/what-we-do/engineering/mobile-app">Mobile App Development</a></li>
          <li><a href="/what-we-do/engineering/cross-platform">Cross Platform App Development</a></li>
          <li><a href="/what-we-do/enterprise/iot">Internet of Things (IoT)</a></li>
          <li><a href="/what-we-do/enterprise/blockchain">Blockchain</a></li>
          <li><a href="/what-we-do/enterprise/digital-transformation">Digital Transformation</a></li>
          <li><a href="/what-we-do/data/engineering">Data Science &amp; Engineering</a></li>
          <li><a href="/what-we-do/data/cloud-solutions">Cloud Services</a></li>
          <li><a href="/what-we-do/ai/agents-automation">Artificial Intelligence &amp; ML</a></li>
        </ul>
      </div>
      <div>
        <div class="footer-col-head">Digital Marketing</div>
        <ul class="footer-col-list">
          <li><a href="/what-we-do/marketing/content">Content Development Services</a></li>
          <li><a href="/what-we-do/marketing/social-media">Social Media Marketing</a></li>
          <li><a href="/what-we-do/marketing/online-reputation">Online Reputation Management</a></li>
          <li><a href="/what-we-do/marketing/seo">Search Engine Optimisation</a></li>
          <li><a href="/what-we-do/marketing/ppc">Pay-Per-Click (PPC)</a></li>
          <li><a href="/what-we-do/marketing/link-building">Link Building Service</a></li>
          <li><a href="/what-we-do/marketing/display">Display Advertising Campaigns</a></li>
          <li><a href="/what-we-do/marketing/lead-gen">Lead Gen Campaign</a></li>
          <li><a href="/what-we-do/marketing/cro">Conversion Rate Optimisation</a></li>
          <li><a href="/what-we-do/marketing/pr">Digital PR</a></li>
          <li><a href="/what-we-do/marketing/personal-branding">Personal Branding</a></li>
        </ul>
      </div>
      <div>
        <div class="footer-col-head">e-RP &amp; Communication</div>
        <ul class="footer-col-list">
          <li><a href="/what-we-do/digital-pr-communication/">About e-RP</a></li>
          <li><a href="/what-we-do/digital-pr-communication/thought-leadership/">Thought Leadership</a></li>
          <li><a href="/what-we-do/digital-pr-communication/media-placement/">Media Placement &amp; Pricing</a></li>
          <li><a href="/what-we-do/digital-pr-communication/quarterly-retainer/">Quarterly Retainer</a></li>
          <li><a href="/what-we-do/digital-pr-communication/bundles/">Bundles</a></li>
          <li><a href="/what-we-do/digital-pr-communication/blog-network/">Blog Network</a></li>
          <li><a href="/what-we-do/digital-pr-communication/blog/">Blog and Articles</a></li>
        </ul>
      </div>
      <div>
        <div class="footer-col-head">Clients We Serve</div>
        <ul class="footer-col-list">
          <li><a href="/who-we-serve/individuals/">Individuals</a></li>
          <li><a href="/who-we-serve/businesses/">Businesses</a></li>
          <li><a href="/who-we-serve/organisations/">Organisations</a></li>
          <li><a href="/who-we-serve/nations/">Nations</a></li>
        </ul>
        <div class="footer-col-subhead">Industries</div>
        <ul class="footer-col-list">
          <li><a href="/industries/financial-technology/">Financial Technology</a></li>
          <li><a href="/industries/healthcare">Healthcare</a></li>
          <li><a href="/industries/telecoms">Telecommunications</a></li>
          <li><a href="/industries/oil-gas">Oil &amp; Gas</a></li>
          <li><a href="/industries/public-sector">Public Sector</a></li>
          <li><a href="/industries/retail-ecommerce">E-Commerce</a></li>
          <li><a href="/industries/education-elearning">Education</a></li>
        </ul>
      </div>
    </div>
  </div>
  <div class="footer-lower">
    <div class="wrap footer-lower-inner">
      <div>
        <div class="footer-follow-label">Follow Us</div>
        <div class="footer-social-row">
          <a href="https://www.facebook.com/greaterheighttech" target="_blank" rel="noopener" aria-label="Facebook"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18 2h-3a5 5 0 00-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 011-1h3z"/></svg></a>
          <a href="https://twitter.com/greaterheightng" target="_blank" rel="noopener" aria-label="X / Twitter"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M23 3a10.9 10.9 0 01-3.14 1.53 4.48 4.48 0 00-7.86 3v1A10.66 10.66 0 013 4s-4 9 5 13a11.64 11.64 0 01-7 2c9 5 20 0 20-11.5a4.5 4.5 0 00-.08-.83A7.72 7.72 0 0023 3z"/></svg></a>
          <a href="https://www.linkedin.com/company/greaterheight-tech" target="_blank" rel="noopener" aria-label="LinkedIn"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16 8a6 6 0 016 6v7h-4v-7a2 2 0 00-2-2 2 2 0 00-2 2v7h-4v-7a6 6 0 016-6z"/><rect x="2" y="9" width="4" height="12"/><circle cx="4" cy="4" r="2"/></svg></a>
          <a href="https://www.instagram.com/greaterheighttech" target="_blank" rel="noopener" aria-label="Instagram"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="5"/><path d="M16 11.37A4 4 0 1112.63 8 4 4 0 0116 11.37z"/><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"/></svg></a>
          <a href="https://www.youtube.com/@greaterheighttech" target="_blank" rel="noopener" aria-label="YouTube"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M22.54 6.42a2.78 2.78 0 00-1.95-1.96C18.88 4 12 4 12 4s-6.88 0-8.59.46a2.78 2.78 0 00-1.95 1.96A29 29 0 001 12a29 29 0 00.46 5.58A2.78 2.78 0 003.41 19.6C5.12 20 12 20 12 20s6.88 0 8.59-.46a2.78 2.78 0 001.95-1.95A29 29 0 0023 12a29 29 0 00-.46-5.58z"/><polygon points="9.75 15.02 15.5 12 9.75 8.98 9.75 15.02"/></svg></a>
        </div>
      </div>
      <div>
        <div class="footer-resources-label">Resources &amp; Other Useful Links</div>
        <div class="footer-resources-links">
          <a href="/insights/blog">Blog and Articles</a><span class="sep">|</span>
          <a href="/insights/events">Events, News &amp; Technologies</a><span class="sep">|</span>
          <a href="/insights/white-papers">White Papers</a><span class="sep">|</span>
          <a href="/insights/webinars">Webinar for Learning</a><span class="sep">|</span>
          <a href="/insights/brochure">Brochure</a><span class="sep">|</span>
          <a href="/insights/videos">Videos Articles for Learning</a><br>
          <a href="/partners">Become a Partner</a><span class="sep">|</span>
          <a href="/why-nigeria">Why Nigeria?</a><span class="sep">|</span>
          <a href="/insights/faq">FAQs</a><span class="sep">|</span>
          <a href="/legal/disclaimer">Disclaimer</a><span class="sep">|</span>
          <a href="/legal/gdpr">GDPR Compliance</a>
        </div>
      </div>
    </div>
  </div>
  <div class="footer-copyright">
    <div class="wrap footer-copyright-inner">
      <span>&copy; 2026 GreaterHeight Technologies. All Rights Reserved.</span>
      <div class="footer-copyright-policy">
        <a href="/legal/privacy-policy">Privacy Policy</a>
        <a href="/legal/terms">Terms of Use</a>
        <a href="/legal/disclaimer">Disclaimer</a>
        <a href="/legal/cookies">Cookie Policy</a>
      </div>
      <span>Developed by <a href="/">GreaterHeight Technologies</a></span>
    </div>
  </div>
</footer>"""

# ── SHARED JS ────────────────────────────────────────────────────────────────
JS = """<script>
(function(){
'use strict';
var preloader=document.getElementById('preloader');
function hidePreloader(){if(preloader)preloader.classList.add('hidden');}
if(sessionStorage.getItem('gh_visited')||window.matchMedia('(prefers-reduced-motion:reduce)').matches){hidePreloader();}
else{setTimeout(hidePreloader,1100);sessionStorage.setItem('gh_visited','1');}
var prog=document.getElementById('scroll-progress');var backTop=document.getElementById('back-top');var hdr=document.getElementById('site-header');
function onScroll(){var total=document.documentElement.scrollHeight-window.innerHeight;if(prog)prog.style.width=(total>0?(window.scrollY/total)*100:0)+'%';if(backTop){backTop.classList.toggle('visible',window.scrollY>400);}if(hdr){hdr.classList.toggle('scrolled',window.scrollY>10);}}
window.addEventListener('scroll',onScroll,{passive:true});
if(backTop)backTop.addEventListener('click',function(){window.scrollTo({top:0,behavior:'smooth'});});
var navItems=document.querySelectorAll('.nav-item[id]');
function closeAll(){navItems.forEach(function(ni){ni.setAttribute('aria-expanded','false');var b=ni.querySelector('button');if(b)b.setAttribute('aria-expanded','false');var p=ni.querySelector('.mega-panel');if(p)p.style.transform='';});}
navItems.forEach(function(item){var btn=item.querySelector('button');var panel=item.querySelector('.mega-panel');if(!btn||!panel)return;function clampOpen(){var r=btn.getBoundingClientRect();var c=r.left+r.width/2;var w=parseFloat(getComputedStyle(panel).minWidth)||280;var vw=document.documentElement.clientWidth;var m=16;var l=c-w/2;var ri=c+w/2;var sh=0;if(l<m)sh=m-l;else if(ri>vw-m)sh=(vw-m)-ri;panel.style.transform=sh?'translateX(calc(-50% + '+Math.round(sh)+'px)) translateY(0)':'';item.setAttribute('aria-expanded','true');btn.setAttribute('aria-expanded','true');}var t;function close(){t=setTimeout(function(){item.setAttribute('aria-expanded','false');btn.setAttribute('aria-expanded','false');panel.style.transform='';},150);}item.addEventListener('mouseenter',function(){clearTimeout(t);clampOpen();});item.addEventListener('mouseleave',close);panel.addEventListener('mouseenter',function(){clearTimeout(t);});panel.addEventListener('mouseleave',close);btn.addEventListener('click',function(){var ex=btn.getAttribute('aria-expanded')==='true';closeAll();if(!ex)clampOpen();});btn.addEventListener('keydown',function(e){if(e.key==='Escape'){close();btn.focus();}});panel.addEventListener('keydown',function(e){if(e.key==='Escape'){close();btn.focus();}});});
document.addEventListener('click',function(e){if(!e.target.closest('.nav-item'))closeAll();});
var hamBtn=document.getElementById('ham-btn');var mobileNav=document.getElementById('mobile-nav');var drawerClose=document.getElementById('drawer-close');
function openMobile(){mobileNav.classList.add('open');hamBtn.setAttribute('aria-expanded','true');document.body.style.overflow='hidden';}
function closeMobile(){mobileNav.classList.remove('open');hamBtn.setAttribute('aria-expanded','false');document.body.style.overflow='';}
if(hamBtn)hamBtn.addEventListener('click',openMobile);if(drawerClose)drawerClose.addEventListener('click',closeMobile);if(mobileNav)mobileNav.addEventListener('click',function(e){if(e.target===mobileNav)closeMobile();});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&mobileNav&&mobileNav.classList.contains('open'))closeMobile();});
window.toggleDrawer=function(btn){var sub=btn.nextElementSibling;var isOpen=sub.classList.contains('open');document.querySelectorAll('.drawer-sub.open').forEach(function(s){s.classList.remove('open');});if(!isOpen)sub.classList.add('open');};
if(window.matchMedia('(prefers-reduced-motion:reduce)').matches){document.querySelectorAll('.reveal').forEach(function(el){el.classList.add('visible');});}
else{var ro=new IntersectionObserver(function(entries){entries.forEach(function(e){if(e.isIntersecting){e.target.classList.add('visible');ro.unobserve(e.target);}});},{threshold:0.1});document.querySelectorAll('.reveal').forEach(function(el){ro.observe(el);});}
window.toggleAccordion=function(btn){var item=btn.closest('.accordion-item');var isOpen=item.classList.contains('open');document.querySelectorAll('.accordion-item.open').forEach(function(el){el.classList.remove('open');el.querySelector('.accordion-btn').setAttribute('aria-expanded','false');});if(!isOpen){item.classList.add('open');btn.setAttribute('aria-expanded','true');}};
})();
</script>"""

# ── PAGE TEMPLATE ─────────────────────────────────────────────────────────────
def make_page(title, desc, url, page_css, breadcrumb_items, body, schema="", current_dpr=False):
    bc_html = " ".join(
        f'<a href="{h}">{n}</a><span class="sep">/</span>' if h else f'<span>{n}</span>'
        for h, n in breadcrumb_items
    )
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} | GreaterHeight Technologies</title>
  <meta name="description" content="{desc}">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="https://greaterheight.tech{url}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="https://greaterheight.tech{url}">
  <meta property="og:title" content="{title} | GreaterHeight Technologies">
  <meta property="og:description" content="{desc}">
  <link rel="icon" type="image/png" href="/assets/images/logo/favicon.png">
  <link rel="apple-touch-icon" href="/assets/images/logo/favicon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Lato:wght@100;300;400;700&display=swap" rel="stylesheet">
  {schema}
  <style>
{CSS_BASE}
{page_css}
  </style>
</head>
<body>
<a class="skip-link" href="#main">Skip to main content</a>
<div id="scroll-progress" aria-hidden="true"></div>
<div id="preloader" aria-hidden="true"><div class="preloader-mark"><img src="/assets/images/logo/favicon.png" alt=""></div></div>
{header(current_dpr)}
<main id="main">
  <div class="breadcrumb"><div class="wrap"><nav aria-label="Breadcrumb">{bc_html}</nav></div></div>
  {body}
</main>
{FOOTER}
<a href="https://wa.me/2349139999700" class="wa-float" target="_blank" rel="noopener noreferrer" aria-label="Chat on WhatsApp"><svg viewBox="0 0 24 24"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51a12.94 12.94 0 00-.569-.01c-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347z"/><path d="M12 0C5.373 0 0 5.373 0 12c0 2.096.541 4.064 1.489 5.776L0 24l6.395-1.676A11.945 11.945 0 0012 24c6.627 0 12-5.373 12-12S18.627 0 12 0zm0 21.818a9.818 9.818 0 01-5.007-1.37l-.36-.213-3.733.978.996-3.643-.234-.374A9.818 9.818 0 1112 21.818z"/></svg></a>
<button id="back-top" aria-label="Back to top"><svg viewBox="0 0 24 24"><polyline points="18 15 12 9 6 15"/></svg></button>
{JS}
</body>
</html>"""

# ════════════════════════════════════════════════════════════════════════════
# PAGE 1: ABOUT e-RP (index)
# ════════════════════════════════════════════════════════════════════════════
P1_CSS = """
.services-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--sp-5);}
.service-card{background:var(--white);border:1px solid var(--border);border-radius:var(--r);padding:var(--sp-6);text-decoration:none;color:inherit;transition:box-shadow var(--dur-fast),transform var(--dur-fast),border-color var(--dur-fast);}
.service-card:hover{box-shadow:var(--sh-md);transform:translateY(-3px);border-color:var(--teal);}
.service-card-icon{font-size:1.8rem;margin-bottom:var(--sp-3);}
.service-card-title{font-size:var(--ts-lg);font-weight:700;color:var(--txt);margin-bottom:var(--sp-3);}
.service-card-desc{font-size:var(--ts-sm);color:var(--txt-2);line-height:1.65;margin-bottom:var(--sp-4);}
.service-card-cta{font-size:var(--ts-sm);font-weight:700;color:var(--cr);}
.guarantee-strip{background:var(--teal);color:var(--white);padding:var(--sp-5) 0;text-align:center;}
.guarantee-inner{display:flex;align-items:center;justify-content:center;gap:var(--sp-7);flex-wrap:wrap;}
.guarantee-item{display:flex;align-items:center;gap:var(--sp-3);font-size:var(--ts-sm);font-weight:600;}
.guarantee-item span{font-size:1.3rem;}
.media-section{background:var(--bg-alt);padding:var(--sp-10) 0;}
.how-works{padding:var(--sp-10) 0;}
@media(max-width:900px){.services-grid{grid-template-columns:1fr 1fr;}}
@media(max-width:600px){.services-grid{grid-template-columns:1fr;}.guarantee-inner{flex-direction:column;gap:var(--sp-4);}}"""

P1_BODY = """
  <div class="hero" aria-labelledby="hero-h1">
    <div class="hero-content">
      <div class="hero-label reveal">Digital PR &amp; Communication</div>
      <h1 id="hero-h1" class="hero-h1 reveal" style="transition-delay:.06s;">Your Brand's Story, Published Where It <strong>Matters Most</strong></h1>
      <p class="hero-desc reveal" style="transition-delay:.12s;">GreaterHeight's electronic PR arm connects your story to Nigeria's most trusted national outlets, pan-African platforms, and global media networks. Every placement is Google-indexed, SEO-optimised, and delivered with a detailed analytics report.</p>
      <div class="hero-btns reveal" style="transition-delay:.18s;">
        <a href="/what-we-do/digital-pr-communication/media-placement/" class="btn-primary">Browse Media Outlets</a>
        <a href="/what-we-do/digital-pr-communication/bundles/" class="btn-outline">View Pricing Bundles</a>
      </div>
    </div>
    <div class="hero-img"><img src="/assets/images/pr/hero.jpg" alt="A professional executive being interviewed in a modern newsroom setting" loading="eager" onerror="this.style.opacity='0'"></div>
  </div>

  <div class="stats-band">
    <div class="wrap">
      <div class="stats-row">
        <div class="stat-item reveal"><div class="stat-num">100+</div><div class="stat-label">Premium Media Outlets<br>Nigeria, Africa &amp; Global</div></div>
        <div class="stat-item reveal" style="transition-delay:.06s;"><div class="stat-num">7</div><div class="stat-label">Specialised PR<br>Service Types</div></div>
        <div class="stat-item reveal" style="transition-delay:.12s;"><div class="stat-num">100%</div><div class="stat-label">Google &amp; AI<br>Indexed Placements</div></div>
        <div class="stat-item reveal" style="transition-delay:.18s;"><div class="stat-num">₦20k</div><div class="stat-label">Starting Price for<br>Media Placements</div></div>
      </div>
    </div>
  </div>

  <section>
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">Our Services</span>
        <h2>Everything you need to control your media narrative</h2>
        <p>From a single press release to a full-year media retainer, our digital PR services are designed to put your brand in front of the right audiences at every stage of your growth.</p>
        <div class="rule"></div>
      </div>
      <div class="services-grid">
        <a href="/what-we-do/digital-pr-communication/" class="service-card reveal">
          <div class="service-card-icon">📡</div>
          <div class="service-card-title">About e-RP</div>
          <p class="service-card-desc">Discover our digital PR philosophy — how we combine media reach, editorial standards, and analytics to deliver measurable brand visibility across Nigeria and Africa.</p>
          <span class="service-card-cta">Learn more →</span>
        </a>
        <a href="/what-we-do/digital-pr-communication/thought-leadership/" class="service-card reveal" style="transition-delay:.06s;">
          <div class="service-card-icon">✍️</div>
          <div class="service-card-title">Thought Leadership</div>
          <p class="service-card-desc">Get published as a subject-matter expert in Vanguard, Guardian, BusinessDay, and 20+ top Nigerian and African outlets. Expert ghostwriting included.</p>
          <span class="service-card-cta">Explore packages →</span>
        </a>
        <a href="/what-we-do/digital-pr-communication/media-placement/" class="service-card reveal" style="transition-delay:.12s;">
          <div class="service-card-icon">📰</div>
          <div class="service-card-title">Media Placement &amp; Pricing</div>
          <p class="service-card-desc">Browse 105+ outlets across Nigerian national news, tech, lifestyle, African, and entertainment categories. Select your platforms and proceed directly to order.</p>
          <span class="service-card-cta">Browse outlets →</span>
        </a>
        <a href="/what-we-do/digital-pr-communication/quarterly-retainer/" class="service-card reveal" style="transition-delay:.18s;">
          <div class="service-card-icon">📅</div>
          <div class="service-card-title">Quarterly Retainer</div>
          <p class="service-card-desc">Stay in the news cycle every quarter with consistent, guaranteed media placements and a dedicated account manager. Built for brands with a story to tell.</p>
          <span class="service-card-cta">View retainer →</span>
        </a>
        <a href="/what-we-do/digital-pr-communication/bundles/" class="service-card reveal" style="transition-delay:.24s;">
          <div class="service-card-icon">📦</div>
          <div class="service-card-title">Bundles</div>
          <p class="service-card-desc">Four clearly priced bundles — Basic at ₦100k, Essential at ₦200k, Authority at ₦500k, and Executive at ₦1.1M. All-inclusive with writing, distribution, and reporting.</p>
          <span class="service-card-cta">See bundles →</span>
        </a>
        <a href="/what-we-do/digital-pr-communication/blog-network/" class="service-card reveal" style="transition-delay:.30s;">
          <div class="service-card-icon">🌐</div>
          <div class="service-card-title">Blog Network</div>
          <p class="service-card-desc">Get published across 10–100 curated Nigerian, African, and global micro-blog platforms. Every placement includes dofollow backlinks and 12–48 hour delivery.</p>
          <span class="service-card-cta">Explore network →</span>
        </a>
      </div>
    </div>
  </section>

  <div class="guarantee-strip">
    <div class="wrap">
      <div class="guarantee-inner">
        <div class="guarantee-item reveal"><span>⚡</span> Fast Distribution — 24hrs</div>
        <div class="guarantee-item reveal" style="transition-delay:.06s;"><span>✅</span> Guaranteed Placement — 100+ Sites or Refund</div>
        <div class="guarantee-item reveal" style="transition-delay:.12s;"><span>📊</span> Detailed Analytics &amp; SEO Report</div>
        <div class="guarantee-item reveal" style="transition-delay:.18s;"><span>🤖</span> Google &amp; AI Indexed</div>
      </div>
    </div>
  </div>

  <div class="media-section">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">Our Media Network</span>
        <h2>Your story reaches Nigeria's most authoritative voices</h2>
        <p>We have established distribution relationships with over 100 carefully vetted editorial platforms — from national newspapers to specialist tech and lifestyle outlets.</p>
        <div class="rule"></div>
      </div>
      <div class="partners-grid reveal" style="transition-delay:.08s;">
        <span class="partner-pill">Vanguard</span>
        <span class="partner-pill">BusinessDay</span>
        <span class="partner-pill">The Guardian Nigeria</span>
        <span class="partner-pill">The Nation</span>
        <span class="partner-pill">Premium Times</span>
        <span class="partner-pill">Daily Trust</span>
        <span class="partner-pill">Punch Nigeria</span>
        <span class="partner-pill">TechCabal</span>
        <span class="partner-pill">BellaNaija</span>
        <span class="partner-pill">Business Insider Africa</span>
        <span class="partner-pill">Nairametrics</span>
        <span class="partner-pill">Disrupt Africa</span>
        <span class="partner-pill">TechPoint Africa</span>
        <span class="partner-pill">Linda Ikeji Blog</span>
        <span class="partner-pill">Legit.ng</span>
        <span class="partner-pill">Pulse Nigeria</span>
        <span class="partner-pill">SunNews</span>
        <span class="partner-pill">Daily Post Nigeria</span>
        <span class="partner-pill">Leadership Nigeria</span>
        <span class="partner-pill">All Africa</span>
        <span class="partner-pill">Morocco World News</span>
        <span class="partner-pill">The East African</span>
      </div>
    </div>
  </div>

  <div class="how-works">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">How It Works</span>
        <h2>Published in three straightforward steps</h2>
        <div class="rule"></div>
      </div>
      <div class="steps-row">
        <div class="step reveal">
          <div class="step-num">1</div>
          <div class="step-title">Submit Your Brief</div>
          <p class="step-desc">Complete our structured brief form with your brand story, key messages, and preferred outlets. Our editorial team reviews every brief before accepting.</p>
        </div>
        <div class="step reveal" style="transition-delay:.08s;">
          <div class="step-num">2</div>
          <div class="step-title">Editorial Review</div>
          <p class="step-desc">Our in-house editors review and, where writing is included, produce SEO-optimised content that meets each outlet's editorial standards. You review before it goes live.</p>
        </div>
        <div class="step reveal" style="transition-delay:.16s;">
          <div class="step-num">3</div>
          <div class="step-title">Distribution &amp; Report</div>
          <p class="step-desc">Your story goes live across the selected outlets within the agreed timeline. You receive a full distribution report with live links, reach estimates, and an SEO backlink summary.</p>
        </div>
        <div class="step reveal" style="transition-delay:.24s;">
          <div class="step-num">4</div>
          <div class="step-title">Google &amp; AI Indexed</div>
          <p class="step-desc">Every placement is tracked until it appears in Google Search and AI platforms. We confirm indexing and provide the final verified links as part of your completion report.</p>
        </div>
      </div>
    </div>
  </div>

  <div class="cta-band">
    <div class="reveal">
      <span class="eyebrow eyebrow-lt">Get Started Today</span>
      <h2>Your first placement is one brief away</h2>
      <p>Tell us your story, your preferred outlets, and your timeline. Our editorial team will review your brief within 24 hours and confirm the placement plan before any payment is required.</p>
      <div class="cta-btns">
        <a href="/contact" class="btn-primary">Submit Your Brief</a>
        <a href="/what-we-do/digital-pr-communication/media-placement/" class="btn-outline">Browse Media Outlets</a>
      </div>
    </div>
  </div>"""

# ════════════════════════════════════════════════════════════════════════════
# PAGE 2: THOUGHT LEADERSHIP
# ════════════════════════════════════════════════════════════════════════════
P2_CSS = """
.tl-badges{display:flex;flex-wrap:wrap;gap:var(--sp-3);margin-bottom:var(--sp-7);}
.tl-badge{padding:6px 16px;background:rgba(30,180,150,.15);border:1px solid rgba(30,180,150,.3);border-radius:20px;font-size:var(--ts-sm);font-weight:600;color:var(--mint);}
.audience-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:var(--sp-5);}
.audience-card{background:var(--bg-alt);border-radius:var(--r);padding:var(--sp-5);text-align:center;}
.audience-icon{font-size:2rem;margin-bottom:var(--sp-3);}
.audience-title{font-size:var(--ts-md);font-weight:700;color:var(--txt);margin-bottom:var(--sp-2);}
.audience-desc{font-size:var(--ts-sm);color:var(--txt-2);}
.outlet-table{width:100%;border-collapse:collapse;margin-top:var(--sp-5);}
.outlet-table th{background:var(--forest);color:var(--white);padding:var(--sp-3) var(--sp-4);text-align:left;font-size:var(--ts-sm);}
.outlet-table td{padding:var(--sp-3) var(--sp-4);border-bottom:1px solid var(--border);font-size:var(--ts-sm);color:var(--txt-2);}
.outlet-table tr:hover td{background:var(--teal-pale);}
.outlet-price{font-weight:700;color:var(--cr);}
.pipeline{display:grid;grid-template-columns:repeat(4,1fr);gap:0;border:1px solid var(--border);border-radius:var(--r);overflow:hidden;margin-top:var(--sp-7);}
.pipe-step{padding:var(--sp-6);border-right:1px solid var(--border);position:relative;}
.pipe-step:last-child{border-right:none;}
.pipe-num{font-size:2.5rem;font-weight:700;color:rgba(13,61,40,.08);line-height:1;margin-bottom:var(--sp-3);}
.pipe-title{font-size:var(--ts-md);font-weight:700;color:var(--txt);margin-bottom:var(--sp-3);}
.pipe-desc{font-size:var(--ts-sm);color:var(--txt-2);line-height:1.65;}
@media(max-width:1024px){.audience-grid{grid-template-columns:1fr 1fr;}.pipeline{grid-template-columns:1fr 1fr;}.pipe-step:nth-child(2){border-right:none;}.pipe-step:nth-child(3){border-right:1px solid var(--border);border-top:1px solid var(--border);}.pipe-step:nth-child(4){border-top:1px solid var(--border);}}
@media(max-width:640px){.audience-grid{grid-template-columns:1fr;}.pipeline{grid-template-columns:1fr;}.pipe-step{border-right:none;border-bottom:1px solid var(--border);}}"""

P2_BODY = """
  <div class="hero" aria-labelledby="hero-h1">
    <div class="hero-content">
      <div class="hero-label reveal">Thought Leadership</div>
      <h1 id="hero-h1" class="hero-h1 reveal" style="transition-delay:.06s;">Don't Just Report the News.<br><strong>Lead the Conversation.</strong></h1>
      <p class="hero-desc reveal" style="transition-delay:.12s;">Get published as a named expert in Nigeria's most authoritative print and digital outlets. Our team handles the strategy, writing, and pitching — you get the byline and the credibility that comes with it.</p>
      <div class="tl-badges reveal" style="transition-delay:.18s;">
        <span class="tl-badge">Top Publications</span>
        <span class="tl-badge">Expert Writers</span>
        <span class="tl-badge">Byline Included</span>
        <span class="tl-badge">48–72hr Delivery</span>
      </div>
      <div class="hero-btns reveal" style="transition-delay:.24s;">
        <a href="/contact" class="btn-primary">Submit Your Brief</a>
        <a href="#packages" class="btn-outline">View Packages</a>
      </div>
    </div>
    <div class="hero-img"><img src="/assets/images/pr/thought-leadership.jpg" alt="A confident executive speaking at a press conference" loading="eager" onerror="this.style.opacity='0'"></div>
  </div>

  <section>
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">Who This Is For</span>
        <h2>Built for people who have something worth saying</h2>
        <div class="rule"></div>
      </div>
      <div class="audience-grid">
        <div class="audience-card reveal">
          <div class="audience-icon">🏢</div>
          <div class="audience-title">Executives &amp; C-Suite</div>
          <p class="audience-desc">CEOs, MDs, and board-level leaders who need to establish a public voice on industry trends and corporate direction.</p>
        </div>
        <div class="audience-card reveal" style="transition-delay:.06s;">
          <div class="audience-icon">🚀</div>
          <div class="audience-title">Founders &amp; Entrepreneurs</div>
          <p class="audience-desc">Startup founders building personal brands alongside their company narrative — positioning themselves as authorities, not just operators.</p>
        </div>
        <div class="audience-card reveal" style="transition-delay:.12s;">
          <div class="audience-icon">📋</div>
          <div class="audience-title">Policy Experts</div>
          <p class="audience-desc">Government officials, NGO leaders, and policy advocates shaping national discourse who need credible media placement for their positions.</p>
        </div>
        <div class="audience-card reveal" style="transition-delay:.18s;">
          <div class="audience-icon">🎓</div>
          <div class="audience-title">Academics &amp; Researchers</div>
          <p class="audience-desc">University professors, researchers, and think-tank analysts who want their insights to reach business and policy audiences, not just academic journals.</p>
        </div>
      </div>
    </div>
  </section>

  <section id="packages" style="background:var(--bg-alt);">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">Packages</span>
        <h2>Three ways to establish your thought leadership</h2>
        <div class="rule"></div>
      </div>
      <div class="pricing-grid">
        <div class="price-card reveal">
          <div class="price-tier">Single Placement</div>
          <div class="price-amount">Custom<small> pricing</small></div>
          <div class="price-features">
            <div class="price-feat">One op-ed or expert article</div>
            <div class="price-feat">Choice of outlet tier</div>
            <div class="price-feat">Expert ghostwriting included</div>
            <div class="price-feat">Your name &amp; byline on the piece</div>
            <div class="price-feat">One revision round</div>
            <div class="price-feat">48–72hr delivery</div>
          </div>
          <a href="/contact" class="btn-primary" style="width:100%;justify-content:center;">Get a Quote</a>
        </div>
        <div class="price-card featured reveal" style="transition-delay:.08s;">
          <div class="price-badge">Most Popular</div>
          <div class="price-tier">Authority Series</div>
          <div class="price-amount">Custom<small> pricing</small></div>
          <div class="price-features">
            <div class="price-feat">3–5 articles over 4–8 weeks</div>
            <div class="price-feat">Mix of outlet tiers</div>
            <div class="price-feat">Strategic brief &amp; content calendar</div>
            <div class="price-feat">Expert ghostwriting for all pieces</div>
            <div class="price-feat">Two revision rounds per piece</div>
            <div class="price-feat">Coordinated publication schedule</div>
            <div class="price-feat">Full analytics report on completion</div>
          </div>
          <a href="/contact" class="btn-primary" style="width:100%;justify-content:center;">Get a Quote</a>
        </div>
        <div class="price-card reveal" style="transition-delay:.16s;">
          <div class="price-tier">Tier-1 Exclusive</div>
          <div class="price-amount">Custom<small> pricing</small></div>
          <div class="price-features">
            <div class="price-feat">Placement in Vanguard, Guardian, Punch, BusinessDay, or The Nation</div>
            <div class="price-feat">Senior editorial handling</div>
            <div class="price-feat">Expert ghostwriting included</div>
            <div class="price-feat">Strategic positioning call</div>
            <div class="price-feat">Unlimited revisions until approval</div>
            <div class="price-feat">Social media amplification pack</div>
          </div>
          <a href="/contact" class="btn-primary" style="width:100%;justify-content:center;">Get a Quote</a>
        </div>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">Our Pipeline</span>
        <h2>Strategy to live article in four steps</h2>
        <div class="rule"></div>
      </div>
      <div class="pipeline">
        <div class="pipe-step reveal">
          <div class="pipe-num">01</div>
          <div class="pipe-title">Strategy Brief</div>
          <p class="pipe-desc">You complete a 7-question brief covering your area of expertise, the specific position you want to take, your preferred tone (Provocative, Inspiring, or Analytical), and the outlets you want to be published in.</p>
        </div>
        <div class="pipe-step reveal" style="transition-delay:.08s;">
          <div class="pipe-num">02</div>
          <div class="pipe-title">Expert Ghostwriting</div>
          <p class="pipe-desc">Our senior writers research, structure, and draft the article under your name. We write to the specific outlet's editorial voice and length requirements. You are credited as the author throughout.</p>
        </div>
        <div class="pipe-step reveal" style="transition-delay:.16s;">
          <div class="pipe-num">03</div>
          <div class="pipe-title">Your Review</div>
          <p class="pipe-desc">You receive the draft and approve or request changes. We work through your revisions until you are satisfied the piece accurately represents your position and voice before submitting to the outlet.</p>
        </div>
        <div class="pipe-step reveal" style="transition-delay:.24s;">
          <div class="pipe-num">04</div>
          <div class="pipe-title">Live &amp; Indexed</div>
          <p class="pipe-desc">The article is submitted to and published in the agreed outlet. You receive the live link, confirmation of Google indexing, and a performance summary within 7 days of publication.</p>
        </div>
      </div>
    </div>
  </section>

  <section style="background:var(--bg-alt);">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">Outlet Pricing Reference</span>
        <h2>Know what placement in each outlet costs</h2>
        <p>Pricing below is per article placement inclusive of editorial and distribution fees. Writing fees may apply separately for certain tiers.</p>
        <div class="rule"></div>
      </div>
      <table class="outlet-table reveal" style="transition-delay:.08s;">
        <thead><tr><th>Outlet</th><th>Tier</th><th style="text-align:right;">Per Placement</th></tr></thead>
        <tbody>
          <tr><td>The Guardian Nigeria</td><td>Premium National</td><td class="outlet-price" style="text-align:right;">₦40,000</td></tr>
          <tr><td>Metro News</td><td>National News</td><td class="outlet-price" style="text-align:right;">₦50,000</td></tr>
          <tr><td>New Telegraph / Blueprint / PM News</td><td>National News</td><td class="outlet-price" style="text-align:right;">₦100,000</td></tr>
          <tr><td>This Day / Tribune / Politics Nigeria / Daily Times</td><td>Premium National</td><td class="outlet-price" style="text-align:right;">₦120,000</td></tr>
          <tr><td>Daily Independent / Sun News</td><td>Premium National</td><td class="outlet-price" style="text-align:right;">₦130,000</td></tr>
          <tr><td>Vanguard / The Nation / Daily Trust / Leadership</td><td>Tier-1 National</td><td class="outlet-price" style="text-align:right;">₦150,000</td></tr>
          <tr><td>BusinessDay</td><td>Tier-1 Business</td><td class="outlet-price" style="text-align:right;">₦150,000</td></tr>
          <tr><td>Punch Nigeria</td><td>Tier-1 National</td><td class="outlet-price" style="text-align:right;">₦150,000</td></tr>
        </tbody>
      </table>
    </div>
  </section>

  <div class="cta-band">
    <div class="reveal">
      <span class="eyebrow eyebrow-lt">Begin Your Thought Leadership Journey</span>
      <h2>Your expert voice deserves a national platform</h2>
      <p>Start with our strategy brief — a 7-question form that takes 15 minutes to complete and gives our team everything they need to propose the right outlets, tone, and angle for your first placement.</p>
      <div class="cta-btns">
        <a href="/contact" class="btn-primary">Submit Your Brief</a>
        <a href="/what-we-do/digital-pr-communication/bundles/" class="btn-outline">View Bundle Packages</a>
      </div>
    </div>
  </div>"""

# ════════════════════════════════════════════════════════════════════════════
# PAGE 3: MEDIA PLACEMENT & PRICING (interactive)
# ════════════════════════════════════════════════════════════════════════════
P3_CSS = """
.media-hero{background:var(--forest-deep);padding:var(--sp-10) var(--sp-6);text-align:center;position:relative;overflow:hidden;}
.media-hero::before{content:'';position:absolute;inset:0;background:radial-gradient(ellipse at 30% 50%,rgba(30,180,150,.12),transparent 60%),radial-gradient(ellipse at 70% 50%,rgba(140,13,12,.1),transparent 60%);}
.media-hero-inner{position:relative;z-index:1;max-width:800px;margin:0 auto;}
.media-hero h1{font-size:clamp(2rem,4vw,3.2rem);font-weight:700;color:var(--white);margin-bottom:var(--sp-4);line-height:1.15;}
.media-hero h1 strong{color:var(--mint);}
.media-hero p{font-size:var(--ts-md);color:rgba(255,255,255,.75);margin-bottom:var(--sp-7);}
.selector-wrap{max-width:1100px;margin:0 auto;}
.cat-tabs{display:flex;flex-wrap:wrap;gap:var(--sp-3);margin-bottom:var(--sp-6);}
.cat-tab{padding:8px 20px;border:2px solid var(--border);border-radius:20px;font-size:var(--ts-sm);font-weight:600;cursor:pointer;background:var(--white);color:var(--txt-2);transition:all var(--dur-fast);}
.cat-tab.active,.cat-tab:hover{background:var(--cr);border-color:var(--cr);color:var(--white);}
.cat-section{display:none;}
.cat-section.visible{display:block;}
.cat-header{display:flex;align-items:center;justify-content:space-between;margin-bottom:var(--sp-5);padding-bottom:var(--sp-3);border-bottom:2px solid var(--border);}
.cat-title{font-size:var(--ts-xl);font-weight:700;color:var(--txt);}
.select-all-btn{padding:6px 16px;border:2px solid var(--teal);border-radius:8px;font-size:var(--ts-sm);font-weight:600;cursor:pointer;background:transparent;color:var(--teal);transition:all var(--dur-fast);}
.select-all-btn:hover{background:var(--teal);color:var(--white);}
.outlet-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--sp-3);}
.outlet-item{display:flex;align-items:center;gap:var(--sp-3);padding:var(--sp-4);border:2px solid var(--border);border-radius:10px;cursor:pointer;transition:all var(--dur-fast);background:var(--white);}
.outlet-item:hover{border-color:var(--teal);background:var(--teal-pale);}
.outlet-item.selected{border-color:var(--cr);background:var(--cr-pale);}
.outlet-check{width:20px;height:20px;border:2px solid var(--border);border-radius:4px;flex-shrink:0;display:flex;align-items:center;justify-content:center;font-size:.7rem;color:var(--cr);transition:all var(--dur-fast);}
.outlet-item.selected .outlet-check{background:var(--cr);border-color:var(--cr);color:var(--white);}
.outlet-name{font-size:var(--ts-sm);font-weight:600;color:var(--txt);flex:1;}
.outlet-price-tag{font-size:var(--ts-sm);font-weight:700;color:var(--cr);white-space:nowrap;}
.selection-bar{position:sticky;bottom:0;background:var(--forest);color:var(--white);padding:var(--sp-4) var(--sp-6);display:flex;align-items:center;justify-content:space-between;gap:var(--sp-5);z-index:100;border-top:3px solid var(--cr);flex-wrap:wrap;}
.selection-info{font-size:var(--ts-sm);}
.selection-count{font-weight:700;color:var(--mint);}
.selection-total{font-size:var(--ts-lg);font-weight:700;color:var(--white);}
.proceed-btn{padding:10px 28px;background:var(--cr);color:var(--white);border:none;border-radius:8px;font-size:var(--ts-sm);font-weight:700;cursor:pointer;transition:background var(--dur-fast);white-space:nowrap;}
.proceed-btn:hover{background:var(--cr-mid);}
.proceed-btn:disabled{background:rgba(255,255,255,.2);cursor:not-allowed;}
@media(max-width:900px){.outlet-grid{grid-template-columns:1fr 1fr;}}
@media(max-width:600px){.outlet-grid{grid-template-columns:1fr;}.selection-bar{flex-direction:column;text-align:center;}}"""

OUTLETS_JS = """
<script>
(function(){
var outlets={
  national:[
    {name:'Metro News',price:20000},{name:'Daily Independent',price:35000},{name:'PM News',price:35000},
    {name:'New Telegraph',price:35000},{name:'Blueprint',price:35000},{name:'This Day',price:40000},
    {name:'Nigerian Pilot',price:40000},{name:'The News Nigeria',price:40000},{name:'Tribune',price:45000},
    {name:'Vanguard',price:45000},{name:'Sun News',price:45000},{name:'The Guardian Nigeria',price:50000},
    {name:'AIT Online',price:50000},{name:'The Nation',price:55000},{name:'Daily Trust',price:55000},
    {name:'News Express',price:60000},{name:'The Conscience',price:65000},{name:'BusinessDay',price:80000},
    {name:'234 Star',price:80000},{name:'Gazette Nigeria',price:80000},{name:'Politics Nigeria',price:80000},
    {name:'Daily Post',price:100000},{name:'Leadership Nigeria',price:100000},{name:'Punch Nigeria',price:150000},
    {name:'Complete Sports',price:350000},{name:'Nigerian Daily Post',price:465000},{name:'Premium Times',price:500000}
  ],
  tech:[
    {name:'Tech Blit Blog',price:100000},{name:'Naija Tech Guide',price:150000},{name:'Tech City',price:185000},
    {name:'Tech Economy',price:200000},{name:'TechNext',price:200000},{name:'Techbuild Africa',price:250000},
    {name:'Tech Cabal',price:300000},{name:'TechPoint Africa',price:330000},{name:'Condia',price:350000},
    {name:'Nairametrics',price:400000}
  ],
  lifestyle:[
    {name:'Africshowbiz Magazine',price:40000},{name:'The Prime',price:50000},{name:'African Female Voices',price:100000},
    {name:'Miss Petite Nigeria',price:100000},{name:'Ladunliadi',price:120000},{name:'Style Vitae',price:150000},
    {name:'Fabwoman',price:150000},{name:'Vanguard Allure',price:150000},{name:'Women International',price:150000},
    {name:'Kanyi Daily',price:200000},{name:'Legit Ng',price:200000},{name:'Exquisite Magazine',price:200000},
    {name:'Zikoko Magazine',price:200000},{name:'BellaNaija Style',price:250000},{name:'City People',price:250000},
    {name:'YNaija',price:250000},{name:'Linda Ikeji Blog',price:350000},{name:'Pulse Nigeria',price:350000},
    {name:'Guardian Life',price:400000},{name:'Marie Claire Nigeria',price:650000},{name:'Leading Ladies Africa',price:750000}
  ],
  african:[
    {name:'Grey Life Africa',price:100000},{name:'MarketForces Africa',price:150000},
    {name:'Pulse Senegal',price:300000},{name:'Ghanaian Times',price:300000},{name:'Pulse Uganda',price:300000},
    {name:'Pulse Ghana',price:350000},{name:'Pulse Kenya',price:400000},{name:'Nairametrics',price:400000},
    {name:'Billionaire Africa',price:400000},{name:'Ghana Business News',price:450000},
    {name:'Kenyan Daily Post',price:470000},{name:'South African Daily Post',price:470000},
    {name:'Ghana Web',price:500000},{name:'Modern Ghana',price:500000},{name:'Disrupt Africa',price:600000},
    {name:'All Africa',price:735000},{name:'Morocco World News',price:950000},
    {name:'Business Insider Africa',price:1000000},{name:'Nation Africa',price:1400000},
    {name:'The East African',price:1400000},{name:'Okay Africa',price:1800000}
  ],
  music:[
    {name:'3 Micro Blogs',price:30000},{name:'5 Micro Blogs',price:50000},{name:'10 Micro Blogs',price:100000},
    {name:'We Talk Sound',price:150000},{name:'Guardian Music',price:150000},{name:'TooXclusive',price:150000},
    {name:'Naijaloaded',price:150000},{name:'TurnTable Charts',price:160000},{name:'Album Talks',price:200000},
    {name:'New Wave Magazine',price:200000},{name:'African Folder',price:200000},{name:'BellaNaija',price:235000},
    {name:'Notjustok',price:250000},{name:'Culture Custodian',price:350000},{name:'Native Mag',price:850000}
  ]
};

var fmt=function(n){return'₦'+n.toLocaleString('en-NG');};
var selected={};

function renderCat(catKey){
  var container=document.getElementById('cat-'+catKey);
  if(!container)return;
  var html='';
  outlets[catKey].forEach(function(o,i){
    var key=catKey+'-'+i;
    var sel=selected[key]?'selected':'';
    html+='<div class="outlet-item '+sel+'" data-key="'+key+'" data-price="'+o.price+'" onclick="toggleOutlet(this)"><div class="outlet-check">'+(selected[key]?'✓':'')+'</div><span class="outlet-name">'+o.name+'</span><span class="outlet-price-tag">'+fmt(o.price)+'</span></div>';
  });
  container.querySelector('.outlet-grid').innerHTML=html;
}

window.toggleOutlet=function(el){
  var key=el.dataset.key;
  var price=parseInt(el.dataset.price);
  if(selected[key]){delete selected[key];}
  else{selected[key]={price:price};}
  el.classList.toggle('selected');
  el.querySelector('.outlet-check').textContent=selected[key]?'✓':'';
  updateBar();
};

window.selectAllInCat=function(catKey){
  var allSelected=true;
  outlets[catKey].forEach(function(o,i){var key=catKey+'-'+i;if(!selected[key])allSelected=false;});
  outlets[catKey].forEach(function(o,i){
    var key=catKey+'-'+i;
    if(allSelected){delete selected[key];}else{selected[key]={price:o.price};}
  });
  renderCat(catKey);
  updateBar();
};

function updateBar(){
  var count=Object.keys(selected).length;
  var total=Object.values(selected).reduce(function(a,v){return a+v.price;},0);
  document.getElementById('sel-count').textContent=count+' platform'+(count!==1?'s':'')+' selected';
  document.getElementById('sel-total').textContent=count>0?'Total: '+fmt(total):'';
  var btn=document.getElementById('proceed-btn');
  btn.disabled=count===0;
}

window.showCat=function(catKey){
  document.querySelectorAll('.cat-tab').forEach(function(t){t.classList.toggle('active',t.dataset.cat===catKey);});
  document.querySelectorAll('.cat-section').forEach(function(s){s.classList.toggle('visible',s.id==='cat-'+catKey);});
};

window.proceedToOrder=function(){
  var count=Object.keys(selected).length;
  window.location.href='/contact/?outlets='+count+'_selected';
};

// init
Object.keys(outlets).forEach(renderCat);
showCat('national');
updateBar();
})();
</script>"""

P3_BODY = """
  <div class="media-hero">
    <div class="media-hero-inner">
      <span class="eyebrow eyebrow-teal">Media Placement &amp; Pricing</span>
      <h1 class="reveal">Grow Your Brand's Visibility Across<br><strong>Top Media Outlets</strong></h1>
      <p class="reveal" style="transition-delay:.08s;">Starting from ₦20,000, with Google-indexed placements on every order. Browse our full catalogue of 105+ verified media outlets across five categories.</p>
      <div class="stats-row" style="max-width:860px;margin:0 auto var(--sp-7);border:1px solid rgba(255,255,255,.12);border-radius:var(--r);overflow:hidden;">
        <div class="stat-item"><div class="stat-num">105+</div><div class="stat-label">Media Outlets</div></div>
        <div class="stat-item"><div class="stat-num">5</div><div class="stat-label">Categories</div></div>
        <div class="stat-item"><div class="stat-num">100%</div><div class="stat-label">Google Indexed</div></div>
        <div class="stat-item"><div class="stat-num">₦20k</div><div class="stat-label">Starting From</div></div>
      </div>
      <div class="cta-btns reveal" style="transition-delay:.12s;">
        <a href="#selector" class="btn-primary">Browse All Outlets</a>
        <a href="/contact" class="btn-outline">Register to Get Started</a>
      </div>
    </div>
  </div>

  <section id="selector">
    <div class="wrap selector-wrap">
      <div class="section-head reveal">
        <span class="eyebrow">Platform Selector</span>
        <h2>Select your outlets and proceed to order</h2>
        <p>Click any outlet to select it. Your running total appears at the bottom of the page. When ready, click "Proceed to Order" to complete your placement request.</p>
        <div class="rule"></div>
      </div>

      <div class="cat-tabs reveal" style="transition-delay:.08s;">
        <button class="cat-tab active" data-cat="national" onclick="showCat('national')">🇳🇬 Nigerian National News</button>
        <button class="cat-tab" data-cat="tech" onclick="showCat('tech')">💻 Tech Outlets</button>
        <button class="cat-tab" data-cat="lifestyle" onclick="showCat('lifestyle')">✨ Lifestyle</button>
        <button class="cat-tab" data-cat="african" onclick="showCat('african')">🌍 African</button>
        <button class="cat-tab" data-cat="music" onclick="showCat('music')">🎵 Music &amp; Entertainment</button>
      </div>

      <div id="cat-national" class="cat-section visible">
        <div class="cat-header"><span class="cat-title">Nigerian National News</span><button class="select-all-btn" onclick="selectAllInCat('national')">Select All</button></div>
        <div class="outlet-grid"></div>
      </div>
      <div id="cat-tech" class="cat-section">
        <div class="cat-header"><span class="cat-title">Tech Outlets</span><button class="select-all-btn" onclick="selectAllInCat('tech')">Select All</button></div>
        <div class="outlet-grid"></div>
      </div>
      <div id="cat-lifestyle" class="cat-section">
        <div class="cat-header"><span class="cat-title">Lifestyle</span><button class="select-all-btn" onclick="selectAllInCat('lifestyle')">Select All</button></div>
        <div class="outlet-grid"></div>
      </div>
      <div id="cat-african" class="cat-section">
        <div class="cat-header"><span class="cat-title">African Platforms</span><button class="select-all-btn" onclick="selectAllInCat('african')">Select All</button></div>
        <div class="outlet-grid"></div>
      </div>
      <div id="cat-music" class="cat-section">
        <div class="cat-header"><span class="cat-title">Music &amp; Entertainment</span><button class="select-all-btn" onclick="selectAllInCat('music')">Select All</button></div>
        <div class="outlet-grid"></div>
      </div>
    </div>
  </section>

  <div class="selection-bar">
    <div class="selection-info"><span class="selection-count" id="sel-count">0 platforms selected</span></div>
    <div class="selection-total" id="sel-total"></div>
    <button class="proceed-btn" id="proceed-btn" onclick="proceedToOrder()" disabled>Proceed to Order</button>
  </div>

  <section>
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">How It Works</span>
        <h2>From selection to published — in four steps</h2>
        <div class="rule"></div>
      </div>
      <div class="steps-row">
        <div class="step reveal"><div class="step-num">1</div><div class="step-title">Browse Outlets</div><p class="step-desc">Use the platform selector above to explore our five outlet categories and select the platforms that match your brand, budget, and audience.</p></div>
        <div class="step reveal" style="transition-delay:.08s;"><div class="step-num">2</div><div class="step-title">Register or Log In</div><p class="step-desc">Create a free account or log in to your existing GreaterHeight account to save your selections and access your order history.</p></div>
        <div class="step reveal" style="transition-delay:.16s;"><div class="step-num">3</div><div class="step-title">Select &amp; Pay</div><p class="step-desc">Confirm your selected platforms, review the total, and complete your payment securely. We accept bank transfer and all major card payments.</p></div>
        <div class="step reveal" style="transition-delay:.24s;"><div class="step-num">4</div><div class="step-title">Published &amp; Indexed</div><p class="step-desc">Your content is submitted, published, and confirmed as Google-indexed. You receive live links and an SEO report within the outlet's delivery window.</p></div>
      </div>
    </div>
  </section>

  <div class="cta-band">
    <div class="reveal">
      <span class="eyebrow eyebrow-lt">Ready to Get Published?</span>
      <h2>Create a free account and place your first order today</h2>
      <p>Your account saves your platform preferences, stores your past placements, and lets you reorder with one click. No subscription required — pay per placement.</p>
      <div class="cta-btns">
        <a href="/contact" class="btn-primary">Create Free Account</a>
        <a href="/what-we-do/digital-pr-communication/bundles/" class="btn-outline">View Bundle Packages</a>
      </div>
    </div>
  </div>
  """ + OUTLETS_JS

# ════════════════════════════════════════════════════════════════════════════
# PAGE 4: QUARTERLY RETAINER
# ════════════════════════════════════════════════════════════════════════════
P4_CSS = """
.problem-solution{display:grid;grid-template-columns:1fr 1fr;gap:0;}
.problem-pane,.solution-pane{padding:var(--sp-10) var(--sp-8);}
.problem-pane{background:var(--bg-alt);}
.solution-pane{background:var(--white);}
.pane-eyebrow{font-size:var(--ts-xs);font-weight:700;text-transform:uppercase;letter-spacing:.1em;margin-bottom:var(--sp-5);}
.pane-eyebrow.red{color:var(--cr);}
.pane-eyebrow.teal{color:var(--teal);}
.pane-h3{font-size:clamp(1.4rem,2.5vw,2rem);font-weight:700;color:var(--txt);margin-bottom:var(--sp-5);line-height:1.25;}
.pain-list{display:flex;flex-direction:column;gap:var(--sp-4);}
.pain-item{display:flex;gap:var(--sp-3);align-items:flex-start;}
.pain-icon{width:28px;height:28px;border-radius:50%;background:var(--cr-pale);color:var(--cr);display:flex;align-items:center;justify-content:center;font-size:.8rem;font-weight:700;flex-shrink:0;margin-top:2px;}
.pain-text{font-size:var(--ts-sm);color:var(--txt-2);line-height:1.65;}
.solution-list{display:flex;flex-direction:column;gap:var(--sp-4);}
.sol-item{display:flex;gap:var(--sp-3);align-items:flex-start;}
.sol-icon{width:28px;height:28px;border-radius:50%;background:var(--teal-pale);color:var(--teal);display:flex;align-items:center;justify-content:center;font-size:.8rem;font-weight:700;flex-shrink:0;margin-top:2px;}
.sol-text{font-size:var(--ts-sm);color:var(--txt-2);line-height:1.65;}
.fit-grid{display:grid;grid-template-columns:1fr 1fr;gap:var(--sp-7);}
.fit-col-head{font-size:var(--ts-lg);font-weight:700;color:var(--txt);margin-bottom:var(--sp-5);padding-bottom:var(--sp-3);border-bottom:2px solid var(--border);}
.fit-col-head.red{border-bottom-color:var(--cr);}
.fit-col-head.teal{border-bottom-color:var(--teal);}
.fit-items{display:flex;flex-direction:column;gap:var(--sp-3);}
.fit-item{display:flex;gap:var(--sp-3);align-items:flex-start;font-size:var(--ts-sm);color:var(--txt-2);line-height:1.6;}
.fit-item::before{content:"✓";color:var(--teal);font-weight:700;flex-shrink:0;}
.fit-item.no::before{content:"✗";color:var(--cr);}
.inclusions-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--sp-5);}
.inclusion-item{display:flex;gap:var(--sp-3);align-items:flex-start;}
.inclusion-icon{font-size:1.3rem;flex-shrink:0;margin-top:2px;}
.inclusion-title{font-size:var(--ts-sm);font-weight:700;color:var(--txt);margin-bottom:3px;}
.inclusion-desc{font-size:var(--ts-xs);color:var(--txt-2);}
@media(max-width:900px){.problem-solution{grid-template-columns:1fr;}.fit-grid{grid-template-columns:1fr;}.inclusions-grid{grid-template-columns:1fr 1fr;}}
@media(max-width:600px){.inclusions-grid{grid-template-columns:1fr;}}"""

P4_BODY = """
  <div class="hero" aria-labelledby="hero-h1">
    <div class="hero-content">
      <div class="hero-label reveal">Quarterly Retainer</div>
      <h1 id="hero-h1" class="hero-h1 reveal" style="transition-delay:.06s;">Stay in the News.<br><strong>Every Quarter.</strong></h1>
      <p class="hero-desc reveal" style="transition-delay:.12s;">A 12-week media coverage commitment that keeps your brand consistently visible across Nigeria's top outlets. Guaranteed placements, a dedicated account manager, and zero sourcing stress.</p>
      <div style="display:flex;flex-wrap:wrap;gap:var(--sp-3);margin-bottom:var(--sp-7);" class="reveal" style="transition-delay:.18s;">
        <span style="padding:5px 14px;background:rgba(30,180,150,.15);border:1px solid rgba(30,180,150,.3);border-radius:20px;font-size:var(--ts-xs);font-weight:600;color:var(--mint);">Consistent Media Coverage</span>
        <span style="padding:5px 14px;background:rgba(30,180,150,.15);border:1px solid rgba(30,180,150,.3);border-radius:20px;font-size:var(--ts-xs);font-weight:600;color:var(--mint);">Guaranteed Placements</span>
        <span style="padding:5px 14px;background:rgba(30,180,150,.15);border:1px solid rgba(30,180,150,.3);border-radius:20px;font-size:var(--ts-xs);font-weight:600;color:var(--mint);">Zero Stress</span>
      </div>
      <div class="hero-btns reveal" style="transition-delay:.24s;">
        <a href="/contact" class="btn-primary">Enquire About Retainer</a>
        <a href="/what-we-do/digital-pr-communication/bundles/" class="btn-outline">Prefer One-Off? View Bundles</a>
      </div>
    </div>
    <div class="hero-img"><img src="/assets/images/pr/quarterly-retainer.jpg" alt="A PR team reviewing media coverage analytics on a large display" loading="eager" onerror="this.style.opacity='0'"></div>
  </div>

  <div class="problem-solution">
    <div class="problem-pane">
      <div class="pane-eyebrow red reveal">The Problem</div>
      <h3 class="pane-h3 reveal" style="transition-delay:.06s;">Ad-hoc PR creates visibility gaps that damage brand momentum</h3>
      <div class="pain-list">
        <div class="pain-item reveal" style="transition-delay:.08s;"><div class="pain-icon">!</div><p class="pain-text"><strong>Inconsistent presence</strong> — brands that only appear in media when launching something are forgotten between announcements. Journalists and audiences expect regular voices.</p></div>
        <div class="pain-item reveal" style="transition-delay:.12s;"><div class="pain-icon">!</div><p class="pain-text"><strong>No editorial relationships</strong> — one-off placements do not build the outlet relationships that lead to being called for comment, being featured in round-ups, or being profiled unprompted.</p></div>
        <div class="pain-item reveal" style="transition-delay:.16s;"><div class="pain-icon">!</div><p class="pain-text"><strong>Reactive rather than strategic</strong> — without a quarterly plan, PR becomes crisis management and launch support rather than a proactive brand-building tool.</p></div>
        <div class="pain-item reveal" style="transition-delay:.20s;"><div class="pain-icon">!</div><p class="pain-text"><strong>No SEO compounding</strong> — a single article provides one backlink. Twelve articles over twelve weeks build a compounding SEO signal that rivals cannot easily replicate.</p></div>
      </div>
    </div>
    <div class="solution-pane">
      <div class="pane-eyebrow teal reveal">The Solution</div>
      <h3 class="pane-h3 reveal" style="transition-delay:.06s;">A quarterly retainer gives you a consistent media presence on autopilot</h3>
      <div class="solution-list">
        <div class="sol-item reveal" style="transition-delay:.08s;"><div class="sol-icon">✓</div><p class="sol-text"><strong>Guaranteed placements every month</strong> — your retainer locks in a minimum number of confirmed placements per month across agreed-upon outlets.</p></div>
        <div class="sol-item reveal" style="transition-delay:.12s;"><div class="sol-icon">✓</div><p class="sol-text"><strong>Dedicated account manager</strong> — one person who knows your brand, your messaging, and your media strategy handles everything. No briefing from scratch each time.</p></div>
        <div class="sol-item reveal" style="transition-delay:.16s;"><div class="sol-icon">✓</div><p class="sol-text"><strong>Quarterly content calendar</strong> — we plan 12 weeks of stories, angles, and outlets in advance, so your media presence aligns with your business calendar and not just reactive news.</p></div>
        <div class="sol-item reveal" style="transition-delay:.20s;"><div class="sol-icon">✓</div><p class="sol-text"><strong>Pan-African coverage options</strong> — retainer clients can include African regional outlets alongside Nigerian nationals, extending reach to Ghana, Kenya, South Africa, and beyond.</p></div>
      </div>
    </div>
  </div>

  <section>
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">Is a Retainer Right for You?</span>
        <h2>Honest criteria for who this works for</h2>
        <div class="rule"></div>
      </div>
      <div class="fit-grid">
        <div>
          <div class="fit-col-head teal reveal">This is for you if you are…</div>
          <div class="fit-items">
            <div class="fit-item reveal" style="transition-delay:.04s;">A founder, CMO, or PR lead responsible for sustained brand visibility</div>
            <div class="fit-item reveal" style="transition-delay:.08s;">A business or brand with news happening at least once per month</div>
            <div class="fit-item reveal" style="transition-delay:.12s;">A public figure building a media presence over six to twelve months</div>
            <div class="fit-item reveal" style="transition-delay:.16s;">An executive who needs consistent editorial backlinks for SEO authority</div>
            <div class="fit-item reveal" style="transition-delay:.20s;">A brand that needs pan-African media coverage alongside Nigerian nationals</div>
          </div>
        </div>
        <div>
          <div class="fit-col-head red reveal">This is not for you if you…</div>
          <div class="fit-items">
            <div class="fit-item no reveal" style="transition-delay:.04s;">Have no news, launches, or expert positions to share in the next quarter</div>
            <div class="fit-item no reveal" style="transition-delay:.08s;">Cannot commit to consistent input for storytelling over 12 weeks</div>
            <div class="fit-item no reveal" style="transition-delay:.12s;">Prefer one-off placements to test the channel first (see our Bundles)</div>
            <div class="fit-item no reveal" style="transition-delay:.16s;">Need a placement within 48 hours rather than a planned campaign</div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section style="background:var(--bg-alt);">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">What's Included</span>
        <h2>Everything managed for you, every quarter</h2>
        <div class="rule"></div>
      </div>
      <div class="inclusions-grid">
        <div class="inclusion-item reveal"><div class="inclusion-icon">✍️</div><div><div class="inclusion-title">Quarterly Writing &amp; Editing</div><div class="inclusion-desc">All article writing, editing, and proofreading handled in-house. No outsourcing.</div></div></div>
        <div class="inclusion-item reveal" style="transition-delay:.06s;"><div class="inclusion-icon">📰</div><div><div class="inclusion-title">Guaranteed Placements</div><div class="inclusion-desc">Minimum confirmed outlet placements every month of the retainer period.</div></div></div>
        <div class="inclusion-item reveal" style="transition-delay:.12s;"><div class="inclusion-icon">📊</div><div><div class="inclusion-title">Analytics Reports</div><div class="inclusion-desc">Monthly performance reports with live links, reach data, and backlink tracking.</div></div></div>
        <div class="inclusion-item reveal" style="transition-delay:.18s;"><div class="inclusion-icon">🔗</div><div><div class="inclusion-title">SEO Backlinks</div><div class="inclusion-desc">Every placement includes at least one dofollow backlink to your preferred landing page.</div></div></div>
        <div class="inclusion-item reveal" style="transition-delay:.24s;"><div class="inclusion-icon">👤</div><div><div class="inclusion-title">Dedicated Account Manager</div><div class="inclusion-desc">One point of contact who manages every aspect of your retainer from brief to report.</div></div></div>
        <div class="inclusion-item reveal" style="transition-delay:.30s;"><div class="inclusion-icon">🌍</div><div><div class="inclusion-title">Pan-African Reach</div><div class="inclusion-desc">Optional coverage across Ghana, Kenya, South Africa, and other African markets.</div></div></div>
      </div>
    </div>
  </section>

  <div class="cta-band">
    <div class="reveal">
      <span class="eyebrow eyebrow-lt">Custom Pricing — Contact Us</span>
      <h2>Retainer pricing is based on your specific outlet mix and coverage volume</h2>
      <p>We design every retainer to match your brand's story cadence, outlet preferences, and quarterly budget. Book a 30-minute scoping call and we will outline a 12-week plan before you commit.</p>
      <div class="cta-btns">
        <a href="/contact" class="btn-primary">Book a Scoping Call</a>
        <a href="/what-we-do/digital-pr-communication/bundles/" class="btn-outline">View One-Off Bundles</a>
      </div>
    </div>
  </div>"""

# ════════════════════════════════════════════════════════════════════════════
# PAGE 5: BUNDLES
# ════════════════════════════════════════════════════════════════════════════
P5_CSS = """
.bundles-intro{background:var(--forest-deep);padding:var(--sp-10) var(--sp-6);text-align:center;}
.bundles-intro h1{font-size:clamp(2rem,4vw,3rem);font-weight:700;color:var(--white);margin-bottom:var(--sp-4);}
.bundles-intro p{font-size:var(--ts-md);color:rgba(255,255,255,.75);max-width:600px;margin:0 auto;}
.bundle-features{display:grid;grid-template-columns:repeat(4,1fr);gap:var(--sp-5);margin-top:var(--sp-7);}
.bundle-feat{text-align:center;padding:var(--sp-5);}
.bundle-feat-icon{font-size:1.8rem;margin-bottom:var(--sp-3);}
.bundle-feat-title{font-size:var(--ts-sm);font-weight:700;color:var(--white);}
.bundle-feat-desc{font-size:var(--ts-xs);color:rgba(255,255,255,.6);margin-top:var(--sp-2);}
.guarantee-banner{background:var(--teal);padding:var(--sp-5) var(--sp-6);text-align:center;margin:var(--sp-7) 0;}
.guarantee-banner p{font-size:var(--ts-md);font-weight:600;color:var(--white);}
.guarantee-banner span{color:var(--mint);}
@media(max-width:900px){.bundle-features{grid-template-columns:1fr 1fr;}.pricing-grid{grid-template-columns:1fr 1fr;}}
@media(max-width:600px){.bundle-features{grid-template-columns:1fr 1fr;}}"""

P5_BODY = """
  <div class="bundles-intro">
    <div class="reveal">
      <span class="eyebrow eyebrow-lt">PR Bundles</span>
      <h1>Simple, Clear Bundles.<br>No Hidden Fees.</h1>
      <p>Four all-inclusive press release distribution bundles — from a first placement to full-scale executive media coverage. Every bundle includes writing, distribution, analytics, and guaranteed Google indexing.</p>
    </div>
    <div class="bundle-features">
      <div class="bundle-feat reveal"><div class="bundle-feat-icon">🤖</div><div class="bundle-feat-title">AI &amp; Google Indexed</div><div class="bundle-feat-desc">Every placement confirmed indexed on Google and AI platforms</div></div>
      <div class="bundle-feat reveal" style="transition-delay:.06s;"><div class="bundle-feat-icon">🌍</div><div class="bundle-feat-title">Nigeria, Africa &amp; Global</div><div class="bundle-feat-desc">Distribution across national, African, and global platforms</div></div>
      <div class="bundle-feat reveal" style="transition-delay:.12s;"><div class="bundle-feat-icon">✍️</div><div class="bundle-feat-title">Expert Editorial</div><div class="bundle-feat-desc">In-house editorial review on every bundle tier</div></div>
      <div class="bundle-feat reveal" style="transition-delay:.18s;"><div class="bundle-feat-icon">🛡️</div><div class="bundle-feat-title">Money-Back Guarantee</div><div class="bundle-feat-desc">Full refund if we cannot deliver your guaranteed placements</div></div>
    </div>
  </div>

  <section>
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">Pricing</span>
        <h2>Choose the bundle that fits your reach and budget</h2>
        <div class="rule"></div>
      </div>
      <div class="pricing-grid">
        <div class="price-card reveal">
          <div class="price-tier">Basic</div>
          <div class="price-amount">₦100,000<small> one-time</small></div>
          <div class="price-features">
            <div class="price-feat">2 national news outlets</div>
            <div class="price-feat">3 micro-blog platforms</div>
            <div class="price-feat">Google indexing confirmed</div>
            <div class="price-feat">1 revision round</div>
            <div class="price-feat">24-hour delivery</div>
            <div class="price-feat">As Seen On badge</div>
          </div>
          <a href="/contact" class="btn-outline-dark" style="width:100%;justify-content:center;">Get Started</a>
        </div>
        <div class="price-card featured reveal" style="transition-delay:.08s;">
          <div class="price-badge">Most Popular</div>
          <div class="price-tier">Essential</div>
          <div class="price-amount">₦200,000<small> one-time</small></div>
          <div class="price-features">
            <div class="price-feat">3 national news outlets</div>
            <div class="price-feat">10 micro-blog platforms</div>
            <div class="price-feat">Writing included</div>
            <div class="price-feat">SEO headline optimisation</div>
            <div class="price-feat">1 revision round</div>
            <div class="price-feat">1–3 day delivery</div>
            <div class="price-feat">Detailed analytics report</div>
          </div>
          <a href="/contact" class="btn-primary" style="width:100%;justify-content:center;">Get Started</a>
        </div>
        <div class="price-card reveal" style="transition-delay:.16s;">
          <div class="price-tier">Authority</div>
          <div class="price-amount">₦500,000<small> one-time</small></div>
          <div class="price-features">
            <div class="price-feat">6 national outlets</div>
            <div class="price-feat">20 micro-blogs with backlinks</div>
            <div class="price-feat">Writing included</div>
            <div class="price-feat">Search &amp; image optimisation</div>
            <div class="price-feat">AI platform visibility</div>
            <div class="price-feat">2 revision rounds</div>
            <div class="price-feat">Full SEO &amp; backlink report</div>
          </div>
          <a href="/contact" class="btn-outline-dark" style="width:100%;justify-content:center;">Get Started</a>
        </div>
        <div class="price-card reveal" style="transition-delay:.24s;">
          <div class="price-tier">Executive</div>
          <div class="price-amount">₦1,100,000<small> one-time</small></div>
          <div class="price-features">
            <div class="price-feat">10 premium national outlets</div>
            <div class="price-feat">50 micro-blogs with backlinks</div>
            <div class="price-feat">Strategy call included</div>
            <div class="price-feat">Premium SEO optimisation</div>
            <div class="price-feat">AI visibility confirmation</div>
            <div class="price-feat">Media monitoring for 30 days</div>
            <div class="price-feat">3 revision rounds</div>
          </div>
          <a href="/contact" class="btn-outline-dark" style="width:100%;justify-content:center;">Get Started</a>
        </div>
      </div>
      <div class="guarantee-banner reveal">
        <p>🛡️ <span>Money-Back Guarantee</span> — If we cannot deliver all guaranteed placements in your bundle, we refund the undelivered portion in full. No questions asked.</p>
      </div>
    </div>
  </section>

  <section style="background:var(--bg-alt);">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">What's In Every Bundle</span>
        <h2>Included as standard, regardless of tier</h2>
        <div class="rule"></div>
      </div>
      <div class="card-grid g3">
        <div class="card reveal"><div class="card-icon teal">🤖</div><div class="card-title">AI &amp; Google Indexed</div><p class="card-desc">Every placement is confirmed as indexed in both Google Search and major AI retrieval systems. We provide verified index confirmation links.</p></div>
        <div class="card reveal" style="transition-delay:.06s;"><div class="card-icon">🌍</div><div class="card-title">Nigeria, Africa &amp; Global Reach</div><p class="card-desc">Placements span Nigerian national media, pan-African platforms, and selected global outlets depending on your bundle tier.</p></div>
        <div class="card reveal" style="transition-delay:.12s;"><div class="card-icon teal">📝</div><div class="card-title">Expert Editorial Review</div><p class="card-desc">Every piece of content is reviewed by our editorial team for accuracy, SEO, and outlet-specific style before submission.</p></div>
        <div class="card reveal" style="transition-delay:.18s;"><div class="card-icon">📰</div><div class="card-title">Premium Media Placements</div><p class="card-desc">We place only on verified, high-authority outlets. No spam sites, no low-DA blogs, no content farms.</p></div>
        <div class="card reveal" style="transition-delay:.24s;"><div class="card-icon teal">📊</div><div class="card-title">Detailed SEO Report</div><p class="card-desc">On completion, you receive a full report listing every live placement, its domain authority, estimated reach, and backlink confirmation.</p></div>
        <div class="card reveal" style="transition-delay:.30s;"><div class="card-icon">🏷️</div><div class="card-title">"As Seen On" Badge</div><p class="card-desc">Every client receives a customised "As Seen On" badge listing their outlet names, ready to display on their website and marketing materials.</p></div>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">How It Works</span>
        <h2>Three steps from brief to published</h2>
        <div class="rule"></div>
      </div>
      <div class="steps-row" style="grid-template-columns:repeat(3,1fr);">
        <div class="step reveal"><div class="step-num">1</div><div class="step-title">Choose Your Bundle</div><p class="step-desc">Select the bundle that matches your reach goals and budget. If unsure, start with Essential — it covers the most popular use cases and delivers real results.</p></div>
        <div class="step reveal" style="transition-delay:.08s;"><div class="step-num">2</div><div class="step-title">Submit Your Content</div><p class="step-desc">Complete our brief form with your press release draft (or request our writing service). We review for quality and outlet compatibility before proceeding.</p></div>
        <div class="step reveal" style="transition-delay:.16s;"><div class="step-num">3</div><div class="step-title">Published &amp; Reported</div><p class="step-desc">Your content goes live across the bundle's outlets within the agreed delivery window. You receive live links, the SEO report, and your As Seen On badge.</p></div>
      </div>
    </div>
  </section>

  <section style="background:var(--bg-alt);">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">Common Questions</span>
        <h2>What people ask before placing their first order</h2>
        <div class="rule"></div>
      </div>
      <div class="faq-wrap">
        <div class="accordion-item open reveal"><button class="accordion-btn" onclick="toggleAccordion(this)" aria-expanded="true"><h4>Do I need to write the press release myself?</h4><span class="accordion-icon">+</span></button><div class="accordion-body"><p>No. All bundles from Essential upward include our writing service. For the Basic bundle, you can supply your own draft or add writing as an optional extra. Our editors will always review and optimise your content for each outlet's requirements, regardless of tier.</p></div></div>
        <div class="accordion-item reveal" style="transition-delay:.04s;"><button class="accordion-btn" onclick="toggleAccordion(this)" aria-expanded="false"><h4>How long does distribution take?</h4><span class="accordion-icon">+</span></button><div class="accordion-body"><p>Basic bundle: 24 hours. Essential: 1–3 days. Authority: 3–5 days. Executive: 5–7 days. These timelines account for editorial review, writing (if included), and outlet submission processes. Actual publication times vary by outlet.</p></div></div>
        <div class="accordion-item reveal" style="transition-delay:.08s;"><button class="accordion-btn" onclick="toggleAccordion(this)" aria-expanded="false"><h4>What if an outlet refuses my content?</h4><span class="accordion-icon">+</span></button><div class="accordion-body"><p>If an outlet declines your content after editorial review, we substitute an equivalent or higher-tier outlet at no additional charge. If we cannot find a suitable substitute, we apply the per-outlet value as a credit toward your next order. Our money-back guarantee covers any placements we cannot deliver.</p></div></div>
        <div class="accordion-item reveal" style="transition-delay:.12s;"><button class="accordion-btn" onclick="toggleAccordion(this)" aria-expanded="false"><h4>Can I choose which outlets I appear in?</h4><span class="accordion-icon">+</span></button><div class="accordion-body"><p>Yes. Within your bundle's outlet count, you can select preferred outlets from our catalogue. For Executive tier, you can hand-pick all 10 national outlets. For lower tiers, we select from your preferred categories and confirm before submitting.</p></div></div>
        <div class="accordion-item reveal" style="transition-delay:.16s;"><button class="accordion-btn" onclick="toggleAccordion(this)" aria-expanded="false"><h4>Is there a reseller or agency programme?</h4><span class="accordion-icon">+</span></button><div class="accordion-body"><p>Yes. Agencies and resellers can access volume pricing and white-label reporting. Contact our partnerships team for reseller rates and terms. We work with PR agencies, marketing consultancies, and digital agencies across Nigeria and Africa.</p></div></div>
        <div class="accordion-item reveal" style="transition-delay:.20s;"><button class="accordion-btn" onclick="toggleAccordion(this)" aria-expanded="false"><h4>What payment methods do you accept?</h4><span class="accordion-icon">+</span></button><div class="accordion-body"><p>We accept Nigerian bank transfer, all major debit and credit cards, and USSD payments. For Executive bundles and quarterly retainers, we can arrange invoice-based payment with net-7 terms for verified businesses.</p></div></div>
      </div>
    </div>
  </section>

  <div class="cta-band">
    <div class="reveal">
      <span class="eyebrow eyebrow-lt">Ready to Get Published?</span>
      <h2>Your first media placement is one bundle away</h2>
      <p>Start with the Essential bundle — it is our most popular entry point for businesses placing their first press release with us. Full writing, distribution to 13 outlets, and a detailed SEO report included.</p>
      <div class="cta-btns">
        <a href="/contact" class="btn-primary">Order the Essential Bundle</a>
        <a href="/what-we-do/digital-pr-communication/media-placement/" class="btn-outline">Browse Individual Outlets</a>
      </div>
    </div>
  </div>"""

# ════════════════════════════════════════════════════════════════════════════
# PAGE 6: BLOG NETWORK
# ════════════════════════════════════════════════════════════════════════════
P6_CSS = """
.blog-net-hero{position:relative;overflow:hidden;background:var(--forest-deep);min-height:60vh;display:flex;align-items:center;}
.blog-net-hero-inner{position:relative;z-index:2;max-width:700px;padding:var(--sp-10) max(var(--sp-6),calc(50vw - 600px + var(--sp-6)));}
.blog-net-hero::before{content:'';position:absolute;inset:0;background:radial-gradient(ellipse at 80% 50%,rgba(30,180,150,.15),transparent 60%);}
.audience-badges{display:flex;flex-wrap:wrap;gap:var(--sp-3);margin-top:var(--sp-7);}
.audience-badge{padding:6px 16px;border:1px solid rgba(255,255,255,.2);border-radius:20px;font-size:var(--ts-sm);color:rgba(255,255,255,.8);}
@media(max-width:900px){.blog-net-hero-inner{max-width:100%;}}"""

P6_BODY = """
  <div class="blog-net-hero" aria-labelledby="hero-h1">
    <div class="blog-net-hero-inner">
      <div class="hero-label reveal">Blog Network</div>
      <h1 id="hero-h1" class="hero-h1 reveal" style="transition-delay:.06s;">Get Published on<br><strong>100+ Sites</strong></h1>
      <p class="hero-desc reveal" style="transition-delay:.12s;">Amplify your message across our curated network of Nigerian, African, and global micro-blog platforms. Every placement includes dofollow backlinks, Google indexing, and delivery in 12–48 hours. We write it for you.</p>
      <div class="hero-btns reveal" style="transition-delay:.18s;">
        <a href="/contact" class="btn-primary">Start Your Campaign</a>
        <a href="/what-we-do/digital-pr-communication/bundles/" class="btn-outline">View Full Bundles</a>
      </div>
    </div>
  </div>

  <div class="stats-band">
    <div class="wrap">
      <div class="stats-row">
        <div class="stat-item reveal"><div class="stat-num">100+</div><div class="stat-label">Blog Platforms<br>in Our Network</div></div>
        <div class="stat-item reveal" style="transition-delay:.06s;"><div class="stat-num">100%</div><div class="stat-label">Dofollow<br>Backlinks</div></div>
        <div class="stat-item reveal" style="transition-delay:.12s;"><div class="stat-num">12–48hr</div><div class="stat-label">Delivery<br>Timeframe</div></div>
        <div class="stat-item reveal" style="transition-delay:.18s;"><div class="stat-num">We</div><div class="stat-label">Write Your<br>Content</div></div>
      </div>
    </div>
  </div>

  <section>
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">Packages</span>
        <h2>Choose your platform count</h2>
        <p>All packages include writing, dofollow backlinks, SEO-optimised placement, and Google indexing. Scale your reach by choosing more platforms.</p>
        <div class="rule"></div>
      </div>
      <div class="pricing-grid">
        <div class="price-card reveal">
          <div class="price-tier">Starter</div>
          <div class="price-amount">₦75,000<small> one-time</small></div>
          <div class="price-features">
            <div class="price-feat">10 blog platforms</div>
            <div class="price-feat">Dofollow backlinks</div>
            <div class="price-feat">Google indexed</div>
            <div class="price-feat">12–48hr delivery</div>
            <div class="price-feat">SEO-optimised placement</div>
            <div class="price-feat">Writing included</div>
          </div>
          <a href="/contact" class="btn-outline-dark" style="width:100%;justify-content:center;">Get Started</a>
        </div>
        <div class="price-card reveal" style="transition-delay:.08s;">
          <div class="price-tier">Growth</div>
          <div class="price-amount">₦150,000<small> one-time</small></div>
          <div class="price-features">
            <div class="price-feat">30 blog platforms</div>
            <div class="price-feat">Dofollow backlinks</div>
            <div class="price-feat">Google indexed</div>
            <div class="price-feat">12–48hr delivery</div>
            <div class="price-feat">SEO-optimised placement</div>
            <div class="price-feat">Writing included</div>
          </div>
          <a href="/contact" class="btn-outline-dark" style="width:100%;justify-content:center;">Get Started</a>
        </div>
        <div class="price-card featured reveal" style="transition-delay:.16s;">
          <div class="price-badge">Most Popular</div>
          <div class="price-tier">Authority</div>
          <div class="price-amount">₦280,000<small> one-time</small></div>
          <div class="price-features">
            <div class="price-feat">60 blog platforms</div>
            <div class="price-feat">Dofollow backlinks</div>
            <div class="price-feat">Google indexed</div>
            <div class="price-feat">12–48hr delivery</div>
            <div class="price-feat">SEO-optimised placement</div>
            <div class="price-feat">Writing included</div>
            <div class="price-feat">Full backlink report</div>
          </div>
          <a href="/contact" class="btn-primary" style="width:100%;justify-content:center;">Get Started</a>
        </div>
        <div class="price-card reveal" style="transition-delay:.24s;">
          <div class="price-tier">Dominator</div>
          <div class="price-amount">₦450,000<small> one-time</small></div>
          <div class="price-features">
            <div class="price-feat">100 blog platforms</div>
            <div class="price-feat">Dofollow backlinks</div>
            <div class="price-feat">Google indexed</div>
            <div class="price-feat">12–48hr delivery</div>
            <div class="price-feat">SEO-optimised placement</div>
            <div class="price-feat">Writing included</div>
            <div class="price-feat">Full backlink report</div>
            <div class="price-feat">Priority support</div>
          </div>
          <a href="/contact" class="btn-outline-dark" style="width:100%;justify-content:center;">Get Started</a>
        </div>
      </div>
    </div>
  </section>

  <section style="background:var(--bg-alt);">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">Why Blog Network Placements Work</span>
        <h2>What you get with every order</h2>
        <div class="rule"></div>
      </div>
      <div class="feat-strip">
        <div class="feat-item reveal">
          <div class="feat-icon">🔗</div>
          <div>
            <div class="feat-title">Dofollow Backlinks</div>
            <p class="feat-desc">Every placement includes dofollow links to your website or landing page — the kind that Google weighs when calculating domain authority and search rankings.</p>
          </div>
        </div>
        <div class="feat-item reveal" style="transition-delay:.06s;">
          <div class="feat-icon">🤖</div>
          <div>
            <div class="feat-title">Google Indexable</div>
            <p class="feat-desc">Every blog in our network is verified as Google-indexable. Your content is confirmed as crawled and indexed within the delivery window.</p>
          </div>
        </div>
        <div class="feat-item reveal" style="transition-delay:.12s;">
          <div class="feat-icon">⚡</div>
          <div>
            <div class="feat-title">12–48 Hour Delivery</div>
            <p class="feat-desc">Blog network placements are our fastest service. Most orders go live within 24 hours of content approval, with the full batch completing within 48 hours.</p>
          </div>
        </div>
        <div class="feat-item reveal" style="transition-delay:.18s;">
          <div class="feat-icon">✍️</div>
          <div>
            <div class="feat-title">We Write It For You</div>
            <p class="feat-desc">Supply a brief or a draft and our writers produce SEO-optimised content tailored to each platform's audience and format. No extra charge.</p>
          </div>
        </div>
        <div class="feat-item reveal" style="transition-delay:.24s;">
          <div class="feat-icon">📊</div>
          <div>
            <div class="feat-title">Backlink Report Included</div>
            <p class="feat-desc">On completion, you receive a detailed report listing every live URL, the domain authority of each platform, and confirmation of indexing status.</p>
          </div>
        </div>
        <div class="feat-item reveal" style="transition-delay:.30s;">
          <div class="feat-icon">🌐</div>
          <div>
            <div class="feat-title">Nigerian, African &amp; Global</div>
            <p class="feat-desc">Our 100+ platform network spans Nigerian, African, and global micro-blogs, giving you geographic diversity alongside topical relevance.</p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">Who Uses Blog Network Placements</span>
        <h2>Built for anyone who needs backlinks and reach</h2>
        <div class="rule"></div>
      </div>
      <div class="card-grid g3">
        <div class="card reveal"><div class="card-icon teal">🏢</div><div class="card-title">Business Owners</div><p class="card-desc">Businesses building domain authority to rank higher in search results and appear more credible to potential clients researching their services online.</p></div>
        <div class="card reveal" style="transition-delay:.06s;"><div class="card-icon">👔</div><div class="card-title">Professionals</div><p class="card-desc">Consultants, coaches, and independent professionals who need an online presence that shows up when prospects search for their name or expertise.</p></div>
        <div class="card reveal" style="transition-delay:.12s;"><div class="card-icon teal">📈</div><div class="card-title">Digital Marketers</div><p class="card-desc">Marketing teams running link-building campaigns for clients and needing reliable, high-volume blog placement at transparent, predictable pricing.</p></div>
        <div class="card reveal" style="transition-delay:.18s;"><div class="card-icon">🏛️</div><div class="card-title">Agencies</div><p class="card-desc">PR and digital agencies looking for a white-label blog placement partner to handle the distribution side of their client campaigns.</p></div>
        <div class="card reveal" style="transition-delay:.24s;"><div class="card-icon teal">✍️</div><div class="card-title">Content Creators</div><p class="card-desc">YouTubers, podcasters, and content creators amplifying new releases and building the backlink profile that drives algorithmic visibility.</p></div>
        <div class="card reveal" style="transition-delay:.30s;"><div class="card-icon">🏢</div><div class="card-title">Organisations</div><p class="card-desc">NGOs, religious organisations, and civic bodies building an online presence to support fundraising, advocacy, and public communications.</p></div>
      </div>
    </div>
  </section>

  <div class="cta-band">
    <div class="reveal">
      <span class="eyebrow eyebrow-lt">Start Your Blog Network Campaign</span>
      <h2>60+ dofollow backlinks in 48 hours</h2>
      <p>The Authority package — 60 platforms at ₦280,000 — is our most popular entry point for SEO-focused clients. Submit your brief and our team will confirm the campaign plan within 24 hours.</p>
      <div class="cta-btns">
        <a href="/contact" class="btn-primary">Start Your Campaign</a>
        <a href="/what-we-do/digital-pr-communication/bundles/" class="btn-outline">View Full PR Bundles</a>
      </div>
    </div>
  </div>"""

# ════════════════════════════════════════════════════════════════════════════
# PAGE 7: BLOG AND ARTICLES
# ════════════════════════════════════════════════════════════════════════════
P7_CSS = """
.blog-header{background:var(--bg-alt);padding:var(--sp-9) 0;}
.blog-header h1{font-size:clamp(2rem,3.5vw,2.8rem);font-weight:700;color:var(--txt);margin-bottom:var(--sp-3);}
.blog-header p{font-size:var(--ts-md);color:var(--txt-2);}
.blog-layout{display:grid;grid-template-columns:1fr 320px;gap:var(--sp-7);max-width:1200px;margin:0 auto;padding:var(--sp-9) var(--sp-6);}
.cat-filter{display:flex;flex-wrap:wrap;gap:var(--sp-2);margin-bottom:var(--sp-6);}
.cat-pill{padding:5px 14px;border:1px solid var(--border);border-radius:16px;font-size:var(--ts-sm);cursor:pointer;background:var(--white);color:var(--txt-2);transition:all var(--dur-fast);}
.cat-pill.active,.cat-pill:hover{background:var(--cr);border-color:var(--cr);color:var(--white);}
.article-cards{display:flex;flex-direction:column;gap:var(--sp-5);}
.article-card{background:var(--white);border:1px solid var(--border);border-radius:var(--r);overflow:hidden;display:grid;grid-template-columns:200px 1fr;transition:box-shadow var(--dur-fast);}
.article-card:hover{box-shadow:var(--sh-md);}
.article-thumb{background:var(--bg-alt);min-height:160px;display:flex;align-items:center;justify-content:center;font-size:3rem;}
.article-body{padding:var(--sp-5);}
.article-cat{font-size:var(--ts-xs);font-weight:700;text-transform:uppercase;letter-spacing:.08em;color:var(--cr);margin-bottom:var(--sp-2);}
.article-title{font-size:var(--ts-lg);font-weight:700;color:var(--txt);line-height:1.3;margin-bottom:var(--sp-3);}
.article-title a:hover{color:var(--cr);}
.article-meta{font-size:var(--ts-xs);color:var(--txt-3);}
.article-excerpt{font-size:var(--ts-sm);color:var(--txt-2);line-height:1.65;margin-top:var(--sp-3);}
.article-read-more{display:inline-block;margin-top:var(--sp-4);font-size:var(--ts-sm);font-weight:700;color:var(--cr);}
.blog-sidebar{display:flex;flex-direction:column;gap:var(--sp-5);}
.sidebar-widget{background:var(--white);border:1px solid var(--border);border-radius:var(--r);padding:var(--sp-5);}
.sidebar-widget-title{font-size:var(--ts-sm);font-weight:700;text-transform:uppercase;letter-spacing:.08em;color:var(--txt-3);margin-bottom:var(--sp-4);padding-bottom:var(--sp-3);border-bottom:1px solid var(--border);}
.sidebar-cats{display:flex;flex-direction:column;gap:var(--sp-2);}
.sidebar-cat{display:flex;justify-content:space-between;font-size:var(--ts-sm);color:var(--txt-2);padding:4px 0;}
.sidebar-cat a:hover{color:var(--cr);}
.sidebar-cat-count{background:var(--bg-alt);padding:1px 8px;border-radius:10px;font-size:var(--ts-xs);color:var(--txt-3);}
@media(max-width:900px){.blog-layout{grid-template-columns:1fr;}.article-card{grid-template-columns:1fr;}.article-thumb{min-height:100px;}}"""

P7_BODY = """
  <div class="blog-header">
    <div class="wrap">
      <span class="eyebrow">Digital PR Insights</span>
      <h1>Blog and Articles</h1>
      <p>Expert guidance on press release distribution, media strategy, and PR in Nigeria and Africa — from the GreaterHeight Digital PR team.</p>
    </div>
  </div>

  <div class="blog-layout">
    <div>
      <div class="cat-filter">
        <span class="cat-pill active">All Posts (5)</span>
        <span class="cat-pill">Industry News (1)</span>
        <span class="cat-pill">Press Release Tips (4)</span>
        <span class="cat-pill">Success Stories (0)</span>
      </div>
      <div class="article-cards">
        <article class="article-card reveal">
          <div class="article-thumb">📰</div>
          <div class="article-body">
            <div class="article-cat">Press Release Tips</div>
            <h2 class="article-title"><a href="/what-we-do/digital-pr-communication/blog/how-long-does-it-take-to-get-published/">How Long Does It Take to Get Published, and What Happens After You Pay?</a></h2>
            <div class="article-meta">November 9, 2026 &nbsp;·&nbsp; 7 min read</div>
            <p class="article-excerpt">A complete timeline from brief submission to live article, with what to expect at each stage of our distribution process — including what happens when an outlet delays or declines.</p>
            <a href="/what-we-do/digital-pr-communication/blog/how-long-does-it-take-to-get-published/" class="article-read-more">Read Article →</a>
          </div>
        </article>
        <article class="article-card reveal" style="transition-delay:.06s;">
          <div class="article-thumb">📈</div>
          <div class="article-body">
            <div class="article-cat">Press Release Tips</div>
            <h2 class="article-title"><a href="/what-we-do/digital-pr-communication/blog/does-pr-help-google-ranking/">Does PR Help Your Google Ranking? What to Expect and What Not To</a></h2>
            <div class="article-meta">November 9, 2026 &nbsp;·&nbsp; 8 min read</div>
            <p class="article-excerpt">The honest answer to whether press release distribution improves your search rankings — including the specific types of backlinks that move the needle and those that do not.</p>
            <a href="/what-we-do/digital-pr-communication/blog/does-pr-help-google-ranking/" class="article-read-more">Read Article →</a>
          </div>
        </article>
        <article class="article-card reveal" style="transition-delay:.12s;">
          <div class="article-thumb">🗞️</div>
          <div class="article-body">
            <div class="article-cat">Press Release Tips</div>
            <h2 class="article-title"><a href="/what-we-do/digital-pr-communication/blog/how-to-get-featured-in-nigerian-news-outlets/">How to Get Featured in Nigerian News Outlets (Step by Step)</a></h2>
            <div class="article-meta">November 9, 2026 &nbsp;·&nbsp; 10 min read</div>
            <p class="article-excerpt">A practical guide to getting your brand, person, or story placed in Vanguard, BusinessDay, The Nation, and other major Nigerian outlets — including what editors actually look for.</p>
            <a href="/what-we-do/digital-pr-communication/blog/how-to-get-featured-in-nigerian-news-outlets/" class="article-read-more">Read Article →</a>
          </div>
        </article>
        <article class="article-card reveal" style="transition-delay:.18s;">
          <div class="article-thumb">✏️</div>
          <div class="article-body">
            <div class="article-cat">Press Release Tips</div>
            <h2 class="article-title"><a href="/what-we-do/digital-pr-communication/blog/press-release-vs-sponsored-post-vs-oped/">Press Release vs Sponsored Post vs Op-Ed: Which One Do You Need?</a></h2>
            <div class="article-meta">November 9, 2026 &nbsp;·&nbsp; 6 min read</div>
            <p class="article-excerpt">Three different media formats, three different purposes, and three different price points. This guide helps you choose the right one for your objective before you spend a naira.</p>
            <a href="/what-we-do/digital-pr-communication/blog/press-release-vs-sponsored-post-vs-oped/" class="article-read-more">Read Article →</a>
          </div>
        </article>
        <article class="article-card reveal" style="transition-delay:.24s;">
          <div class="article-thumb">💰</div>
          <div class="article-body">
            <div class="article-cat">Industry News</div>
            <h2 class="article-title"><a href="/what-we-do/digital-pr-communication/blog/how-much-does-press-release-distribution-cost-in-nigeria/">How Much Does Press Release Distribution Cost in Nigeria?</a></h2>
            <div class="article-meta">November 9, 2026 &nbsp;·&nbsp; 9 min read</div>
            <p class="article-excerpt">A transparent breakdown of media placement rates across Nigerian national newspapers, tech outlets, and lifestyle platforms — with real figures and what drives price variation by outlet tier.</p>
            <a href="/what-we-do/digital-pr-communication/blog/how-much-does-press-release-distribution-cost-in-nigeria/" class="article-read-more">Read Article →</a>
          </div>
        </article>
      </div>
    </div>
    <aside class="blog-sidebar">
      <div class="sidebar-widget reveal">
        <div class="sidebar-widget-title">Categories</div>
        <div class="sidebar-cats">
          <div class="sidebar-cat"><a href="#">Press Release Tips</a><span class="sidebar-cat-count">4</span></div>
          <div class="sidebar-cat"><a href="#">Industry News</a><span class="sidebar-cat-count">1</span></div>
          <div class="sidebar-cat"><a href="#">Success Stories</a><span class="sidebar-cat-count">0</span></div>
        </div>
      </div>
      <div class="sidebar-widget reveal" style="transition-delay:.08s;background:var(--forest-deep);border-color:transparent;">
        <div class="sidebar-widget-title" style="color:var(--mint);border-bottom-color:rgba(255,255,255,.1);">Ready to Get Published?</div>
        <p style="font-size:var(--ts-sm);color:rgba(255,255,255,.7);margin-bottom:var(--sp-5);">Start with our Essential Bundle — ₦200,000 for placement in 3 national outlets and 10 micro-blogs. Full writing and analytics included.</p>
        <a href="/what-we-do/digital-pr-communication/bundles/" class="btn-primary" style="width:100%;justify-content:center;">View Bundles</a>
      </div>
      <div class="sidebar-widget reveal" style="transition-delay:.12s;">
        <div class="sidebar-widget-title">Our Services</div>
        <div class="sidebar-cats">
          <div class="sidebar-cat"><a href="/what-we-do/digital-pr-communication/thought-leadership/">Thought Leadership</a></div>
          <div class="sidebar-cat"><a href="/what-we-do/digital-pr-communication/media-placement/">Media Placement &amp; Pricing</a></div>
          <div class="sidebar-cat"><a href="/what-we-do/digital-pr-communication/quarterly-retainer/">Quarterly Retainer</a></div>
          <div class="sidebar-cat"><a href="/what-we-do/digital-pr-communication/bundles/">PR Bundles</a></div>
          <div class="sidebar-cat"><a href="/what-we-do/digital-pr-communication/blog-network/">Blog Network</a></div>
        </div>
      </div>
    </aside>
  </div>

  <div class="cta-band">
    <div class="reveal">
      <span class="eyebrow eyebrow-lt">From Reading to Publishing</span>
      <h2>Put what you have learned to work</h2>
      <p>Every article on this blog leads to one practical next step — a brief, a bundle order, or a conversation with our editorial team. We are ready when you are.</p>
      <div class="cta-btns">
        <a href="/contact" class="btn-primary">Start Your PR Campaign</a>
        <a href="/what-we-do/digital-pr-communication/media-placement/" class="btn-outline">Browse Media Outlets</a>
      </div>
    </div>
  </div>"""

# ════════════════════════════════════════════════════════════════════════════
# BUILD ALL PAGES
# ════════════════════════════════════════════════════════════════════════════
PR_BC = [("/", "Home"), ("/what-we-do/", "What We Do"), ("/what-we-do/digital-pr-communication/", "Digital PR &amp; Communication")]

pages = [
    # (filepath, title, desc, url, page_css, breadcrumb_items, body, current_dpr)
    (
        f"{BASE}{PR}/index.html",
        "Digital PR &amp; Communication",
        "GreaterHeight's electronic PR service distributes your brand story to 100+ verified Nigerian, African, and global media outlets. Google-indexed on every order. Starting from ₦20,000.",
        f"{PR}/",
        P1_CSS,
        [("/", "Home"), ("/what-we-do/", "What We Do"), (None, "Digital PR &amp; Communication")],
        P1_BODY,
        True
    ),
    (
        f"{BASE}{PR}/thought-leadership/index.html",
        "Thought Leadership PR",
        "Get published as a named expert in Vanguard, Guardian, BusinessDay, and 20+ top Nigerian and African media outlets. Expert ghostwriting, strategic brief, and guaranteed byline placement.",
        f"{PR}/thought-leadership/",
        P2_CSS,
        PR_BC + [(None, "Thought Leadership")],
        P2_BODY,
        False
    ),
    (
        f"{BASE}{PR}/media-placement/index.html",
        "Media Placement &amp; Pricing",
        "Browse 105+ Nigerian, African, and global media outlets with transparent per-placement pricing. Select your platforms and proceed to order. Starting from ₦20,000, 100% Google-indexed.",
        f"{PR}/media-placement/",
        P3_CSS,
        PR_BC + [(None, "Media Placement &amp; Pricing")],
        P3_BODY,
        False
    ),
    (
        f"{BASE}{PR}/quarterly-retainer/index.html",
        "Quarterly PR Retainer",
        "12-week media coverage commitment with guaranteed monthly placements, dedicated account manager, and pan-African reach. Consistent brand presence in Nigeria's top outlets every quarter.",
        f"{PR}/quarterly-retainer/",
        P4_CSS,
        PR_BC + [(None, "Quarterly Retainer")],
        P4_BODY,
        False
    ),
    (
        f"{BASE}{PR}/bundles/index.html",
        "PR Bundles",
        "Four all-inclusive press release distribution bundles. Basic ₦100k, Essential ₦200k, Authority ₦500k, Executive ₦1.1M. Writing, distribution, analytics, and Google indexing included. Money-back guarantee.",
        f"{PR}/bundles/",
        P5_CSS,
        PR_BC + [(None, "Bundles")],
        P5_BODY,
        False
    ),
    (
        f"{BASE}{PR}/blog-network/index.html",
        "Blog Network",
        "Get published on 10–100 curated Nigerian, African, and global micro-blog platforms. Dofollow backlinks, 12–48hr delivery, writing included. From ₦75,000 for 10 platforms.",
        f"{PR}/blog-network/",
        P6_CSS,
        PR_BC + [(None, "Blog Network")],
        P6_BODY,
        False
    ),
    (
        f"{BASE}{PR}/blog/index.html",
        "Blog and Articles",
        "Expert insights on press release distribution, media strategy, and PR in Nigeria and Africa. Tips, pricing guides, and how-to articles from the GreaterHeight Digital PR team.",
        f"{PR}/blog/",
        P7_CSS,
        PR_BC + [(None, "Blog and Articles")],
        P7_BODY,
        False
    ),
]

for filepath, title, desc, url, page_css, bc_items, body, current_dpr in pages:
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    content = make_page(title, desc, url, page_css, bc_items, body, current_dpr=current_dpr)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"✓ {filepath}")

print("\nAll 7 Digital PR pages generated successfully!")
