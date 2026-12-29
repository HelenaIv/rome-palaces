"""Build the static Rome palazzi field guide into public/.

Usage: python scripts/build.py
Validates content first and stops on any error.
"""
import html
import json
import re
import shutil
import sys
from pathlib import Path

import markdown

import art
from rome import (ACCESS, CERTAINTY, COLLI, HILL_STATUS, MARKER, ROOT, STATUS, VILLE, VISIT, era_order,
                  load_anatomy, load_dynasties, load_entries, load_map, load_pictures, load_schemas,
                  load_photos, load_sources, validate)

DIST = ROOT / "public"
LT = lambda x: x  # translator for JSON data, set per language in build_site
SITE = ROOT / "site"
TITLE = "Palazzi of Rome"

NAV = [
    # href, label, key, icon, in desktop header
    ("palazzi.html", "Palazzi", "browse", "palazzi", True),
    ("ville.html", "Villas", "ville", "villa", True),
    ("colli.html", "Hills", "colli", "hill", True),
    ("dynasties.html", "Families", "dynasties", "tree", True),
    ("index.html#explore", "Map", "explore", "map", True),
    ("palazzi.html#timeline", "Timeline", "timeline", "timeline", True),
    ("anatomy.html", "Anatomy", "anatomy", "anatomy", True),
    ("families.html", "Who built what", "families", "links", False),
    ("list.html", "My list", "list", "heart", True),
    ("app.html", "Get the app", "app", "download", False),
    ("method.html", "How it works", "method", "info", False),
    ("sources.html", "Sources", "sources", "book", False),
]
TABS = ("browse", "ville", "colli", "list")

ICONS = {
    "heart": '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
    "home": '<path d="M4 11l8-6 8 6v8H4z"/><path d="M10 19v-5h4v5"/>',
    "palazzi": '<rect x="4" y="5" width="16" height="14" rx="1"/><path d="M9 19v-6h6v6M4 9h16"/>',
    "map": '<path d="M9 5l-5 2v12l5-2 6 2 5-2V5l-5 2z"/><path d="M9 5v12M15 7v12"/>',
    "timeline": '<path d="M4 7h10M4 12h16M4 17h7"/><circle cx="17" cy="7" r="2"/><circle cx="14" cy="17" r="2"/>',
    "download": '<path d="M12 3v11M7.5 10l4.5 4.5 4.5-4.5"/><path d="M4 17v3h16v-3"/>',
    "villa": '<path d="M3 20h18M5 20v-8l7-5 7 5v8"/><path d="M10 20v-4h4v4M8 12h.01M16 12h.01"/>',
    "hill": '<path d="M2 19l6-8 4 5 3-4 7 7z"/><circle cx="17" cy="6" r="2"/>',
    "tree": '<circle cx="12" cy="5" r="2"/><circle cx="6" cy="18" r="2"/><circle cx="18" cy="18" r="2"/><path d="M12 7v5M6 16v-4h12v4"/>',
    "anatomy": '<path d="M4 20h16M5 20V9h14v11M3 9l9-5 9 5M9 20v-6h6v6"/>',
    "links": '<circle cx="6" cy="7" r="2.5"/><circle cx="18" cy="7" r="2.5"/><circle cx="12" cy="18" r="2.5"/><path d="M8 8.5l3 7M16 8.5l-3 7M8.5 7h7"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.01"/>',
    "book": '<path d="M5 4h10a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3z"/><path d="M5 17a3 3 0 0 1 3-3h10"/>',
    "more": '<circle cx="6" cy="12" r="1.6"/><circle cx="12" cy="12" r="1.6"/><circle cx="18" cy="12" r="1.6"/>',
}


def esc(s):
    return html.escape(str(s), quote=True)


def short(title):
    return title.replace("Palazzo della ", "").replace("Palazzo ", "")


import hashlib as _hl
ASSET_V = _hl.sha1(b"".join(open(p, "rb").read() for p in sorted((Path(__file__).resolve().parent.parent / "site").iterdir()))).hexdigest()[:8]


def page(title, body, root="", current="", description="", cls=""):
    def is_cur(key):
        return key == current or (key == "browse" and current == "palazzo")

    links = "".join(
        '<a href="%s%s"%s class="nl%s%s"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg><span>%s</span>%s</a>' % (
            root, href, ' aria-current="page"' if is_cur(key) else "",
            "" if desk else " sheet-only", " in-tab" if key in TABS else "", ICONS[icon], label,
            ' <span class="list-n" hidden></span>' if key == "list" else "")
        for href, label, key, icon, desk in NAV
    )
    desc = esc(description or "The palaces, villas, hills and families of Rome: who built what, why it looks the way it does, and what happened inside.")

    def tab(href, label, icon, key):
        cur = ' aria-current="page"' if is_cur(key) else ""
        return (f'<a href="{root}{href}"{cur}><svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[icon]}</svg><span>{label}</span></a>')

    tabbar = (tab("palazzi.html", "Palazzi", "palazzi", "browse") + tab("ville.html", "Villas", "villa", "ville")
              + tab("colli.html", "Hills", "hill", "colli") + tab("list.html", "My list", "heart", "list")
              + '<button type="button" id="more-btn" aria-expanded="false" aria-controls="main-nav"><svg viewBox="0 0 24 24" aria-hidden="true">'
              + ICONS["more"] + '</svg><span>More</span></button>')
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#e6ae3a"><meta name="description" content="{desc}">
<title>{esc(title)}</title>
<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{root}assets/touch-icon.png"><link rel="manifest" href="{root}manifest.webmanifest">
<meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Rome">
<link rel="stylesheet" href="{root}assets/style.css?v={ASSET_V}">
<script>document.documentElement.classList.add('js')</script>
</head>
<body class="{cls}"><a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <a href="{root}index.html" class="brand" aria-label="Palazzi of Rome, home">{art.logo()}<span class="brand-name">Palazzi<small>of Rome</small></span></a>
  <!--LANG--><nav id="main-nav" class="main-nav" aria-label="Main navigation"><div class="sheet-top"><b>Explore</b><button type="button" class="nav-close" aria-label="Close menu">&times;</button></div>{links}</nav>
</header>
<main id="main" tabindex="-1">
{body}
</main>
<footer class="site-footer">
  <div class="plaque small"><span>Palazzi of Rome</span></div>
  <p>Stories, plans and photographs of the palaces, villas, hills and families of Rome.</p>
  <div class="foot-links"><a href="{root}app.html">Get the app</a><a href="{root}method.html">How it works</a><a href="{root}sources.html">Sources</a><a href="{root}families.html">Who built what</a></div>
</footer>
<nav class="tabbar" aria-label="Quick navigation">{tabbar}</nav>
<div class="scrim" hidden></div>
<script src="{root}assets/app.js?v={ASSET_V}" defer></script><script src="{root}assets/offline.js?v={ASSET_V}" defer></script>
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
ALLPH = {}
IMG_MARK = re.compile(r"\{\{img:([a-z0-9-]+)(?:\|([a-z]+))?\}\}")
PORTRAITS = {}
ARMS = {}
DYN_BY_NAME = {}


def photo_src(ph, w=1100):
    if ph.get("flickr"):
        suf = "n" if w <= 320 else "z" if w <= 640 else "c" if w <= 800 else "b"
        return f'https://live.staticflickr.com/{ph["flickr"]}_{suf}.jpg'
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
        return (f'<figure class="pic-photo zoomable" data-full="{photo_src(ph, 2000)}">'
                f'<div class="pic" role="button" tabindex="0" aria-label="Open photo larger: {esc(ph["caption"])}">{img}</div>{c}</figure>')
    return f'<figure class="pic-photo"><div class="pic">{img}</div>{c}</figure>'


def inline_ids(body):
    return {m.group(1) for m in IMG_MARK.finditer(body)}


def inline_figs(html):
    """Swap {{img:photo-id}} (or {{img:photo-id|wide}}) paragraphs for framed figures inside the story."""
    def sub(m):
        if m.group(1) not in ALLPH:
            return ""
        return artwork_fig(m.group(1), m.group(2) or "")
    one = r"<p>\{\{img:[a-z0-9-]+(?:\|[a-z]+)?\}\}</p>"
    def row(m):
        figs = re.sub(r"<p>\{\{img:([a-z0-9-]+)(?:\|([a-z]+))?\}\}</p>", lambda k: sub(k).replace(" wide", ""), m.group(0))
        return f'<div class="fig-row">{figs}</div>'
    html = re.sub(rf"{one}(?:\s*{one})+", row, html)
    return re.sub(r"<p>\{\{img:([a-z0-9-]+)(?:\|([a-z]+))?\}\}</p>", sub, html)


def artwork_fig(aid, mode=""):
    ph = ALLPH[aid]
    img = (f'<img src="{photo_src(ph, 1280)}" alt="{esc(ph["caption"])}" loading="lazy" decoding="async" '
           f'onerror="this.closest(\'figure\').classList.add(\'broken\')">')
    return (f'<figure class="artwork zoomable{" wide" if mode == "wide" else ""}{" photo" if ph.get("kind") != "artwork" else ""}" data-full="{photo_src(ph, 2000)}">'
            f'<div class="frame" role="button" tabindex="0" aria-label="Open larger: {esc(ph["caption"])}">{img}</div>'
            f'<figcaption><span>{esc(ph["caption"])}</span><small>{credit(ph)}</small></figcaption></figure>')


def place(e):
    return e["area"].split(",")[0]


def maps_url(e):
    from urllib.parse import quote_plus
    name = re.sub(r"\s*\(.*?\)", "", e["title"]).split(" and ")[0].strip()
    return ("https://www.google.com/maps/search/?api=1&query="
            + quote_plus(f'{name}, {e["address"]}, Roma, Italia'))


EXT_ICON = ('<svg class="ext" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" '
            'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M14 4h6v6M20 4l-8.5 8.5"/>'
            '<path d="M18 14.5V19a1.5 1.5 0 0 1-1.5 1.5h-11A1.5 1.5 0 0 1 4 19V8a1.5 1.5 0 0 1 1.5-1.5H10"/></svg>')


def tags(e):
    cls = "open" if e["access"] == "open" else "closed"
    return f'<span class="tag {cls}">{esc(ACCESS[e["access"]])}</span><span class="tag">{esc(e["visit"])}</span>'


HEART = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 '
         '7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/></svg>')


def want_btn(ref, title, big=False):
    if big:
        return (f'<button type="button" class="want big" data-want="{ref}" aria-pressed="false">'
                f'{HEART}<span class="want-off">Add to my want-to-go list</span>'
                f'<span class="want-on">On your want-to-go list</span></button>')
    return (f'<button type="button" class="want" data-want="{ref}" aria-pressed="false" '
            f'aria-label="Want to go: {esc(title)}" title="Add to my want-to-go list">{HEART}</button>')


