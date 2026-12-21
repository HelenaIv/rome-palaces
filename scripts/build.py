"""Build the static Rome palazzi field guide into dist/.

Usage: python scripts/build.py
Validates content first and stops on any error.
"""
import html
import re
import shutil
import sys
from pathlib import Path

import markdown

import art
from rome import (ACCESS, CERTAINTY, MARKER, ROOT, STATUS, VISIT, era_order,
                  load_anatomy, load_map, load_schemas, load_photos, load_sources, validate)

DIST = ROOT / "dist"
SITE = ROOT / "site"
TITLE = "Rome palazzi"

NAV = [
    ("index.html#explore", "Explore places", "explore"),
    ("index.html#browse", "Browse", "browse"),
    ("index.html#timeline", "Timeline", "timeline"),
    ("anatomy.html", "Anatomy", "anatomy"),
    ("families.html", "Who built what", "families"),
    ("sources.html", "Sources", "sources"),
    ("method.html", "Method", "method"),
]


def esc(s):
    return html.escape(str(s), quote=True)


def short(title):
    return title.replace("Palazzo della ", "").replace("Palazzo ", "")


import hashlib as _hl
ASSET_V = _hl.sha1(b"".join(open(p, "rb").read() for p in sorted((Path(__file__).resolve().parent.parent / "site").iterdir()))).hexdigest()[:8]


def page(title, body, root="", current="", description=""):
    links = "".join(
        '<a href="%s%s"%s>%s</a>' % (root, href, ' aria-current="page"' if key == current else "", label)
        for href, label, key in NAV
    )
    desc = esc(description or "An illustrated guide to the palazzi of Rome: which ones you can enter, which stay closed, and what each is built from.")
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#231a15"><meta name="description" content="{desc}">
<title>{esc(title)}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600&family=Source+Serif+4:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Hanken+Grotesk:wght@400;500;600&display=swap">
<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{root}assets/style.css?v={ASSET_V}">
<script>document.documentElement.classList.add('js')</script>
</head>
<body><a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <a href="{root}index.html" class="brand" aria-label="Rome palazzi field guide, home">{art.logo()}<span>ROME<small>PALAZZI FIELD GUIDE</small></span></a>
  <nav id="main-nav" aria-label="Main navigation">{links}</nav>
  <button id="menu-toggle" class="menu-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="main-nav"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="mt-open" d="M3 6h18M3 12h18M3 18h18"/><path class="mt-close" d="M5 5l14 14M19 5 5 19"/></svg></button>
</header>
<main id="main" tabindex="-1">
{body}
</main>
<footer>
  <div class="footer-brand">ROME <span>Look at the door before you knock.</span></div>
  <div><a href="{root}method.html">About &amp; method</a><a href="{root}sources.html">Sources</a><span>English</span></div>
  <p>Drawings are original.</p>
