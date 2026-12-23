// Offline support. Every file is cached at install and served from the cache first.
// A fresh copy is fetched in the background, so an update shows on the next launch.
const CACHE = 'blocks';
const FILES = ['./', 'index.html', 'manifest.json', 'icon-192.png', 'icon-512.png']; // add any new file the game loads

self.addEventListener('install', e =>
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting())));

self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));

self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const fresh = fetch(e.request);
  const saved = fresh.then(r => {
    if (!r.ok) return;
    const copy = r.clone(); // clone now, before the page starts reading the response
    return caches.open(CACHE).then(c => c.put(e.request, copy));
  });
  e.respondWith(caches.match(e.request, {ignoreSearch: true}).then(hit => hit || fresh));
  e.waitUntil(saved.catch(() => {})); // offline: the cached copy stays as it is
});
