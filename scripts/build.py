"""Build the static Rome palazzi field guide into dist/.

Usage: python scripts/build.py
Validates content first and stops on any error.
"""
import html
import json
import shutil
import sys
from pathlib import Path

import markdown

from rome import (ACCESS, CERTAINTY, MARKER, ROOT, STATUS, VISIT, era_order,
                  load_sources, validate)

DIST = ROOT / "dist"
SITE = ROOT / "site"
SITE_TITLE = "Rome palazzi field guide"


def esc(s):
    return html.escape(str(s), quote=True)


def page(title, body, root="", nav_current="", description=""):
    nav = [
        ("index.html", "Palazzi"),
        ("families.html", "Families and architects"),
        ("sources.html", "Sources"),
        ("method.html", "Method"),
    ]
    links = "".join(
        '<a href="%s%s"%s>%s</a>' % (root, href, ' aria-current="page"' if href == nav_current else "", label)
        for href, label in nav
    )
    desc = esc(description or "Visitor guide to the palazzi of Rome, with sourced claims and field-check status.")
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="{root}assets/style.css">
</head>
<body>
<header class="site-header">
  <a class="brand" href="{root}index.html">{SITE_TITLE}</a>
  <nav>{links}</nav>
</header>
<main>
{body}
</main>
<footer class="site-footer">
  <p>Every fact here points to a source, and every entry carries a status. Nothing is promised about opening hours or access until it has been checked in person. See the <a href="{root}method.html">method</a>.</p>
</footer>
</body>
</html>
"""


def status_badges(statuses):
    return "".join(f'<span class="badge status">{esc(STATUS[s])}</span>' for s in statuses)


def access_badge(e):
    cls = "open" if e["access"] == "open" else "closed"
    return f'<span class="badge access-{cls}">{esc(ACCESS[e["access"]])}</span>'


def render_entry(e, sources, all_ids):
    claims = {c["id"]: c for c in e["claims"]}
    order = []

    def repl(m):
        cid = m.group(1)
        if cid not in order:
            order.append(cid)
        n = order.index(cid) + 1
        return f'<sup class="cite"><a href="#claim-{cid}" title="Evidence {n}">{n}</a></sup>'

    body_md = MARKER.sub(repl, e["_body"])
    for c in e["claims"]:  # uncited claims follow the cited ones
        if c["id"] not in order:
            order.append(c["id"])
    body_html = markdown.markdown(body_md, extensions=["extra"])

    glance = "".join(
        f"<div><dt>{esc(g['label'])}</dt><dd>{esc(g['value'])}</dd></div>" for g in e["glance"]
    )

    ev = []
    for n, cid in enumerate(order, 1):
        c = claims[cid]
        cites = "".join(
            f'<li><a href="../sources.html#{esc(ci["source"])}">{esc(sources[ci["source"]]["publisher"])}: {esc(sources[ci["source"]]["title"])}</a>'
            f' <span class="locator">({esc(ci["locator"])})</span></li>'
            for ci in c["citations"]
        )
        ev.append(
            f'<li id="claim-{cid}"><span class="badge cert-{c["certainty"]}">{esc(CERTAINTY[c["certainty"]])}</span> '
            f'{esc(c["text"])}<ul class="cites">{cites}</ul></li>'
        )

    questions = "".join(f"<li>{esc(q)}</li>" for q in e["questions"])
    caveats = "".join(f"<li>{esc(q)}</li>" for q in e["caveats"])
    srcs = "".join(
        f'<li><a href="../sources.html#{esc(s)}">{esc(sources[s]["publisher"])}: {esc(sources[s]["title"])}</a></li>'
        for s in e["sources"]
    )
    fams = ", ".join(f'{esc(f["name"])} <span class="muted">({esc(f["role"])})</span>' for f in e["families"])

    idx = all_ids.index(e["id"])
    prev_l = (f'<a href="{all_ids[idx-1]}.html">&larr; previous</a>' if idx > 0 else "")
    next_l = (f'<a href="{all_ids[idx+1]}.html">next &rarr;</a>' if idx < len(all_ids) - 1 else "")

    body = f"""