</footer>
<script src="{root}assets/app.js?v={ASSET_V}" defer></script>
</body></html>
"""


def eyebrow(text):
    return f'<span class="eyebrow">{esc(text)}</span>'


def access_badge(e):
    cls = "open" if e["access"] == "open" else "closed"
    return f'<span class="badge access-{cls}">{esc(ACCESS[e["access"]])}</span>'


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


# ------------------------------------------------------------------ home

def chip_group(key, label, items, open_=True):
    chips = "".join(
        f'<button type="button" class="chip" data-group="{key}" data-value="{esc(v)}" aria-pressed="false">{esc(t)}</button>'
        for v, t in items
    )
    if open_:
        return f'<div class="fgroup"><span class="flabel">{label}</span><div class="chips">{chips}</div></div>'
    return (f'<details class="fgroup"><summary><span class="flabel">{label}</span></summary>'
            f'<div class="chips">{chips}</div></details>')


from urllib.parse import quote

PHOTOS = {}
ARTWORKS = {}


def photo_src(ph, w=1100):
    if ph.get("url"):
        return "%s?auto=format&fit=crop&w=%d&q=80" % (ph["url"], w)
    return "https://commons.wikimedia.org/wiki/Special:FilePath/%s?width=%d" % (quote(ph["file"].replace(" ", "_")), w)


def photo_page(ph):
    if ph.get("page"):
        return ph["page"]
    return "https://commons.wikimedia.org/wiki/File:%s" % quote(ph["file"].replace(" ", "_"))


def credit(ph):
    lic = esc(ph["license"])
    if ph.get("license_url"):
        lic = f'<a href="{esc(ph["license_url"])}" rel="noopener">{lic}</a>'
    return (f'{esc(ph["author"])} · {lic} · <a href="{photo_page(ph)}" rel="noopener">{esc(ph.get("source", "Wikimedia Commons"))}</a>')


def arch_photo(ph, root="", w=1100, lazy=True, cap=True, zoom=False):
    img = (f'<img src="{photo_src(ph, w)}" alt="{esc(ph["caption"])}" '
           f'{"loading=\"lazy\" " if lazy else ""}decoding="async" onerror="this.closest(\'figure\').classList.add(\'broken\')">')
    c = (f'<figcaption><span>{esc(ph["caption"])}</span><small>{credit(ph)}</small></figcaption>' if cap else "")
    if zoom:
        return (f'<figure class="arch-photo zoomable" data-full="{photo_src(ph, 2000)}">'
                f'<div class="arch" role="button" tabindex="0" aria-label="Open photo larger: {esc(ph["caption"])}">{img}</div>{c}</figure>')
    return f'<figure class="arch-photo"><div class="arch">{img}</div>{c}</figure>'


def artwork_fig(aid):
    ph = ARTWORKS[aid]
    img = (f'<img src="{photo_src(ph, 900)}" alt="{esc(ph["caption"])}" loading="lazy" decoding="async" '
           f'onerror="this.closest(\'figure\').classList.add(\'broken\')">')
    return (f'<figure class="artwork zoomable" data-full="{photo_src(ph, 2000)}">'
            f'<div class="frame" role="button" tabindex="0" aria-label="Open larger: {esc(ph["caption"])}">{img}</div>'
            f'<figcaption><span>{esc(ph["caption"])}</span><small>{credit(ph)}</small></figcaption></figure>')


def card_visual(e, n):
    phs = PHOTOS.get(e["id"])
    if phs:
        return (f'<span class="arch"><img src="{photo_src(phs[0], 700)}" alt="" loading="lazy" decoding="async" '
                f'onerror="this.parentNode.remove()"></span>' + art.motif(e["styles"][0], n))
    return art.motif(e["styles"][0], n)


def card(e, n):
    search = " ".join([e["title"], e["area"], e["summary"]] + e["styles"] + e["eras"] + e["architects"]
                      + [f["name"] for f in e["families"]]).lower()
    return (
        f'<article class="card reveal" data-id="{e["id"]}" data-access="{e["access"]}" data-visit="{esc(e["visit"])}" '
        f'data-eras="{esc("|".join(e["eras"]))}" data-styles="{esc("|".join(e["styles"]))}" '
        f'data-families="{esc("|".join(f["name"] for f in e["families"]))}" data-architects="{esc("|".join(e["architects"]))}" '
        f'data-area="{esc(e["area"])}" data-year="{e["sortYear"]}" data-name="{esc(e["title"])}" data-search="{esc(search)}">'
        f'<a class="card-image" href="palazzi/{e["id"]}.html" aria-label="{esc(e["title"])}">{card_visual(e, n)}'
        f'<span class="num {"open" if e["access"] == "open" else "closed"}">{n}</span></a>'
        f'<div class="card-body"><span class="kicker">{esc(ACCESS[e["access"]])} · {esc(e["visit"])}</span>'
        f'<h3><a href="palazzi/{e["id"]}.html">{esc(e["title"])}</a></h3>'
        f'<p>{esc(e["summary"])}</p>'
        f'<p class="meta">{esc(e["built"])}</p><p class="meta">{esc(", ".join(e["styles"]))} · {esc(e["area"])}</p></div></article>'
    )


def build_index(entries, mp):
    nums = {e["id"]: i + 1 for i, e in enumerate(entries)}
    n_open = sum(1 for e in entries if e["access"] == "open")
    n_closed = len(entries) - n_open

    def group(label, access, cls):
        items = "".join(
            f'<li><a href="palazzi/{e["id"]}.html" data-id="{e["id"]}"><b class="{cls}">{nums[e["id"]]}</b>'
            f'<span>{esc(e["title"])}</span><small>{esc(e["visit"])}</small></a></li>'
            for e in entries if e["access"] == access)
        return f'<div class="zone {cls}"><h3>{label}</h3><ul>{items}</ul></div>'

    eras = sorted({x for e in entries for x in e["eras"]}, key=lambda x: (era_order(x), x))
    styles = sorted({x for e in entries for x in e["styles"]})
    fams = sorted({f["name"] for e in entries for f in e["families"]})
    archs = sorted({x for e in entries for x in e["architects"]})
    visits = [v for v in VISIT if any(e["visit"] == v for e in entries)]

    filters = (
        chip_group("access", "Access", [("open", "Open to the public"), ("not-open", "Not open")])
        + chip_group("visit", "Visit type", [(v, v) for v in visits])
        + chip_group("era", "Era", [(v, v) for v in eras])
        + chip_group("style", "Style", [(v, v) for v in styles])
        + chip_group("family", "Family or owner", [(v, v) for v in fams], open_=False)
        + chip_group("architect", "Architect", [(v, v) for v in archs], open_=False)
    )
    cards = "".join(card(e, nums[e["id"]]) for e in entries)
    gal = []
    for e in entries:
        for ph in PHOTOS.get(e["id"], [])[:1]:
            gal.append(f'<a class="gal-item" href="palazzi/{e["id"]}.html">{arch_photo(ph, w=800, cap=False)}<span>{esc(short(e["title"]))}</span></a>')
    gallery_html = ""
    if gal:
        gallery_html = (f'<section class="section dark" id="pictures"><div class="section-head reveal">{eyebrow("In pictures")}'
                        f'<h2>Doors, courts <em>and ceilings.</em></h2></div>'
                        f'<div class="gallery reveal">{"".join(gal)}</div></section>')

    body = f"""
