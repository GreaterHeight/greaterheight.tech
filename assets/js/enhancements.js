/* GreaterHeight Technologies: shared enhancements
   Theme toggle (dark mode), language switch, click-to-load maps and video players.
   The head script written by tools/sync_enhancements.py sets the theme before first paint;
   this file adds the controls and components. */
(function(){
  'use strict';
  var doc=document, root=doc.documentElement;
  var KEY='gh_theme';

  function store(k,v){try{if(v===null)localStorage.removeItem(k);else localStorage.setItem(k,v);}catch(e){}}
  function read(k){try{return localStorage.getItem(k);}catch(e){return null;}}
  function currentTheme(){
    var t=root.getAttribute('data-theme');
    if(t==='dark'||t==='light')return t;
    return (window.matchMedia&&matchMedia('(prefers-color-scheme: dark)').matches)?'dark':'light';
  }
  function applyTheme(t){root.setAttribute('data-theme',t);}

  var SVG_MOON='<svg class="gh-icon-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>';
  var SVG_SUN='<svg class="gh-icon-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>';

  var isFr=(root.getAttribute('lang')||'').toLowerCase().indexOf('fr')===0;
  var T=isFr?{dark:'Passer en mode sombre',light:'Passer en mode clair',lang:'English',langLabel:'Switch to English',langHref:'/'}
            :{dark:'Switch to dark mode',light:'Switch to light mode',lang:'FR',langLabel:'Lire en français',langHref:'/fr/'};

  function themeButton(){
    var b=doc.createElement('button');
    b.type='button';b.className='gh-tool-btn gh-theme-toggle';
    b.innerHTML=SVG_MOON+SVG_SUN;
    function sync(){var d=currentTheme()==='dark';b.setAttribute('aria-pressed',String(d));b.setAttribute('aria-label',d?T.light:T.dark);b.title=b.getAttribute('aria-label');}
    b.addEventListener('click',function(){var n=currentTheme()==='dark'?'light':'dark';applyTheme(n);store(KEY,n);syncAll();});
    b._sync=sync;sync();return b;
  }
  function alternateFor(){
    var want=isFr?'en':'fr',links=doc.querySelectorAll('link[rel="alternate"][hreflang]'),i,l,h;
    for(i=0;i<links.length;i++){l=links[i];h=(l.getAttribute('hreflang')||'').toLowerCase();
      if(h===want||h.indexOf(want+'-')===0)return l.getAttribute('href');}
    return null;
  }
  function langLink(){
    var href=alternateFor();
    if(!href)href=T.langHref;
    try{var u=new URL(href,location.href);if(u.origin===location.origin)href=u.pathname+u.search+u.hash;}catch(e){}
    var a=doc.createElement('a');
    a.className='gh-tool-btn gh-lang-switch';a.href=href;
    a.setAttribute('hreflang',isFr?'en':'fr');a.setAttribute('lang',isFr?'en':'fr');
    a.textContent=T.lang;a.setAttribute('aria-label',T.langLabel);a.title=T.langLabel;
    return a;
  }

  var buttons=[];
  function syncAll(){buttons.forEach(function(b){b._sync();});}

  function mountTools(){
    var nav=doc.getElementById('main-nav'),trigger=nav&&nav.querySelector('.nav-search-trigger');
    if(trigger&&!doc.querySelector('.gh-tools')){
      var li=doc.createElement('li');li.className='nav-item gh-tools';
      var tb=themeButton();buttons.push(tb);li.appendChild(tb);li.appendChild(langLink());
      trigger.parentNode.insertBefore(li,trigger.nextSibling);
    }
    var drawer=doc.querySelector('#mobile-nav .mobile-drawer');
    if(drawer&&!drawer.querySelector('.gh-drawer-tools')){
      var wrap=doc.createElement('div');wrap.className='gh-drawer-tools';
      var tb2=themeButton();buttons.push(tb2);wrap.appendChild(tb2);wrap.appendChild(langLink());
      var links=drawer.querySelector('.drawer-links');
      if(links&&links.parentNode===drawer)drawer.insertBefore(wrap,links);else drawer.appendChild(wrap);
    }
  }

  /* Follow the device setting while the visitor has made no choice */
  if(window.matchMedia){
    var mq=matchMedia('(prefers-color-scheme: dark)');
    var onChange=function(){if(!read(KEY)){applyTheme(mq.matches?'dark':'light');syncAll();}};
    if(mq.addEventListener)mq.addEventListener('change',onChange);else if(mq.addListener)mq.addListener(onChange);
  }

  /* Click-to-load map: nothing from the map provider loads until the visitor asks */
  function initMaps(){
    var maps=doc.querySelectorAll('.gh-map[data-embed]');
    Array.prototype.forEach.call(maps,function(m){
      var btn=m.querySelector('.gh-map-load');if(!btn||btn._ready)return;btn._ready=true;
      btn.addEventListener('click',function(){
        var f=doc.createElement('iframe');
        f.src=m.getAttribute('data-embed');f.title=m.getAttribute('data-title')||'Map';
        f.loading='lazy';f.referrerPolicy='no-referrer';
        f.setAttribute('allowfullscreen','');
        btn.parentNode.replaceChild(f,btn);
      });
    });
  }

  /* Click-to-load video: YouTube (privacy-enhanced domain) or a file on this site */
  function initVideos(){
    var vids=doc.querySelectorAll('.gh-video');
    Array.prototype.forEach.call(vids,function(v){
      var btn=v.querySelector('.gh-video-play');if(!btn||btn._ready)return;btn._ready=true;
      var poster=v.getAttribute('data-poster');
      if(poster)v.style.backgroundImage='url("'+poster+'")';
      btn.addEventListener('click',function(){
        var yt=v.getAttribute('data-youtube'),src=v.getAttribute('data-src'),title=v.getAttribute('data-title')||'Video',el;
        if(yt&&/^[A-Za-z0-9_-]{6,20}$/.test(yt)){
          el=doc.createElement('iframe');
          el.src='https://www.youtube-nocookie.com/embed/'+yt+'?autoplay=1&rel=0';
          el.title=title;el.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';
          el.setAttribute('allowfullscreen','');el.referrerPolicy='strict-origin-when-cross-origin';
        }else if(src){
          el=doc.createElement('video');el.src=src;el.controls=true;el.autoplay=true;el.playsInline=true;
          el.setAttribute('aria-label',title);if(poster)el.poster=poster;
        }else return;
        v.innerHTML='';v.appendChild(el);if(el.focus)el.focus();
      });
    });
  }

  function init(){mountTools();initMaps();initVideos();}
  if(doc.readyState==='loading')doc.addEventListener('DOMContentLoaded',init);else init();
})();