def card_visual(e, n):
    phs = PHOTOS.get(e["id"])
    img = (f'<img src="{photo_src(phs[0], 800)}" alt="" loading="lazy" decoding="async" onerror="this.remove()">' if phs else "")
    return img + art.motif(e["styles"][0], n)


def card(e, n):
    search = " ".join([e["title"], e["area"], e["summary"]] + e["styles"] + e["eras"] + e["architects"]
                      + [f["name"] for f in e["families"]]).lower()
    cls = "open" if e["access"] == "open" else "closed"
    return (
        f'<article class="card" data-id="{e["id"]}" data-access="{e["access"]}" data-visit="{esc(e["visit"])}" '
        f'data-eras="{esc("|".join(e["eras"]))}" data-styles="{esc("|".join(e["styles"]))}" '
        f'data-families="{esc("|".join(f["name"] for f in e["families"]))}" data-architects="{esc("|".join(e["architects"]))}" '
        f'data-area="{esc(e["area"])}" data-year="{e["sortYear"]}" data-name="{esc(e["title"])}" data-search="{esc(search)}">'
        f'<a class="card-photo" href="palazzi/{e["id"]}.html" aria-label="{esc(e["title"])}">{card_visual(e, n)}'
        f'<span class="num {cls}">{n}</span><span class="plaque tiny"><span>{esc(place(e))}</span></span></a>'
        f'{want_btn("p:" + e["id"], e["title"])}'
        f'<div class="card-body"><p class="tags">{tags(e)}</p>'
        f'<h3><a href="palazzi/{e["id"]}.html">{esc(e["title"])}</a></h3>'
        f'<p class="sum">{esc(e["summary"])}</p>'
        f'<p class="meta">{esc(e["built"])}</p><p class="meta">{esc(", ".join(e["styles"]))}</p></div></article>'
    )


def build_palazzi_index(entries, mp, ville=()):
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
        chip_group("visit", "How you get in", [(v, v) for v in visits])
        + chip_group("era", "Era", [(v, v) for v in eras])
        + chip_group("style", "Style", [(v, v) for v in styles])
        + chip_group("family", "Family or owner", [(v, v) for v in fams], open_=False)
        + chip_group("architect", "Architect", [(v, v) for v in archs], open_=False)
    )
    cards = "".join(card(e, nums[e["id"]]) for e in entries)
    n = len(entries)

    body = f"""
<section class="section page-head pal-head">
  <div class="section-head">{eyebrow("The palazzi")}<h1>Choose a <em>door.</em></h1>
  <p class="lede">Some of Rome’s palaces welcome visitors and some stay behind their gates. Pick a group, then narrow it by era, style, family or architect.</p></div>
</section>

<section class="section pal-browse" id="browse">
  <div class="toolbar">
    <div class="tabs" role="group" aria-label="Show palazzi">
      <button type="button" class="tab on" data-access="all" aria-pressed="true">All <small>{n}</small></button>
      <button type="button" class="tab" data-access="open" aria-pressed="false">Open <small>{n_open}</small></button>
      <button type="button" class="tab" data-access="not-open" aria-pressed="false">Closed <small>{n_closed}</small></button>
    </div>
    <div class="tool-row">
      <label class="search"><span class="sr">Search</span><input id="q" type="search" placeholder="Search palazzi" autocomplete="off"></label>
      <button type="button" id="filter-btn" class="btn line sm" aria-expanded="false" aria-controls="filters">Filters<span id="fcount" class="fcount" hidden></span></button>
    </div>
  </div>
  <div id="filters" class="filters" hidden>
    <div class="sheet-head"><b>Filters</b><button type="button" class="sheet-x" id="filter-close" aria-label="Close filters">&times;</button></div>
    <div class="sheet-body">
      <label class="field">Sort by<select id="sort"><option value="name">Name</option><option value="year">Year begun, oldest first</option><option value="year-desc">Year begun, newest first</option><option value="access">Open first</option></select></label>
      {filters}
    </div>
    <div class="sheet-foot"><button type="button" id="reset" class="btn line sm">Clear all</button><button type="button" id="filter-done" class="btn solid sm">Show <span id="fshow">{n}</span> palazzi</button></div>
  </div>
  <p id="count" class="count" aria-live="polite">{n} of {n} palazzi</p>
  <div class="card-grid" id="results">{cards}</div>
  <p id="empty" class="empty" hidden>No palazzi match these filters yet. The guide has {n} entries so far and more are on the way.</p>
</section>

<section class="section tint" id="explore">
  <div class="sec-head">
    {eyebrow("The map")}
    <h2>Where they stand</h2>
    <p class="lede">The historic centre on one map, palazzi and villas together. Green is open to visitors, red is closed.</p>
  </div>
  <div class="explore">
    <div class="map-wrap">
      <div class="map-tools" role="group" aria-label="Show on map">
        <button type="button" class="seg on" data-map="all">All</button><button type="button" class="seg" data-map="open">Open</button><button type="button" class="seg" data-map="not-open">Closed</button>
      </div>
      <div class="map-stage">{art.map_svg(entries, mp, ville=ville)}
        <div class="map-zoom" role="group" aria-label="Zoom the map">
          <button type="button" class="zin" aria-label="Zoom in">+</button><button type="button" class="zout" aria-label="Zoom out">&minus;</button><button type="button" class="zfit" aria-label="Fit the whole map">Fit</button>
        </div>
      </div>
      <div class="pin-card" hidden></div>
      <p class="map-hint">Tap a marker to see which palazzo it is. Pinch or use + to zoom in, drag to move, Fit to go back.</p>
      <p class="map-note">{esc(mp["note"])}</p>
    </div>
    <div class="zones">{group("Open to visitors", "open", "open")}{group("Closed to visitors", "not-open", "closed")}</div>
  </div>
</section>

<section class="section" id="timeline">
  <div class="sec-head">
    {eyebrow("The timeline")}
    <h2>Six centuries of building</h2>
    <p class="lede">Each bar covers the dates the sources give. Dots mark events, orange ones are dated differently by different sources, and a hollow dot is the alternative date.</p>
  </div>
  <div class="tl-wrap">{art.timeline_html(entries)}
    <p class="legend"><span><i class="c-established"></i>Agreed date</span><span><i class="c-interpretation"></i>One source</span><span><i class="c-disputed"></i>Disputed</span><span><i class="alt"></i>Alternative date</span></p>
  </div>
</section>

"""
    return page(f"All the palazzi – {TITLE}", body, current="browse",
                description="The great palaces of Rome, open and closed: sort them by era, style, family or architect, on a map and a timeline.")


# ------------------------------------------------------------------ home

# The home page leads with stories, not lists: (id, photo, hook, line).
HOME_PALAZZI = [
    ("colonna", "colonna-p02", "The cannonball on the stairs", "French guns fired it from the Janiculum in 1849. It is still lodged in the marble, a few steps from the most dazzling gallery in Rome."),
    ("spada", "spada-p02", "The corridor that lies", "Borromini’s colonnade looks four times longer than it is."),
    ("cancelleria", "cancelleria-p09", "Paid for in one night", "Rome whispered that a cardinal won the money gambling."),
    ("barberini", "art-barberini-providence", "A ceiling that opens into the sky", "Three bees, one pope and the most triumphant painting in the city."),
    ("doria-pamphilj", "doria-pamphilj-p01", "The family never moved out", "Four gilded galleries, a Velázquez pope, and owners still upstairs."),
    ("quirinale", "quirinale-p01", "Popes, kings, presidents", "Twelve hundred rooms on the highest hill, built to escape the river air."),
    ("civilta", "civilta-p01", "The Square Colosseum", "216 arches for a world’s fair that never happened."),
]
HOME_VILLE = [
    ("castel-santangelo", "castel-santangelo-p01", "The tomb that became a fortress", "Built for an emperor, borrowed by popes in a hurry."),
    ("farnesina", "farnesina-p02", "Raphael on the walls, graffiti too", "A banker’s pleasure house, and the soldiers who camped in it in 1527."),
    ("villa-torlonia", "villa-torlonia-p03", "The house of the owls", "A Swiss hut that turned into a stained-glass fantasy."),
    ("casino-aurora", "casino-aurora-p02", "The villa nobody would buy", "The only ceiling Caravaggio ever painted, and two auctions without a bid."),
]


def home_img(pid, w=800, eager=False):
    ph = ALLPH.get(pid) or PORTRAITS.get(pid)
    if not ph:
        return ""
    return (f'<img src="{photo_src(ph, w)}" alt="{esc(ph["caption"])}" '
            f'{"" if eager else "loading=\"lazy\" "}decoding="async" onerror="this.remove()">')


