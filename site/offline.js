/* Install as an app, and save the whole guide for reading without internet. */
(function () {
  'use strict';
  var me = document.currentScript.src, ROOT = me.replace(/(uk\/)?assets\/offline\.js.*$/, '');
  var uk = document.documentElement.lang === 'uk', KEY = 'rome-offline';
  var W = uk ? {
    start: 'Зберегти все', size: ' · близько ', mb: ' МБ', saving: 'Зберігаю… ', keep: 'Не закривайте цю сторінку, поки триває збереження.',
    ready: 'Готово. Уся книжка з вами, навіть без інтернету.', some: 'Майже все збережено. Не вдалося завантажити фото: ', fail: 'Не вдалося зберегти. Перевірте інтернет і спробуйте ще раз.',
    full: 'На пристрої замало вільного місця.', again: 'Спробувати ще раз', done: 'Збережено', no: 'Цей браузер не вміє зберігати сайти. Спробуйте Safari або Chrome.',
    installed: 'Встановлено. Шукайте вікно із зеленими віконницями серед своїх застосунків.', wipe: 'Прибрати збережену копію з цього пристрою?'
  } : {
    start: 'Save everything', size: ' · about ', mb: ' MB', saving: 'Saving… ', keep: 'Keep this page open while it saves.',
    ready: 'Done. The whole guide is with you, even without internet.', some: 'Almost everything is saved. Photos that would not load: ', fail: 'It could not be saved. Check your connection and try again.',
    full: 'There is not enough free space on this device.', again: 'Try again', done: 'Saved', no: 'This browser cannot save websites. Try Safari or Chrome.',
    installed: 'Installed. Look for the window with green shutters among your apps.', wipe: 'Remove the saved copy from this device?'
  };
  function $(s) { return document.querySelector(s); }
  function read() { try { return JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { return {}; } }
  function write(o) { try { localStorage.setItem(KEY, JSON.stringify(o)); } catch (e) {} }
  var can = 'serviceWorker' in navigator && 'caches' in window && window.isSecureContext;
  var standalone = (window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone === true;
  if (can) navigator.serviceWorker.register(ROOT + 'sw.js', { scope: ROOT, updateViaCache: 'none' }).catch(function () {});

  function photoUrl(k) { return ROOT + '__photo/' + encodeURIComponent(k); }
  function sources(k, u) {
    if (/_c\.jpg$/.test(u)) return [u, u.replace('_c.jpg', '_b.jpg'), u.replace('_c.jpg', '_z.jpg')];
    var m = u.match(/^https:\/\/thumb\.wikimedia\.org(\/wikipedia\/commons\/)thumb\/(.+)\/([^/]+)$/);
    return m ? [u, u.replace(m[3], '960px-thumbnail.jpg'), 'https://upload.wikimedia.org' + m[1] + m[2]] : [u, u];
  }
  function getOne(urls, opt) {
    return fetch(urls[0], opt).then(function (r) { if (!r.ok) throw new Error(r.status); return r; })
      .catch(function (e) { if (urls.length > 1) return getOne(urls.slice(1), opt); throw e; });
  }
  function run(jobs, n, tick) {
    var i = 0, done = 0;
    function next() { if (i >= jobs.length) return Promise.resolve(); return jobs[i++]().then(function () { tick(++done, jobs.length); return next(); }); }
    var w = []; while (n--) w.push(next());
    return Promise.all(w);
  }
  var busy = null;
  function save(tick) {
    if (busy) return busy;
    var st = read(), had = st.h || {}, now = {}, missed = 0;
    write({ on: true, v: st.v, h: had, part: true });
    busy = fetch(ROOT + 'offline.json?t=' + Date.now(), { cache: 'no-store' }).then(function (r) { return r.json(); }).then(function (m) {
      return Promise.all([caches.open('rome-pages'), caches.open('rome-assets'), caches.open('rome-photos')]).then(function (c) {
        return Promise.all(c.map(function (x) { return x.keys(); })).then(function (ks) {
          var have = {}, want = {};
          ks.forEach(function (l) { l.forEach(function (r) { have[r.url] = 1; }); });
          var jobs = [];
          m.files.forEach(function (f) {
            var u = ROOT + f[0], page = /\.html$/.test(f[0]);
            want[u] = 1;
            if (have[u] && had[f[0]] === f[1]) { now[f[0]] = f[1]; return; }
            jobs.push(function () {
              return getOne([u, u], { cache: 'reload' }).then(function (r) { return c[page ? 0 : 1].put(u, r); }).then(function () { now[f[0]] = f[1]; });
            });
          });
          m.photos.forEach(function (p) {
            var u = photoUrl(p[0]); want[u] = 1;
            if (have[u]) return;
            jobs.push(function () {
              return getOne(sources(p[0], p[1]), { mode: 'cors', credentials: 'omit' }).then(function (r) { return c[2].put(u, r); })
                .catch(function (e) { if (e && e.name === 'QuotaExceededError') throw e; missed++; });
            });
          });
          return run(jobs, 6, tick || function () {}).then(function () {
            return Promise.all(ks.map(function (l, i) { return Promise.all(l.filter(function (r) { return !want[r.url]; }).map(function (r) { return c[i].delete(r); })); }));
          });
        });
      }).then(function () {
        write({ on: true, v: m.v, h: now, part: missed > 0, missed: missed });
        if (navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(function () {});
        return missed;
      });
    });
    busy.then(function () { busy = null; }, function () { busy = null; });
    return busy;
  }

  /* the "Take Rome with you" page */
  var btn = $('#off-save');
  if (btn) {
    var bar = $('#off-bar'), msg = $('#off-msg'), wipe = $('#off-wipe'), ask = $('#app-install'), size = +btn.dataset.mb;
    var show = function () {
      var st = read(), ok = st.on && !st.part;
      btn.hidden = !!ok; wipe.hidden = !st.on; bar.hidden = true;
      btn.disabled = false;
      btn.textContent = st.missed || st.part ? W.again : W.start + W.size + size + W.mb;
      msg.textContent = ok ? W.ready : st.missed ? W.some + st.missed + '.' : '';
      msg.classList.toggle('ok', !!ok);
    };
    var go = function () {
      btn.disabled = true; bar.hidden = false; bar.value = 0; msg.classList.remove('ok');
      msg.textContent = W.keep; btn.textContent = W.saving + '0%';
      save(function (d, t) { var p = Math.floor(100 * d / t); bar.value = p; btn.textContent = W.saving + p + '%'; }).then(show, function (e) {
        show(); btn.textContent = W.again;
        msg.textContent = e && e.name === 'QuotaExceededError' ? W.full : W.fail;
      });
    };
    if (!can) { btn.hidden = true; msg.textContent = W.no; }
    else {
      show(); btn.addEventListener('click', go);
      if (read().part && !read().missed && navigator.onLine) go();
      wipe.addEventListener('click', function () {
        if (!confirm(W.wipe)) return;
        Promise.all(['rome-pages', 'rome-assets', 'rome-photos'].map(function (n) { return caches.delete(n); })).then(function () { try { localStorage.removeItem(KEY); } catch (e) {} show(); });
      });
    }
    var ua = navigator.userAgent, ios = /iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
    var mine = $('#how-' + (ios ? 'ios' : /Android/.test(ua) ? 'android' : 'desk'));
    if (mine) { mine.open = true; mine.parentNode.insertBefore(mine, mine.parentNode.querySelector('details')); }
    if (ios && !standalone) $('#ios-note').hidden = false;
    var im = $('#app-msg');
    if (standalone) { im.textContent = W.installed; im.classList.add('ok'); $('#app-how').hidden = true; }
    window.addEventListener('beforeinstallprompt', function (e) {
      e.preventDefault(); ask.hidden = false;
      ask.onclick = function () { e.prompt(); e.userChoice.then(function (c) { if (c.outcome === 'accepted') ask.hidden = true; }); };
    });
    window.addEventListener('appinstalled', function () { ask.hidden = true; im.textContent = W.installed; im.classList.add('ok'); });
  } else if (can && read().on && navigator.onLine && !(navigator.connection && navigator.connection.saveData)) {
    /* already saved once: quietly fetch only what changed on the site */
    window.addEventListener('load', function () {
      setTimeout(function () {
        fetch(ROOT + 'offline.json?t=' + Date.now(), { cache: 'no-store' }).then(function (r) { return r.json(); })
          .then(function (m) { var s = read(); if (s.on && (s.v !== m.v || s.part)) return save(); }).catch(function () {});
      }, 3000);
    });
  }
  var strip = $('.app-strip');
  if (strip && standalone && read().on && !read().part) strip.hidden = true;
})();