<article class="entry">
  <p class="crumbs"><a href="../index.html">All palazzi</a></p>
  <h1>{esc(e["title"])}</h1>
  <p class="badges">{access_badge(e)}<span class="badge visit">{esc(e["visit"])}</span>{status_badges(e["status"])}</p>
  <p class="lede">{esc(e["summary"])}</p>
  <p class="visitnote">{esc(e["visitNote"])}</p>
  <dl class="glance">{glance}</dl>
  <p class="tags"><strong>Era:</strong> {esc(", ".join(e["eras"]))} &middot; <strong>Style:</strong> {esc(", ".join(e["styles"]))} &middot; <strong>Families:</strong> {fams} &middot; <strong>Area:</strong> {esc(e["area"])}</p>
  <div class="prose">{body_html}</div>
  <section>
    <h2>Evidence</h2>
    <p class="muted">Numbers in the text point here. Each claim carries a certainty label and the sources behind it.</p>
    <ol class="evidence">{"".join(ev)}</ol>
  </section>
  <section>
    <h2>Open questions</h2>
    <ul>{questions}</ul>
  </section>
  <section>
    <h2>Caveats</h2>
    <ul>{caveats}</ul>
  </section>
  <section>
    <h2>Sources for this entry</h2>
    <ul>{srcs}</ul>
  </section>
  <p class="pager">{prev_l} {next_l}</p>
</article>
"""
    return page(f'{e["title"]} – {SITE_TITLE}', body, root="../", description=e["summary"])


def build_index(entries):
    data = []
    for e in entries:
        data.append({
            "id": e["id"],
            "title": e["title"],
            "access": e["access"],
            "visit": e["visit"],
            "eras": e["eras"],
            "sortYear": e["sortYear"],
            "built": e["built"],
            "styles": e["styles"],
            "families": [f["name"] for f in e["families"]],
            "architects": e["architects"],
            "area": e["area"],
            "summary": e["summary"],
            "status": [STATUS[s] for s in e["status"]],
        })
    eras = sorted({x for e in entries for x in e["eras"]}, key=lambda x: (era_order(x), x))
    config = {
        "eras": eras,
        "styles": sorted({x for e in entries for x in e["styles"]}),
        "families": sorted({f["name"] for e in entries for f in e["families"]}),
        "architects": sorted({x for e in entries for x in e["architects"]}),
        "visits": [v for v in VISIT if any(e["visit"] == v for e in entries)],
        "areas": sorted({e["area"] for e in entries}),
    }
    payload = json.dumps({"entries": data, "config": config}, ensure_ascii=False).replace("</", "<\\/")
    body = f"""
<section class="intro">
  <h1>Palazzi of Rome</h1>
  <p>A visitor guide to Rome’s palaces, split into those you can enter and those you cannot, and sortable by era, style, family, architect and area. Entries are built from cited sources; opening details stay marked as pending a field check until someone has stood at the door.</p>
</section>
<section class="controls" aria-label="Filters">
  <div class="row">
    <label>Search <input id="q" type="search" placeholder="Name, family, architect, area"></label>
    <label>Sort by
      <select id="sort">
        <option value="name">Name</option>
        <option value="year">Year begun (oldest first)</option>
        <option value="year-desc">Year begun (newest first)</option>
        <option value="access">Access</option>
      </select>
    </label>
    <button type="button" id="reset">Reset filters</button>
  </div>
  <div class="row groups" id="filters"></div>
</section>
<p id="count" class="count" aria-live="polite"></p>
<div id="results" class="cards"></div>
<script id="data" type="application/json">{payload}</script>
<script src="assets/app.js"></script>
"""
    return page(SITE_TITLE, body, nav_current="index.html")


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
                e, role = (it if with_role else (it, None))
                r = f' <span class="muted">({esc(role)})</span>' if role else ""
                items.append(f'<li><a href="palazzi/{e["id"]}.html">{esc(e["title"])}</a>{r}</li>')
            out.append(f"<h3>{esc(name)}</h3><ul>{''.join(items)}</ul>")
        return "".join(out)

    body = f"""
<h1>Families and architects</h1>
<p>Palaces are listed under every family and architect their entry names, so this is also the quickest way to see who built, bought or inherited what.</p>
<h2>Families and owners</h2>
{block(fams, True)}
<h2>Architects</h2>
{block(archs, False)}
"""
    return page(f"Families and architects – {SITE_TITLE}", body, nav_current="families.html")


def build_sources(entries, sources, meta):
    used = {}
    for e in entries:
        for s in e["sources"]:
            used.setdefault(s, []).append(e)
    rows = []
    for sid in sorted(sources, key=lambda k: (sources[k]["publisher"].lower(), sources[k]["title"].lower())):
        s = sources[sid]
        cited = ", ".join(f'<a href="palazzi/{e["id"]}.html">{esc(e["title"])}</a>' for e in used.get(sid, [])) or "–"
        rows.append(
            f'<tr id="{esc(sid)}"><td><a href="{esc(s["url"])}" rel="noopener">{esc(s["title"])}</a></td>'
            f'<td>{esc(s["publisher"])}</td><td>{esc(s["kind"])}</td><td>{esc(s["accessed"])}</td><td>{cited}</td></tr>'
        )
    body = f"""