def build_index(entries, mp, ville=(), hills=(), dynasties=()):
    """Home: a front door to all four chapters. The full palazzo browser lives on palazzi.html."""
    pal = {e["id"]: e for e in entries}
    vil = {v["id"]: v for v in ville}

    def door(href, pid, n, label, text, cls):
        return (f'<a class="door {cls}" href="{href}">{home_img(pid, 900, True)}<span class="door-txt">'
                 f'<strong>{esc(label)}</strong><b>{n}</b><small>{esc(text)}</small></span></a>')

    def tale(folder, by, row, ref, cls):
        i, pid, hook, line = row
        e = by[i]
        return (f'<article class="tale {cls}"><a href="{folder}/{i}.html"><span class="tale-img">{home_img(pid, 1000)}</span>'
                f'<span class="tale-txt"><span class="tale-name">{esc(e["title"])}</span><strong>{esc(hook)}</strong>'
                f'<span class="tale-line">{esc(line)}</span></span></a>{want_btn(ref + ":" + i, e["title"])}</article>')

    def head(eb, h2, lede, href, go):
        return (f'<div class="home-head"><div class="sec-head">{eyebrow(eb)}<h2>{h2}</h2><p class="lede">{esc(lede)}</p></div>'
                f'<a class="btn line sm" href="{href}">{esc(go)}</a></div>')

    pals = "".join(tale("palazzi", pal, r, "p", "lead" if k == 0 else "") for k, r in enumerate(HOME_PALAZZI) if r[0] in pal)
    vils = "".join(tale("ville", vil, r, "v", "arch") for r in HOME_VILLE if r[0] in vil)

    def hill_row(h):
        phs = hill_photos(h)
        img = f'<img src="{photo_src(phs[0], 500)}" alt="" loading="lazy" decoding="async">' if phs else ""
        return (f'<li><a href="colli/{h["id"]}.html"><span class="hr-img">{img}</span><span class="hr-txt">'
                f'<b>{esc(h["title"])}</b><small>{esc(h["tagline"])}</small></span></a></li>')

    def face(d):
        gal = [x for x in d.get("gallery", []) if x in PORTRAITS]
        img = (f'<img src="{photo_src(PORTRAITS[gal[0]], 300)}" alt="{esc(PORTRAITS[gal[0]]["caption"])}" loading="lazy" decoding="async">' if gal else "")
        return f'<li><a href="famiglie/{d["id"]}.html"><span class="face">{img}</span><b>{esc(d["name"])}</b></a></li>'

    def step(href, pid, kind, name, text):
        return (f'<li><a href="{href}"><span class="st-img">{home_img(pid, 700)}</span><span class="st-kind">{esc(kind)}</span>'
                f'<b>{esc(name)}</b><span class="st-line">{esc(text)}</span></a></li>')

    def small(href, icon, title, text):
        return (f'<a class="chap-s" href="{href}"><svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[icon]}</svg>'
                f'<span><b>{esc(title)}</b><small>{esc(text)}</small></span></a>')

    body = f"""
<script>(function(){{var h=location.hash;if(h==='#browse'||h==='#timeline')location.replace('palazzi.html'+h)}})()</script>
<section class="hero home-hero">
  <div class="hero-wall">
    <div class="hero-in">
      <div class="hero-copy">
        <h1 class="plaque xl"><span>Rome</span><span>behind its doors</span></h1>
        <p class="intro">A handful of families built much of the Rome you walk through: palaces, villas, gardens on the hills. Come in and see what went on inside.</p>
      </div>
      <div class="doors">
        {door("palazzi.html", "barberini-ext1", len(entries), "Palazzi", "The great houses, one by one", "d-pal")}
        {door("ville.html", "villa-doria-pamphilj-p01", len(ville), "Villas", "And castles, and poets’ rooms", "d-vil")}
        {door("colli.html", "colle-palatino-p01", len(hills), "Hills", "Where the city began", "d-hil")}
        {door("dynasties.html", "pam-innocent", len(dynasties), "Families", "Popes, nephews, heiresses", "d-fam")}
      </div>
    </div>
  </div>
  <div class="hero-scene">{art.hero_svg()}</div>
</section>

<a class="app-strip" href="app.html"><svg viewBox="0 0 24 24" aria-hidden="true">{ICONS["download"]}</svg><span><b>Take Rome with you</b><small>Put the guide on your phone and read it without internet</small></span><i aria-hidden="true">→</i></a>

<section class="section h-pal" id="palazzi">
  {head("The palazzi", "Every palace <em>has a story</em>", "The heart of this guide. Start with one of these stories, or go straight to the full list and sort it by era, style, family or architect.", "palazzi.html", "See all the palazzi")}
  <div class="tales">{pals}</div>
</section>

<section class="section h-vil" id="villas">
  {head("Villas, houses and castles", "Away from <em>the street</em>", "The same people also wanted air, water and a view. So they built a second Rome, among gardens.", "ville.html", "See all the villas")}
  <div class="tales arches">{vils}</div>
</section>

<section class="section h-hil" id="hills">
  {head("The hills of Rome", "Seven hills, <em>and three more</em>", "This is where Rome began, and where it still keeps its best views. Tap a hill on the map, or pick it from the list.", "colli.html", "See all the hills")}
  <div class="hills-in"><div class="hills-map">{art.colli_map_svg(hills, mp)}</div>
  <ul class="hill-rows">{"".join(hill_row(h) for h in hills)}</ul></div>
</section>

<section class="section h-fam" id="families">
  {head("Family trees", "The people <em>who paid for it</em>", "Bankers, popes, a gardener’s son and a very determined sister-in-law. Pick a face to see the family tree and the houses it left behind.", "dynasties.html", "See all the families")}
  <ul class="faces">{"".join(face(d) for d in dynasties)}</ul>
</section>

<section class="section h-thread" id="thread">
  <div class="sec-head">{eyebrow("How it all connects")}<h2>One family, <em>all over the city</em></h2>
  <p class="lede">Follow the Farnese and you walk through every part of this guide in a day.</p></div>
  <ol class="thread">
    {step("famiglie/farnese.html", "far-paul", "The family", "Farnese", "Alessandro Farnese became a cardinal at 25 and Pope Paul III at 66.")}
    {step("palazzi/farnese.html", "farnese-p03", "The palace", "Palazzo Farnese", "His cardinal’s house grew to fit a pope, with a cornice by Michelangelo.")}
    {step("ville/farnesina.html", "farnesina-p09", "The villa", "Villa Farnesina", "His grandson bought a banker’s villa across the river, and the family name stuck to it.")}
    {step("colli/palatino.html", "colle-palatino-p02", "The hill", "Palatino", "The same grandson planted his gardens on top of an emperor’s palace.")}
  </ol>
</section>

<section class="section tint" id="explore">
  <div class="sec-head">
    {eyebrow("The map")}
    <h2>All of it on one map</h2>
    <p class="lede">Circles are palazzi, diamonds are villas, houses and castles, and the shaded shapes are the hills. Green is open to visitors, red is closed.</p>
  </div>
  <div class="map-wrap home-map">
    <div class="map-tools four" role="group" aria-label="Show on map">
      <button type="button" class="hseg on" data-layer="all" aria-pressed="true">All</button><button type="button" class="hseg" data-layer="palazzi" aria-pressed="false">Palazzi</button><button type="button" class="hseg" data-layer="villas" aria-pressed="false">Villas</button><button type="button" class="hseg" data-layer="hills" aria-pressed="false">Hills</button>
    </div>
    <div class="map-stage">{art.map_svg(entries, mp, ville=ville, hills=hills)}
      <div class="map-zoom" role="group" aria-label="Zoom the map">
        <button type="button" class="zin" aria-label="Zoom in">+</button><button type="button" class="zout" aria-label="Zoom out">&minus;</button><button type="button" class="zfit" aria-label="Fit the whole map">Fit</button>
      </div>
    </div>
    <div class="pin-card" hidden></div>
    <p class="map-hint">Tap a marker to see which place it is. Pinch or use + to zoom in, drag to move, Fit to go back.</p>
  </div>
</section>

<section class="section h-tools">
  <div class="sec-head">{eyebrow("More ways in")}<h2>Look closer</h2></div>
  <div class="chap-row">
    {small("palazzi.html#timeline", "timeline", "Six centuries of building", "Every palazzo on one timeline, from first stone to today")}
    {small("anatomy.html", "anatomy", "Anatomy of a palazzo", "Base, main floor, cornice, courtyard: learn to read a façade")}
    {small("families.html", "links", "Who built what", "Every family, owner and architect, linked to their buildings")}
    {small("list.html", "heart", "My want-to-go list", "Save places as you browse, no sign-up, kept for a month")}
  </div>
</section>
"""
    return page("Rome behind its doors: palaces, villas, hills and families", body, current="home", cls="home")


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
    sp = LT(load_schemas())["schemas"].get(e["id"])
    if sp:
        items = "".join(
            f'<li{"" if k.get("n") else " class=plain"}>{("<b>" + str(k["n"]) + "</b>") if k.get("n") else "<b>·</b>"}'
            f'<span>{esc(k["text"])} <a class="ev" href="#claim-{k["claim"]}">evidence</a></span></li>'
            for k in sp["key"])
        schema_html = (f'<section class="schema"><h2>{esc(sp["title"])}</h2>'
                       f'<div class="schema-grid"><figure class="figure">{art.schema_svg(sp, sp["title"])}'
                       f'<figcaption class="muted">Simplified plan, not to scale.</figcaption></figure><p class="swipe">Swipe the plan sideways to see all of it.</p>'
                       f'<ol class="schema-key">{items}</ol></div></section>')

    body_md = MARKER.sub(repl, e["_body"])
    for c in e["claims"]:
        if c["id"] not in order:
            order.append(c["id"])
    body_html = markdown.markdown(body_md, extensions=["extra"])
    body_html = inline_figs(body_html)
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
    def fam_link(name):
        did = DYN_BY_NAME.get(name)
        return (f'<a href="../famiglie/{did}.html">{esc(name)}</a>' if did else esc(name))
    fams = "".join(f'<li>{fam_link(f["name"])} <span class="muted">({esc(f["role"])})</span></li>'
                   for f in e["families"])
    archs = "".join(f"<li>{esc(a)}</li>" for a in e["architects"]) or '<li class="muted">Not recorded</li>'

    used = inline_ids(e["_body"])
    phs = [ph for ph in PHOTOS.get(e["id"], []) if ph["id"] not in used]
    drawing = f'<div class="art-panel">{art.motif(e["styles"][0], nums[e["id"]], big=True)}</div>'
    if phs:
        hero_art = arch_photo(phs[0], w=1000, lazy=False, zoom=True) + f'<div class="fallback">{drawing}</div>'
    else:
        hero_art = drawing
    photos_html = ""
    if len(phs) > 1:
        photos_html = ('<section class="photos"><h2>In pictures</h2><div class="photo-row">'
                       + "".join(arch_photo(ph, root="../", zoom=True) for ph in phs[1:]) + '</div></section>')

    idx = [x["id"] for x in entries].index(e["id"])
    prev_e = entries[idx - 1] if idx > 0 else None
    next_e = entries[idx + 1] if idx < len(entries) - 1 else None
    pager = ""
    if prev_e:
        pager += f'<a class="pg prev" href="{prev_e["id"]}.html"><small>← Previous</small><span>{esc(prev_e["title"])}</span></a>'
    if next_e:
        pager += f'<a class="pg next" href="{next_e["id"]}.html"><small>Next →</small><span>{esc(next_e["title"])}</span></a>'

    cls = "open" if e["access"] == "open" else "closed"
    body = f"""
<article class="entry">
<section class="entry-hero">
  <div class="entry-copy">
    <p class="crumbs"><a href="../palazzi.html">← All palazzi</a></p>
    <p class="tags">{tags(e)}</p>
    <h1>{esc(e["title"])}</h1>
    <p class="intro">{esc(e["summary"])}</p>
    <a class="addr-link" href="{maps_url(e)}" target="_blank" rel="noopener"
       aria-label="Open {esc(e["title"])}, {esc(e["address"])}, on Google Maps"><span class="plaque small addr"><span>{esc(place(e))}</span></span>{EXT_ICON}</a>
    <p class="addr-line">{esc(e["address"])} · <span class="muted">opens in Google Maps</span></p>
    {want_btn("p:" + e["id"], e["title"], big=True)}
  </div>
  <figure class="entry-art">{hero_art}</figure>
</section>

<section class="glance">{glance}</section>

<nav class="toc" aria-label="On this page">{toc_html}</nav>
<div class="reading">
  <div class="prose">
    {body_html}
  </div>
</div>

{schema_html}
{photos_html}

<section class="where">
  <div class="where-map">
    <h2>Where it is</h2>
    <div class="map-stage">{art.map_svg(entries, mp, root="../", selected=e["id"], mini=True)}
      <div class="map-zoom" role="group" aria-label="Zoom the map">
        <button type="button" class="zin" aria-label="Zoom in">+</button><button type="button" class="zout" aria-label="Zoom out">&minus;</button><button type="button" class="zfit" aria-label="Fit the whole map">Fit</button>
      </div>
    </div>
    <div class="pin-card" hidden></div>
    <p class="map-hint">Tap another marker to see which palazzo it is. Pinch or use + to zoom in, drag to move, Fit to go back.</p>
  </div>
  <div class="where-facts">
    <h2>At a glance</h2>
    <dl>
      <dt>Era</dt><dd>{esc(", ".join(e["eras"]))}</dd>
      <dt>Style</dt><dd>{esc(", ".join(e["styles"]))}</dd>
      <dt>Area</dt><dd>{esc(e["area"])}</dd>
      <dt>Families and owners</dt><dd><ul>{fams}</ul></dd>
      <dt>Architects</dt><dd><ul>{archs}</ul></dd>
    </dl>
  </div>
</section>

<section class="when">
  <h2>Key dates</h2>
  {art.ladder_html(e)}
</section>

<section class="backing">
  <details class="acc" id="evidence"><summary><span>Evidence behind the facts</span><small>{len(ev)} claims</small></summary>
  <ol class="evidence">{"".join(ev)}</ol></details>
  <details class="acc" id="sources"><summary><span>Sources</span><small>{len(e["sources"])} listed</small></summary><ul>{srcs}</ul></details>
</section>
<nav class="pager" aria-label="Other palazzi">{pager}</nav>
</article>
"""
    return page(f'{e["title"]} – {TITLE}', body, root="../", description=e["summary"], current="palazzo")