<section class="hero">
  <div class="hero-copy">
    {eyebrow("An illustrated guide to Rome’s palaces")}
    <h1>Rome’s palaces, <em>door by door.</em></h1>
    <p class="intro">The stories behind Rome’s great palaces: who built them, why they look the way they do, and what happened inside their walls.</p>
    <a class="primary" href="#explore">Explore the map <span>→</span></a>
    <div class="hero-meta"><span>ROME, ITALY</span><span>ARCHITECTURE · FAMILIES · ACCESS</span></div>
    <div class="hero-stats"><div><b data-count="{len(entries)}">{len(entries)}</b><span>palazzi so far</span></div><div><b data-count="{n_open}">{n_open}</b><span>open to visitors</span></div><div><b data-count="{n_closed}">{n_closed}</b><span>not open</span></div></div>
  </div>
  <div class="hero-photo">
    {art.hero_svg()}
    <span class="hero-badge">AN ORIGINAL DRAWING</span>
    <p class="photo-note"><span>A palazzo in the manner of Rome’s 16th-century palaces, drawn for this guide</span><span>Decorative, not a real building</span></p>
  </div>
</section>
<div class="arcade" aria-hidden="true"></div>
<div class="intro-strip"><p>Palazzi are sorted into two groups, open to the public and not open, and can be filtered by era, style, family and architect. Details stay marked until someone has checked them on site.</p><a href="method.html">About the method ↗</a></div>

