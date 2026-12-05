/* GreaterHeight Technologies — Service Worker
   Cache strategy: cache-first with network fallback.
   Navigation misses (offline) fall back to /offline.html.
   Update: bump CACHE_NAME to invalidate on next deploy. */

const CACHE_NAME = 'gh-v1';

const CORE_ASSETS = [
  '/',
  '/offline.html',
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

/* ── Fetch ── cache-first, network fallback ────────────────────── */
self.addEventListener('fetch', event => {
  const { request } = event;

  /* Only handle GET requests over http(s) */
  if (request.method !== 'GET') return;
  if (!request.url.startsWith('http')) return;

  event.respondWith(
    caches.match(request).then(cached => {
      if (cached) return cached;

      return fetch(request)
        .then(response => {
          /* Cache successful same-origin responses */
          if (
            response.ok &&
            response.type === 'basic' &&
            !response.url.includes('/contact') /* skip form endpoints */
          ) {
            const clone = response.clone();
            caches.open(CACHE_NAME).then(cache => cache.put(request, clone));
          }
          return response;
        })
        .catch(() => {
          /* Navigation request and we are offline — serve fallback page */
          if (request.mode === 'navigate') {
            return caches.match('/offline.html');
          }
          /* For non-navigation requests (images, scripts) return nothing;
             the browser's normal error handling applies */
        });
    })
  );
});