def add_sheet(label="place"):
    return f"""
  <div id="addsheet" class="filters addsheet" hidden>
    <div class="sheet-head"><b>Add a {label}</b><button type="button" class="sheet-x" id="add-close" aria-label="Close">&times;</button></div>
    <form class="sheet-body" id="addform" autocomplete="off">
      <p class="add-note">Goes on your want-to-go list only, in this browser, for 30 days. Nobody else sees it.</p>
      <label class="field">Name<input name="title" required maxlength="80" placeholder="Villa Sciarra"></label>
      <label class="field">What is it<select name="kind"><option value="palazzo">Palazzo</option><option value="villa">Villa</option><option value="castle">Castle or fort</option><option value="house">Historic house</option></select></label>
      <label class="field">Street or square<input name="address" maxlength="90" placeholder="Via Calandrelli 35"></label>
      <label class="field">Can you get in<select name="access"><option value="open">Open to visitors</option><option value="not-open">Not open</option></select></label>
      <label class="field">Era<input name="era" maxlength="40" placeholder="17th century"></label>
      <label class="field">Style<input name="style" maxlength="40" placeholder="Baroque"></label>
      <label class="field wide">Why it is worth it<textarea name="note" rows="3" maxlength="400" placeholder="What you saw, what to look for."></textarea></label>
      <label class="field wide">Photo link, if you have one<input name="photo" type="url" maxlength="400" placeholder="https://..."></label>
    </form>
    <div class="sheet-foot"><button type="button" id="add-cancel" class="btn line sm">Cancel</button><button type="button" id="add-save" class="btn solid sm">Save it</button></div>
  </div>"""


def build_list(entries, ville, hills=()):
    cat = {}
    for h in hills:
        phs = PHOTOS.get("colle-" + h["id"]) or []
        cat["h:" + h["id"]] = {"t": h["title"], "k": "Hill", "u": f'colli/{h["id"]}.html',
                               "i": photo_src(phs[0], 640) if phs else "", "a": h["italian"],
                               "o": True, "s": h["summary"], "m": hill_maps(h)}
    for e in entries:
        phs = PHOTOS.get(e["id"]) or []
        cat["p:" + e["id"]] = {"t": e["title"], "k": "Palazzo", "u": f'palazzi/{e["id"]}.html',
                               "i": photo_src(phs[0], 640) if phs else "", "a": e["area"],
                               "o": e["access"] == "open", "s": e["summary"], "m": maps_url(e)}
    for v in ville:
        phs = PHOTOS.get(v["id"]) or []
        cat["v:" + v["id"]] = {"t": v["title"], "k": VKIND.get(v["kind"], "Villa"), "u": f'ville/{v["id"]}.html',
                               "i": photo_src(phs[0], 640) if phs else "", "a": v["area"],
                               "o": v["access"] == "open", "s": v["summary"], "m": maps_url(v)}
    data = json.dumps(cat, ensure_ascii=False).replace("</", "<\\/")
    body = f"""
<section class="section list-page">
  <div class="sec-head">{eyebrow("Yours")}<h1>Want to go</h1>
  <p class="lede">Tap the heart on any palazzo, villa, house, castle or hill in the guide and it lands here. You can add
  places the guide doesn’t cover too. Everything stays in this browser for 30 days after you last touch it: no account,
  and nothing is sent anywhere.</p></div>
  <div class="list-tools">
    <button type="button" id="add-btn" class="btn solid sm" aria-expanded="false" aria-controls="addsheet">+ Add your own place</button>
    <a class="btn line sm" href="palazzi.html">Browse palazzi</a><a class="btn line sm" href="ville.html#browse">Browse villas</a>
  </div>
  {add_sheet("place to your list")}
  <p id="list-count" class="count" aria-live="polite"></p>
  <div class="list-grid" id="mylist"></div>
  <div id="list-empty" class="list-empty" hidden>
    <p><b>Nothing here yet.</b> Tap the heart on a palazzo or villa to keep it for your trip.</p>
  </div>
</section>
<script type="application/json" id="catalogue">{data}</script>
"""
    return page(f"My want-to-go list – {TITLE}", body, current="list",
                description="Your own list of Roman palaces and villas to visit, kept in this browser.")


VKIND = {"villa": "Villa", "castle": "Castle", "house": "Historic house"}


def villa_card(v, n):
    phs = PHOTOS.get(v["id"]) or []
    img = (f'<img src="{photo_src(phs[0], 800)}" alt="" loading="lazy" decoding="async" onerror="this.remove()">'
           if phs else "")
    search = " ".join([v["title"], v["area"], v["summary"]] + v["styles"] + v["eras"]
                      + v["architects"] + [f["name"] for f in v["families"]]).lower()
    cls = "open" if v["access"] == "open" else "closed"
    return (
        f'<article class="vcard" data-id="{v["id"]}" data-access="{v["access"]}" data-kind="{v["kind"]}" '
        f'data-eras="{esc("|".join(v["eras"]))}" data-styles="{esc("|".join(v["styles"]))}" '
        f'data-name="{esc(v["title"])}" data-year="{v["sortYear"]}" data-search="{esc(search)}">'
        f'<a class="vcard-photo" href="ville/{v["id"]}.html" aria-label="{esc(v["title"])}">'
        f'{img}{art.motif(v["styles"][0] if v["styles"] else "Baroque", n)}'
        f'<span class="vkind">{esc(VKIND.get(v["kind"], "Villa"))}</span></a>'
        f'{want_btn("v:" + v["id"], v["title"])}'
        f'<div class="vcard-body"><h3><a href="ville/{v["id"]}.html">{esc(v["title"])}</a></h3>'
        f'<p class="vsum">{esc(v["summary"])}</p>'
        f'<p class="vmeta"><span class="dot {cls}"></span>{esc(ACCESS[v["access"]])} · {esc(v["area"])}</p></div></article>'
    )


def build_ville_index(ville, mp, entries):
    n = len(ville)
    n_open = sum(1 for v in ville if v["access"] == "open")
    cards = "".join(villa_card(v, i + 1) for i, v in enumerate(ville))
    keys = "".join(f'<li><a href="ville/{v["id"]}.html">{esc(v["title"])}</a></li>' for v in ville)
    rows = "".join(
        f'<tr><td><a href="ville/{v["id"]}.html">{esc(v["title"])}</a></td>'
        f'<td>{esc(VKIND.get(v["kind"], "Villa"))}</td><td>{esc(v["area"])}</td>'
        f'<td>{esc(ACCESS[v["access"]])}</td></tr>' for v in ville)
    body = f"""
<section class="section vhead">
  <div class="section-head">{eyebrow("Villas, houses and castles")}<h1>Out of the <em>street.</em></h1>
  <p class="lede">A palazzo is a house wedged into a city block. These are the other kind: built for air, water and
  a view, on ground the owner did not have to share. {n} of them here, {n_open} you can walk into.</p></div>
</section>

<section class="section">
  <div class="prose">
    <h2>What a villa was for</h2>
    <p>The Roman villa suburbana was a device for leaving the city without going anywhere. Close enough to ride out
    to after lunch, far enough for the air to change, and laid out so that the garden, not the street, was the thing
    the building faced. The great families kept one of each: a palace for business and a villa for everything else.</p>
    <p>The pattern held for four hundred years, through the banker’s pleasure house of the 1500s, the
    cardinal-nephew’s gallery of the 1600s, the collector’s museum of the 1700s and the banker’s park of the 1800s.
    What changed was who had the money. Castles and writers’ houses sit alongside them here because they answer the
    same question from the other side: what people built in Rome when they wanted to be somewhere else, or when they
    wanted not to be reached at all.</p>
  </div>
</section>

<section class="section" id="browse">
  <div class="sec-head">{eyebrow("The list")}<h2>Where to go</h2></div>
  <div class="vtabs" role="group" aria-label="Show">
    <button type="button" class="vtab on" data-f="all" aria-pressed="true">All <small>{n}</small></button>
    <button type="button" class="vtab" data-f="open" aria-pressed="false">Open <small>{n_open}</small></button>
    <button type="button" class="vtab" data-f="not-open" aria-pressed="false">Closed <small>{n - n_open}</small></button>
  </div>
  <div class="vgrid" id="vresults">{cards}</div>
</section>

<section class="section tint" id="vmap">
  <div class="sec-head">{eyebrow("The map")}<h2>How far out they are</h2>
  <p class="lede">Wider than the palazzi map, because that is the point of a villa. The dotted box is the piece of
  Rome the palazzi map covers; the small dots inside it are the palaces.</p></div>
  <div class="map-stage">{art.ville_map_svg(ville, mp, entries=entries)}
    <div class="map-zoom" role="group" aria-label="Zoom the map">
      <button type="button" class="zin" aria-label="Zoom in">+</button><button type="button" class="zout" aria-label="Zoom out">&minus;</button><button type="button" class="zfit" aria-label="Fit the whole map">Fit</button>
    </div>
  </div>
  <div class="pin-card" hidden></div>
  <ol class="vmap-key">{keys}</ol>
</section>

<section class="section tint">
  <div class="sec-head">{eyebrow("At a glance")}<h2>The whole list</h2></div>
  <div class="vtable-wrap"><table class="vtable">
    <thead><tr><th>Name</th><th>Kind</th><th>Where</th><th>Access</th></tr></thead>
    <tbody>{rows}</tbody>
  </table></div>
</section>
"""
    return page(f"Villas, houses and castles – {TITLE}", body, current="ville", cls="ville",
                description="The villas, historic houses and castles of Rome, open and closed, with their stories.")


