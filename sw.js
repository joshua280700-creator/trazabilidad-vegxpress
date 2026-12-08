/* Trazabilidad VegXpress — service worker mínimo, preparado 2026-12-07.
   Regla clave: los DATOS siempre se piden primero a la red, para que el
   dashboard nunca muestre lotes viejos. Solo si no hay red se usa la copia
   guardada. La página (index.html) también es network-first, para que los
   cambios que se publiquen se vean sin tener que borrar nada. Solo los
   íconos y el manifiesto se guardan (cache-first), para que la app abra
   también sin datos. El Excel en vivo de SharePoint y la librería SheetJS
   son de otro origen y este worker no los intercepta: siempre van directo
   a la red. */
const CACHE = 'trazabilidad-v1';
const CORE = [
  './',
  './index.html',
  './manifest.webmanifest',
  './icon-192.png',
  './icon-512.png',
  './apple-touch-icon.png'
];

self.addEventListener('install', (event) => {
  event.waitUntil(caches.open(CACHE).then((c) => c.addAll(CORE)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;

  const isDatos = url.pathname.endsWith('/datos.json') || url.pathname === '/datos.json';
  const isPage = req.mode === 'navigate' || url.pathname.endsWith('.html') || url.pathname.endsWith('/');

  if (isDatos || isPage) {
    // Network-first para datos y página: nunca mostrar información vieja.
    event.respondWith(
      fetch(req)
        .then((res) => {
          const copy = res.clone();
          caches.open(CACHE).then((c) => c.put(req, copy));
          return res;
        })
        .catch(() => caches.match(req).then((r) => r || (isPage ? caches.match('./index.html') : undefined)))
    );
    return;
  }
  // Cache-first para íconos, manifiesto y demás archivos del sitio.
  event.respondWith(
    caches.match(req).then((cached) => {
      if (cached) return cached;
      return fetch(req).then((res) => {
        if (res.ok) {
          const copy = res.clone();
          caches.open(CACHE).then((c) => c.put(req, copy));
        }
        return res;
      });
    })
  );
});
