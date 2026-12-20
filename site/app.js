(function () {
  var data = JSON.parse(document.getElementById('data').textContent);
  var entries = data.entries, cfg = data.config;
  var state = { q: '', sort: 'name', access: [], visits: [], eras: [], styles: [], families: [], architects: [], areas: [] };
  var groups = [
    ['access', 'Access', [['open', 'Open to the public'], ['not-open', 'Not open']]],
    ['visits', 'Visit type', cfg.visits.map(function (v) { return [v, v]; })],
    ['eras', 'Era', cfg.eras.map(function (v) { return [v, v]; })],
    ['styles', 'Style', cfg.styles.map(function (v) { return [v, v]; })],
    ['families', 'Family', cfg.families.map(function (v) { return [v, v]; })],
    ['architects', 'Architect', cfg.architects.map(function (v) { return [v, v]; })],
    ['areas', 'Area', cfg.areas.map(function (v) { return [v, v]; })]
  ];
  var filters = document.getElementById('filters');
  groups.forEach(function (g) {
    var fs = document.createElement('fieldset');
    var lg = document.createElement('legend');
    lg.textContent = g[1];
    fs.appendChild(lg);
    g[2].forEach(function (o) {
      var l = document.createElement('label');
      var cb = document.createElement('input');
      cb.type = 'checkbox'; cb.value = o[0]; cb.dataset.group = g[0];
      cb.addEventListener('change', function () {
        var arr = state[g[0]], i = arr.indexOf(o[0]);
        if (cb.checked && i < 0) arr.push(o[0]);
        if (!cb.checked && i >= 0) arr.splice(i, 1);
        render();
      });
      l.appendChild(cb);
      l.appendChild(document.createTextNode(' ' + o[1]));
      fs.appendChild(l);
    });
    filters.appendChild(fs);
  });

  function any(sel, vals) { return !sel.length || vals.some(function (v) { return sel.indexOf(v) >= 0; }); }
  function matches(e) {
    if (!any(state.access, [e.access])) return false;
    if (!any(state.visits, [e.visit])) return false;
    if (!any(state.eras, e.eras)) return false;
    if (!any(state.styles, e.styles)) return false;
    if (!any(state.families, e.families)) return false;
    if (!any(state.architects, e.architects)) return false;
    if (!any(state.areas, [e.area])) return false;
    if (state.q) {
      var hay = [e.title, e.area, e.summary, e.built].concat(e.families, e.architects, e.styles, e.eras).join(' ').toLowerCase();
      if (hay.indexOf(state.q.toLowerCase()) < 0) return false;
    }
    return true;
  }
  function sorted(list) {
    var s = list.slice();
    var by = {
      'name': function (a, b) { return a.title.localeCompare(b.title); },
      'year': function (a, b) { return a.sortYear - b.sortYear || a.title.localeCompare(b.title); },
      'year-desc': function (a, b) { return b.sortYear - a.sortYear || a.title.localeCompare(b.title); },
      'access': function (a, b) { return (a.access === b.access ? 0 : a.access === 'open' ? -1 : 1) || a.title.localeCompare(b.title); }
    };
    return s.sort(by[state.sort]);
  }
  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text) n.textContent = text;
    return n;
  }
  function render() {
    var list = sorted(entries.filter(matches));
    var out = document.getElementById('results');
    out.textContent = '';
    document.getElementById('count').textContent = list.length + ' of ' + entries.length + ' palazzi';
    list.forEach(function (e) {
      var c = el('article', 'card');
      var h = el('h3'); var a = el('a', '', e.title); a.href = 'palazzi/' + e.id + '.html'; h.appendChild(a);
      var b = el('p', 'badges');
      b.appendChild(el('span', 'badge ' + (e.access === 'open' ? 'access-open' : 'access-closed'), e.access === 'open' ? 'Open to the public' : 'Not open'));
      b.appendChild(el('span', 'badge visit', e.visit));
      c.appendChild(h); c.appendChild(b);
      c.appendChild(el('p', '', e.summary));
      c.appendChild(el('p', 'meta', e.built + ' · ' + e.styles.join(', ') + ' · ' + e.area));
      c.appendChild(el('p', 'meta', 'Families: ' + e.families.join(', ')));
      out.appendChild(c);
    });
    if (!list.length) out.appendChild(el('p', 'muted', 'No palazzi match these filters.'));
  }
  document.getElementById('q').addEventListener('input', function (ev) { state.q = ev.target.value.trim(); render(); });
  document.getElementById('sort').addEventListener('change', function (ev) { state.sort = ev.target.value; render(); });
  document.getElementById('reset').addEventListener('click', function () {
    Object.keys(state).forEach(function (k) { if (Array.isArray(state[k])) state[k] = []; });
    state.q = ''; document.getElementById('q').value = '';
    Array.prototype.forEach.call(filters.querySelectorAll('input'), function (i) { i.checked = false; });
    render();
  });
  render();
})();