def render_villa(v, ville, sources, mp):
    claims = {c["id"]: c for c in v["claims"]}
    order = []

    def repl(m):
        cid = m.group(1)
        if cid not in order:
            order.append(cid)
        k = order.index(cid) + 1
        return f'<sup class="cite"><a href="#claim-{cid}" title="Evidence {k}">{k}</a></sup>'

    html = inline_figs(markdown.markdown(re.sub(r"\{\{c:([a-z0-9-]+)\}\}", repl, v["_body"])))
    for cid in (c["id"] for c in v["claims"]):
        if cid not in order:
            order.append(cid)
    ev = []
    for cid in order:
        c = claims[cid]
        cites = "".join(
            f'<li><a href="../sources.html#{esc(ci["source"])}">{esc(sources[ci["source"]]["publisher"])}: '
            f'{esc(sources[ci["source"]]["title"])}</a> <span class="locator">({esc(ci["locator"])})</span></li>'
            for ci in c["citations"])
        ev.append(f'<li id="claim-{cid}"><span class="badge cert-{c["certainty"]}">{esc(CERTAINTY[c["certainty"]])}</span> '
                  f'{esc(c["text"])}<details class="mini"><summary>{len(c["citations"])} source'
                  f'{"s" if len(c["citations"]) != 1 else ""}</summary><ul class="cites">{cites}</ul></details></li>')
    srcs = "".join(f'<li><a href="../sources.html#{esc(x)}">{esc(sources[x]["publisher"])}: '
                   f'{esc(sources[x]["title"])}</a></li>' for x in v["sources"])

    phs = [ph for ph in PHOTOS.get(v["id"]) or [] if ph["id"] not in inline_ids(v["_body"])]
    hero = (arch_photo(phs[0], root="../", w=1600, lazy=False, cap=True, zoom=True) if phs
            else f'<div class="vhero-art">{art.motif(v["styles"][0] if v["styles"] else "Baroque", 3, big=True)}</div>')
    gallery = ""
    if len(phs) > 1:
        gallery = ('<section class="vgallery"><h2>The place</h2><div class="vgal-grid">'
                   + "".join(arch_photo(ph, root="../", w=1100, zoom=True) for ph in phs[1:]) + "</div></section>")
    glance = "".join(f'<div class="gtile"><dt>{esc(g["label"])}</dt><dd>{esc(g["value"])}</dd></div>'
                     for g in v.get("glance", []))
    fams = "".join(f'<li>{esc(f["name"])} <span class="muted">({esc(f["role"])})</span></li>' for f in v["families"])
    archs = "".join(f"<li>{esc(a)}</li>" for a in v["architects"]) or "<li class=\"muted\">Not recorded here</li>"
    i = [x["id"] for x in ville].index(v["id"])
    prev_, next_ = ville[i - 1], ville[(i + 1) % len(ville)]
    pager = (f'<a class="pg prev" href="{prev_["id"]}.html"><small>Previous</small>{esc(prev_["title"])}</a>'
             f'<a class="pg next" href="{next_["id"]}.html"><small>Next</small>{esc(next_["title"])}</a>')
    body = f"""
<article class="ventry">
<header class="vhero">
  <div class="vhero-img">{hero}</div>
  <div class="vhero-copy">
    <nav class="crumbs"><a href="../index.html">Home</a> <span>/</span> <a href="../ville.html">Villas</a></nav>
    <p class="vribbon">{esc(VKIND.get(v["kind"], "Villa"))} · {esc(ACCESS[v["access"]])}</p>
    <h1>{esc(v["title"])}</h1>
    <p class="lede">{esc(v["summary"])}</p>
    <a class="addr-link" href="{maps_url(v)}" target="_blank" rel="noopener"
       aria-label="Open {esc(v["title"])} on Google Maps"><span class="vaddr">{esc(v["address"])}</span>{EXT_ICON}</a>
    {want_btn("v:" + v["id"], v["title"], big=True)}
  </div>
</header>

<section class="vglance"><dl>{glance}</dl></section>

<div class="vwrap">
<div class="prose">{html}</div>

{gallery}

<section class="vfacts">
  <h2>The file</h2>
  <dl>
    <dt>Built</dt><dd>{esc(v["built"])}</dd>
    <dt>Era</dt><dd>{esc(", ".join(v["eras"]))}</dd>
    <dt>Style</dt><dd>{esc(", ".join(v["styles"]))}</dd>
    <dt>Where</dt><dd>{esc(v["area"])}</dd>
    <dt>Visiting</dt><dd>{esc(v["visit"])}</dd>
    <dt>Families and owners</dt><dd><ul>{fams}</ul></dd>
    <dt>Architects</dt><dd><ul>{archs}</ul></dd>
  </dl>
</section>

<section class="vwhere">
  <h2>Where it is</h2>
  <div class="map-stage">{art.ville_map_svg(ville, mp, root="../", selected=v["id"])}
    <div class="map-zoom" role="group" aria-label="Zoom the map">
      <button type="button" class="zin" aria-label="Zoom in">+</button><button type="button" class="zout" aria-label="Zoom out">&minus;</button><button type="button" class="zfit" aria-label="Fit the whole map">Fit</button>
    </div>
  </div>
  <div class="pin-card" hidden></div>
  <p class="map-hint">Tap another marker to see which place it is. Pinch or use + to zoom, drag to move.</p>
</section>

<section class="when">
  <h2>Key dates</h2>
  {art.ladder_html(v)}
</section>

<section class="backing">
  <details class="acc" id="evidence"><summary><span>Evidence behind the facts</span><small>{len(ev)} claims</small></summary>
  <ol class="evidence">{"".join(ev)}</ol></details>
  <details class="acc" id="sources"><summary><span>Sources</span><small>{len(v["sources"])} listed</small></summary><ul>{srcs}</ul></details>
</section>
</div>
<nav class="pager" aria-label="Other places">{pager}</nav>
</article>
"""
    return page(f'{v["title"]} – {TITLE}', body, root="../", description=v["summary"], cls="ville", current="ville")



# ------------------------------------------------------------------ the hills

ROMAN = "I II III IV V VI VII".split()


def hill_maps(h):
    from urllib.parse import quote_plus
    q = {"gianicolo": "Gianicolo", "pincio": "Terrazza del Pincio", "vaticano": "Città del Vaticano"}.get(
        h["id"], f'Colle {h["italian"]}' if h["id"] != "campidoglio" else "Campidoglio")
    return "https://www.google.com/maps/search/?api=1&query=" + quote_plus(f"{q}, Roma, Italia")


def bld_maps(b):
    from urllib.parse import quote_plus
    return "https://www.google.com/maps/search/?api=1&query=" + quote_plus(b.get("maps") or f'{b["name"]}, Roma')


def hill_photos(h):
    return PHOTOS.get("colle-" + h["id"]) or []


def hill_card(h):
    phs = hill_photos(h)
    img = (f'<img src="{photo_src(phs[0], 800)}" alt="" loading="lazy">' if phs else "")
    first = min(h["events"], key=lambda e: e["year"])
    num = ROMAN[h["order"] - 1] if h["group"] == "seven" else ""
    return (f'<article class="hcard {h["group"]}" data-id="{h["id"]}"><a class="hc-link" href="colli/{h["id"]}.html">'
            f'<span class="hc-img">{img}</span>'
            f'<span class="hc-body">{f"<b class=hc-num>{num}</b>" if num else ""}'
            f'<span class="hc-it">{esc(h["italian"])}</span><span class="hc-en">{esc(h["title"])}</span>'
            f'<span class="hc-tag">{esc(h["tagline"])}</span>'
            f'<span class="hc-first">Earliest date here: {esc(art.fmt_year(first["year"], first.get("circa")))}</span>'
            f'</span></a>{want_btn("h:" + h["id"], h["title"])}</article>')


def build_colli_index(hills, mp):
    seven = [h for h in hills if h["group"] == "seven"]
    beyond = [h for h in hills if h["group"] == "beyond"]
    n_ev = sum(len(h["events"]) for h in hills)
    body = f"""
<section class="chero">
  <div class="chero-copy">
    {eyebrow("The hills of Rome")}
    <h1>Seven hills, <em>and three more.</em></h1>
    <p class="lede">Every story in this guide happened on one of them. Here is each hill on its own: what was built on
    it, what was lost, who lived there, and when it all began, with {n_ev} dated moments on the timelines.</p>
    <p class="chero-jump"><a class="btn solid sm" href="#hills">The hills</a> <a class="btn line sm" href="#band">One timeline for all</a></p>
  </div>
  <div class="chero-map">{art.colli_map_svg(hills, mp)}</div>
</section>

<section class="section" id="hills">
  <div class="sec-head">{eyebrow("I to VII")}<h2>The seven</h2>
  <p class="lede">The Palatine, Capitoline, Aventine, Caelian, Esquiline, Viminal and Quirinal: the hills Rome counted as its own.</p></div>
  <div class="hgrid">{"".join(hill_card(h) for h in seven)}</div>
</section>

<section class="section beyond-sec">
  <div class="sec-head">{eyebrow("Beyond the seven")}<h2>Across the river and to the north</h2>
  <p class="lede">Never part of the count, but as much a part of the city: the Janiculum and the Vatican across the
  Tiber, and the Pincian, the old Hill of Gardens, to the north.</p></div>
  <div class="hgrid">{"".join(hill_card(h) for h in beyond)}</div>
</section>

<section class="section tint" id="band">
  <div class="sec-head">{eyebrow("Timeline")}<h2>Three thousand years, hill by hill</h2>
  <p class="lede">Each line starts at the earliest date on record for that hill. The scale squeezes the deep past
  so the busy centuries have room.</p></div>
  {art.colli_band_html(hills)}
</section>
"""
    return page(f"The hills of Rome – {TITLE}", body, current="colli", cls="colli",
                description="The seven hills of Rome and three more: history, timelines, buildings past and present, and photographs.")


