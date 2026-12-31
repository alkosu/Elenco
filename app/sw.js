/*
  Service worker Elenco: работа без сети и установка как приложение (PWA, Google Play через TWA).

  Правила:
  - Страница приложения: сначала сеть (свежая версия), при отсутствии сети или ответе дольше 6 с — копия из кэша.
    Поэтому обновления, выложенные на GitHub Pages, приходят так же, как без service worker.
  - Иконки, манифест, шрифты и библиотеки с cdnjs (pdf.js, QR): из кэша, в фоне обновляются.
  - Google (вход, Диск, Таблицы, Picker) никогда не кэшируется и идёт напрямую.
  Чтобы сбросить кэш у всех, поменяйте VERSION.
*/
var VERSION = 'elenco-v1';
var SHELL = ['./', 'manifest.webmanifest', 'icons/icon-192.png', 'icons/icon-512.png', 'icons/apple-touch-icon.png', 'icons/favicon-64.png'];
var STATIC_HOSTS = ['fonts.googleapis.com', 'fonts.gstatic.com', 'cdnjs.cloudflare.com'];

self.addEventListener('install', function (e) {
  e.waitUntil(caches.open(VERSION).then(function (c) { return c.addAll(SHELL); }).then(function () { return self.skipWaiting(); }));
});

self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (keys) {
    return Promise.all(keys.filter(function (k) { return k !== VERSION; }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});

function put(req, res) {
  if (res && (res.ok || res.type === 'opaque')) {
    var copy = res.clone();
    caches.open(VERSION).then(function (c) { c.put(req, copy); });
  }
  return res;
}

// Страница: сеть, с запасным вариантом из кэша
function page(req) {
  var shellKey = new URL('./', self.registration.scope).href;
  var net = fetch(req).then(function (res) { if (res.ok) put(shellKey, res.clone()); return res; });
  var timeout = new Promise(function (resolve) { setTimeout(resolve, 6000); });
  var cached = function () { return caches.match(shellKey, { ignoreSearch: true }); };
  return Promise.race([net, timeout.then(function () { return cached().then(function (r) { return r || net; }); })])
    .catch(function () { return cached().then(function (r) { return r || Response.error(); }); });
}

// Статика: кэш, обновление в фоне
function staleWhileRevalidate(req) {
  return caches.match(req).then(function (hit) {
    var net = fetch(req).then(function (res) { return put(req, res); }).catch(function () { return hit; });
    return hit || net;
  });
}

self.addEventListener('fetch', function (e) {
  var req = e.request;
  if (req.method !== 'GET') return;
  var url = new URL(req.url);
  var scope = new URL(self.registration.scope);

  if (req.mode === 'navigate' && url.origin === scope.origin && url.pathname.indexOf(scope.pathname) === 0) {
    e.respondWith(page(req));
    return;
  }
  if (url.origin === scope.origin && url.pathname.indexOf(scope.pathname) === 0) {
    e.respondWith(staleWhileRevalidate(req));
    return;
  }
  if (STATIC_HOSTS.indexOf(url.hostname) >= 0) {
    e.respondWith(staleWhileRevalidate(req));
  }
  // всё остальное (Google API, вход и т. п.) — без участия service worker
});