<section class="section" id="explore">
  <div class="section-head reveal">
    {eyebrow("Explore Rome")}
    <h2>Find your way around.</h2>
    <p class="lede">The historic centre on one map. Select a numbered marker to open its entry. Green markers are open to the public, red ones are not.</p>
  </div>
  <div class="explore reveal">
    <div class="map-wrap">
      <div class="map-tools" role="group" aria-label="Show on map">
        <button type="button" class="seg on" data-map="all">All</button><button type="button" class="seg" data-map="open">Open</button><button type="button" class="seg" data-map="not-open">Not open</button>
      </div>
      {art.map_svg(entries, mp)}
      <p class="map-note">{esc(mp["note"])}</p>
    </div>
    <div class="zones">{group("Open to the public", "open", "open")}{group("Not open", "not-open", "closed")}</div>
  </div>
</section>

{gallery_html}
<section class="section band" id="browse">
  <div class="section-head reveal">
    {eyebrow("Browse the palazzi")}
    <h2>Sort them <em>your way.</em></h2>
    <p class="lede">Filter by era, style, family or architect, or search for a name. Choosing several values in one group shows palazzi that match any of them.</p>
  </div>
  <div class="controls reveal">
    <div class="row">
      <label class="field">Search<input id="q" type="search" placeholder="Name, family, architect, area"></label>
      <label class="field">Sort by<select id="sort"><option value="name">Name</option><option value="year">Year begun, oldest first</option><option value="year-desc">Year begun, newest first</option><option value="access">Access</option></select></label>
      <button type="button" id="reset" class="ghost">Reset filters</button>
    </div>
    {filters}
  </div>
  <p id="count" class="count" aria-live="polite">{len(entries)} of {len(entries)} palazzi</p>
  <div class="card-grid" id="results">{cards}</div>
  <p id="empty" class="empty" hidden>No palazzi match these filters yet. The guide has {len(entries)} entries so far, and more are queued in the research backlog.</p>
</section>

<section class="section" id="timeline">
  <div class="section-head reveal">
    {eyebrow("When they were built")}
    <h2>Five centuries, <em>and a few disputes.</em></h2>
    <p class="lede">Solid dots are dates the sources agree on, orange dots mark dates they give differently, and hollow circles show the alternatives. Hover a dot for the event.</p>
  </div>
  <figure class="figure reveal">{art.timeline_svg(entries)}
    <figcaption class="legend"><span><i style="background:{art.CERT["established"]}"></i>Established</span><span><i style="background:{art.CERT["interpretation"]}"></i>Single-source</span><span><i style="background:{art.CERT["disputed"]}"></i>Disputed</span><span><i class="hollow"></i>Alternative date</span></figcaption>
  </figure>
</section>

<section class="section band callouts">
  <a class="callout reveal" href="anatomy.html">
    {eyebrow("How a palazzo is put together")}
    <h3>Base, main floor, cornice, courtyard</h3>
    <p>Why the stone gets smoother as it rises, where the family lived and what the courtyard is for. With step-by-step drawings. →</p>
  </a>
  <a class="callout reveal" href="families.html">
    {eyebrow("Families and architects")}
    <h3>Who built what, and who bought it next</h3>
    <p>One diagram linking every family, owner and architect to the palazzi they shaped. →</p>
  </a>
