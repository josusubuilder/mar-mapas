/* Servicio de fondo mínimo: guarda la página para abrirla sin internet y siempre intenta cargar la versión nueva primero */
const C = 'mar-v2';
self.addEventListener('install', e => { e.waitUntil(caches.open(C).then(c => c.addAll(['./', 'icon-192.png', 'icon-512.png', 'manifest.webmanifest']).catch(() => {}))); self.skipWaiting(); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== C).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== 'GET' || u.origin !== location.origin || u.pathname.includes('/mapas/')) return;   // datos y mapas: siempre de internet
  e.respondWith(fetch(r, { cache: 'no-store' }).then(x => { const cp = x.clone(); caches.open(C).then(c => c.put(r, cp)); return x; }).catch(() => caches.match(r).then(m => m || caches.match('./'))));
});
