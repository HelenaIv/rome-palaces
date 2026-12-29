"""Original SVG drawings for the Rome palazzi field guide.

Everything here is drawn from scratch. The drawings are decorative or explanatory:
none is a survey, an elevation or a plan of a real building, and the pages say so.
"""
import html
import math

INK = "#1c1a17"
GOLD = "#a63a26"
SAND = "#e2d4ba"
STONE = "#9a7b55"
OPEN = "#3f6150"
CLOSED = "#a63a26"
CERT = {"established": "#2f6b4a", "interpretation": "#3d6fb6", "disputed": "#c2762d", "unknown": "#8a8a80"}


def esc(s):
    return html.escape(str(s), quote=True)


def d(path, delay=0.0, cls="d"):
    """A path that draws itself in (pathLength is normalised to 1)."""
    return f'<path class="{cls} draw" d="{path}" pathLength="1" style="--d:{delay:.2f}s"/>'


def f(path, delay=0.0, cls="fill"):
    """A filled shape that fades in."""
    return f'<path class="{cls} fade" d="{path}" style="--d:{delay:.2f}s"/>'


def logo():
    """A shuttered window: the mark of the guide."""
    return ('<svg viewBox="0 0 44 44" aria-hidden="true"><rect class="lg-sh" x="3" y="8" width="9" height="28" rx="1"/>'
            '<rect class="lg-sh" x="32" y="8" width="9" height="28" rx="1"/>'
            '<rect class="lg-fr" x="14" y="6" width="16" height="32" rx="1"/><path class="lg-fr" d="M22 6v32M14 22h16M11 5h22"/></svg>')


FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44"><rect width="44" height="44" rx="8" fill="#e6ae3a"/>'
           '<rect x="4" y="9" width="8" height="26" fill="#3f6150"/><rect x="32" y="9" width="8" height="26" fill="#3f6150"/>'
           '<rect x="14" y="7" width="16" height="30" fill="#2b2a33" stroke="#f6f3ec" stroke-width="2.5"/>'
           '<path d="M22 7v30M14 22h16" stroke="#f6f3ec" stroke-width="2"/></svg>')


# ---------------------------------------------------------------- hero

def hero_svg():
    """A strip of painted façade: travertine-framed windows with green shutters, one of them lit."""
    W, H = 1200, 330
    p = []
    # cornice with dentils
    p.append(f'<rect x="0" y="0" width="{W}" height="26" fill="#f6f3ec"/><rect x="0" y="26" width="{W}" height="8" fill="#d9d2c3"/>')
    for x in range(6, W, 22):
        p.append(f'<rect x="{x}" y="34" width="10" height="12" fill="#f6f3ec"/>')
    # wall
    p.append(f'<rect x="0" y="46" width="{W}" height="{H-46}" fill="#d38f22"/>')
    # rusticated base
    p.append(f'<rect x="0" y="266" width="{W}" height="64" fill="#b87717"/>')
    for k, y in enumerate((282, 298, 314)):
        p.append(f'<path d="M0 {y}H{W}" stroke="#a46710" stroke-width="2"/>')
        for x in range(30 + 40 * (k % 2), W, 80):
            p.append(f'<path d="M{x} {y-16}V{y}" stroke="#a46710" stroke-width="2"/>')
    p.append(f'<rect x="0" y="258" width="{W}" height="8" fill="#f6f3ec"/>')
    for i in range(7):
        cx = 100 + i * 166
        w, h, y = 84, 150, 78
        lit = i == 3
        # pediment
        if i % 2 == 0:
            p.append(f'<path d="M{cx-w/2-14} {y-2}L{cx} {y-34}L{cx+w/2+14} {y-2}Z" fill="#f6f3ec"/>')
        else:
            p.append(f'<path d="M{cx-w/2-14} {y-2}Q{cx} {y-52} {cx+w/2+14} {y-2}Z" fill="#f6f3ec"/>')
        # frame and glass
        p.append(f'<rect x="{cx-w/2-8}" y="{y}" width="{w+16}" height="{h+10}" fill="#f6f3ec"/>')
        glass = "#ffe3a0" if lit else "#2b2a33"
        p.append(f'<rect x="{cx-w/2}" y="{y+8}" width="{w}" height="{h-6}" fill="{glass}"/>')
        if lit:
            p.append(f'<rect x="{cx-w/2}" y="{y+8}" width="{w}" height="{h-6}" fill="url(#glow)"/>')
            p.append(f'<path d="M{cx-14} {y+h-2}V{y+78}a14 14 0 0 1 28 0V{y+h-2}Z" fill="#8a5a1d" opacity=".55"/>')
        else:
            p.append(f'<path d="M{cx-w/2+8} {y+16}L{cx-w/2+34} {y+16}L{cx-w/2+8} {y+66}Z" fill="#ffffff" opacity=".08"/>')
        p.append(f'<path d="M{cx} {y+8}V{y+h+2}M{cx-w/2} {y+h/2+8}H{cx+w/2}" stroke="#f6f3ec" stroke-width="4"/>')
        p.append(f'<rect x="{cx-w/2-14}" y="{y+h+10}" width="{w+28}" height="9" fill="#f6f3ec"/>')
        # shutters, folded back against the wall
        for side in (-1, 1):
            sx = cx + side * (w / 2 + 8) - (0 if side == 1 else 30)
            hinge = "l" if side == -1 else "r"
            anim = " swing" if i in (1, 4, 6) else ""
            slats = "".join(f'<path d="M{sx+4:.0f} {y+12+k*13}H{sx+26:.0f}" stroke="#2c4739" stroke-width="2.5"/>' for k in range(11))
            p.append(f'<g class="shut {hinge}{anim}" style="--d:{i*0.9:.1f}s"><rect x="{sx:.0f}" y="{y+2}" width="30" height="{h+8}" fill="#3f6150"/>{slats}</g>')
        # flower box on two sills
        if i in (2, 5):
            p.append(f'<rect x="{cx-w/2-8}" y="{y+h+19}" width="{w+16}" height="14" fill="#8a3a22"/>')
            for k in range(7):
                p.append(f'<circle cx="{cx-w/2+k*13:.0f}" cy="{y+h+14}" r="7" fill="#c63f2c"/><circle cx="{cx-w/2+6+k*13:.0f}" cy="{y+h+9}" r="5" fill="#4f7a43"/>')
    defs = '<defs><radialGradient id="glow" cx=".5" cy=".6" r=".7"><stop offset="0" stop-color="#fff6d6"/><stop offset="1" stop-color="#ffd27a" stop-opacity=".1"/></radialGradient></defs>'
    return (f'<svg class="hero-scene-svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice" aria-hidden="true" focusable="false">'
            f'{defs}{"".join(p)}</svg>')


# ---------------------------------------------------------------- façade motifs

STYLE_KEY = {"Renaissance": "ren", "High Renaissance": "high", "Baroque": "bar", "Late Baroque": "late"}