</section>
"""
    return page(f"{TITLE} field guide: an illustrated guide to Rome’s palaces", body)


# ------------------------------------------------------------------ entries

def render_entry(e, entries, mp, sources):
    nums = {x["id"]: i + 1 for i, x in enumerate(entries)}
    claims = {c["id"]: c for c in e["claims"]}
    order = []

    def repl(m):
        cid = m.group(1)
        if cid not in order:
            order.append(cid)
        n = order.index(cid) + 1
        return f'<sup class="cite"><a href="#claim-{cid}" title="Evidence {n}">{n}</a></sup>'

    schema_html = ""
    sp = load_schemas()["schemas"].get(e["id"])
    if sp:
        items = "".join(
            f'<li{"" if k.get("n") else " class=plain"}>{("<b>" + str(k["n"]) + "</b>") if k.get("n") else "<b>·</b>"}'
            f'<span>{esc(k["text"])} <a class="ev" href="#claim-{k["claim"]}">evidence</a></span></li>'
            for k in sp["key"])
        schema_html = (f'<section class="schema reveal"><h2>{esc(sp["title"])}</h2>'
                       f'<div class="schema-grid"><figure class="figure">{art.schema_svg(sp, sp["title"])}'
                       f'<figcaption class="muted">{esc(load_schemas()["note"])}</figcaption></figure>'
                       f'<ol class="schema-key">{items}</ol></div></section>')

    body_md = MARKER.sub(repl, e["_body"])
    for c in e["claims"]:
        if c["id"] not in order:
            order.append(c["id"])
    body_html = markdown.markdown(body_md, extensions=["extra"])
    body_html = re.sub(r"<p>\{\{img:([a-z0-9-]+)\}\}</p>", lambda m: artwork_fig(m.group(1)), body_html)
    toc = []

    def h2(m):
        t = re.sub(r"<[^>]+>", "", m.group(1))
        toc.append((slug(t), t))
        return f'<h2 id="{slug(t)}">{m.group(1)}</h2>'

    body_html = re.sub(r"<h2>(.*?)</h2>", h2, body_html)
    toc += [("evidence", "Evidence"), ("sources", "Sources")]
    toc_html = "".join(f'<a href="#{i}">{esc(t)}</a>' for i, t in toc)

    glance = "".join(
        f'<div class="gcard"><span class="glabel">{esc(g["label"])}</span><p>{esc(g["value"])}</p></div>' for g in e["glance"])

    ev = []
    for n, cid in enumerate(order, 1):
        c = claims[cid]
        cites = "".join(
            f'<li><a href="../sources.html#{esc(ci["source"])}">{esc(sources[ci["source"]]["publisher"])}: {esc(sources[ci["source"]]["title"])}</a>'
            f' <span class="locator">({esc(ci["locator"])})</span></li>' for ci in c["citations"])
        n_src = len(c["citations"])
        ev.append(f'<li id="claim-{cid}"><span class="badge cert-{c["certainty"]}">{esc(CERTAINTY[c["certainty"]])}</span> {esc(c["text"])}'
                  f'<details class="mini"><summary>{n_src} source{"s" if n_src != 1 else ""}</summary><ul class="cites">{cites}</ul></details></li>')

    srcs = "".join(
        f'<li><a href="../sources.html#{esc(s)}">{esc(sources[s]["publisher"])}: {esc(sources[s]["title"])}</a></li>' for s in e["sources"])
    fams = "".join(f'<li>{esc(f["name"])} <span class="muted">({esc(f["role"])})</span></li>' for f in e["families"])
    archs = "".join(f"<li>{esc(a)}</li>" for a in e["architects"]) or '<li class="muted">Not recorded</li>'

    phs = PHOTOS.get(e["id"], [])
    drawing = (f'<div class="art-panel">{art.motif(e["styles"][0], nums[e["id"]], big=True)}</div>'
               '<p class="art-cap">Decorative drawing in the manner of the period. It is not an elevation or plan of this building.</p>')
    if phs:
        hero_art = arch_photo(phs[0], w=1000, lazy=False, zoom=True) + f'<div class="fallback">{drawing}</div>'
    else:
        hero_art = drawing
    photos_html = ""
    if phs:
        photos_html = ('<section class="photos reveal"><h2>In pictures</h2><div class="photo-row">'
                       + "".join(arch_photo(ph, root="../", zoom=True) for ph in phs) + '</div></section>')

    idx = [x["id"] for x in entries].index(e["id"])
    prev_e = entries[idx - 1] if idx > 0 else None
    next_e = entries[idx + 1] if idx < len(entries) - 1 else None
    pager = ""
    if prev_e:
        pager += f'<a class="pg prev" href="{prev_e["id"]}.html"><small>← Previous</small><span>{esc(prev_e["title"])}</span></a>'
    if next_e:
        pager += f'<a class="pg next" href="{next_e["id"]}.html"><small>Next →</small><span>{esc(next_e["title"])}</span></a>'

    statuses = "".join(f'<span class="badge status">{esc(STATUS[s])}</span>' for s in e.get("status", []))
    body = f"""