def render_hill(h, hills, sources, mp, entries_by_href):
    claims = {c["id"]: c for c in h["claims"]}
    order = []

    def repl(m):
        cid = m.group(1)
        if cid not in order:
            order.append(cid)
        k = order.index(cid) + 1
        return f'<sup class="cite"><a href="#claim-{cid}" title="Evidence {k}">{k}</a></sup>'

    html = inline_figs(markdown.markdown(re.sub(r"\{\{c:([a-z0-9-]+)\}\}", repl, h["_body"])))
    for cid in claims:
        if cid not in order:
            order.append(cid)
    ev = []
    for cid in order:
        c = claims[cid]
        cites = "".join(
            f'<li><a href="../sources.html#{esc(ci["source"])}">{esc(sources[ci["source"]]["publisher"])}: '
            f'{esc(sources[ci["source"]]["title"])}</a> <span class="locator">({esc(ci["locator"])})</span></li>'
            for ci in c["citations"])
        ev.append(f'<li id="claim-{cid}"><span class="badge cert-{c["certainty"]}">{esc(CERTAINTY[c["certainty"]])}</span> '
                  f'{esc(c["text"])}<details class="mini"><summary>{len(c["citations"])} source'
                  f'{"s" if len(c["citations"]) != 1 else ""}</summary><ul class="cites">{cites}</ul></details></li>')
    srcs = "".join(f'<li><a href="../sources.html#{esc(x)}">{esc(sources[x]["publisher"])}: '
                   f'{esc(sources[x]["title"])}</a></li>' for x in h["sources"])
    phs = [ph for ph in hill_photos(h) if ph["id"] not in inline_ids(h["_body"])]
    hero = arch_photo(phs[0], root="../", w=1800, lazy=False, cap=True, zoom=True) if phs else ""
    gallery = ""
    if len(phs) > 1:
        gallery = ('<section class="hgallery" id="photos"><div class="sec-head">' + eyebrow("Photographs")
                   + '<h2>On the hill</h2></div><div class="hgal-grid">'
                   + "".join(arch_photo(ph, root="../", w=1100, zoom=True) for ph in phs[1:]) + "</div></section>")
    glance = "".join(f'<div class="gtile"><dt>{esc(g["label"])}</dt><dd>{esc(g["value"])}</dd></div>' for g in h["glance"])
    blds = "".join(
        f'<li class="bl st-{b["status"]}"><span class="bl-st">{esc(HILL_STATUS[b["status"]])}</span>'
        f'<strong>{esc(b["name"])}</strong><span class="bl-yr">{esc(b["years"])}</span>'
        f'<span class="bl-links"><a class="bl-map" href="{bld_maps(b)}" target="_blank" rel="noopener">Google Maps{EXT_ICON}</a>'
        f'<a class="bl-ev" href="#claim-{b["claim"]}">source</a></span></li>' for b in h["buildings"])
    rel = ""
    if h["related"]:
        rel = ('<section class="hrel"><h2>In this guide</h2><ul>' + "".join(
            f'<li><a href="../{r["href"]}">{esc(r["label"])}</a></li>' for r in h["related"]
            if r["href"] in entries_by_href) + "</ul></section>")
    i = [x["id"] for x in hills].index(h["id"])
    prev_, next_ = hills[i - 1], hills[(i + 1) % len(hills)]
    pager = (f'<a class="pg prev" href="{prev_["id"]}.html"><small>Previous hill</small>{esc(prev_["title"])}</a>'
             f'<a class="pg next" href="{next_["id"]}.html"><small>Next hill</small>{esc(next_["title"])}</a>')
    num = ROMAN[h["order"] - 1] if h["group"] == "seven" else "Beyond the seven"
    body = f"""
<article class="hentry">
<header class="hhero">
  <div class="hhero-img">{hero}</div>
  <div class="hhero-copy">
    <nav class="crumbs"><a href="../index.html">Home</a> <span>/</span> <a href="../colli.html">Hills</a></nav>
    <p class="hnum">{esc(num)}</p>
    <h1><span class="h-it">{esc(h["italian"])}</span><span class="h-en">{esc(h["title"])}</span></h1>
    <p class="h-lat">{esc(h["latin"])}</p>
    <p class="lede">{esc(h["summary"])}</p>
    <p class="h-acts"><a class="addr-link" href="{hill_maps(h)}" target="_blank" rel="noopener" aria-label="Open {esc(h["title"])} on Google Maps"><span class="vaddr">On the map</span>{EXT_ICON}</a>
    {want_btn("h:" + h["id"], h["title"], big=True)}</p>
  </div>
</header>

<section class="vglance hglance"><dl>{glance}</dl></section>

<div class="hwrap">
<div class="hcols">
  <div class="prose">{html}</div>
  <aside class="hside">
    <section class="htime"><h2>Timeline</h2>{art.colli_timeline_html(h)}</section>
  </aside>
</div>

<section class="hbuild"><div class="sec-head">{eyebrow("Then and now")}<h2>What stands, what stood</h2></div>
  <ul class="bl-list">{blds}</ul></section>

{gallery}

<section class="hwhere"><h2>Where it is</h2>{art.colli_map_svg(hills, mp, root="../", selected=h["id"])}</section>

{rel}

<section class="backing">
  <details class="acc" id="evidence"><summary><span>Evidence behind the facts</span><small>{len(ev)} claims</small></summary>
  <ol class="evidence">{"".join(ev)}</ol></details>
  <details class="acc" id="sources"><summary><span>Sources</span><small>{len(h["sources"])} listed</small></summary><ul>{srcs}</ul></details>
</section>
</div>
<nav class="pager" aria-label="Other hills">{pager}</nav>
</article>
"""
    return page(f'{h["title"]} – {TITLE}', body, root="../", description=h["summary"], cls="colli", current="colli")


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
    <p class="lede">Each line links a family, owner or architect to a palazzo. Tap any name to light up everything connected to it and list it underneath.</p>
  </div>
  <figure class="figure reveal rel-figure">{art.relations_svg(entries)}</figure>
  <p class="swipe">Drag the diagram sideways to reach the families and the architects.</p>
  <div class="pin-card rel-pin" hidden></div>
</section>
<section class="section band">
  <div class="section-head reveal">{eyebrow("As lists")}<h2>Families and owners</h2></div>
  <div class="list-grid">{block(fams, True)}</div>
  <div class="section-head reveal spaced">{eyebrow("As lists")}<h2>Architects</h2></div>
  <div class="list-grid">{block(archs, False)}</div>
</section>
"""
    return page(f"Who built what – {TITLE}", body, current="families")



def dyn_card(d, by_id):
    pals = " · ".join(esc(by_id[x]["title"]) for x in d["palazzi"] if x in by_id)
    arms = (f'<img class="arms" src="{photo_src(ARMS[d["id"]], 300)}" alt="Arms of the {esc(d["name"])}" loading="lazy">'
            if d["id"] in ARMS else '')
    face = ""
    gal = [x for x in d.get("gallery", []) if x in PORTRAITS]
    if gal:
        g = PORTRAITS[gal[0]]
        who = re.split(r"[;,]", g["caption"])[0]
        face = (f'<span class="dc-face"><img src="{photo_src(g, 260)}" alt="{esc(g["caption"])}" '
                f'loading="lazy" decoding="async"></span>')
        who_html = f'<p class="dc-who">{esc(who)}</p>'
    else:
        who_html = ""
    return (f'<a class="dyn-card" href="famiglie/{d["id"]}.html">{arms}{face}'
            f'<h3>{esc(d["name"])}</h3><p class="dyn-from">{esc(d["origin"])}</p>{who_html}'
            f'<p class="sum">{esc(d["lede"])}</p><p class="meta">{pals}</p></a>')


def build_dynasty_index(dyns, entries):
    by_id = {e["id"]: e for e in entries}
    ancient = [d for d in dyns if d.get("ancientClaim")]
    cards = "".join(dyn_card(d, by_id) for d in dyns)
    origins = "".join(f'<div><dt>{esc(d["name"])}</dt><dd>{esc(d["origin"])}</dd></div>' for d in dyns)
    body = f"""
<section class="section page-head">
  <div class="section-head">{eyebrow("Family trees")}<h1>Who they <em>were.</em></h1>
  <p class="lede">{len(dyns)} families built, bought or inherited the palaces in this guide. Each tree holds only the
  people who touch a building: the pope, the brother, the nephew who did the spending.</p></div>
</section>

<section class="section">
  <div class="prose">
    <h2>Most of them were not Roman</h2>
    <p>The great houses of papal Rome mostly arrived from somewhere else, and usually within living memory of the
    election that made them. Siena sent the Borghese and the Chigi, Florence the Medici, the Aldobrandini and the
    Corsini, Tuscany the Barberini and the Farnese, Savona and Genoa the Riario and the Doria, Bologna the Ludovisi,
    Venice the Barbo, Gubbio the Pamphilj, Austria the Altemps, and the Marche sent a gardener’s son who became
    Sixtus V.</p>
    <p>Three of them claim a line back to ancient Rome: {esc(", ".join(d["name"] for d in ancient))}. All three
    claims are traditions rather than documented descent, and each of those trees starts with the claim drawn as a
    dotted box, kept apart from the part that can be traced. The Chigi make a smaller claim of the same kind, to a
    line of medieval Tuscan counts.</p>
    <h3>Where each family came from</h3>
    <dl class="origins">{origins}</dl>
  </div>
</section>

<section class="section">
  <div class="section-head">{eyebrow("The families")}<h2>Nineteen houses</h2></div>
  <div class="dyn-grid">{cards}</div>
