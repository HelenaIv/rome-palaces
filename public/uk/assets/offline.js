/* Saves the guide for offline use by itself and shows the state in the header, like the Karnak guide. */
(function () {
  'use strict';
  if (!('serviceWorker' in navigator)) return;
  var ROOT = document.currentScript.src.replace(/(uk\/)?assets\/offline\.js.*$/, '');
  var T = document.documentElement.lang === 'uk'
    ? { ready: '✓ Офлайн', fail: '! Офлайн', savingL: 'Завантаження для офлайн-доступу', readyL: 'Увесь путівник збережено на пристрої, він доступний без інтернету', failL: 'Офлайн-копія не завершена. Відкрийте путівник з інтернетом' }
    : { ready: '✓ Offline', fail: '! Offline', savingL: 'Saving the guide for offline use', readyL: 'The whole guide is saved on this device and works without internet', failL: 'Offline copy not finished. Open the guide again with internet' };
  var sw = navigator.serviceWorker, badge = document.createElement('span');
  badge.id = 'offline-status';
  badge.setAttribute('role', 'status');
  function show(text, label, ok) {
    badge.textContent = text; badge.title = label; badge.setAttribute('aria-label', label);
    badge.className = ok ? 'ok' : '';
    if (!badge.isConnected) { var h = document.querySelector('.site-header'); if (h) h.appendChild(badge); }
  }
  sw.addEventListener('message', function (e) {
    var m = e.data || {};
    if (m.type === 'progress') show('↓ ' + Math.min(99, Math.floor(100 * m.done / m.total)) + '%', T.savingL);
    if (m.type === 'ready') show(T.ready, T.readyL, true);
    if (m.type === 'pending' && !navigator.onLine) show(T.fail, T.failL);
  });
  function watch(w) {
    if (!w) return;
    w.postMessage('status');
    w.addEventListener('statechange', function () {
      if (w.state !== 'redundant') return;
      if (sw.controller) sw.controller.postMessage('status'); else show(T.fail, T.failL);
    });
  }
  sw.register(ROOT + 'sw.js', { scope: ROOT, updateViaCache: 'none' }).then(function (reg) {
    if (navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(function () {});
    if (reg.installing) watch(reg.installing); else if (reg.active) reg.active.postMessage('status');
    reg.addEventListener('updatefound', function () { watch(reg.installing); });
  }).catch(function () { if (sw.controller) sw.controller.postMessage('status'); else show(T.fail, T.failL); });
})();