def motif(style, seed, big=False):
    """A decorative façade drawing in the manner of the period. Not a depiction of a real building."""
    key = STYLE_KEY.get(style, "ren")
    bays = 4 + (seed % 3)
    x0, x1 = 50, 350
    w = (x1 - x0) / bays
    cx = [x0 + w * (i + 0.5) for i in range(bays)]
    p = []
    if big:
        p.append('<circle class="sun" cx="318" cy="70" r="42"/>')
    p.append(d("M20 270H380", 0.0, "d g"))
    # body
    top = 70
    p.append(d(f"M{x0} 270V{top}H{x1}V270", 0.1))
    # base course
    p.append(d(f"M{x0} 222H{x1}", 0.2, "d soft"))
    if key in ("ren", "high"):
        for i, y in enumerate((234, 246, 258)):
            p.append(d(f"M{x0} {y}H{x1}", 0.25 + i * 0.03, "d soft thin"))
    # string course
    p.append(d(f"M{x0} 156H{x1}", 0.3, "d soft"))
    # openings
    for i, x in enumerate(cx):
        dl = 0.4 + i * 0.08
        hw = min(14, w * 0.28)
        if key == "late":
            p.append(d(f"M{x-hw:.0f} 214V176A{hw:.0f} {hw:.0f} 0 0 1 {x+hw:.0f} 176V214Z", dl))
        else:
            p.append(d(f"M{x-hw:.0f} 214V178H{x+hw:.0f}V214Z", dl))
            if key == "bar" and i % 2 == 1:
                p.append(d(f"M{x-hw-4:.0f} 176Q{x:.0f} 160 {x+hw+4:.0f} 176", dl + 0.05, "d g"))
            else:
                p.append(d(f"M{x-hw-4:.0f} 176L{x:.0f} 164L{x+hw+4:.0f} 176", dl + 0.05, "d g"))
        # upper window
        p.append(d(f"M{x-hw*0.8:.0f} 142V102H{x+hw*0.8:.0f}V142Z", dl + 0.1))
        if key == "bar":
            p.append(d(f"M{x-hw*0.8-3:.0f} 100Q{x:.0f} 86 {x+hw*0.8+3:.0f} 100", dl + 0.15, "d g"))
        elif key == "late":
            p.append(d(f"M{x-hw*0.8-3:.0f} 100H{x+hw*0.8+3:.0f}", dl + 0.15, "d g"))
    # portal
    mid = (x0 + x1) / 2
    p.append(d(f"M{mid-16:.0f} 270V248A16 16 0 0 1 {mid+16:.0f} 248V270", 0.7, "d g"))
    if key == "bar":
        p.append(d(f"M{mid-34:.0f} 222Q{mid:.0f} 196 {mid+34:.0f} 222", 0.8, "d g"))
    if key == "late":
        for dx in (-30, 30):
            p.append(d(f"M{mid+dx-4:.0f} 270V222M{mid+dx+4:.0f} 270V222", 0.8, "d soft"))
    if key == "high":
        for y in range(80, 270, 28):
            p.append(d(f"M{x0} {y}h12V{y+14}H{x0}M{x1} {y}h-12V{y+14}H{x1}", 0.35, "d soft thin"))
    # cornice
    p.append(d(f"M{x0-8} {top}H{x1+8}M{x0-4} {top-8}H{x1+4}", 0.9, "d g"))
    if key in ("high", "bar"):
        p.append(d(f"M{x0-12} {top-16}H{x1+12}", 0.95, "d g"))
    if key == "late":
        p.append(d(f"M{mid-30:.0f} {top-8}V{top-30}H{mid+30:.0f}V{top-8}M{mid-34:.0f} {top-30}L{mid:.0f} {top-46} {mid+34:.0f} {top-30}", 1.0, "d g"))
    brackets = "".join(f"M{x} {top}V{top-8}" for x in range(int(x0), int(x1), 14))
    p.append(d(brackets, 1.0, "d soft thin"))
    if big:
        # a stone pine at the right
        p.append(d("M372 270C370 250 376 236 372 222", 0.5, "d soft"))
        p.append(d("M350 232Q356 206 372 202Q388 206 394 232Q372 222 350 232Z", 0.6, "d soft"))
    return (f'<svg class="motif" viewBox="0 0 400 300" role="img" aria-hidden="true">{"".join(p)}</svg>')


# ---------------------------------------------------------------- map

def _proj(mp, lon, lat, W=900, H=600, key="bounds"):
    b = mp[key]
    x = (lon - b["lonMin"]) / (b["lonMax"] - b["lonMin"]) * W
    y = (b["latMax"] - lat) / (b["latMax"] - b["latMin"]) * H
    return x, y


