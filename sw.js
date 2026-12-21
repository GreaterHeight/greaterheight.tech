/* GreaterHeight Technologies — Service Worker
   Cache strategy: pages, scripts, styles and data are network-first (visitors always get the latest
   version when online, the cached copy when offline); images and fonts are cache-first.
   Navigation misses (offline) fall back to /offline.html.
   Update: bump CACHE_NAME to invalidate on next deploy. */

const CACHE_NAME = 'gh-v4';

const CORE_ASSETS = [
  '/',
  '/offline.html',
  '/assets/css/enhancements.css',
  '/assets/js/enhancements.js',
  '/site.webmanifest',
  '/assets/images/logo/favicon.png',
  '/assets/images/logo/greaterheight-logo.png',
  '/assets/images/icons/icon-192.png',
  '/assets/images/icons/icon-512.png',
  '/assets/images/icons/apple-touch-icon.png',
];

/* ── Install ── cache core assets ──────────────────────────────── */
self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(CACHE_NAME).then(cache => cache.addAll(CORE_ASSETS))
  );
  /* Activate immediately — do not wait for old tabs to close */
  self.skipWaiting();
});

/* ── Activate ── remove caches from previous versions ─────────── */
self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys().then(keys =>
      Promise.all(
        keys
          .filter(key => key !== CACHE_NAME)
          .map(key => caches.delete(key))
      )
    )
  );
  /* Take control of all open clients immediately */
  self.clients.claim();
});

/* ── Fetch ── network-first for pages, code and data; cache-first for images and fonts ── */
const FRESH = /\.(?:js|css|json|xml|txt|webmanifest)$/i;

function store(request, response) {
  /* Cache successful same-origin responses */
  if (response.ok && response.type === 'basic' && !response.url.includes('/contact')) {
    const clone = response.clone();
    caches.open(CACHE_NAME).then(cache => cache.put(request, clone));
  }
  return response;
}

self.addEventListener('fetch', event => {
  const { request } = event;

  /* Only handle GET requests over http(s) */
  if (request.method !== 'GET') return;
  if (!request.url.startsWith('http')) return;

  const url = new URL(request.url);
  const wantsFresh = request.mode === 'navigate' || (url.origin === location.origin && FRESH.test(url.pathname));

  if (wantsFresh) {
    event.respondWith(
      fetch(request)
        .then(response => store(request, response))
        .catch(() =>
          caches.match(request).then(cached =>
            cached || (request.mode === 'navigate' ? caches.match('/offline.html') : undefined)
          )
        )
    );
    return;
  }

  event.respondWith(
    caches.match(request).then(cached => {
      if (cached) return cached;
      return fetch(request)
        .then(response => store(request, response))
        .catch(() => {
          /* Offline and not cached: the browser's normal error handling applies */
        });
    })
  );
});
