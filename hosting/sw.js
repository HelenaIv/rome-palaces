/* Offline copy, same behaviour as the Karnak guide: everything is downloaded in the background on the
   first visit, the old copy stays in use until a new one is complete. Lists are filled in by build.py. */
var VERSION = '__VERSION__';
var FILES = __FILES__;
var PHOTO_LIST = __PHOTOS__;
var CACHE = 'rome-v-' + VERSION, PHOTOS = 'rome-photos', PHOTO_BYTES = 225000;
var ROOT = new URL('./', self.location).href;
var TOTAL = FILES.reduce(function (s, f) { return s + f[2]; }, 0) + PHOTO_LIST.length * PHOTO_BYTES;
var done = 0, running = false;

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
function photoUrl(k) { return ROOT + '__photo/' + encodeURIComponent(k); }
function sources(u) {
  if (/_c\.jpg$/.test(u)) return [u, u.replace('_c.jpg', '_b.jpg'), u.replace('_c.jpg', '_z.jpg')];
  var m = u.match(/^https:\/\/thumb\.wikimedia\.org(\/wikipedia\/commons\/)thumb\/(.+)\/([^/]+)$/);
  return m ? [u, u.replace(m[3], '960px-thumbnail.jpg'), 'https://upload.wikimedia.org' + m[1] + m[2]] : [u, u];
}
function wait(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }

async function tell(msg) {
  (await self.clients.matchAll({ includeUncontrolled: true })).forEach(function (c) { c.postMessage(msg); });
}

async function saveFile(cache, f, old) {
  var url = ROOT + f[0];
  if (await cache.match(url)) return;
  if (old && old.map[f[0]] === f[1]) { // not changed since the last version: copy, do not download
    var same = await old.cache.match(url);
    if (same) return cache.put(url, same);
  }
  var res = await fetch(url, { cache: 'reload' });
  if (!res.ok) throw new Error('Failed ' + url);
  await cache.put(url, res);
}

async function savePhoto(cache, p) {
  var key = photoUrl(p[0]);
  if (await cache.match(key)) return true;
  for (var u of sources(p[1])) {
    var res = null;
    try { res = await fetch(u, { mode: 'cors', credentials: 'omit' }); } catch (e) { res = null; }
    if (res && res.ok) { await cache.put(key, res); return true; }
  }
  return false;
}

async function saveAll() {
  running = true; done = 0;
  var cache = await caches.open(CACHE), photos = await caches.open(PHOTOS), old = null, n = 0, missed = 0;
  for (var k of await caches.keys()) {
    if (k.indexOf('rome-v-') !== 0 || k === CACHE) continue;
    var c = await caches.open(k), m = await c.match(ROOT + '__complete__');
    if (m) old = { cache: c, map: await m.json() };
  }
  var queue = FILES.map(function (f) { return [f[2], function () { return saveFile(cache, f, old); }]; })
    .concat(PHOTO_LIST.map(function (p) { return [PHOTO_BYTES, function () { return savePhoto(photos, p).then(function (ok) { if (!ok) missed++; }); }]; }));
  var worker = async function () {
    while (queue.length) {
      var j = queue.shift();
      await j[1]();
      done += j[0];
      if (++n % 5 === 0 || !queue.length) tell({ type: 'progress', done: done, total: TOTAL });
      if (missed > PHOTO_LIST.length / 20) throw new Error('Too many photos failed');
    }
  };
  await Promise.all([worker(), worker(), worker(), worker(), worker()]);
  var map = {};
  FILES.forEach(function (f) { map[f[0]] = f[1]; });
  await cache.put(ROOT + '__complete__', new Response(JSON.stringify(map)));
  var want = {};
  PHOTO_LIST.forEach(function (p) { want[photoUrl(p[0])] = 1; });
  for (var r of await photos.keys()) if (!want[r.url]) await photos.delete(r);
  running = false;
  await tell({ type: 'ready' });
}

self.addEventListener('install', function (e) {
  e.waitUntil(saveAll().then(function () { return self.skipWaiting(); }).catch(function (err) { running = false; throw err; }));
});
self.addEventListener('activate', function (e) {
  e.waitUntil((async function () {
    for (var k of await caches.keys()) if (k.indexOf('rome-') === 0 && k !== CACHE && k !== PHOTOS) await caches.delete(k);
    await self.clients.claim();
  })());
});
self.addEventListener('message', function (e) {
  if (e.data !== 'status') return;
  if (running) return e.source.postMessage({ type: 'progress', done: done, total: TOTAL });
  e.waitUntil(caches.open(CACHE).then(function (c) { return c.match(ROOT + '__complete__'); }).then(function (r) {
    e.source.postMessage({ type: r ? 'ready' : 'pending' });
  }));
});

/* pages: fresh from the site when there is a connection, the saved copy when there is not */
function getPage(e) {
  var saved = function () { return caches.open(CACHE).then(function (c) { return c.match(pageKey(e.request.url)); }); };
  if (!navigator.onLine) return saved().then(function (r) { return r || home(); });
  var net = fetch(e.request);
  net.catch(function () {});
  var slow = wait(3000).then(saved).then(function (r) { return r || net; });
  return Promise.race([net, slow]).catch(function () { return saved().then(function (r) { return r || home(); }); });
}
function home() { return caches.open(CACHE).then(function (c) { return c.match(ROOT + 'index.html'); }).then(function (r) { return r || Response.error(); }); }

function getAsset(req) {
  return caches.open(CACHE).then(function (c) {
    return c.match(req).then(function (hit) {
      return hit || fetch(req).catch(function () { return c.match(req, { ignoreSearch: true }).then(function (r) { return r || Response.error(); }); });
    });
  });
}
function getPhoto(req) {
  return caches.open(PHOTOS).then(function (c) { return c.match(photoUrl(photoKey(req.url))); }).then(function (saved) {
    if (!saved) return fetch(req);
    if (photoWidth(req.url) <= 800 || !navigator.onLine) return saved;
    var net = fetch(req);
    net.catch(function () {});
    return Promise.race([net, wait(5000).then(function () { return saved; })]).catch(function () { return saved; });
  });
}

self.addEventListener('fetch', function (e) {
  if (e.request.method !== 'GET') return;
  var u = new URL(e.request.url);
  if (u.href.indexOf(ROOT) === 0) {
    if (e.request.mode === 'navigate') return e.respondWith(getPage(e));
    if (/\/assets\//.test(u.pathname) || /\.webmanifest$/.test(u.pathname)) e.respondWith(getAsset(e.request));
    return;
  }
  if (e.request.destination === 'image' && photoKey(e.request.url)) e.respondWith(getPhoto(e.request));
});