<h1>Sources</h1>
<p>{esc(meta["note"])}</p>
<div class="table-wrap"><table>
<thead><tr><th>Source</th><th>Publisher</th><th>Kind</th><th>Accessed</th><th>Cited by</th></tr></thead>
<tbody>{"".join(rows)}</tbody>
</table></div>
"""
    return page(f"Sources – {SITE_TITLE}", body, nav_current="sources.html")


def build_method():
    cert = "".join(f"<tr><td>{esc(v)}</td><td>{esc(d)}</td></tr>" for v, d in [
        ("Established", "Stated consistently by the sources consulted, including at least one institutional or official one where available."),
        ("Interpretation", "A reading, description or attribution given by a source without independent confirmation here."),
        ("Disputed", "Sources give different answers; each is recorded with its citation."),
        ("Unknown", "Not found in the sources consulted."),
    ])
    stat = "".join(f"<tr><td>{esc(v)}</td><td>{esc(d)}</td></tr>" for v, d in [
        ("Source check pending", "Facts come from search-result excerpts, not from reading the full source. A claim stays here until the source has been read in full."),
        ("Field check pending", "Opening days, hours, booking rules and access have not been confirmed in person or with the institution."),
        ("Source checked", "Every claim has been checked against the full text of its source."),
        ("Ready", "Source checked and field checked."),
    ])
    vis = "".join(f"<tr><td>{esc(v)}</td></tr>" for v in VISIT)
    body = f"""
<h1>Method</h1>
<h2>Two categories</h2>
<p>Every palazzo is either <strong>open to the public</strong> or <strong>not open</strong>. A second label, the visit type, says how: regular opening, booked guided tours, limited days, special programs only, or no public visits. Palazzi with booked tours or limited days count as open, because a visitor can get in without a special invitation.</p>
<table><thead><tr><th>Visit type</th></tr></thead><tbody>{vis}</tbody></table>
<h2>Certainty of a claim</h2>
<table><thead><tr><th>Label</th><th>Meaning</th></tr></thead><tbody>{cert}</tbody></table>
<h2>Status of an entry</h2>
<table><thead><tr><th>Status</th><th>Meaning</th></tr></thead><tbody>{stat}</tbody></table>
<h2>Rules</h2>
<ul>
<li>When a source is missing or sources disagree, the entry says so and does not choose silently.</li>
<li>Opening hours and access are never promised. Always confirm with the institution before travelling.</li>
<li>No photographs or plans are copied from other sites. Any drawing added later must be original.</li>
<li>Dates, names and attributions that rest on a single secondary source are flagged in the entry’s caveats.</li>
</ul>
"""
    return page(f"Method – {SITE_TITLE}", body, nav_current="method.html")


def main():
    entries, errors, warnings = validate()
    for w in warnings:
        print("warning:", w)
    if errors:
        for e in errors:
            print("ERROR:", e)
        sys.exit(1)
    sources, meta = load_sources()
    entries.sort(key=lambda e: e["title"].lower())
    ids = [e["id"] for e in entries]

    if DIST.exists():
        shutil.rmtree(DIST)
    (DIST / "palazzi").mkdir(parents=True)
    (DIST / "assets").mkdir()
    for f in SITE.iterdir():
        shutil.copy(f, DIST / "assets" / f.name)
    (DIST / ".nojekyll").write_text("", encoding="utf-8")

    (DIST / "index.html").write_text(build_index(entries), encoding="utf-8")
    (DIST / "families.html").write_text(build_families(entries), encoding="utf-8")
    (DIST / "sources.html").write_text(build_sources(entries, sources, meta), encoding="utf-8")
    (DIST / "method.html").write_text(build_method(), encoding="utf-8")
    for e in entries:
        (DIST / "palazzi" / f'{e["id"]}.html').write_text(render_entry(e, sources, ids), encoding="utf-8")
    print(f"Built {len(entries)} entries and {len(sources)} sources into {DIST}")


if __name__ == "__main__":
    main()