</section>
"""
    return page(f"Family trees – {TITLE}", body, current="dynasties",
                description=f"Family trees of the {len(dyns)} houses that built the palaces of Rome.")


def render_dynasty(d, dyns, entries, sources):
    by_id = {e["id"]: e for e in entries}
    claims = {c["id"]: c for c in d["claims"]}
    used = []

    def repl(m):
        cid = m.group(1)
        if cid not in used:
            used.append(cid)
        return f'<a class="ev" href="#claim-{cid}">{used.index(cid) + 1}</a>'

    body_html = "".join(f"<p>{para}</p>" for para in
                        re.sub(r"\{\{c:([a-z0-9-]+)\}\}", repl, d["body"]).split("\n\n") if para.strip())
    facts_html = ""
    if d.get("facts"):
        items = "".join(f'<li>{re.sub(r"\{\{c:([a-z0-9-]+)\}\}", repl, f)}</li>' for f in d["facts"])
        facts_html = f'<section class="facts"><h2>Worth knowing</h2><ul>{items}</ul></section>'

    for c in d["claims"]:
        if c["id"] not in used:
            used.append(c["id"])
    ev = []
    for cid in used:
        c = claims[cid]
        cites = "".join(
            f'<li><a href="../sources.html#{esc(ci["source"])}">{esc(sources[ci["source"]]["publisher"])}: '
            f'{esc(sources[ci["source"]]["title"])}</a> <span class="locator">({esc(ci["locator"])})</span></li>'
            for ci in c["citations"])
        ev.append(f'<li id="claim-{cid}"><span class="badge cert-{c["certainty"]}">'
                  f'{esc(CERTAINTY[c["certainty"]])}</span> {esc(c["text"])}'
                  f'<details class="mini"><summary>{len(c["citations"])} source'
                  f'{"s" if len(c["citations"]) != 1 else ""}</summary><ul class="cites">{cites}</ul></details></li>')

    pals = "".join(f'<a class="tag" href="../palazzi/{x}.html">{esc(by_id[x]["title"])}</a>'
                   for x in d["palazzi"] if x in by_id)
    srcs = "".join(f'<li><a href="../sources.html#{esc(x)}">{esc(sources[x]["publisher"])}: '
                   f'{esc(sources[x]["title"])}</a></li>' for x in d["sources"])
    cl = (f'<p class="dyn-claim"><b>Claimed ancestor:</b> {esc(d["claimed"]["label"])} — '
          f'{esc(d["claimed"]["sub"])}</p>') if d.get("claimed") else ""
    arms = (f'<figure class="arms-fig">{arch_photo(ARMS[d["id"]], root="../", w=420, cap=True, zoom=True)}</figure>'
            if d["id"] in ARMS else "")
    gal = [PORTRAITS[x] for x in d.get("gallery", []) if x in PORTRAITS]
    gallery = ""
    if gal:
        gallery = ('<section class="pgal"><h2>Faces</h2><div class="pgal-row">'
                   + "".join(f'<figure class="pic-figure">{arch_photo(g, root="../", w=700, zoom=True)}</figure>'
                             for g in gal) + '</div></section>')

    i = [x["id"] for x in dyns].index(d["id"])
    prev_, next_ = dyns[i - 1], dyns[(i + 1) % len(dyns)]
    pager = (f'<a class="pg prev" href="{prev_["id"]}.html"><small>Previous</small>{esc(prev_["name"])}</a>'
             f'<a class="pg next" href="{next_["id"]}.html"><small>Next</small>{esc(next_["name"])}</a>')

    body = f"""
<article class="entry">
<div class="fam-wrap">
<header class="entry-head">
  <nav class="crumbs"><a href="../index.html">Home</a> <span>/</span> <a href="../dynasties.html">Family trees</a></nav>
  <h1>{esc(d["name"])}</h1>
  <p class="lede">{esc(d["lede"])}</p>
  <p class="dyn-from">{esc(d["origin"])}</p>
  <p class="tags">{pals}</p>
  {cl}
  {arms}
</header>

<section class="tree-sec">
  <h2>The tree</h2>
  <figure class="tree-wrap">{art.tree_svg(d)}</figure>
  <ul class="legend-list">
    <li><span class="lg lg-direct"></span> Solid: parent to child.</li>
    <li><span class="lg lg-later"></span> Dashed: generations skipped, descent rather than a parent.</li>
    <li><span class="lg lg-nephew"></span> Dotted: a nephew, a niece or an adoption.</li>
    <li><span class="lg lg-mar"></span> Double: a marriage.</li>
    <li><span class="lg lg-pal"></span> A dot marks someone tied to a palazzo here.</li>
  </ul>
</section>

{gallery}

<div class="reading"><div class="prose">{body_html}</div></div>

{facts_html}

<section class="backing">
  <details class="acc"><summary><span>Evidence behind the facts</span><small>{len(ev)} claims</small></summary>
  <ol class="evidence">{"".join(ev)}</ol></details>
  <details class="acc"><summary><span>Sources</span><small>{len(d["sources"])} listed</small></summary><ul>{srcs}</ul></details>
</section>
</div>
<nav class="pager" aria-label="Other families">{pager}</nav>
</article>
"""
    return page(f'{d["name"]} – {TITLE}', body, root="../", description=d["lede"], current="dynasties")


def build_anatomy(sources):
    an = LT(load_anatomy())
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
    {eyebrow("Five steps")}
    <h1>How a palazzo is <em>put together.</em></h1>
    <p class="lede">Step through the drawing: base, main floor, cornice, courtyard, loggia. Each step adds one layer and says what to look for.</p>
    <p class="note-small">{esc(an["note"])}</p>
  </div>
  <div class="anat reveal">
    <figure class="figure anat-fig">{art.anatomy_svg()}</figure>
    <div class="anat-side">
      <div class="steps">{btns}</div>
      <div class="step-texts">{"".join(texts)}</div>
      <div class="step-nav"><button type="button" id="prev" class="ghost">← Back</button><button type="button" id="next" class="primary small">Next step <span>→</span></button></div>
    </div>
  </div>
</section>
"""
    return page(f"Anatomy of a palazzo – {TITLE}", body, current="anatomy")


KIND_LABEL = {"art-guide": "Art guides", "guide": "Guides", "heritage-ngo": "Heritage organisations", "institution": "Institutions",
              "journal-abstract": "Journal abstracts", "magazine": "Magazines", "ministry": "Ministries", "museum": "Museums",
              "reference": "Reference works", "regional-government": "Regional government", "review-site": "Review sites",
              "secondary-guide": "Guidebooks", "study-guide": "Study guides", "ticket-reseller": "Ticket sellers",
              "tour-operator": "Tour operators", "tourism-authority": "Tourism authorities", "travel-database": "Travel databases",
              "travel-guide": "Travel guides"}


def build_sources(entries, sources, meta, ville=(), hills=()):
    used = {}
    for e in entries:
        for s in e["sources"]:
            used.setdefault(s, []).append(e)
    for e in ville:
        for s in e["sources"]:
            used.setdefault(s, []).append(dict(e, _dir="ville"))
    for e in hills:
        for s in e["sources"]:
            used.setdefault(s, []).append(dict(e, _dir="colli"))
    anatomy_ids = {c["source"] for st in load_anatomy()["steps"] for c in st["citations"]}
    groups = {}
    for sid in sorted(sources, key=lambda k: (sources[k]["publisher"].lower(), sources[k]["title"].lower())):
        s_ = sources[sid]
        cited = [f'<a href="{e.get("_dir", "palazzi")}/{e["id"]}.html">{esc(short(e["title"]) if e.get("_dir") != "colli" else e["title"])}</a>' for e in used.get(sid, [])]
        if sid in anatomy_ids:
            cited.append('<a href="anatomy.html">Anatomy</a>')
        groups.setdefault(s_["kind"], []).append(
            f'<li id="{esc(sid)}"><a href="{esc(s_["url"])}" rel="noopener">{esc(s_["title"])}</a> '
            f'<span class="muted">{esc(s_["publisher"])} · accessed {esc(s_["accessed"])} · cited by {", ".join(cited) or "–"}</span></li>')
    accs = "".join(
        f'<details class="acc"><summary><span>{esc(KIND_LABEL.get(k, k.replace('-', ' ').capitalize()))}</span><small>{len(v)}</small></summary><ul class="src-list">{"".join(v)}</ul></details>'
        for k, v in sorted(groups.items()))
    body = f"""
<section class="section page-head">
  <div class="section-head">{eyebrow("Sources")}<h1>Where the facts <em>come from.</em></h1><p class="lede">{esc(meta["note"])}</p></div>
  <div class="reveal">{accs}</div>
</section>
"""
    return page(f"Sources – {TITLE}", body, current="sources")


def build_method():
    vis = "".join(f'<li>{esc(v)}</li>' for v in VISIT)
    body = f"""
<section class="section page-head">
  <div class="sec-head">{eyebrow("How it works")}<h1>How this guide <em>works</em></h1>
  <p class="lede">Every fact in a story comes from a named source, and every claim says how sure it is.</p></div>
  <div class="method-grid">
    <figure class="figure">{art.ladder_svg()}</figure>
    <div class="prose-block">
      <h2>Two groups</h2>
      <p>Each palazzo is either <strong>open to visitors</strong> or <strong>closed</strong>. A visit type then says how you get in. A palazzo with guided tours or limited days counts as open, because a visitor can enter without a special invitation.</p>
      <ul class="plain">{vis}</ul>
      <h2>Reading the evidence</h2>
      <p>The small numbers in a story open the claim behind them, with its sources. When sources disagree the entry shows both dates and cites each.</p>
      <h2>Maps and plans</h2>
      <p>The map is a schematic of the historic centre, and the plans are simplified diagrams that show only what the sources describe.</p>
    </div>
  </div>
</section>
"""
    return page(f"How it works – {TITLE}", body, current="method")