<article class="entry">
<section class="entry-hero">
  <div class="entry-copy">
    <p class="crumbs"><a href="../index.html#browse">← All palazzi</a></p>
    {eyebrow(ACCESS[e["access"]] + " · " + e["visit"])}
    <h1>{esc(e["title"])}</h1>
    <p class="intro">{esc(e["summary"])}</p>
    <p class="badges">{access_badge(e)}<span class="badge visit">{esc(e["visit"])}</span></p>
  </div>
  <figure class="entry-art">
    {hero_art}
  </figure>
</section>

<section class="glance reveal">{glance}</section>
{photos_html}

{schema_html}
<section class="where reveal">
  <div class="where-map">
    <h2>Where it is</h2>
    {art.map_svg(entries, mp, root="../", selected=e["id"], mini=True)}
    <p class="map-note">{esc(mp["note"])}</p>
  </div>
  <div class="where-facts">
    <h2>Facts to sort by</h2>
    <dl>
      <dt>Era</dt><dd>{esc(", ".join(e["eras"]))}</dd>
      <dt>Style</dt><dd>{esc(", ".join(e["styles"]))}</dd>
      <dt>Area</dt><dd>{esc(e["area"])}</dd>
      <dt>Families and owners</dt><dd><ul>{fams}</ul></dd>
      <dt>Architects</dt><dd><ul>{archs}</ul></dd>
    </dl>
  </div>
</section>

<section class="when reveal">
  <h2>When it was built</h2>
  <figure class="figure">{art.timeline_svg([e])}</figure>
</section>

<div class="reading">
  <nav class="toc" aria-label="On this page"><span class="eyebrow">On this page</span>{toc_html}</nav>
  <div class="prose">
    {body_html}
    <details class="acc" id="evidence"><summary><span>Evidence behind the numbers</span><small>{len(ev)} claims</small></summary>
    <ol class="evidence">{"".join(ev)}</ol></details>
    <details class="acc" id="sources"><summary><span>Sources</span><small>{len(e["sources"])} listed</small></summary><ul>{srcs}</ul></details>
  </div>
</div>
<nav class="pager" aria-label="Other palazzi">{pager}</nav>
</article>
"""
    return page(f'{e["title"]} – {TITLE} field guide', body, root="../", description=e["summary"])


# ------------------------------------------------------------------ other pages

def build_families(entries):
    fams, archs = {}, {}
    for e in entries:
        for f in e["families"]:
            fams.setdefault(f["name"], []).append((e, f["role"]))
        for a in e["architects"]:
            archs.setdefault(a, []).append(e)

    def block(d, with_role):
        out = []
        for name in sorted(d):
            items = []
            for it in d[name]:
                e, role = it if with_role else (it, None)
                r = f' <span class="muted">({esc(role)})</span>' if role else ""
                items.append(f'<li><a href="palazzi/{e["id"]}.html">{esc(e["title"])}</a>{r}</li>')
            out.append(f'<div class="list-card reveal"><h3>{esc(name)}</h3><ul>{"".join(items)}</ul></div>')
        return "".join(out)

    body = f"""
<section class="section page-head">
  <div class="section-head">
    {eyebrow("Families and architects")}
    <h1>Who built what, <em>and who bought it next.</em></h1>
    <p class="lede">Each line links a family, owner or architect to a palazzo. Hover or tap a name to light up everything connected to it, or select a palazzo to open its entry.</p>
  </div>
  <figure class="figure reveal">{art.relations_svg(entries)}</figure>
