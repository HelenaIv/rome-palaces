/* Offline reader. Pages: network first, saved copy when there is no signal. Photos: saved copy first. */
var PAGES = 'rome-pages', ASSETS = 'rome-assets', PHOTOS = 'rome-photos';
var ROOT = new URL('./', self.location).href;

function pageKey(u) { u = new URL(u); return u.origin + u.pathname.replace(/\/$/, '/index.html'); }
function photoKey(u) {
  u = new URL(u);
  if (u.hostname === 'live.staticflickr.com') return u.pathname.slice(1).replace(/_[a-z]\.jpg$/, '');
  if (u.hostname === 'images.unsplash.com') return u.pathname.slice(1);
  var m = u.hostname === 'commons.wikimedia.org' && u.pathname.split('/Special:FilePath/')[1];
  return m ? decodeURIComponent(m).replace(/ /g, '_') : '';
}
function photoWidth(u) {
  u = new URL(u);
  var f = u.pathname.match(/_([a-z])\.jpg$/);
  if (u.hostname === 'live.staticflickr.com') return { n: 320, z: 640, c: 800 }[f && f[1]] || 1024;
  return +(u.searchParams.get('w') || u.searchParams.get('width') || 9999);
}
function wait(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }

self.addEventListener('install', function () { self.skipWaiting(); });
self.addEventListener('activate', function (e) { e.waitUntil(self.clients.claim()); });

function notSaved() {
  return new Response('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Offline</title>' +
    '<body style="margin:0;min-height:100vh;display:grid;place-items:center;background:#e6ae3a;font:19px/1.5 Georgia,serif;text-align:center;color:#1c1a17"><main style="background:#f6f3ec;margin:20px;padding:32px 26px;border-radius:6px;max-width:420px">' +
    '<h1 style="margin:0 0 10px;font-size:30px;line-height:1.15">No signal behind this door</h1><p>This page is not saved on your device yet.</p><p lang="uk">Ця сторінка ще не збережена на вашому пристрої.</p>' +
    '<p><a href="' + ROOT + 'app.html" style="color:#a63a26">Take Rome with you</a></p></main>', { status: 503, headers: { 'Content-Type': 'text/html; charset=utf-8' } });
}

function getPage(e) {
  var key = pageKey(e.request.url);
  var saved = function () { return caches.open(PAGES).then(function (c) { return c.match(key); }); };
  var net = fetch(e.request).then(function (r) {
    if (r.ok && !r.redirected) { var copy = r.clone(); return caches.open(PAGES).then(function (c) { return c.put(key, copy); }).catch(function () {}).then(function () { return r; }); }
    return r;
  });
  e.waitUntil(net.catch(function () {}));
  var slow = wait(4000).then(saved).then(function (r) { return r || net; });
  return Promise.race([net, slow]).catch(function () { return saved().then(function (r) { return r || notSaved(); }); });
}

function getAsset(req) {
  return caches.open(ASSETS).then(function (c) {
    return c.match(req).then(function (hit) {
      return hit || fetch(req).then(function (r) { if (r.ok) c.put(req, r.clone()).catch(function () {}); return r; })
        .catch(function () { return c.match(req, { ignoreSearch: true }).then(function (old) { return old || Response.error(); }); });
    });
  });
}

function getPhoto(req) {
  return caches.open(PHOTOS).then(function (c) { return c.match(ROOT + '__photo/' + encodeURIComponent(photoKey(req.url))); }).then(function (saved) {
    if (!saved) return fetch(req);
    if (photoWidth(req.url) <= 800 || !navigator.onLine) return saved;
    var net = fetch(req);
    return Promise.race([net, wait(5000).then(function () { return saved; })]).catch(function () { return saved; });
  });
}

self.addEventListener('fetch', function (e) {
  if (e.request.method !== 'GET') return;
  var u = new URL(e.request.url);
  if (u.href.indexOf(ROOT) === 0) {
    if (/\/(sw\.js|offline\.json)$/.test(u.pathname)) return;
    if (e.request.mode === 'navigate') return e.respondWith(getPage(e));
    if (/\/assets\//.test(u.pathname) || /\.webmanifest$/.test(u.pathname)) return e.respondWith(getAsset(e.request));
    return;
  }
  if (e.request.destination === 'image' && photoKey(e.request.url)) e.respondWith(getPhoto(e.request));
});
