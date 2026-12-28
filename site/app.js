/* Ukrainian words for the few strings the script writes itself */
var UKW = {
  ' of ': ' з ', ' places': ' місць', 'Open the story': 'Читати історію', 'Close': 'Закрити',
  'Not open': 'Закрито для відвідин', 'Open to the public': 'Відкрито для відвідувачів',
  'Families and owners': 'Родини та власники', 'Architects': 'Архітектори', 'One palazzo': 'Один палац',
  ' palazzi': ' палаців', 'Photo viewer': 'Перегляд фото', 'Previous photo': 'Попереднє фото',
  'Next photo': 'Наступне фото', 'Palazzo': 'Палац', 'Villa': 'Вілла', 'Castle': 'Замок',
  'Historic house': 'Історичний будинок', 'Place': 'Місце', ' · added by you': ' · додано вами', 'Edit': 'Змінити',
  'Remove': 'Прибрати', 'kept ': 'зберігається ще ', ' more': '', ' day': ' дн.', ' days': ' дн.',
  ' place': ' місце', ' on your list': ' у вашому списку'
};
function T(s) { return document.documentElement.lang === 'uk' && UKW.hasOwnProperty(s) ? UKW[s] : s; }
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
      $('#count').textContent = shown + T(' of ') + cards.length + T(' places');
      var fs = $('#fshow'); if (fs) fs.textContent = shown;
      $('#empty').hidden = shown !== 0;
      $$('.map .mk').forEach(function (m) {
        var inMode = mapMode === 'all' || m.classList.contains(mapMode === 'open' ? 'open' : 'closed');
        m.classList.toggle('dim', !(ids[m.getAttribute('data-id')] && inMode));
      });
    }
    window.__refreshCards = function () { cards = $$('.card', grid); render(); };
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

  /* home map: show one layer at a time */
  $$('.hseg').forEach(function (b) {
    b.addEventListener('click', function () {
      $$('.hseg').forEach(function (x) { var on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on ? 'true' : 'false'); });
      $('.home-map .map').setAttribute('data-layer', b.dataset.layer);
    });
  });

  /* every map: on a touch screen the first tap names the palazzo instead of leaving the page */
  $$('.map-stage').forEach(function (stage) {
    var svg = $('.map', stage);
    var card = (stage.parentNode || stage).querySelector('.pin-card');
    if (!svg || !card) return;
    var picked = null;
    function clearPick() {
      picked = null;
      svg.classList.remove('has-pick');
      $$('.pick', svg).forEach(function (m) { m.classList.remove('pick'); });
      card.hidden = true; card.innerHTML = '';
    }
    function pick(m) {
      picked = m.getAttribute('data-id');
      svg.classList.add('has-pick');
      $$('.mk, .vmk', svg).forEach(function (x) { x.classList.toggle('pick', x === m); });
      var closed = m.getAttribute('data-access') !== 'open';
      card.innerHTML =
        '<button type="button" class="pin-x" aria-label="' + T('Close') + '">\u00d7</button>' +
        '<h4><span class="pin-n' + (closed ? ' closed' : '') + '">' + (m.getAttribute('data-n') || '\u25c6') + '</span>' +
        esc(m.getAttribute('data-title')) + '</h4>' +
        '<p class="pin-where">' + esc(m.getAttribute('data-area')) + '</p>' +
        '<p class="tags"><span class="tag ' + (closed ? 'closed' : 'open') + '">' +
        (closed ? T('Not open') : T('Open to the public')) + '</span><span class="tag">' +
        esc(m.getAttribute('data-visit')) + '</span></p>' +
        '<a class="btn" href="' + m.getAttribute('href') + '">' + T('Open the story') + '</a>';
      card.hidden = false;
      $('.pin-x', card).addEventListener('click', clearPick);
      var r = svg.getBoundingClientRect(), c = card.getBoundingClientRect();
      var over = r.bottom - (c.top - 10), room = Math.max(0, r.top - 70);
      if (over > 0 && room > 0) window.scrollBy({ top: Math.min(over, room), behavior: 'smooth' });
    }
    $$('.mk, .vmk', svg).forEach(function (m) {
      m.addEventListener('click', function (ev) {
        if (svg.__moved) { ev.preventDefault(); return; }
        if (!touchFirst()) return;
        if (picked === m.getAttribute('data-id')) return;
        ev.preventDefault();
        pick(m);
      });
    });
    svg.addEventListener('click', function (ev) { if (!ev.target.closest('.mk, .vmk')) clearPick(); });
    panzoom(svg, stage);
  });

  function touchFirst() { return window.matchMedia('(hover: none)').matches; }
  function esc(t) { var d = document.createElement('div'); d.textContent = t == null ? '' : t; return d.innerHTML; }

  /* drag to move, pinch or buttons to zoom, on one SVG */
  function panzoom(svg, stage) {
    var base = svg.getAttribute('viewBox').split(/[\s,]+/).map(Number);
    var vb = base.slice(), zoom = 1, pts = {}, start = null;
    var zin = $('.zin', stage), zout = $('.zout', stage), zfit = $('.zfit', stage);
    function apply() {
      svg.setAttribute('viewBox', vb.map(function (n) { return Math.round(n * 10) / 10; }).join(' '));
      svg.classList.toggle('zoomed', zoom > 1.02);
      if (zout) zout.disabled = zoom <= 1.02;
      if (zin) zin.disabled = zoom >= 5.9;
    }
    function clamp() {
      vb[0] = Math.max(base[0] - vb[2] * .12, Math.min(base[0] + base[2] - vb[2] * .88, vb[0]));
      vb[1] = Math.max(base[1] - vb[3] * .12, Math.min(base[1] + base[3] - vb[3] * .88, vb[1]));
    }
    function zoomTo(z, fx, fy) {
      z = Math.max(1, Math.min(6, z));
      if (fx == null) { fx = .5; fy = .5; }
      var ax = vb[0] + vb[2] * fx, ay = vb[1] + vb[3] * fy;
      zoom = z;
      vb[2] = base[2] / z; vb[3] = base[3] / z;
      vb[0] = ax - vb[2] * fx; vb[1] = ay - vb[3] * fy;
      if (z === 1) { vb = base.slice(); } else { clamp(); }
      apply();
    }
    function local(ev) {
      var r = svg.getBoundingClientRect();
      return { x: (ev.clientX - r.left) / r.width, y: (ev.clientY - r.top) / r.height };
    }
    function keys() { return Object.keys(pts); }
    svg.addEventListener('pointerdown', function (ev) {
      if (ev.pointerType === 'mouse' && zoom <= 1.02) return;
      pts[ev.pointerId] = local(ev);
      svg.__moved = false;
      if (keys().length === 1) {
        start = { vb: vb.slice(), p: pts[ev.pointerId] };
        svg.classList.add('dragging');
      } else if (keys().length === 2) {
        var k = keys(), a = pts[k[0]], b = pts[k[1]];
        start = { vb: vb.slice(), zoom: zoom, d: Math.hypot(a.x - b.x, a.y - b.y) || .001,
                  c: { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 } };
      }
    });
    svg.addEventListener('pointermove', function (ev) {
      if (!(ev.pointerId in pts) || !start) return;
      pts[ev.pointerId] = local(ev);
      var k = keys();
      if (k.length === 1) {
        if (zoom <= 1.02) return;
        var d = pts[ev.pointerId];
        var dx = (d.x - start.p.x) * start.vb[2], dy = (d.y - start.p.y) * start.vb[3];
        if (Math.abs(dx) + Math.abs(dy) > vb[2] * .01) svg.__moved = true;
        vb[0] = start.vb[0] - dx; vb[1] = start.vb[1] - dy;
        clamp(); apply();
        ev.preventDefault();
      } else if (k.length === 2) {
        var a = pts[k[0]], b = pts[k[1]];
        var dist = Math.hypot(a.x - b.x, a.y - b.y) || .001;
        svg.__moved = true;
        zoomTo(start.zoom * (dist / start.d), start.c.x, start.c.y);
        ev.preventDefault();
      }
    });
    function up(ev) {
      delete pts[ev.pointerId];
      if (!keys().length) { start = null; svg.classList.remove('dragging'); setTimeout(function () { svg.__moved = false; }, 60); }
    }
    svg.addEventListener('pointerup', up);
    svg.addEventListener('pointercancel', up);
    if (zin) zin.addEventListener('click', function () { zoomTo(zoom * 1.7); });
    if (zout) zout.addEventListener('click', function () { zoomTo(zoom / 1.7); });
    if (zfit) zfit.addEventListener('click', function () { zoomTo(1); });
    apply();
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
    var relCard = $('#rel-card'), relPick = null;
    var label = {}, link = {};
    nodes.forEach(function (n) {
      var k = n.getAttribute('data-n');
      label[k] = n.getAttribute('data-full') || (n.textContent || '').trim();
      if (n.getAttribute('href')) link[k] = n.getAttribute('href');
    });
    function joined(key) {
      var fams = [], archs = [], pals = [];
      links.forEach(function (l) {
        var a = l.getAttribute('data-a'), b = l.getAttribute('data-b');
        if (b === key) {
          var t = (l.querySelector('title') || {}).textContent || '';
          var role = t.indexOf(': ') > -1 ? t.slice(t.indexOf(': ') + 2) : '';
          (a.charAt(0) === 'f' ? fams : archs).push({ k: a, role: role });
        } else if (a === key) {
          pals.push({ k: b, role: '' });
        }
      });
      return { fams: fams, archs: archs, pals: pals };
    }
    function chips(list) {
      if (!list.length) return '';
      return '<ul>' + list.map(function (it) {
        var name = esc(label[it.k] || '') + (it.role ? ' <span class="muted">(' + esc(it.role) + ')</span>' : '');
        return '<li>' + (link[it.k] ? '<a href="' + link[it.k] + '">' + name + '</a>' : '<span>' + name + '</span>') + '</li>';
      }).join('') + '</ul>';
    }
    function closeCard() {
      relPick = null; clear();
      if (relCard) { relCard.hidden = true; relCard.innerHTML = ''; }
    }
    function openCard(key) {
      if (!relCard) return;
      var j = joined(key), html = '<button type="button" class="pin-x" aria-label="' + T('Close') + '">\u00d7</button>' +
        '<h4>' + esc(label[key] || '') + '</h4>';
      if (key.charAt(0) === 'p') {
        if (j.fams.length) html += '<h5>' + T('Families and owners') + '</h5>' + chips(j.fams);
        if (j.archs.length) html += '<h5>' + T('Architects') + '</h5>' + chips(j.archs);
        if (link[key]) html += '<a class="btn" href="' + link[key] + '">' + T('Open the story') + '</a>';
      } else {
        html += '<h5>' + (j.pals.length === 1 ? T('One palazzo') : j.pals.length + T(' palazzi')) + '</h5>' + chips(j.pals);
      }
      relCard.innerHTML = html;
      relCard.hidden = false;
      $('.pin-x', relCard).addEventListener('click', closeCard);
      relPick = key;
    }
    nodes.forEach(function (n) {
      var k = n.getAttribute('data-n');
      n.addEventListener('mouseenter', function () { if (!relPick) light(k); });
      n.addEventListener('mouseleave', function () { if (!relPick) clear(); });
      n.addEventListener('focus', function () { if (!relPick) light(k); });
      n.addEventListener('blur', function () { if (!relPick) clear(); });
      if (!n.getAttribute('href')) n.setAttribute('tabindex', '0');
      n.addEventListener('click', function (ev) {
        if (relPick === k && link[k]) return;
        if (link[k]) {
          if (!touchFirst()) return;
          ev.preventDefault();
        }
        if (relPick === k) { closeCard(); return; }
        light(k); openCard(k);
      });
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
    box.setAttribute('aria-label', T('Photo viewer'));
    box.hidden = true;
    box.innerHTML = '<button class="lb-close" aria-label="' + T('Close') + '">&times;</button>' +
      '<button class="lb-nav lb-prev" aria-label="' + T('Previous photo') + '">&#8249;</button>' +
      '<figure><img alt=""><figcaption></figcaption></figure>' +
      '<button class="lb-nav lb-next" aria-label="' + T('Next photo') + '">&#8250;</button>';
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

/* ------------------------------------------------------------------ *
 * Want-to-go list. Kept in this browser only, 30 days after last change.
 * Guide places are saved by reference ("p:barberini", "v:farnesina");
 * places the visitor adds live only on the list, never in the guide.
 * ------------------------------------------------------------------ */
(function () {
  var KEY = 'rome.list.v1', OLD = 'rome.places.v1', MS = 30 * 864e5;

  function read() {
    var d;
    try { d = JSON.parse(localStorage.getItem(KEY) || 'null'); } catch (e) { d = null; }
    if (!d || typeof d !== 'object') d = { refs: [], own: [] };
    if (!Array.isArray(d.refs)) d.refs = [];
    if (!Array.isArray(d.own)) d.own = [];
    try {                                   // bring over places added with the old feature
      var old = JSON.parse(localStorage.getItem(OLD) || '[]');
      if (Array.isArray(old) && old.length) { d.own = d.own.concat(old); localStorage.removeItem(OLD); write(d); }
    } catch (e) {}
    var now = Date.now(), n = d.refs.length + d.own.length;
    d.refs = d.refs.filter(function (r) { return r && r.ref && now - r.saved < MS; });
    d.own = d.own.filter(function (p) { return p && p.title && now - p.saved < MS; });
    if (d.refs.length + d.own.length !== n) write(d);
    return d;
  }
  function write(d) { try { localStorage.setItem(KEY, JSON.stringify(d)); } catch (e) {} }
  function has(ref) { return read().refs.some(function (r) { return r.ref === ref; }); }
  function toggle(ref) {
    var d = read(), on = d.refs.some(function (r) { return r.ref === ref; });
    if (on) d.refs = d.refs.filter(function (r) { return r.ref !== ref; });
    else d.refs.unshift({ ref: ref, saved: Date.now() });
    write(d); sync(); return !on;
  }
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function safeUrl(u) { return /^https?:\/\//i.test(u || '') ? u : ''; }
  function daysLeft(t) { var n = Math.max(0, Math.ceil((t + MS - Date.now()) / 864e5)); return n + (n === 1 ? T(' day') : T(' days')); }

  // hearts everywhere + the count in the menu
  function sync() {
    var d = read(), set = {};
    d.refs.forEach(function (r) { set[r.ref] = 1; });
    Array.prototype.forEach.call(document.querySelectorAll('.want'), function (b) {
      var on = !!set[b.dataset.want];
      b.classList.toggle('on', on);
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    var n = d.refs.length + d.own.length;
    Array.prototype.forEach.call(document.querySelectorAll('.list-n'), function (el) {
      el.textContent = n; el.hidden = !n;
    });
    Array.prototype.forEach.call(document.querySelectorAll('.tabbar a[href$="list.html"]'), function (el) {
      el.classList.toggle('has', n > 0);
    });
  }
  document.addEventListener('click', function (ev) {
    var b = ev.target.closest('.want');
    if (!b) return;
    ev.preventDefault(); ev.stopPropagation();
    var on = toggle(b.dataset.want);
    b.classList.remove('pop'); void b.offsetWidth; if (on) b.classList.add('pop');
    if (window.__paintList) window.__paintList();
  });
  window.addEventListener('storage', function (e) { if (e.key === KEY) { sync(); if (window.__paintList) window.__paintList(); } });
  sync();

  // the list page
  var grid = document.getElementById('mylist');
  if (!grid) return;
  var cat = {};
  try { cat = JSON.parse(document.getElementById('catalogue').textContent); } catch (e) {}
  var KINDS = { palazzo: T('Palazzo'), villa: T('Villa'), castle: T('Castle'), house: T('Historic house') };

  function item(o) {
    var img = o.img ? '<img src="' + esc(o.img) + '" alt="" loading="lazy" onerror="this.remove()">' : '';
    var link = o.href ? '<a class="li-photo" href="' + esc(o.href) + '">' + img + '</a>' : '<span class="li-photo">' + img + '</span>';
    var title = o.href ? '<a href="' + esc(o.href) + '">' + esc(o.title) + '</a>' : esc(o.title);
    return '<article class="li-card' + (o.own ? ' own' : '') + '">' + link +
      '<div class="li-body"><p class="li-kind"><span class="dot ' + (o.open ? 'open' : 'closed') + '"></span>' +
      esc(o.kind) + (o.own ? T(' · added by you') : '') + '</p><h3>' + title + '</h3>' +
      (o.text ? '<p class="li-sum">' + esc(o.text) + '</p>' : '') +
      (o.area ? '<p class="li-meta">' + esc(o.area) + '</p>' : '') +
      '<p class="li-actions"><a class="linkish" href="' + esc(o.maps) + '" target="_blank" rel="noopener">Google Maps</a>' +
      (o.own ? ' · <button type="button" class="linkish" data-edit="' + esc(o.id) + '">' + T('Edit') + '</button>' : '') +
      ' · <button type="button" class="linkish" data-del="' + esc(o.id) + '">' + T('Remove') + '</button>' +
      ' <span class="li-keep">' + T('kept ') + daysLeft(o.saved) + T(' more') + '</span></p></div></article>';
  }
  function paint() {
    var d = read(), rows = [];
    d.refs.forEach(function (r) {
      var c = cat[r.ref]; if (!c) return;
      rows.push({ id: r.ref, title: c.t, kind: c.k, href: c.u, img: c.i, area: c.a, open: c.o, text: c.s,
                  maps: c.m, saved: r.saved });
    });
    d.own.forEach(function (p) {
      rows.push({ id: p.id, own: true, title: p.title, kind: KINDS[p.kind] || T('Place'), img: safeUrl(p.photo),
                  area: [p.address, p.era, p.style].filter(Boolean).join(' · '), open: p.access === 'open',
                  text: p.note, saved: p.saved,
                  maps: 'https://www.google.com/maps/search/?api=1&query=' +
                        encodeURIComponent([p.title, p.address, 'Roma, Italia'].filter(Boolean).join(', ')) });
    });
    grid.innerHTML = rows.map(item).join('');
    document.getElementById('list-empty').hidden = rows.length > 0;
    var c = document.getElementById('list-count');
    c.textContent = rows.length ? rows.length + (rows.length === 1 ? T(' place') : T(' places')) + T(' on your list') : '';
    sync();
  }
  window.__paintList = paint;

  grid.addEventListener('click', function (ev) {
    var del = ev.target.closest('[data-del]'), ed = ev.target.closest('[data-edit]');
    if (del) {
      var id = del.dataset.del, d = read();
      d.refs = d.refs.filter(function (r) { return r.ref !== id; });
      d.own = d.own.filter(function (p) { return p.id !== id; });
      write(d); paint();
    } else if (ed) {
      var p = read().own.filter(function (x) { return x.id === ed.dataset.edit; })[0];
      if (p) openSheet(p);
    }
  });

  var sheet = document.getElementById('addsheet'), form = document.getElementById('addform'), editing = null;
  var FIELDS = ['title', 'kind', 'address', 'access', 'era', 'style', 'note', 'photo'];
  function openSheet(p) {
    editing = p || null; form.reset();
    if (p) FIELDS.forEach(function (k) { if (form[k]) form[k].value = p[k] || ''; });
    sheet.hidden = false; document.body.classList.add('sheet-open');
    var sc = document.querySelector('.scrim'); if (sc) sc.hidden = false;
    setTimeout(function () { form.title.focus(); }, 30);
  }
  function closeSheet() {
    sheet.hidden = true; editing = null; document.body.classList.remove('sheet-open');
    var sc = document.querySelector('.scrim'); if (sc) sc.hidden = true;
  }
  document.getElementById('add-btn').addEventListener('click', function () { sheet.hidden ? openSheet(null) : closeSheet(); });
  document.getElementById('add-close').addEventListener('click', closeSheet);
  document.getElementById('add-cancel').addEventListener('click', closeSheet);
  var scrim = document.querySelector('.scrim'); if (scrim) scrim.addEventListener('click', function () { if (!sheet.hidden) closeSheet(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !sheet.hidden) closeSheet(); });
  document.getElementById('add-save').addEventListener('click', function () {
    if (!form.title.value.trim()) { form.title.focus(); return; }
    var d = read();
    var rec = editing || { id: 'u' + Date.now().toString(36) + Math.random().toString(36).slice(2, 6) };
    FIELDS.forEach(function (k) { rec[k] = form[k] ? form[k].value.trim() : ''; });
    rec.photo = safeUrl(rec.photo); rec.saved = Date.now();
    if (editing) d.own = d.own.map(function (x) { return x.id === rec.id ? rec : x; });
    else d.own.unshift(rec);
    write(d); closeSheet(); paint();
  });
  form.addEventListener('submit', function (e) { e.preventDefault(); document.getElementById('add-save').click(); });
  paint();
})();

/* ---------------------------------------------- villas: open / closed tabs */
(function () {
  var grid = document.getElementById('vresults');
  if (!grid) return;
  var mode = 'all';
  function apply() {
    Array.prototype.forEach.call(grid.querySelectorAll('.vcard'), function (c) {
      c.hidden = !(mode === 'all' || c.dataset.access === mode);
    });
  }
  window.__villeFilter = apply;
  Array.prototype.forEach.call(document.querySelectorAll('.vtab'), function (b) {
    b.addEventListener('click', function () {
      mode = b.dataset.f;
      Array.prototype.forEach.call(document.querySelectorAll('.vtab'), function (o) {
        o.classList.toggle('on', o === b);
        o.setAttribute('aria-pressed', o === b ? 'true' : 'false');
      });
      apply();
    });
  });
  apply();
})();

/* ------------------------------------------------ hills: read a dot on the shared timeline */
(function () {
  var band = document.querySelector('.band');
  if (!band) return;
  var out = band.querySelector('.band-read');
  function show(list) {
    Array.prototype.forEach.call(band.querySelectorAll('.bd.on'), function (b) { b.classList.remove('on'); });
    list.forEach(function (b) { b.classList.add('on'); });
    out.innerHTML = '<span class="br-h">' + list[0].dataset.h + '</span>' + list.map(function (b) {
      return '<span class="br-e"><b>' + b.dataset.y + '</b> ' + b.dataset.l + '</span>';
    }).join('');
  }
  // A tap anywhere on a lane reads every event within a finger's width of it,
  // so dots that overlap on a phone can all be read.
  band.addEventListener('click', function (ev) {
    var track = ev.target.closest('.track');
    if (!track) return;
    var x = ev.clientX, near = [];
    Array.prototype.forEach.call(track.querySelectorAll('.bd'), function (b) {
      var r = b.getBoundingClientRect(), c = r.left + r.width / 2;
      if (Math.abs(c - x) <= 14) near.push([Math.abs(c - x), b]);
    });
    if (!near.length) return;
    near.sort(function (a, b) { return a[0] - b[0]; });
    var list = near.map(function (n) { return n[1]; });
    list.sort(function (a, b) { return a.style.left.localeCompare(b.style.left, undefined, { numeric: true }); });
    show(list);
  });
  band.addEventListener('keydown', function (ev) {
    var b = ev.target.closest && ev.target.closest('.bd');
    if (b && (ev.key === 'Enter' || ev.key === ' ')) { ev.preventDefault(); show([b]); }
  });
})();