</section>
<section class="section band">
  <div class="section-head reveal">{eyebrow("As lists")}<h2>Families and owners</h2></div>
  <div class="list-grid">{block(fams, True)}</div>
  <div class="section-head reveal spaced">{eyebrow("As lists")}<h2>Architects</h2></div>
  <div class="list-grid">{block(archs, False)}</div>
</section>
"""
    return page(f"Who built what – {TITLE} field guide", body, current="families")


def build_anatomy(sources):
    an = load_anatomy()
    steps = an["steps"]
    btns = "".join(
        f'<button type="button" class="step{" on" if i == 0 else ""}" data-step="{i}"><b>{i+1}</b><span>{esc(s["label"])}</span></button>'
        for i, s in enumerate(steps))
    texts = []
    for i, s in enumerate(steps):
        cites = "".join(
            f'<li><a href="sources.html#{esc(c["source"])}">{esc(sources[c["source"]]["publisher"])}: {esc(sources[c["source"]]["title"])}</a> <span class="locator">({esc(c["locator"])})</span></li>'
            for c in s["citations"])
        texts.append(
            f'<div class="step-text{" on" if i == 0 else ""}" data-step="{i}" data-layers="{" ".join(s["layers"])}">'
            f'<h3>{i+1}. {esc(s["label"])}</h3><p>{esc(s["text"])}</p>'
            f'<span class="badge cert-{s["certainty"]}">{esc(CERTAINTY[s["certainty"]])}</span><details class="mini"><summary>Sources</summary><ul class="cites">{cites}</ul></details></div>')
    body = f"""
<section class="section page-head">
  <div class="section-head">
    {eyebrow("Guided study · 5 steps")}
    <h1>How a palazzo is <em>put together.</em></h1>
    <p class="lede">Step through the drawing: base, main floor, cornice, courtyard, loggia. Each step adds one layer and says what to look for.</p>
    <p class="note-box">{esc(an["note"])}</p>
  </div>
  <div class="anat reveal">
    <figure class="figure anat-fig">{art.anatomy_svg()}<figcaption class="muted">Original explanatory drawing, not a survey or a facsimile.</figcaption></figure>
    <div class="anat-side">
      <div class="steps">{btns}</div>
      <div class="step-texts">{"".join(texts)}</div>
      <div class="step-nav"><button type="button" id="prev" class="ghost">← Back</button><button type="button" id="next" class="primary small">Next step <span>→</span></button></div>
    </div>
  </div>
</section>
"""
    return page(f"Anatomy of a palazzo – {TITLE} field guide", body, current="anatomy")


def build_sources(entries, sources, meta):
    used = {}
    for e in entries:
        for s in e["sources"]:
            used.setdefault(s, []).append(e)
    anatomy_ids = {c["source"] for st in load_anatomy()["steps"] for c in st["citations"]}
    groups = {}
    for sid in sorted(sources, key=lambda k: (sources[k]["publisher"].lower(), sources[k]["title"].lower())):
        s_ = sources[sid]
        cited = [f'<a href="palazzo/{e["id"]}.html">{esc(short(e["title"]))}</a>'.replace("palazzo/", "palazzi/") for e in used.get(sid, [])]
        if sid in anatomy_ids:
            cited.append('<a href="anatomy.html">Anatomy</a>')
        groups.setdefault(s_["kind"], []).append(
            f'<li id="{esc(sid)}"><a href="{esc(s_["url"])}" rel="noopener">{esc(s_["title"])}</a> '
            f'<span class="muted">{esc(s_["publisher"])} · accessed {esc(s_["accessed"])} · cited by {", ".join(cited) or "–"}</span></li>')
    accs = "".join(
        f'<details class="acc"><summary><span>{esc(k.capitalize())}</span><small>{len(v)}</small></summary><ul class="src-list">{"".join(v)}</ul></details>'
        for k, v in sorted(groups.items()))
    body = f"""
<section class="section page-head">
  <div class="section-head">{eyebrow("Sources")}<h1>Where the facts <em>come from.</em></h1><p class="lede">{esc(meta["note"])}</p></div>
  <div class="reveal">{accs}</div>
