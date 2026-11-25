/* Camemberts — service worker. Incrémenter CACHE à chaque déploiement (même numéro que APP_VERSION). */
const CACHE = 'camemberts-v1';
const FILES = [
  './', './index.html', './manifest.webmanifest',
  './icons/icon-180.png', './icons/icon-192.png', './icons/icon-512.png',
  './fonts/nunito-latin-400-normal.woff2', './fonts/nunito-latin-ext-400-normal.woff2',
  './fonts/nunito-latin-600-normal.woff2', './fonts/nunito-latin-ext-600-normal.woff2',
  './fonts/nunito-latin-700-normal.woff2', './fonts/nunito-latin-ext-700-normal.woff2',
  './fonts/fredoka-latin-500-normal.woff2', './fonts/fredoka-latin-ext-500-normal.woff2',
  './fonts/fredoka-latin-600-normal.woff2', './fonts/fredoka-latin-ext-600-normal.woff2',
];
self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(FILES)));
  self.skipWaiting();
});
self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys()
    .then((ks) => Promise.all(ks.filter((k) => k.startsWith('camemberts-') && k !== CACHE).map((k) => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('fetch', (e) => {
  if (e.request.method !== 'GET') return;
  if (e.request.mode === 'navigate') {
    e.respondWith(fetch(e.request)
      .then((r) => { const copy = r.clone(); caches.open(CACHE).then((c) => c.put('./index.html', copy)); return r; })
      .catch(() => caches.match('./index.html')));
  } else {
    e.respondWith(caches.match(e.request).then((r) => r || fetch(e.request)));
  }
});