def build_site(lang="en"):
    """Render the whole site. English goes to public/, Ukrainian to public/uk/."""
    global DIST
    import i18n
    uk = lang == "uk"
    T = i18n.deep if uk else (lambda x: x)
    global LT, ACCESS, CERTAINTY, HILL_STATUS, STATUS, VISIT
    LT = T
    if uk:
        ACCESS, CERTAINTY, HILL_STATUS, STATUS = (T(dict(x)) for x in (ACCESS, CERTAINTY, HILL_STATUS, STATUS))
        VISIT = T(VISIT) if isinstance(VISIT, (dict, list)) else VISIT
        for nm in ("KIND_WORD", "HILL_ERAS"):
            if hasattr(art, nm):
                setattr(art, nm, T(getattr(art, nm)))
    entries, errors, warnings = validate()
    if not uk:
        for w in warnings:
            print("warning:", w)
        if errors:
            for e in errors:
                print("ERROR:", e)
            sys.exit(1)
    if uk:
        entries = [i18n.entry(e, "palazzi") for e in entries]
    sources, meta = load_sources()
    mp = T(load_map())
    dynasties = T(load_dynasties())
    for reg in (ALLPH, ARTWORKS, PHOTOS, PORTRAITS, ARMS, DYN_BY_NAME):
        reg.clear()
    for ph in load_photos()["photos"]:
        ph = T(ph)
        ALLPH[ph["id"]] = ph
        if ph.get("kind") == "artwork":
            ARTWORKS[ph["id"]] = ph
        else:
            PHOTOS.setdefault(ph["palazzo"], []).append(ph)
    for d in load_dynasties():
        for nm in [d["name"]] + d["name"].replace(" and ", "|").split("|"):
            DYN_BY_NAME.setdefault(nm.strip(), d["id"])
    for d in dynasties:
        for nm in [d["name"]] + d["name"].replace(" and ", "|").split("|"):
            DYN_BY_NAME.setdefault(nm.strip(), d["id"])
    DYN_BY_NAME.update({"Pamphilj": "pamphilj", "Doria": "pamphilj", "Capodiferro": "spada",
                        "Imperiali": "bonelli", "Valentini": "bonelli", "Peretti": "peretti",
                        "Medici": "medici", "Riario": "riario"})
    pics = T(load_pictures())
    PORTRAITS.update({x["id"]: x for x in pics.get("portraits", [])})
    ARMS.update({x["family"]: x for x in pics.get("arms", [])})
    entries.sort(key=lambda e: e["title"].lower())

    base = ROOT / "public"
    DIST = base / "uk" if uk else base
    if not uk and base.exists():
        shutil.rmtree(base)
    (DIST / "palazzi").mkdir(parents=True)
    (DIST / "assets").mkdir()
    for f in sorted(SITE.iterdir()):
        shutil.copy(f, DIST / "assets" / f.name)
    if not uk:
        (DIST / ".nojekyll").write_text("", encoding="utf-8")
    (DIST / "assets" / "favicon.svg").write_text(art.FAVICON, encoding="utf-8")

    ville = sorted(load_entries(VILLE), key=lambda x: x["title"].lower()) if VILLE.exists() else []
    if uk:
        ville = [i18n.entry(v, "ville") for v in ville]
    (DIST / "families.html").write_text(build_families(entries), encoding="utf-8")
    (DIST / "dynasties.html").write_text(build_dynasty_index(dynasties, entries), encoding="utf-8")
    (DIST / "famiglie").mkdir(parents=True, exist_ok=True)
    for d in dynasties:
        (DIST / "famiglie" / f'{d["id"]}.html').write_text(
            render_dynasty(d, dynasties, entries, sources), encoding="utf-8")
    if ville:
        (DIST / "ville.html").write_text(build_ville_index(ville, mp, entries), encoding="utf-8")
        (DIST / "ville").mkdir(parents=True, exist_ok=True)
        for v in ville:
            (DIST / "ville" / f'{v["id"]}.html').write_text(render_villa(v, ville, sources, mp), encoding="utf-8")
    hills = sorted(load_entries(COLLI), key=lambda h: h["order"]) if COLLI.exists() else []
    if uk:
        hills = [i18n.entry(h, "colli") for h in hills]
    if hills:
        hrefs = {f'palazzi/{e["id"]}.html' for e in entries} | {f'ville/{v["id"]}.html' for v in ville}
        (DIST / "colli.html").write_text(build_colli_index(hills, mp), encoding="utf-8")
        (DIST / "colli").mkdir(parents=True, exist_ok=True)
        for h in hills:
            (DIST / "colli" / f'{h["id"]}.html').write_text(render_hill(h, hills, sources, mp, hrefs), encoding="utf-8")
    (DIST / "palazzi.html").write_text(build_palazzi_index(entries, mp, ville), encoding="utf-8")
    (DIST / "index.html").write_text(build_index(entries, mp, ville, hills, dynasties), encoding="utf-8")
    (DIST / "list.html").write_text(build_list(entries, ville, hills), encoding="utf-8")
    (DIST / "anatomy.html").write_text(build_anatomy(sources), encoding="utf-8")
    (DIST / "sources.html").write_text(build_sources(entries, sources, meta, ville, hills), encoding="utf-8")
    (DIST / "app.html").write_text(build_app(), encoding="utf-8")
    (DIST / "method.html").write_text(build_method(), encoding="utf-8")
    for e in entries:
        (DIST / "palazzi" / f'{e["id"]}.html').write_text(render_entry(e, entries, mp, sources), encoding="utf-8")
    left = {}
    for f in DIST.rglob("*.html"):
        rel = f.relative_to(DIST).as_posix()
        if uk is False and rel.startswith("uk/"):
            continue
        for t in i18n.postprocess(f, rel, lang):
            left[t] = left.get(t, 0) + 1
    if uk:
        (ROOT / "uk-leftovers.json").write_text(
            json.dumps(sorted(left.items(), key=lambda x: -x[1]), ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"Built {lang}: {len(entries)} entries, {len(ville)} villas, {len(hills)} hills and {len(sources)} sources into {DIST}"
          + (f"; {len(left)} English strings left" if uk else ""))


def build_app():
    """The page that installs the guide as an app and saves it for offline reading."""
    def how(i, title, steps):
        return f'<details id="how-{i}"><summary>{title}</summary><ol>' + "".join(f"<li>{x}</li>" for x in steps) + "</ol></details>"
    body = f"""
<section class="section page-head app-head">
  <div class="section-head">{eyebrow("The app")}<h1>Take Rome <em>with you.</em></h1>
  <p class="lede">Put the guide on your phone like an app, then save it. Stories, photographs, family trees and maps open anywhere, even where thick palace walls swallow the signal.</p></div>
</section>
<section class="section app-steps">
  <div class="app-card"><span class="app-n" aria-hidden="true">I</span>
    <h2>Put it on your home screen</h2>
    <p>It gets its own icon and opens full screen. No store, no account, and it is free.</p>
    <button type="button" class="btn solid" id="app-install" hidden>Install the app</button>
    <p class="app-msg" id="app-msg" role="status"></p>
    <div id="app-how">
      {how("ios", "On iPhone and iPad", ["Open this page in Safari.", "Tap the Share button, the square with an arrow.", "Choose “Add to Home Screen”, then “Add”."])}
      {how("android", "On Android", ["Open this page in Chrome.", "Tap the menu with three dots.", "Choose “Install app” or “Add to Home screen”."])}
      {how("desk", "On a computer", ["Open this page in Chrome or Edge.", "Click the install icon at the right end of the address bar.", "Confirm with “Install”."])}
    </div>
  </div>
  <div class="app-card"><span class="app-n" aria-hidden="true">II</span>
    <h2>Save it for offline</h2>
    <p>Every page and every photo, in English and Ukrainian. Best done on Wi-Fi, before you go out.</p>
    <p class="ios-note" id="ios-note" hidden>On iPhone, do step I first. Then open Rome from your home screen, tap More, “Get the app”, and save it there.</p>
    <button type="button" class="btn solid" id="off-save" data-mb="{OFFLINE_MB}">Save everything</button>
    <progress id="off-bar" max="100" value="0" hidden aria-label="Saving"></progress>
    <p class="app-msg" id="off-msg" role="status"></p>
    <button type="button" class="linkish" id="off-wipe" hidden>Remove the saved copy</button>
  </div>
</section>
"""
    return page(f"Get the app – {TITLE}", body, current="app", description="Install the guide to Rome on your phone and read it without internet: stories, photographs, family trees and maps.")


OFFLINE_MB = 110  # photos measured in the browser on 2026-12-29, plus the pages


def offline_photo(ph):
    """(key, address) of the one copy of a photo kept for offline reading. Keys match photoKey() in hosting/sw.js."""
    import hashlib
    if ph.get("flickr"):
        return ph["flickr"], f'https://live.staticflickr.com/{ph["flickr"]}_c.jpg'
    if ph.get("url"):
        return ph["url"].split("://", 1)[1].split("/", 1)[1], f'{ph["url"]}?auto=format&fit=crop&w=900&q=75'
    name = ph["file"].replace(" ", "_")
    h = hashlib.md5(name.encode("utf-8")).hexdigest()
    q = quote(name)
    return name, f"https://thumb.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/960px-{q}{'.png' if name.lower().endswith('.svg') else ''}"


def build_offline():
    """Manifests for installing, and offline.json: every file and photo with a fingerprint, read by site/offline.js."""
    import hashlib
    out = ROOT / "public"
    icons = lambda pre: [{"src": f"{pre}assets/icon-192.png", "sizes": "192x192", "type": "image/png"},
                         {"src": f"{pre}assets/icon-512.png", "sizes": "512x512", "type": "image/png"},
                         {"src": f"{pre}assets/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]
    common = {"display": "standalone", "background_color": "#e6ae3a", "theme_color": "#e6ae3a", "categories": ["travel", "education"]}
    en = {"id": "rome-en", "name": "Rome behind its doors", "short_name": "Rome", "lang": "en",
          "description": "The palaces, villas, hills and families of Rome. Works offline.", "start_url": "./index.html", "scope": "./", **common, "icons": icons("")}
    uk = {"id": "rome-uk", "name": "Рим за дверима", "short_name": "Рим", "lang": "uk",
          "description": "Палаци, вілли, пагорби й родини Рима. Працює без інтернету.", "start_url": "./index.html", "scope": "../", **common, "icons": icons("")}
    for d, m in ((out, en), (out / "uk", uk)):
        (d / "manifest.webmanifest").write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")
    html = "".join(p.read_text(encoding="utf-8") for p in out.rglob("*.html"))
    photos = {}
    for reg in (ALLPH, PORTRAITS, ARMS):
        for ph in reg.values():
            if photo_src(ph, 2000).split("?")[0].rsplit("_b.jpg", 1)[0] in html or esc(photo_src(ph, 2000)).split("?")[0] in html:
                k, u = offline_photo(ph)
                photos[k] = u
    files = []
    for p in sorted(out.rglob("*")):
        rel = p.relative_to(out).as_posix()
        if p.is_dir() or not re.search(r"\.(html|css|js|svg|woff2|webmanifest|png)$", rel) or rel in ("sw.js", "404.html"):
            continue
        fp = hashlib.md5(p.read_bytes()).hexdigest()[:8]
        files.append([rel + (f"?v={ASSET_V}" if re.search(r"assets/[^/]+\.(css|js)$", rel) else ""), fp])
    data = {"files": files, "photos": sorted(photos.items())}
    data["v"] = hashlib.md5(json.dumps(data).encode()).hexdigest()[:10]
    (out / "offline.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"Offline copy: {len(files)} files, {len(photos)} photos")


def build_server_files():
    """What a normal web hosting expects next to the pages: 404, robots, sitemap, Apache settings."""
    import i18n
    out = ROOT / "public"
    url = i18n.SITE_URL
    for f in (ROOT / "hosting").iterdir():
        shutil.copy(f, out / f.name)
    rels = sorted(p.relative_to(out).as_posix() for p in out.rglob("*.html") if not p.relative_to(out).as_posix().startswith("uk/"))
    rels = [r for r in rels if r != "404.html"]
    clean = lambda r: "" if r == "index.html" else r
    rows = "".join(
        f'<url><loc>{url}{pre}{clean(r)}</loc><xhtml:link rel="alternate" hreflang="en" href="{url}{clean(r)}"/>'
        f'<xhtml:link rel="alternate" hreflang="uk" href="{url}uk/{clean(r)}"/></url>\n' for r in rels for pre in ("", "uk/"))
    (out / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        f'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n{rows}</urlset>\n', encoding="utf-8")
    (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {url}sitemap.xml\n", encoding="utf-8")


def main():
    build_site("en")
    build_site("uk")
    build_server_files()
    build_offline()


if __name__ == "__main__":
    main()