</section>
"""
    return page(f"Sources – {TITLE} field guide", body, current="sources")


def build_method():
    stat = "".join(f"<tr><td>{esc(v)}</td><td>{esc(d)}</td></tr>" for v, d in [
        ("Source check pending", "Facts come from search-result excerpts, not from the full source. A claim stays here until the source has been read in full."),
        ("Field check pending", "Opening days, hours, booking rules and access have not been confirmed in person or with the institution."),
        ("Source checked", "Every claim has been checked against the full text of its source."),
        ("Ready", "Source checked and field checked.")])
    vis = "".join(f'<li><b>{esc(v)}</b></li>' for v in VISIT)
    body = f"""
<section class="section page-head">
  <div class="section-head">{eyebrow("Method")}<h1>How this guide <em>works.</em></h1>
  <p class="lede">Built the way the Karnak field guide is built: a claim says how sure it is, every claim names its sources, and nothing about access is promised before someone has checked it.</p></div>
  <div class="method-grid">
    <figure class="figure reveal">{art.ladder_svg()}<figcaption class="muted">The four certainty labels. Disputed claims cite every source that disagrees.</figcaption></figure>
    <div class="reveal">
      <h2>Two groups</h2>
      <p>Every palazzo is either <strong>open to the public</strong> or <strong>not open</strong>. A visit type then says how: regular opening, booked guided tours, limited days, special programs only, or no public visits. A palazzo with booked tours or limited days counts as open, because a visitor can get in without a special invitation.</p>
      <ul class="plain">{vis}</ul>
    </div>
  </div>
</section>
<section class="section band">
  <div class="section-head reveal">{eyebrow("Rules")}<h2>What the guide will not do.</h2></div>
  <ul class="rules reveal">
    <li>Choose between sources silently. When they disagree, the entry says so.</li>
    <li>Copy plans or drawings from other sites. Every drawing here is original; photographs come from Wikimedia Commons with their credits.</li>
    <li>Place buildings precisely. The map is schematic and its positions are approximate.</li>
  </ul>
</section>
"""
    return page(f"Method – {TITLE} field guide", body, current="method")


def main():
    entries, errors, warnings = validate()
    for w in warnings:
        print("warning:", w)
    if errors:
        for e in errors:
            print("ERROR:", e)
        sys.exit(1)
    sources, meta = load_sources()
    mp = load_map()
    for ph in load_photos()["photos"]:
        if ph.get("kind") == "artwork":
            ARTWORKS[ph["id"]] = ph
        else:
            PHOTOS.setdefault(ph["palazzo"], []).append(ph)
    entries.sort(key=lambda e: e["title"].lower())

    if DIST.exists():
        shutil.rmtree(DIST)
    (DIST / "palazzi").mkdir(parents=True)
    (DIST / "assets").mkdir()
    for f in SITE.iterdir():
        shutil.copy(f, DIST / "assets" / f.name)
    (DIST / ".nojekyll").write_text("", encoding="utf-8")
    fav = art.logo().replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1).replace(
        "<path ", '<path fill="none" stroke="#231a15" stroke-width="2" ', 1)
    (DIST / "assets" / "favicon.svg").write_text(fav, encoding="utf-8")

    (DIST / "index.html").write_text(build_index(entries, mp), encoding="utf-8")
    (DIST / "families.html").write_text(build_families(entries), encoding="utf-8")
    (DIST / "anatomy.html").write_text(build_anatomy(sources), encoding="utf-8")
    (DIST / "sources.html").write_text(build_sources(entries, sources, meta), encoding="utf-8")
    (DIST / "method.html").write_text(build_method(), encoding="utf-8")
    for e in entries:
        (DIST / "palazzi" / f'{e["id"]}.html').write_text(render_entry(e, entries, mp, sources), encoding="utf-8")
    print(f"Built {len(entries)} entries and {len(sources)} sources into {DIST}")


if __name__ == "__main__":
    main()