def _smooth(points):
    """Catmull-Rom spline through the points, as cubic Béziers."""
    if len(points) < 3:
        return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in points)
    out = [f"M{points[0][0]:.1f} {points[0][1]:.1f}"]
    for i in range(len(points) - 1):
        p0 = points[max(i - 1, 0)]
        p1 = points[i]
        p2 = points[i + 1]
        p3 = points[min(i + 2, len(points) - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        out.append(f"C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}")
    return "".join(out)


LABEL_OFFSET = {"stpeters": (14, 4, "start"), "castel": (-12, -8, "end"), "popolo": (12, 4, "start"),
                "steps": (12, 4, "start"), "pantheon": (0, 22, "middle"), "trevi": (12, -6, "start"),
                "venezia": (10, 16, "start"), "colosseum": (12, 4, "start"), "termini": (-12, 4, "end"),
                "isola": (12, 12, "start"), "navona": (-30, 4, "end"), "campo": (18, -6, "start")}


def map_svg(entries, mp, root="", selected=None, mini=False, ville=None, hills=None):
    W, H = 900, 600
    nums = {e["id"]: i + 1 for i, e in enumerate(entries)}
    pos = {}
    far = {}
    b = mp["bounds"]
    for e in entries:
        lon, lat = mp["palazzi"][e["id"]]
        if lat < b["latMin"] - 0.004:
            far[e["id"]] = True
            lat = b["latMin"] + 0.0030
        pos[e["id"]] = list(_proj(mp, lon, lat, W, H))
    # nudge markers apart
    ids = list(pos)
    for _ in range(40):
        moved = False
        for i in range(len(ids)):
            for j in range(i + 1, len(ids)):
                a, b = pos[ids[i]], pos[ids[j]]
                dx, dy = b[0] - a[0], b[1] - a[1]
                dist = math.hypot(dx, dy) or 0.01
                if dist < 38:
                    k = (38 - dist) / 2
                    ux, uy = dx / dist, dy / dist
                    a[0] -= ux * k; a[1] -= uy * k
                    b[0] += ux * k; b[1] += uy * k
                    moved = True
        if not moved:
            break
    hitr = {}
    for i in ids:
        near = min([math.hypot(pos[i][0] - pos[j][0], pos[i][1] - pos[j][1]) for j in ids if j != i] or [80])
        hitr[i] = max(15, min(36, near / 2))

    river = [_proj(mp, lo, la, W, H) for lo, la in mp["river"]]
    rpath = _smooth(river)
    parts = [f'<rect class="map-bg" width="{W}" height="{H}"/>']
    for gx in range(0, W + 1, 100):
        parts.append(f'<path class="map-grid" d="M{gx} 0V{H}"/>')
    for gy in range(0, H + 1, 100):
        parts.append(f'<path class="map-grid" d="M0 {gy}H{W}"/>')
    hill_labs = []
    for h in (hills or []):
        g = mp["colli"][h["id"]]
        hx, hy = _proj(mp, *g["c"], W, H)
        k = W / ((mp["bounds"]["lonMax"] - mp["bounds"]["lonMin"]) * 83000)
        parts.append(f'<a class="mhill" href="{root}colli/{h["id"]}.html" tabindex="-1" aria-hidden="true">'
                     f'<ellipse cx="{hx:.1f}" cy="{hy:.1f}" rx="{g["rx"]*k:.1f}" ry="{g["ry"]*k:.1f}" transform="rotate({g["rot"]} {hx:.1f} {hy:.1f})"/></a>')
        ox, oy = {"campidoglio": (98, 8), "pincio": (14, -4)}.get(h["id"], (0, 0))
        lx, ly = min(max(hx + ox, 70), W - 80), min(max(hy + oy, 26), H - 14)
        hill_labs.append(f'<a class="mhill-lab" href="{root}colli/{h["id"]}.html" aria-label="{esc(h["title"])}">'
                         f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="middle">{esc(h["italian"].replace("Colle ", ""))}</text></a>')
    parts.append(f'<path class="river-wide" d="{rpath}"/><path class="river" d="{rpath}"/>')
    rid = "rp-mini" if mini else "rp"
    parts.append(f'<path id="{rid}" d="{rpath}" fill="none" stroke="none"/>'
                 f'<text class="map-water" dy="5"><textPath href="#{rid}" startOffset="64%">Tiber</textPath></text>')
    for lm in mp["landmarks"]:
        x, y = _proj(mp, lm["lon"], lm["lat"], W, H)
        dx, dy, anchor = LABEL_OFFSET.get(lm["id"], (10, 4, "start"))
        if lm["id"] == "navona":
            parts.append(f'<ellipse class="map-area" cx="{x:.1f}" cy="{y:.1f}" rx="9" ry="30"/>')
        elif lm["id"] == "campo":
            parts.append(f'<rect class="map-area" x="{x-10:.1f}" y="{y-8:.1f}" width="20" height="16" rx="3"/>')
        else:
            parts.append(f'<rect class="map-lm" x="{x-4:.1f}" y="{y-4:.1f}" width="8" height="8" transform="rotate(45 {x:.1f} {y:.1f})"/>')
        if hills and lm["id"] in ("venezia", "campo", "popolo", "termini"):
            continue  # markers and hill names already fill this spot
        parts.append(f'<text class="map-label" x="{x+dx:.1f}" y="{y+dy:.1f}" text-anchor="{anchor}">{esc(lm["name"])}</text>')
    parts.extend(hill_labs)
    parts.append('<g class="map-north" transform="translate(850 44)"><path d="M0 14L-7 -4H7Z"/><text y="30" text-anchor="middle">N</text></g>')
    for e in entries:
        x, y = pos[e["id"]]
        cls = "mk open" if e["access"] == "open" else "mk closed"
        if far.get(e["id"]):
            cls += " far"
        if selected == e["id"]:
            cls += " sel"
        elif selected:
            cls += " faded"
        title = f'{e["title"]}: {e["visit"]}'
        if far.get(e["id"]):
            title += " (south of this map, in EUR)"
            parts.append(f'<text class="map-off" x="{x:.1f}" y="{y+26:.1f}" text-anchor="middle">south of the map, in EUR</text>')
        ring = '<circle class="pulse" r="12"/>' if selected == e["id"] else ""
        parts.append(
            f'<a class="{cls}" data-id="{e["id"]}" data-n="{nums[e["id"]]}" '
            f'data-title="{esc(e["title"])}" data-visit="{esc(e["visit"])}" data-area="{esc(e["area"])}" '
            f'data-access="{e["access"]}" href="{root}palazzi/{e["id"]}.html" '
            f'transform="translate({x:.1f} {y:.1f})" aria-label="{esc(title)}">'
            f'<title>{esc(title)}</title>{ring}<circle class="hit" r="{hitr[e["id"]]:.0f}"/>'
            f'<g class="mkin"><circle class="dot" r="12"/><text y="4.5">{nums[e["id"]]}</text></g></a>')
    for v in (ville or []):
        lon, lat = mp["ville"][v["id"]]
        x, y = _proj(mp, lon, lat, W, H)
        off = x < 14 or x > W - 14 or y < 14 or y > H - 14
        x, y = min(max(x, 16), W - 16), min(max(y, 16), H - 16)
        for px, py in ([] if off else pos.values()):  # keep villas off the palazzo markers
            d = math.hypot(x - px, y - py) or 0.01
            if d < 36:
                x, y = px, py - 36
        cls = "vmk" + (" off" if off else "") + (" faded" if selected else "")
        parts.append(
            f'<a class="{cls}" data-id="{v["id"]}" data-title="{esc(v["title"])}" '
            f'data-visit="{esc(v["visit"])}" data-area="{esc(v["area"])}" data-access="{v["access"]}" '
            f'href="{root}ville/{v["id"]}.html" transform="translate({x:.1f} {y:.1f})" '
            f'aria-label="{esc(v["title"])}: {esc(v["visit"])}">'
            f'<title>{esc(v["title"])}: {esc(v["visit"])}{" (beyond the edge of this map)" if off else ""}</title>'
            f'<circle class="hit" r="17"/><g class="mkin"><path class="vdot" d="M0 -9L9 0L0 9L-9 0Z"/></g></a>')
    return (f'<svg class="map{" mini" if mini else ""}" viewBox="0 0 {W} {H}" role="img" '
            f'aria-label="Schematic map of central Rome with the palazzi marked">{"".join(parts)}</svg>')


def ville_map_svg(ville, mp, root="", selected=None, entries=None):
    """A wider schematic map: the villas, with the palazzi shown as a cluster of small dots."""
    W, H = 900, 620
    K = "villeBounds"
    pos = {v["id"]: list(_proj(mp, *mp["ville"][v["id"]], W=W, H=H, key=K)) for v in ville}
    ids = list(pos)
    for _ in range(40):
        moved = False
        for i in range(len(ids)):
            for j in range(i + 1, len(ids)):
                a, b = pos[ids[i]], pos[ids[j]]
                dx, dy = b[0] - a[0], b[1] - a[1]
                dist = math.hypot(dx, dy) or 0.01
                if dist < 44:
                    k = (44 - dist) / 2
                    ux, uy = dx / dist, dy / dist
                    a[0] -= ux * k; a[1] -= uy * k
                    b[0] += ux * k; b[1] += uy * k
                    moved = True
        if not moved:
            break
    river = [_proj(mp, lo, la, W, H, key=K) for lo, la in mp["river"]]
    rpath = _smooth(river)
    p = [f'<rect class="map-bg" width="{W}" height="{H}"/>']
    for gx in range(0, W + 1, 100):
        p.append(f'<path class="map-grid" d="M{gx} 0V{H}"/>')
    for gy in range(0, H + 1, 100):
        p.append(f'<path class="map-grid" d="M0 {gy}H{W}"/>')
    p.append(f'<path class="river-wide" d="{rpath}"/><path class="river" d="{rpath}"/>')
    p.append(f'<path id="rp-ville" d="{rpath}" fill="none" stroke="none"/>'
             f'<text class="map-water" dy="5"><textPath href="#rp-ville" startOffset="62%">Tiber</textPath></text>')
    b = mp["bounds"]
    x0, y0 = _proj(mp, b["lonMin"], b["latMax"], W, H, key=K)
    x1, y1 = _proj(mp, b["lonMax"], b["latMin"], W, H, key=K)
    p.append(f'<rect class="map-centre" x="{x0:.1f}" y="{y0:.1f}" width="{x1-x0:.1f}" height="{y1-y0:.1f}" rx="6"/>'
             f'<text class="map-label centre-label" x="{x0+10:.1f}" y="{y0+20:.1f}">the palazzi map covers this</text>')
    for e in (entries or []):
        lon, lat = mp["palazzi"][e["id"]]
        if lat < b["latMin"] - 0.004:
            continue
        ex, ey = _proj(mp, lon, lat, W, H, key=K)
        p.append(f'<circle class="map-pal" cx="{ex:.1f}" cy="{ey:.1f}" r="2.6"/>')
    for lm in mp["landmarks"]:
        x, y = _proj(mp, lm["lon"], lm["lat"], W, H, key=K)
        if lm["id"] not in ("stpeters", "castel", "popolo", "colosseo", "pantheon"):
            continue
        p.append(f'<rect class="map-lm" x="{x-4:.1f}" y="{y-4:.1f}" width="8" height="8" '
                 f'transform="rotate(45 {x:.1f} {y:.1f})"/>'
                 f'<text class="map-label" x="{x+10:.1f}" y="{y+4:.1f}">{esc(lm["name"])}</text>')
    p.append('<g class="map-north" transform="translate(850 44)"><path d="M0 14L-7 -4H7Z"/><text y="30" text-anchor="middle">N</text></g>')
    for i, v in enumerate(ville):
        x, y = pos[v["id"]]
        cls = "vmk big " + ("open" if v["access"] == "open" else "closed")
        if selected == v["id"]:
            cls += " sel"
        elif selected:
            cls += " faded"
        p.append(
            f'<a class="{cls}" data-id="{v["id"]}" data-title="{esc(v["title"])}" '
            f'data-visit="{esc(v["visit"])}" data-area="{esc(v["area"])}" data-access="{v["access"]}" '
            f'href="{root}ville/{v["id"]}.html" transform="translate({x:.1f} {y:.1f})" '
            f'aria-label="{esc(v["title"])}: {esc(v["visit"])}">'
            f'<title>{esc(v["title"])}: {esc(v["visit"])}</title><circle class="hit" r="22"/>'
            f'<g class="mkin"><path class="vdot" d="M0 -13L13 0L0 13L-13 0Z"/>'
            f'<text y="4.5">{i + 1}</text></g></a>')
    return (f'<svg class="map ville-map" viewBox="0 0 {W} {H}" role="img" '
            f'aria-label="Schematic map of Rome with the villas, houses and castles marked">{"".join(p)}</svg>')


# ---------------------------------------------------------------- timeline

def timeline_svg(entries):
    rows = sorted(entries, key=lambda e: min([ev["year"] for ev in e["events"]] + [a for ev in e["events"] for a in ev["alts"]]))
    y0, y1 = 1450, 1800
    L, R = 250, 960
    top = 56
    rh = 62
    H = top + rh * len(rows) + 30

    def X(y):
        return L + (y - y0) / (y1 - y0) * (R - L)

    p = [f'<rect class="tl-bg" width="1000" height="{H}"/>']
    for y in range(y0, y1 + 1, 50):
        p.append(f'<path class="tl-grid" d="M{X(y):.1f} {top-14}V{H-24}"/>'
                 f'<text class="tl-year" x="{X(y):.1f}" y="{top-22}" text-anchor="middle">{y}</text>')
    for r, e in enumerate(rows):
        cy = top + rh * r + 28
        cls = "tl-open" if e["access"] == "open" else "tl-closed"
        p.append(f'<g class="tl-row {cls}" data-id="{e["id"]}">')
        p.append(f'<a href="palazzi/{e["id"]}.html"><text class="tl-name" x="{L-20}" y="{cy+4}" text-anchor="end">{esc(e["title"].replace("Palazzo della ", "").replace("Palazzo ", ""))}</text></a>')
        yrs = [ev["year"] for ev in e["events"]]
        allx = yrs + [a for ev in e["events"] for a in ev["alts"]]
        p.append(f'<path class="tl-span" d="M{X(min(allx)):.1f} {cy}H{X(max(allx)):.1f}"/>')
        last_x = -999
        for ev in sorted(e["events"], key=lambda v: v["year"]):
            col = CERT[ev["certainty"]]
            xs_ev = [X(ev["year"])] + [X(a) for a in ev["alts"]]
            for a_ in ev["alts"]:
                lo, hi = sorted((a_, ev["year"]))
                p.append(f'<path class="tl-alt" d="M{X(lo):.1f} {cy}H{X(hi):.1f}" style="stroke:{col}"/>')
                p.append(f'<circle class="tl-dot alt" cx="{X(a_):.1f}" cy="{cy}" r="5" style="stroke:{col}"><title>{a_}: alternative date for {esc(ev["label"].lower())}</title></circle>')
            note = f' ({ev["note"]})' if ev["note"] else ""
            p.append(f'<circle class="tl-dot" cx="{X(ev["year"]):.1f}" cy="{cy}" r="6.5" style="fill:{col};stroke:{col}"><title>{ev["year"]}: {esc(ev["label"])}{esc(note)}</title></circle>')
            years = sorted([ev["year"]] + ev["alts"])
            text = " / ".join(str(y) for y in years)
            mid = sum(xs_ev) / len(xs_ev)
            ypos = cy - 15 if abs(mid - last_x) > 46 else cy + 24
            p.append(f'<text class="tl-note strong" x="{mid:.1f}" y="{ypos}" text-anchor="middle">{text}</text>')
            if ypos < cy:
                last_x = mid
        p.append("</g>")
    return (f'<svg class="timeline" viewBox="0 0 1000 {H}" role="img" '
            f'aria-label="Timeline of construction events for each palazzo, with disputed dates shown as hollow circles">{"".join(p)}</svg>')


# ---------------------------------------------------------------- relations

def relations_svg(entries):
    fam = {}
    arch = {}
    for e in entries:
        for fm in e["families"]:
            fam.setdefault(fm["name"], []).append((e["id"], fm["role"]))
        for a in e["architects"]:
            arch.setdefault(a.split(" (")[0], []).append((e["id"], ""))
    fnames = sorted(fam)
    anames = sorted(arch)
    n = max(len(fnames), len(anames))
    rowh = 30
    H = 40 + n * rowh
    W = 1000
    xf, xp, xa = 230, 500, 770

    def ys(count):
        gap = (H - 60) / max(count - 1, 1)
        return [40 + i * gap for i in range(count)]

    fy = dict(zip(fnames, ys(len(fnames))))
    ay = dict(zip(anames, ys(len(anames))))
    prows = sorted(entries, key=lambda e: e["title"].lower())
    py = dict(zip([e["id"] for e in prows], ys(len(prows))))
    p = []
    p.append(f'<text class="rel-head" x="{xf}" y="18" text-anchor="end">Families and owners</text>'
             f'<text class="rel-head" x="{xp}" y="18" text-anchor="middle">Palazzi</text>'
             f'<text class="rel-head" x="{xa}" y="18">Architects</text>')
    for name, lst in fam.items():
        for pid, role in lst:
            x1, y1, x2, y2 = xf + 8, fy[name], xp - 78, py[pid]
            p.append(f'<path class="rel-link fam" data-a="f:{esc(name)}" data-b="p:{pid}" d="M{x1} {y1:.1f}C{x1+90} {y1:.1f} {x2-90} {y2:.1f} {x2} {y2:.1f}"><title>{esc(name)}: {esc(role)}</title></path>')
    for name, lst in arch.items():
        for pid, _ in lst:
            x1, y1, x2, y2 = xp + 78, py[pid], xa - 8, ay[name]
            p.append(f'<path class="rel-link arch" data-a="a:{esc(name)}" data-b="p:{pid}" d="M{x1} {y1:.1f}C{x1+90} {y1:.1f} {x2-90} {y2:.1f} {x2} {y2:.1f}"/>')
    for name in fnames:
        p.append(f'<g class="rel-node fam" data-n="f:{esc(name)}"><circle cx="{xf}" cy="{fy[name]:.1f}" r="5"/><text x="{xf-14}" y="{fy[name]+4:.1f}" text-anchor="end">{esc(name)}</text></g>')
    for e in prows:
        cls = "open" if e["access"] == "open" else "closed"
        label = e["title"].replace("Palazzo della ", "").replace("Palazzo ", "")
        if "(" in label:
            label = label.split(" (")[0]
        p.append(f'<a class="rel-node pal {cls}" data-n="p:{e["id"]}" data-full="{esc(e["title"])}" href="palazzi/{e["id"]}.html"><rect x="{xp-78}" y="{py[e["id"]]-13:.1f}" width="156" height="26" rx="3"/><text x="{xp}" y="{py[e["id"]]+4:.1f}" text-anchor="middle">{esc(label)}</text></a>')
    for name in anames:
        p.append(f'<g class="rel-node arch" data-n="a:{esc(name)}"><circle cx="{xa}" cy="{ay[name]:.1f}" r="5"/><text x="{xa+14}" y="{ay[name]+4:.1f}">{esc(name)}</text></g>')
    return (f'<svg class="relations" viewBox="0 0 {W} {H}" role="img" '
            f'aria-label="Diagram linking each palazzo to its families and architects">{"".join(p)}</svg>')


# ---------------------------------------------------------------- anatomy

def anatomy_svg():
    """Generic palazzo: a façade (left) and a courtyard plan (right), drawn as switchable layers."""
    L = []

    def layer(name, inner):
        L.append(f'<g class="layer" data-layer="{name}">{inner}</g>')

    xs = [100, 180, 260, 340, 420]
    # ground line (always on)
    base_static = '<path class="d g" d="M30 470H530"/><path class="d" d="M60 470V90H460V470" style="opacity:0"/>'
    # base
    b = '<path class="d" d="M60 470V390H460V470Z"/>'
    for i, y in enumerate((410, 430, 450)):
        b += f'<path class="d soft" d="M60 {y}H460"/>'
        off = 25 * (i % 2)
        b += '<path class="d soft thin" d="' + "".join(f"M{x} {y-20}V{y}" for x in range(85 + off, 460, 50)) + '"/>'
    b += '<path class="d g" d="M235 470V430A25 25 0 0 1 285 430V470"/>'
    layer("base", b)
    # nobile
    n = '<path class="d" d="M60 390V260H460V390Z"/><path class="d soft" d="M60 270H460M60 382H460"/>'
    for x in xs:
        n += f'<path class="d" d="M{x-18} 372V318A18 18 0 0 1 {x+18} 318V372Z"/><path class="d soft" d="M{x-22} 378H{x+22}"/>'
    n += '<path class="d g" d="M236 380H284M240 380V372M260 380V372M280 380V372"/>'
    layer("nobile", n)
    # attic
    a = '<path class="d" d="M60 260V150H460V260Z"/>'
    for x in xs:
        a += f'<path class="d" d="M{x-14} 240V190H{x+14}V240Z"/>'
        a += f'<path class="d g" d="M{x-18} 188L{x} 174L{x+18} 188"/>' if xs.index(x) % 2 == 0 else f'<path class="d g" d="M{x-19} 188Q{x} 170 {x+19} 188"/>'
    layer("attic", a)
    # cornice
    c = '<path class="d g" d="M48 150H472M54 138H466M60 126H460"/><path class="d soft thin" d="' + "".join(f"M{x} 150V138" for x in range(66, 460, 16)) + '"/>'
    layer("cornice", c)
    # courtyard plan (right)
    ox, oy = 580, 130
    plan = f'<rect class="plan-block" x="{ox}" y="{oy}" width="320" height="340"/>'
    plan += f'<rect class="plan-court" x="{ox+80}" y="{oy+90}" width="160" height="160"/>'
    plan += f'<path class="d g" d="M{ox+130} {oy+340}V{oy+300}H{ox+190}V{oy+340}"/>'
    plan += f'<path class="d soft" d="M{ox+160} {oy+300}V{oy+250}"/>'
    plan += f'<rect class="plan-stair" x="{ox+36}" y="{oy+250}" width="40" height="60"/>'
    for i in range(6):
        plan += f'<path class="d soft thin" d="M{ox+36} {oy+256+i*9}H{ox+76}"/>'
    plan += f'<text class="plan-label" x="{ox+160}" y="{oy+174}" text-anchor="middle">courtyard</text>'
    plan += f'<text class="plan-label" x="{ox+160}" y="{oy+330}" text-anchor="middle">entrance</text>'
    plan += f'<text class="plan-label" x="{ox+56}" y="{oy+324}" text-anchor="middle">stair</text>'
    plan += f'<text class="plan-title" x="{ox+160}" y="{oy-14}" text-anchor="middle">Typical plan</text>'
    layer("court", plan)
    # loggia: a row of arches around the courtyard edge
    arches = ""
    for i in range(5):
        x = ox + 90 + i * 32
        arches += f'<path class="d" d="M{x} {oy+104}V{oy+94}A12 12 0 0 1 {x+24} {oy+94}V{oy+104}"/>'
    for i in range(5):
        y = oy + 112 + i * 26
        arches += f'<path class="d" d="M{ox+86} {y}H{ox+96}"/><path class="d" d="M{ox+224} {y}H{ox+234}"/>'
    layer("loggia", arches)
    facade_title = '<text class="plan-title" x="260" y="90" text-anchor="middle">Typical façade</text>'
    svg = (f'<svg class="anatomy" viewBox="0 0 920 520" role="img" aria-label="Generic palazzo façade and courtyard plan drawn in layers">'
           f'<rect class="anat-bg" width="920" height="520"/>{base_static}{facade_title}{"".join(L)}</svg>')
    return svg


# ---------------------------------------------------------------- method ladder

def ladder_svg():
    rungs = [("Established", "Sources agree, ideally including the institution itself", "established"),
             ("Interpretation", "A reading or attribution given by one source", "interpretation"),
             ("Disputed", "Sources disagree, and each is cited", "disputed"),
             ("Unknown", "Looked for and not found", "unknown")]
    p = []
    for i, (name, text, key) in enumerate(rungs):
        y = 20 + i * 78
        w = 560 - i * 70
        p.append(f'<g class="rung" style="--d:{i*0.15:.2f}s"><rect x="0" y="{y}" width="{w}" height="58" rx="3" style="fill:{CERT[key]}22;stroke:{CERT[key]}"/>'
                 f'<circle cx="30" cy="{y+29}" r="9" style="fill:{CERT[key]}"/>'
                 f'<text class="rung-t" x="56" y="{y+25}">{name}</text><text class="rung-s" x="56" y="{y+45}">{text}</text></g>')
    return f'<svg class="ladder" viewBox="0 0 580 340" role="img" aria-label="The four certainty labels used for claims">{"".join(p)}</svg>'


# ---------------------------------------------------------------- palace schemas

SCHEMA_FILL = {
    "palace": ("#f0cf85", "#b87717"), "palace2": ("#e6bd6a", "#b87717"), "gallery": ("#f6e4b8", "#a63a26"),
    "court": ("#f6f3ec", "#b87717"), "garden": ("#c9d8bd", "#3f6150"), "stair": ("#f1c1b0", "#a63a26"),
    "church": ("#e7d2cc", "#a63a26"), "street": ("#e9e5da", "#c6bfae"), "stucco": ("#a63a26", "#a63a26"),
    "colonnade": ("#f6e4b8", "#a63a26"), "tower": ("#d9b46a", "#7a5410"), "hill": ("#dfe0c8", "#a8aa84"),
    "fountain": ("#c9dde5", "#4d7a86"),
}


def _badge(x, y, n):
    return (f'<g class="sch-badge"><circle cx="{x}" cy="{y}" r="17"/>'
            f'<text x="{x}" y="{y+6}" text-anchor="middle">{n}</text></g>')


def schema_svg(spec, title):
    """A simplified, not-to-scale diagram built from a spec in content/schemas.json."""
    out = []
    badges = []
    for s in spec["shapes"]:
        t = s["t"]
        if t == "text":
            out.append(f'<text class="sch-note" x="{s["x"]}" y="{s["y"]}" text-anchor="{s.get("a","middle")}">{esc(s["s"])}</text>')
            continue
        k = s.get("k", "palace")
        fill, stroke = SCHEMA_FILL.get(k, SCHEMA_FILL["palace"])
        label, sub, n = s.get("label", ""), s.get("sub", ""), s.get("n")
        container = False
        if t == "rect":
            x, y, w, h = s["x"], s["y"], s["w"], s["h"]
            out.append(f'<rect class="sch-shape sch-{k}" x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}"/>')
            cx, cy = x + w / 2, y + h / 2
            bx, by = x + 18, y + 18
            tall = h > w * 1.6
            container = (k in ("palace", "garden", "hill", "church") and h >= 100 and not tall and label)
        elif t == "ellipse":
            cx, cy = s["cx"], s["cy"]
            out.append(f'<ellipse class="sch-shape sch-{k}" cx="{cx}" cy="{cy}" rx="{s["rx"]}" ry="{s["ry"]}" fill="{fill}" stroke="{stroke}"/>')
            bx, by = cx, cy - s["ry"] - 4
            tall = False
            container = False
        elif t == "circle":
            cx, cy = s["cx"], s["cy"]
            out.append(f'<circle class="sch-shape sch-{k}" cx="{cx}" cy="{cy}" r="{s["r"]}" fill="{fill}" stroke="{stroke}"/>')
            bx, by = cx, cy
            tall = False
        elif t == "poly":
            pts = s["pts"]
            out.append(f'<polygon class="sch-shape sch-{k}" points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="{fill}" stroke="{stroke}"/>')
            cx = s.get("lx") or sum(a for a, _ in pts) / len(pts)
            cy = s.get("ly") or sum(b for _, b in pts) / len(pts)
            bx, by = cx, cy
            tall = False
        elif t == "dot":
            out.append(f'<circle cx="{s["cx"]}" cy="{s["cy"]}" r="{s["r"]}" fill="{INK}"/>')
            continue
        else:
            continue
        if label and t == "rect" and container:
            out.append(f'<text class="sch-label" x="{x+22}" y="{y+40}" text-anchor="start">{esc(label)}</text>')
            if sub:
                out.append(f'<text class="sch-sub" x="{x+22}" y="{y+64}" text-anchor="start">{esc(sub)}</text>')
            bx, by = x + w - 22, y
        elif label and t != "circle":
            if tall:
                out.append(f'<text class="sch-label" transform="rotate(-90 {cx} {cy})" x="{cx}" y="{cy}" text-anchor="middle">{esc(label)}</text>')
            else:
                dy = -6 if sub else 6
                out.append(f'<text class="sch-label" x="{cx}" y="{cy+dy}" text-anchor="middle">{esc(label)}</text>')
                if sub:
                    out.append(f'<text class="sch-sub" x="{cx}" y="{cy+16}" text-anchor="middle">{esc(sub)}</text>')
        if n:
            badges.append(_badge(bx if t != "rect" else bx, by, n))
    return (f'<svg class="schema-svg" viewBox="0 0 1000 520" role="img" aria-label="{esc(title)}: simplified diagram, not to scale">'
            f'<rect width="1000" height="520" fill="#f6f3ec"/>{"".join(out)}{"".join(badges)}'
            f'</svg>')


# ---------------------------------------------------------------- timeline (HTML, readable on a phone)

def _span(e):
    yrs = [ev["year"] for ev in e["events"]] + [a for ev in e["events"] for a in ev["alts"]]
    return min(yrs), max(yrs)


def timeline_html(entries, y0=1400, y1=2000):
    rows = sorted(entries, key=lambda e: _span(e))

    def pct(y):
        return (y - y0) / (y1 - y0) * 100

    ticks = "".join(f'<span class="t{" first" if y == y0 else " last" if y == y1 else ""}" style="left:{pct(y):.2f}%">{y}</span>'
                    for y in range(y0, y1 + 1, 100))
    out = [f'<div class="tl"><div class="tl-axis" aria-hidden="true"><i></i><span class="ticks">{ticks}</span></div>']
    for e in rows:
        lo, hi = _span(e)
        cls = "open" if e["access"] == "open" else "closed"
        dots = "".join(
            f'<i class="tl-dot c-{ev["certainty"]}" style="left:{pct(ev["year"]):.2f}%" title="{ev["year"]}: {esc(ev["label"])}"></i>'
            for ev in e["events"])
        alts = "".join(f'<i class="tl-dot alt" style="left:{pct(a):.2f}%"></i>' for ev in e["events"] for a in ev["alts"])
        txt = " · ".join(
            f'<b>{" / ".join(str(y) for y in sorted([ev["year"]] + ev["alts"]))}</b> {esc(ev["label"])}'
            for ev in sorted(e["events"], key=lambda v: v["year"]))
        out.append(
            f'<a class="tl-row {cls}" href="palazzi/{e["id"]}.html"><span class="tl-name">{esc(e["title"])}</span>'
            f'<span class="tl-track"><i class="tl-bar" style="left:{pct(lo):.2f}%;width:{max(pct(hi) - pct(lo), 1.2):.2f}%"></i>{dots}{alts}</span>'
            f'<span class="tl-text">{txt}</span></a>')
    out.append("</div>")
    return "".join(out)


def ladder_html(e):
    items = []
    for ev in sorted(e["events"], key=lambda v: v["year"]):
        years = sorted([ev["year"]] + ev["alts"])
        yr = " / ".join(str(y) for y in years)
        note = f'<small>{esc(ev["note"])}</small>' if ev.get("note") else ""
        items.append(f'<li class="ev-{ev["certainty"]}"><b class="yr">{yr}</b><span class="dot"></span>'
                     f'<div><strong>{esc(ev["label"])}</strong>{note}</div></li>')
    return f'<ol class="ladder-list">{"".join(items)}</ol>'


# ---------------------------------------------------------------- family trees

def _wrap(text, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if len(t) <= width or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def tree_svg(dyn):
    """A genealogy laid out top to bottom, two nodes a row at most, so it fits a phone."""
    W, NW, GAP, PAD = 560, 252, 24, 26
    rows = {}
    for p in dyn["people"]:
        rows.setdefault(p["row"], []).append(p)

    claimed = dyn.get("claimed")
    lines = []          # visual lines: list of people
    if claimed:
        lines.append([{"id": "__claimed", "claimed": True, "name": claimed["label"],
                       "dates": "", "role": claimed["sub"], "of": [], "kind": "direct"}])
    for r in sorted(rows):
        group = rows[r]
        for i in range(0, len(group), 2):
            lines.append(group[i:i + 2])

    # measure
    box, y = {}, PAD
    placed = []
    for ln in lines:
        heights = []
        for p in ln:
            nm = _wrap(p["name"], 22)[:2]
            ro = _wrap(p.get("role", ""), 28)[:4] if p.get("role") else []
            h = 16 + len(nm) * 25 + (20 if p.get("dates") else 0) + len(ro) * 19 + 14
            heights.append((p, nm, ro, h))
        hmax = max(h for _, _, _, h in heights)
        n = len(ln)
        total = n * NW + (n - 1) * GAP
        x0 = (W - total) / 2
        for k, (p, nm, ro, h) in enumerate(heights):
            x = x0 + k * (NW + GAP)
            box[p["id"]] = (x, y, NW, hmax)
            placed.append((p, nm, ro, x, y, hmax))
        y += hmax + 46
    H = y - 46 + PAD

    parts = [f'<svg class="tree" viewBox="0 0 {W} {int(H)}" role="img" '
             f'aria-label="Family tree of the {esc(dyn["name"])}">']

    # edges first, so the boxes sit on top
    for p, _, _, x, yy, h in placed:
        for o in p.get("of", []):
            if o not in box:
                continue
            px, py, pw, ph = box[o]
            x1, y1 = px + pw / 2, py + ph
            x2, y2 = x + NW / 2, yy
            cls = "tedge " + {"later": "later", "nephew": "nephew"}.get(p.get("kind"), "direct")
            mid = (y1 + y2) / 2
            parts.append(f'<path class="{cls}" d="M{x1:.0f} {y1:.0f}C{x1:.0f} {mid:.0f} '
                         f'{x2:.0f} {mid:.0f} {x2:.0f} {y2:.0f}"/>')
    for p, _, _, x, yy, h in placed:
        sp = p.get("spouse")
        if sp and sp in box:
            sx, sy, sw, sh = box[sp]
            a, b = sorted([(x, x + NW), (sx, sx + sw)])
            if a[1] <= b[0]:
                cy = yy + h / 2
                parts.append(f'<path class="tmar" d="M{a[1]:.0f} {cy - 3:.0f}H{b[0]:.0f}"/>')
                parts.append(f'<path class="tmar" d="M{a[1]:.0f} {cy + 3:.0f}H{b[0]:.0f}"/>')
                parts.append(f'<text class="tmarl" x="{(a[1] + b[0]) / 2:.0f}" y="{cy - 10:.0f}" '
                             f'text-anchor="middle">m.</text>')

    for p, nm, ro, x, yy, h in placed:
        cl = "tnode" + (" claimed" if p.get("claimed") else "")
        parts.append(f'<g class="{cl}">')
        parts.append(f'<rect x="{x:.0f}" y="{yy:.0f}" width="{NW}" height="{h:.0f}" rx="5"/>')
        if p.get("pal"):
            parts.append(f'<circle class="tpal" cx="{x + NW - 15:.0f}" cy="{yy + 15:.0f}" r="5"/>')
        ty = yy + 16 + 18
        for line in nm:
            parts.append(f'<text class="tname" x="{x + 14:.0f}" y="{ty:.0f}">{esc(line)}</text>')
            ty += 25
        if p.get("dates"):
            parts.append(f'<text class="tdates" x="{x + 14:.0f}" y="{ty:.0f}">{esc(p["dates"])}</text>')
            ty += 20
        for line in ro:
            parts.append(f'<text class="trole" x="{x + 14:.0f}" y="{ty:.0f}">{esc(line)}</text>')
            ty += 19
        parts.append('</g>')
    parts.append('</svg>')
    return "".join(parts)


# ---------------------------------------------------------------- the hills

def fmt_year(y, circa=False):
    c = "c. " if circa else ""
    if y < 0:
        return f"{c}{-y} BC"
    if y < 500:
        return f"{c}AD {y}"
    return f"{c}{y}"


HILL_ERAS = [(-10000, -509, "Before the Republic"), (-509, -27, "Republic"), (-27, 476, "Empire"),
             (476, 1400, "Middle Ages"), (1400, 1800, "Renaissance and Baroque"), (1800, 3000, "Modern Rome")]


def hill_era(y):
    for a, b, name in HILL_ERAS:
        if a <= y < b:
            return name
    return HILL_ERAS[-1][2]


def colli_map_svg(hills, mp, root="", selected=None, mini=False):
    """An illustrated relief map: each hill drawn as nested contour rings, the Tiber, a few landmarks."""
    b = mp["colliBounds"]
    W = 900
    kx = 83.0 * 1000  # metres per degree of longitude at Rome
    ky = 111.0 * 1000
    H = round(W * (b["latMax"] - b["latMin"]) * ky / ((b["lonMax"] - b["lonMin"]) * kx))
    sx = W / ((b["lonMax"] - b["lonMin"]) * kx)  # px per metre

    def P(lon, lat):
        return ((lon - b["lonMin"]) / (b["lonMax"] - b["lonMin"]) * W,
                (b["latMax"] - lat) / (b["latMax"] - b["latMin"]) * H)

    river = _smooth([P(lo, la) for lo, la in mp["colliRiver"]])
    p = [f'<defs><pattern id="hatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">'
         f'<path d="M0 0V7" class="hatch"/></pattern></defs>',
         f'<rect class="cm-bg" width="{W}" height="{H}"/>']
    for gx in range(0, W + 1, 90):
        p.append(f'<path class="cm-grid" d="M{gx} 0V{H}"/>')
    for gy in range(0, H + 1, 90):
        p.append(f'<path class="cm-grid" d="M0 {gy}H{W}"/>')
    p.append(f'<path class="cm-river-wide" d="{river}"/><path class="cm-river" d="{river}"/>'
             f'<path id="cm-rp" d="{river}" fill="none" stroke="none"/>'
             f'<text class="cm-water" dy="-9"><textPath href="#cm-rp" startOffset="24%">TEVERE</textPath></text>')
    by_id = {h["id"]: h for h in hills}
    order = sorted(hills, key=lambda h: -mp["colli"][h["id"]]["rx"] * mp["colli"][h["id"]]["ry"])
    labels = []
    for h in order:
        g = mp["colli"][h["id"]]
        cx, cy = P(*g["c"])
        rx, ry = g["rx"] * sx, g["ry"] * sx
        cls = "hill " + h["group"]
        if selected == h["id"]:
            cls += " sel"
        elif selected:
            cls += " dim"
        rings = []
        for k, f_ in enumerate((1.0, 0.74, 0.5, 0.27)):
            rings.append(f'<ellipse class="ring r{k}" rx="{rx*f_:.1f}" ry="{ry*f_:.1f}"/>')
        hatch = f'<ellipse class="hatched" rx="{rx:.1f}" ry="{ry:.1f}" fill="url(#hatch)"/>'
        p.append(f'<a class="{cls}" href="{root}colli/{h["id"]}.html" data-id="{h["id"]}" '
                 f'aria-label="{esc(h["title"])}"><title>{esc(h["title"])} · {esc(h["italian"])}</title>'
                 f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({g["rot"]})">{hatch}{"".join(rings)}</g></a>')
        lx, ly = cx + g["lab"][0], cy + g["lab"][1]
        n = h["order"]
        labels.append(f'<a class="hill-lab {h["group"]}{" sel" if selected == h["id"] else ""}{" dim" if selected and selected != h["id"] else ""}" '
                      f'href="{root}colli/{h["id"]}.html" tabindex="-1" aria-hidden="true">'
                      f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="middle">{esc(h["italian"].replace("Colle ", "").upper())}</text>'
                      f'<text class="n" x="{lx:.1f}" y="{ly + 17:.1f}" text-anchor="middle">{"I II III IV V VI VII".split()[n - 1] if n <= 7 else "·"}</text></a>')
    if not mini:
        for lm in mp["colliLandmarks"]:
            x, y = P(lm["lon"], lm["lat"])
            p.append(f'<g class="cm-lm"><rect x="{x-3.5:.1f}" y="{y-3.5:.1f}" width="7" height="7" transform="rotate(45 {x:.1f} {y:.1f})"/>'
                     f'<text x="{x+9:.1f}" y="{y+4:.1f}">{esc(lm["name"])}</text></g>')
    p.extend(labels)
    p.append(f'<g class="cm-north" transform="translate({W-40} 46)"><path d="M0 14L-7 -4H7Z"/><text y="30" text-anchor="middle">N</text></g>')
    bar = 500 * sx
    p.append(f'<g class="cm-scale" transform="translate(30 {H-30})"><path d="M0 0H{bar:.1f}M0 -5V5M{bar:.1f} -5V5"/>'
             f'<text x="{bar/2:.1f}" y="-9" text-anchor="middle">500 m, roughly</text></g>')
    return (f'<svg class="colli-map{" mini" if mini else ""}" viewBox="0 0 {W} {H}" role="img" '
            f'aria-label="Illustrated map of the hills of Rome">{"".join(p)}</svg>')


_BRK = [(-1600, 0.0), (-500, 0.14), (0, 0.30), (500, 0.44), (1000, 0.56), (1500, 0.68), (2030, 1.0)]


def _tx(y):
    for (a, fa), (b, fb) in zip(_BRK, _BRK[1:]):
        if y <= b:
            return fa + (max(y, a) - a) / (b - a) * (fb - fa)
    return 1.0


def colli_band_html(hills):
    """Every hill on one shared timeline, one lane each; a dot per dated event."""
    ticks = "".join(f'<span class="tk" style="left:{_tx(y)*100:.2f}%">{fmt_year(y) if y else "AD 1"}</span>'
                    for y in (-1500, -500, 0, 500, 1000, 1500, 2000))
    rows = []
    for h in hills:
        evs = sorted(h["events"], key=lambda e: e["year"])
        first = _tx(evs[0]["year"])
        dots = "".join(
            f'<button type="button" class="bd k-{e["kind"]}" style="left:{_tx(e["year"])*100:.2f}%" '
            f'data-y="{esc(fmt_year(e["year"], e.get("circa")))}" data-l="{esc(e["label"])}" data-h="{esc(h["title"])}" '
            f'aria-label="{esc(fmt_year(e["year"], e.get("circa")))}: {esc(e["label"])}"></button>' for e in evs)
        rows.append(f'<li class="lane {h["group"]}"><a class="ln" href="colli/{h["id"]}.html">{esc(h["italian"])}</a>'
                    f'<div class="track"><span class="life" style="left:{first*100:.2f}%"></span>{dots}</div></li>')
    return (f'<div class="band"><div class="band-axis">{ticks}</div><ol class="lanes">{"".join(rows)}</ol>'
            f'<p class="band-read" aria-live="polite">Tap a dot to read what happened.</p>'
            f'<ul class="band-key"><li><i class="k-built"></i>Built</li><li><i class="k-lost"></i>Lost or destroyed</li>'
            f'<li><i class="k-people"></i>People</li><li><i class="k-event"></i>Events</li></ul></div>')


KIND_WORD = {"built": "Built", "lost": "Lost", "people": "People", "event": "Event"}


def colli_timeline_html(h):
    out, era = [], None
    for e in sorted(h["events"], key=lambda v: v["year"]):
        er = hill_era(e["year"])
        if er != era:
            out.append(f'<li class="era"><span>{esc(er)}</span></li>')
            era = er
        alts = "".join(f" / {fmt_year(a)}" for a in e.get("alts", []))
        out.append(f'<li class="tev k-{e["kind"]} ev-{e["certainty"]}"><b class="ty">{esc(fmt_year(e["year"], e.get("circa")))}{esc(alts)}</b>'
                   f'<span class="tdot"></span><div><span class="tk">{KIND_WORD[e["kind"]]}</span>'
                   f'<strong><a href="#claim-{e["claim"]}">{esc(e["label"])}</a></strong></div></li>')
    return f'<ol class="htl">{"".join(out)}</ol>'
