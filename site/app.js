(function () {
  'use strict';
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }

  /* menu: a bottom sheet on phones */
  var more = $('#more-btn'), nav = $('#main-nav'), scrim = $('.scrim');
  function menu(open) {
    document.body.classList.toggle('menu-open', open);
    if (more) more.setAttribute('aria-expanded', open ? 'true' : 'false');
    if (scrim) scrim.hidden = !open && !document.body.classList.contains('sheet-open');
    if (scrim && open) scrim.hidden = false;
  }
  if (more && nav) {
    more.addEventListener('click', function () { menu(!document.body.classList.contains('menu-open')); });
    var nc = $('.nav-close'); if (nc) nc.addEventListener('click', function () { menu(false); });
    $$('a', nav).forEach(function (a) { a.addEventListener('click', function () { menu(false); }); });
  }
  if (scrim) scrim.addEventListener('click', function () { menu(false); if (window.__closeFilters) window.__closeFilters(); });

  /* reveal on scroll */
  var rev = $$('.reveal');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (items) {
      items.forEach(function (it) { if (it.isIntersecting) { it.target.classList.add('in'); io.unobserve(it.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    rev.forEach(function (el) { io.observe(el); });
  } else {
    rev.forEach(function (el) { el.classList.add('in'); });
  }

  /* count-up numbers in the hero */
  $$('[data-count]').forEach(function (el) {
    var end = parseInt(el.getAttribute('data-count'), 10), start = null;
    if (reduce || !end) return;
    el.textContent = '0';
    function step(ts) {
      if (start === null) start = ts;
      var t = Math.min((ts - start) / 1100, 1);
      el.textContent = Math.round(end * (1 - Math.pow(1 - t, 3)));
      if (t < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  });

  /* home: filters, sorting, map sync */
  var grid = $('#results');
  if (grid) {
    var cards = $$('.card', grid);
    var state = { q: '', sort: 'name', access: [], visit: [], era: [], style: [], family: [], architect: [] };
    var map = { access: 'access', visit: 'visit', era: 'eras', style: 'styles', family: 'families', architect: 'architects' };
    var mapMode = 'all';

    function matchAny(sel, vals) { return !sel.length || vals.some(function (v) { return sel.indexOf(v) >= 0; }); }
    function visible(c) {
      var d = c.dataset;
      return matchAny(state.access, [d.access]) && matchAny(state.visit, [d.visit]) &&
        matchAny(state.era, d.eras.split('|')) && matchAny(state.style, d.styles.split('|')) &&
        matchAny(state.family, d.families.split('|')) && matchAny(state.architect, d.architects.split('|')) &&
        (!state.q || d.search.indexOf(state.q.toLowerCase()) >= 0);
    }
    var sorters = {
      name: function (a, b) { return a.dataset.name.localeCompare(b.dataset.name); },
      year: function (a, b) { return a.dataset.year - b.dataset.year || sorters.name(a, b); },
      'year-desc': function (a, b) { return b.dataset.year - a.dataset.year || sorters.name(a, b); },
      access: function (a, b) { return (a.dataset.access === b.dataset.access ? 0 : a.dataset.access === 'open' ? -1 : 1) || sorters.name(a, b); }
    };
    function render() {
      var shown = 0, ids = {};
      cards.slice().sort(sorters[state.sort]).forEach(function (c) { grid.appendChild(c); });
      cards.forEach(function (c) {
        var v = visible(c);
        c.hidden = !v;
        if (v) { shown++; ids[c.dataset.id] = 1; c.classList.add('in'); }
      });
      $('#count').textContent = shown + ' of ' + cards.length + ' palazzi';
      var fs = $('#fshow'); if (fs) fs.textContent = shown;
      $('#empty').hidden = shown !== 0;
      $$('.map .mk').forEach(function (m) {
        var inMode = mapMode === 'all' || m.classList.contains(mapMode === 'open' ? 'open' : 'closed');
        m.classList.toggle('dim', !(ids[m.getAttribute('data-id')] && inMode));
      });
    }
    function updateBadge() {
      var n = state.visit.length + state.era.length + state.style.length + state.family.length + state.architect.length;
      var fc = $('#fcount'); fc.textContent = n; fc.hidden = !n;
    }
    $$('.chip').forEach(function (b) {
      b.addEventListener('click', function () {
        var g = b.dataset.group, v = b.dataset.value, i = state[g].indexOf(v);
        if (i >= 0) state[g].splice(i, 1); else state[g].push(v);
        b.setAttribute('aria-pressed', i >= 0 ? 'false' : 'true');
        updateBadge();
        render();
      });
    });
    $('#q').addEventListener('input', function (e) { state.q = e.target.value.trim(); render(); });
    $('#sort').addEventListener('change', function (e) { state.sort = e.target.value; render(); });
    $('#reset').addEventListener('click', function () {
      Object.keys(state).forEach(function (k) { if (Array.isArray(state[k])) state[k] = []; });
      state.q = ''; $('#q').value = '';
      $$('.chip').forEach(function (b) { b.setAttribute('aria-pressed', 'false'); });
      state.access = []; setTab('all');
      updateBadge();
      render();
    });
    /* access tabs */
    function setTab(v) {
      $$('.tab').forEach(function (x) { var on = x.dataset.access === v; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on ? 'true' : 'false'); });
    }
    $$('.tab').forEach(function (b) {
      b.addEventListener('click', function () {
        var v = b.dataset.access;
        state.access = v === 'all' ? [] : [v];
        setTab(v); render();
      });
    });
    /* filter sheet */
    var fp = $('#filters'), fb = $('#filter-btn');
    function filters(open) {
      fp.hidden = !open;
      fb.setAttribute('aria-expanded', open ? 'true' : 'false');
      var mobile = window.matchMedia('(max-width: 999px)').matches;
      document.body.classList.toggle('sheet-open', open && mobile);
      if (scrim) scrim.hidden = !(open && mobile);
    }
    window.__closeFilters = function () { filters(false); };
    fb.addEventListener('click', function () { filters(fp.hidden); });
    $('#filter-close').addEventListener('click', function () { filters(false); });
    $('#filter-done').addEventListener('click', function () {
      filters(false);
      var g = $('#results'); if (g && window.scrollY > 0) g.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { filters(false); menu(false); } });
    $$('.seg').forEach(function (b) {
      b.addEventListener('click', function () {
        mapMode = b.dataset.map;
        $$('.seg').forEach(function (x) { x.classList.toggle('on', x === b); });
        render();
      });
    });

    /* hover sync between the map and the list */
    function hl(id, on) {
      $$('.mk[data-id="' + id + '"]').forEach(function (m) { m.classList.toggle('hl', on); });
      $$('.zone a[data-id="' + id + '"]').forEach(function (a) { a.classList.toggle('hl', on); });
    }
    $$('.mk').forEach(function (m) {
      m.addEventListener('mouseenter', function () { hl(m.getAttribute('data-id'), true); });
      m.addEventListener('mouseleave', function () { hl(m.getAttribute('data-id'), false); });
    });
    $$('.zone a').forEach(function (a) {
      a.addEventListener('mouseenter', function () { hl(a.dataset.id, true); });
      a.addEventListener('mouseleave', function () { hl(a.dataset.id, false); });
    });
    render();
  }

  /* who built what: highlight connections */
  var rel = $('.relations');
  if (rel) {
    var links = $$('.rel-link', rel), nodes = $$('.rel-node', rel);
    function light(key) {
      var keep = {}; keep[key] = 1;
      links.forEach(function (l) {
        var hit = l.getAttribute('data-a') === key || l.getAttribute('data-b') === key;
        l.classList.toggle('hl', hit);
        if (hit) { keep[l.getAttribute('data-a')] = 1; keep[l.getAttribute('data-b')] = 1; }
      });
      nodes.forEach(function (n) { n.classList.toggle('hl', !!keep[n.getAttribute('data-n')]); });
      rel.classList.add('on');
    }
    function clear() {
      rel.classList.remove('on');
      links.concat(nodes).forEach(function (x) { x.classList.remove('hl'); });
    }
    nodes.forEach(function (n) {
      var k = n.getAttribute('data-n');
      n.addEventListener('mouseenter', function () { light(k); });
      n.addEventListener('mouseleave', clear);
      n.addEventListener('focus', function () { light(k); });
      n.addEventListener('blur', clear);
      if (!n.getAttribute('href')) {
        n.setAttribute('tabindex', '0');
        n.addEventListener('click', function () { rel.classList.contains('on') ? clear() : light(k); });
      }
    });
  }

  /* anatomy stepper */
  var steps = $$('.step');
  if (steps.length) {
    var texts = $$('.step-text'), layers = $$('.anatomy .layer'), cur = 0;
    function show(i) {
      cur = Math.max(0, Math.min(i, steps.length - 1));
      steps.forEach(function (s, k) { s.classList.toggle('on', k === cur); });
      texts.forEach(function (t, k) { t.classList.toggle('on', k === cur); });
      var active = {};
      texts.slice(0, cur + 1).forEach(function (t) { t.dataset.layers.split(' ').forEach(function (l) { active[l] = 1; }); });
      layers.forEach(function (l) { l.classList.toggle('on', !!active[l.getAttribute('data-layer')]); });
      $('#prev').disabled = cur === 0;
      $('#next').style.visibility = cur === steps.length - 1 ? 'hidden' : 'visible';
    }
    steps.forEach(function (s, k) { s.addEventListener('click', function () { show(k); }); });
    $('#prev').addEventListener('click', function () { show(cur - 1); });
    $('#next').addEventListener('click', function () { show(cur + 1); });
    show(0);
  }

  /* entry: highlight the section being read */
  var toc = $$('.toc a');
  if (toc.length && 'IntersectionObserver' in window) {
    var secs = toc.map(function (a) { return document.getElementById(a.getAttribute('href').slice(1)); }).filter(Boolean);
    var so = new IntersectionObserver(function (items) {
      items.forEach(function (it) {
        if (it.isIntersecting) {
          toc.forEach(function (a) { a.classList.toggle('on', a.getAttribute('href') === '#' + it.target.id); });
        }
      });
    }, { rootMargin: '-20% 0px -70% 0px' });
    secs.forEach(function (s) { so.observe(s); });
  }

  /* lightbox: photos on entry pages open large, with the credit line */
  (function () {
    var figs = $$('.zoomable');
    if (!figs.length) return;
    var items = [], seen = {};
    figs.forEach(function (f) {
      var full = f.getAttribute('data-full');
      if (!seen[full]) { seen[full] = items.length; items.push({ full: full, cap: f.querySelector('figcaption').innerHTML }); }
      f._idx = seen[full];
    });
    var box = document.createElement('div');
    box.className = 'lightbox';
    box.setAttribute('role', 'dialog');
    box.setAttribute('aria-modal', 'true');
    box.setAttribute('aria-label', 'Photo viewer');
    box.hidden = true;
    box.innerHTML = '<button class="lb-close" aria-label="Close">&times;</button>' +
      '<button class="lb-nav lb-prev" aria-label="Previous photo">&#8249;</button>' +
      '<figure><img alt=""><figcaption></figcaption></figure>' +
      '<button class="lb-nav lb-next" aria-label="Next photo">&#8250;</button>';
    document.body.appendChild(box);
    var img = box.querySelector('img'), cap = box.querySelector('figcaption'), cur = 0, last = null;
    function show(i) {
      cur = (i + items.length) % items.length;
      box.classList.add('loading');
      img.onload = img.onerror = function () { box.classList.remove('loading'); };
      img.src = items[cur].full;
      img.alt = (items[cur].cap.match(/<span>(.*?)<\/span>/) || [0, ''])[1];
      cap.innerHTML = items[cur].cap;
      box.classList.toggle('single', items.length < 2);
    }
    function open(i) {
      last = document.activeElement;
      box.hidden = false;
      document.body.classList.add('lb-open');
      show(i);
      box.querySelector('.lb-close').focus();
    }
    function close() {
      box.hidden = true;
      document.body.classList.remove('lb-open');
      img.removeAttribute('src');
      if (last && last.focus) last.focus();
    }
    figs.forEach(function (f) {
      var a = f.querySelector('.pic, .frame');
      a.addEventListener('click', function () { open(f._idx); });
      a.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(f._idx); } });
    });
    box.querySelector('.lb-close').addEventListener('click', close);
    box.querySelector('.lb-prev').addEventListener('click', function () { show(cur - 1); });
    box.querySelector('.lb-next').addEventListener('click', function () { show(cur + 1); });
    box.addEventListener('click', function (e) { if (e.target === box) close(); });
    document.addEventListener('keydown', function (e) {
      if (box.hidden) return;
      if (e.key === 'Escape') close();
      else if (e.key === 'ArrowLeft') show(cur - 1);
      else if (e.key === 'ArrowRight') show(cur + 1);
    });
    var x0 = null;
    box.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    box.addEventListener('touchend', function (e) {
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0; x0 = null;
      if (Math.abs(dx) > 50) show(cur + (dx < 0 ? 1 : -1));
    });
  })();
})();
