/* GreaterHeight site search: one script and one index (search-index.js) for every page.
   Opens with the search button, "/" or Ctrl/Cmd+K. Arrow keys move, Enter opens, Esc closes.
   Matching: every word typed must appear in the page title, section, address or description. */
(function () {
  'use strict';
  var overlay = document.getElementById('search-overlay');
  if (!overlay) return;

  /* Pages carried their own older search code. Replacing these nodes with clones drops those listeners,
     so this script is the only one in charge. */
  function fresh(node) { var c = node.cloneNode(true); node.parentNode.replaceChild(c, node); return c; }
  overlay = fresh(overlay);
  var btn = document.getElementById('search-btn');
  if (btn) btn = fresh(btn);
  var input = overlay.querySelector('.search-input-row input');
  var results = overlay.querySelector('.search-results');
  var escBtn = overlay.querySelector('.search-esc-badge');
  if (!input || !results) return;

  var INDEX = (window.GH_SEARCH_INDEX || []).map(function (it) {
    return { t: it.t, p: it.p, g: it.g, d: it.d || '',
             tl: it.t.toLowerCase(), gl: it.g.toLowerCase(), dl: (it.d || '').toLowerCase(),
             pl: it.p.toLowerCase().replace(/[\/-]+/g, ' ') };
  });
  var POPULAR = ['/what-we-do/', '/what-we-do/engineering/custom-software/', '/case-studies/', '/who-we-are/', '/contact/'];

  var css = document.createElement('style');
  css.textContent =
    '.gh-sr-head{padding:.7rem 1.25rem .3rem;font-size:.7rem;letter-spacing:.06em;text-transform:uppercase;color:var(--txt-3,#8a8a84);font-weight:600}' +
    '.gh-sr-item{display:block;padding:.65rem 1.25rem;text-decoration:none;color:var(--txt,#1a1a1a);border-left:3px solid transparent}' +
    '.gh-sr-item:hover,.gh-sr-item.active{background:rgba(13,61,40,.07);border-left-color:var(--teal,#005A3C);outline:none}' +
    '.gh-sr-title{font-size:.95rem;font-weight:600;line-height:1.3}' +
    '.gh-sr-desc{font-size:.8rem;color:var(--txt-3,#6b6b66);line-height:1.4;margin-top:.15rem;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}' +
    '.gh-sr-none{padding:1.5rem 1.25rem;color:var(--txt-3,#6b6b66);font-size:.9rem;line-height:1.5}' +
    '.gh-sr-none a{color:var(--teal,#005A3C);font-weight:600}';
  document.head.appendChild(css);

  var active = -1;
  function esc(s) { return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
  function trim(s, n) { return s.length > n ? s.slice(0, n - 1).replace(/\s+\S*$/, '') + '…' : s; }

  function search(q) {
    var words = q.toLowerCase().split(/\s+/).filter(Boolean), out = [];
    INDEX.forEach(function (it) {
      var score = 0;
      for (var i = 0; i < words.length; i++) {
        var w = words[i], s = 0;
        if (it.tl.indexOf(w) === 0 || it.tl.indexOf(' ' + w) > -1) s += 8;
        else if (it.tl.indexOf(w) > -1) s += 5;
        if (it.gl.indexOf(w) > -1) s += 2;
        if (it.pl.indexOf(w) > -1) s += 2;
        if (it.dl.indexOf(w) > -1) s += 1;
        if (!s) return;            /* every word must match somewhere */
        score += s;
      }
      if (it.tl.indexOf(q.toLowerCase()) > -1) score += 6;      /* the whole phrase is in the title */
      if (it.tl === q.toLowerCase()) score += 10;
      out.push({ it: it, score: score });
    });
    out.sort(function (a, b) { return b.score - a.score || a.it.t.length - b.it.t.length || a.it.t.localeCompare(b.it.t); });
    return out.slice(0, 12).map(function (o) { return o.it; });
  }

  function render(list, heading) {
    results.innerHTML = ''; active = -1;
    var groups = {}, order = [];
    list.forEach(function (it) { var g = heading || it.g; if (!groups[g]) { groups[g] = []; order.push(g); } groups[g].push(it); });
    order.forEach(function (g) {
      var h = document.createElement('div'); h.className = 'gh-sr-head'; h.textContent = g; results.appendChild(h);
      groups[g].forEach(function (it) {
        var a = document.createElement('a');
        a.className = 'gh-sr-item'; a.href = it.p; a.setAttribute('role', 'option');
        a.innerHTML = '<div class="gh-sr-title">' + esc(it.t) + '</div>' + (it.d ? '<div class="gh-sr-desc">' + esc(trim(it.d, 110)) + '</div>' : '');
        results.appendChild(a);
      });
    });
  }

  function update() {
    var q = input.value.trim();
    if (!q) {
      var pop = POPULAR.map(function (p) { return INDEX.filter(function (i) { return i.p === p; })[0]; }).filter(Boolean);
      render(pop, 'Popular pages'); return;
    }
    var list = search(q);
    if (!list.length) {
      results.innerHTML = '<p class="gh-sr-none">No pages match <strong>' + esc(q) + '</strong>. Try a shorter word, or <a href="/contact/">contact us</a> and we will point you to the right place.</p>';
      active = -1; return;
    }
    render(list);
  }

  function items() { return Array.prototype.slice.call(results.querySelectorAll('.gh-sr-item')); }
  function setActive(i) {
    var all = items(); if (!all.length) return;
    i = Math.max(0, Math.min(i, all.length - 1));
    all.forEach(function (el, n) { el.classList.toggle('active', n === i); el.setAttribute('aria-selected', n === i ? 'true' : 'false'); });
    all[i].scrollIntoView({ block: 'nearest' }); active = i;
  }

  var lastFocus = null;
  function open() {
    lastFocus = document.activeElement;
    overlay.classList.add('open'); overlay.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
    input.value = ''; update();
    setTimeout(function () { input.focus(); }, 30);
  }
  function close() {
    overlay.classList.remove('open'); overlay.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = ''; input.value = ''; results.innerHTML = ''; active = -1;
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }

  if (btn) btn.addEventListener('click', open);
  if (escBtn) escBtn.addEventListener('click', close);
  overlay.addEventListener('click', function (e) { if (e.target === overlay) close(); });
  input.addEventListener('input', update);
  overlay.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowDown') { e.preventDefault(); setActive(active + 1); }
    else if (e.key === 'ArrowUp') { e.preventDefault(); setActive(active - 1); }
    else if (e.key === 'Enter') {
      var all = items(), target = all[active >= 0 ? active : 0];
      if (target) { e.preventDefault(); window.location.href = target.getAttribute('href'); }
    }
  });
  document.addEventListener('keydown', function (e) {
    var tag = (document.activeElement && document.activeElement.tagName) || '';
    var typing = tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT' || (document.activeElement && document.activeElement.isContentEditable);
    var isOpen = overlay.classList.contains('open');
    if (e.key === 'Escape' && isOpen) { close(); return; }
    if (!isOpen && ((e.key === '/' && !typing) || ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k'))) { e.preventDefault(); open(); }
  });
})();
