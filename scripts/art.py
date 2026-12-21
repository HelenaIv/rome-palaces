"""Original SVG drawings for the Rome palazzi field guide.

Everything here is drawn from scratch. The drawings are decorative or explanatory:
none is a survey, an elevation or a plan of a real building, and the pages say so.
"""
import html
import math

INK = "#231a15"
GOLD = "#c0562c"
SAND = "#e2d4ba"
STONE = "#9a7b55"
OPEN = "#2f6b4a"
CLOSED = "#7a2f4a"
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
    return ('<svg viewBox="0 0 40 35" aria-hidden="true"><path d="M3 31V9h34v22M1 9h38M3 31h34'
            'M9 31V20a4.5 4.5 0 0 1 9 0v11M22 31V20a4.5 4.5 0 0 1 9 0v11M7 5h26"/></svg>')


# ---------------------------------------------------------------- hero

def hero_svg():
    parts = []
    X0, X1 = 110, 650
    xs = [164, 272, 380, 488, 596]
    parts.append('<circle class="sun" cx="590" cy="150" r="82"/>')
    parts.append('<circle class="sun-ring" cx="590" cy="150" r="100"/>')
    # dome behind the roofline
    parts.append(d("M236 176V138A64 64 0 0 1 364 138V176", 0.5, "d soft"))
    parts.append(d("M250 176V142M268 176V128M300 176V124M332 176V128M350 176V142", 0.7, "d soft thin"))
    parts.append(d("M282 82V62M318 82V62M276 62H324M300 62V36M293 46H307", 0.9, "d soft"))
    # stone pines at both edges
    for x, h, dl in ((44, 1.0, 0.2), (714, 0.86, 0.4)):
        top = 470 - 170 * h
        parts.append(d(f"M{x} 600C{x-5} {540-40*h:.0f} {x+7} {top+60:.0f} {x} {top:.0f}", dl, "d soft"))
        w = 46 * h
        parts.append(d(f"M{x-w:.0f} {top+22:.0f}Q{x-w*0.85:.0f} {top-30*h:.0f} {x} {top-34*h:.0f}"
                       f"Q{x+w*0.85:.0f} {top-30*h:.0f} {x+w:.0f} {top+22:.0f}"
                       f"Q{x} {top+4:.0f} {x-w:.0f} {top+22:.0f}Z", dl + 0.2, "d soft"))
    parts.append(d("M20 600H740", 0.1, "d g"))
    # the façade hides everything behind it
    parts.append(f(f"M{X0} 600V176H{X1}V600Z", 0.0, "fill wall"))
    # rusticated base
    parts.append(d(f"M{X0} 600V500H{X1}V600", 0.3))
    for i, y in enumerate((520, 540, 560, 580)):
        parts.append(d(f"M{X0} {y}H{X1}", 0.4 + i * 0.05, "d soft"))
        off = 27 * (i % 2)
        joints = "".join(f"M{x} {y-20}V{y}" for x in range(X0 + 27 + off, X1, 54))
        parts.append(d(joints, 0.5 + i * 0.05, "d soft thin"))
    parts.append(d("M352 600V548A28 28 0 0 1 408 548V600", 0.8, "d g"))
    # piano nobile with arched windows and a central balcony
    parts.append(d(f"M{X0} 500V330H{X1}V500", 0.9))
    parts.append(d(f"M{X0} 330H{X1}M{X0} 340H{X1}M{X0} 492H{X1}", 1.0, "d soft"))
    for i, x in enumerate(xs):
        dl = 1.1 + i * 0.12
        win = "M%d 470V402A28 28 0 0 1 %d 402V470Z" % (x - 28, x + 28)
        parts.append(f(win, dl, "fill glass"))
        parts.append(d(win, dl))
        parts.append(d("M%d 478H%d" % (x - 34, x + 34), dl + 0.05, "d soft"))
        parts.append(d("M%d 478V470M%d 478V470M%d 478V470" % (x - 18, x, x + 18), dl + 0.1, "d soft thin"))
    parts.append(d("M344 478H416V466M344 466V478", 1.7, "d g"))
    for x in (218, 326, 434, 542):
        parts.append(d(f"M{x-4} 492V340M{x+4} 492V340", 1.3, "d soft"))
    # upper floor
    parts.append(d(f"M{X0} 330V200H{X1}V330", 1.5))
    for i, x in enumerate(xs):
        dl = 1.6 + i * 0.1
        win = "M%d 312V252H%d V312Z" % (x - 20, x + 20)
        parts.append(f(win, dl, "fill glass"))
        parts.append(d(win, dl))
        if i % 2 == 0:
            parts.append(d("M%d 250L%d 228L%d 250" % (x - 26, x, x + 26), dl + 0.05, "d g"))
        else:
            parts.append(d("M%d 250Q%d 216 %d 250" % (x - 26, x, x + 26), dl + 0.05, "d g"))
    # cornice with brackets
    parts.append(d(f"M{X0-14} 200H{X1+14}M{X0-8} 188H{X1+8}M{X0-2} 176H{X1+2}", 2.1, "d g"))
    brackets = "".join(f"M{x} 200V188" for x in range(X0 + 6, X1, 18))
    parts.append(d(brackets, 2.3, "d soft thin"))
    # altana (roof belvedere)
    parts.append(f("M352 176V128H408V176Z", 2.4, "fill wall"))
    parts.append(d("M352 176V128H408V176", 2.5))
    parts.append(d("M346 128H414M352 128L380 100 408 128", 2.6, "d g"))
    parts.append(d("M362 176V150A8 8 0 0 1 378 150V176M382 176V150A8 8 0 0 1 398 150V176", 2.7, "d soft"))
    for i, (x, y) in enumerate(((470, 70), (505, 46), (440, 36))):
        parts.append(f'<path class="bird" style="--b:{i*1.3:.1f}s" d="M{x} {y}q8 -9 16 0q8 -9 16 0"/>')
    return (f'<svg class="hero-art" viewBox="0 0 760 640" role="img" '
            f'aria-label="Original line drawing of a palazzo with an arcaded piano nobile, a dome and stone pines">'
            f'{"".join(parts)}</svg>')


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

def _proj(mp, lon, lat, W=900, H=600):
    b = mp["bounds"]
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


def map_svg(entries, mp, root="", selected=None, mini=False):
    W, H = 900, 600
    nums = {e["id"]: i + 1 for i, e in enumerate(entries)}
    pos = {}
    for e in entries:
        lon, lat = mp["palazzi"][e["id"]]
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
                if dist < 30:
                    k = (30 - dist) / 2
                    ux, uy = dx / dist, dy / dist
                    a[0] -= ux * k; a[1] -= uy * k
                    b[0] += ux * k; b[1] += uy * k
                    moved = True
        if not moved:
            break
    river = [_proj(mp, lo, la, W, H) for lo, la in mp["river"]]
    rpath = _smooth(river)
    parts = [f'<rect class="map-bg" width="{W}" height="{H}"/>']
    for gx in range(0, W + 1, 100):
        parts.append(f'<path class="map-grid" d="M{gx} 0V{H}"/>')
    for gy in range(0, H + 1, 100):
        parts.append(f'<path class="map-grid" d="M0 {gy}H{W}"/>')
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
        parts.append(f'<text class="map-label" x="{x+dx:.1f}" y="{y+dy:.1f}" text-anchor="{anchor}">{esc(lm["name"])}</text>')
    parts.append('<g class="map-north" transform="translate(850 44)"><path d="M0 14L-7 -4H7Z"/><text y="30" text-anchor="middle">N</text></g>')
    for e in entries:
        x, y = pos[e["id"]]
        cls = "mk open" if e["access"] == "open" else "mk closed"
        if selected == e["id"]:
            cls += " sel"
        elif selected:
            cls += " faded"
        title = f'{e["title"]}: {e["visit"]}'
        ring = '<circle class="pulse" r="12"/>' if selected == e["id"] else ""
        parts.append(
            f'<a class="{cls}" data-id="{e["id"]}" href="{root}palazzi/{e["id"]}.html" '
            f'transform="translate({x:.1f} {y:.1f})" aria-label="{esc(title)}">'
            f'<title>{esc(title)}</title>{ring}<g class="mkin"><circle class="dot" r="12"/><text y="4.5">{nums[e["id"]]}</text></g></a>')
    return (f'<svg class="map{" mini" if mini else ""}" viewBox="0 0 {W} {H}" role="img" '
            f'aria-label="Schematic map of central Rome with the palazzi marked">{"".join(parts)}</svg>')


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
        p.append(f'<a class="rel-node pal {cls}" data-n="p:{e["id"]}" href="palazzi/{e["id"]}.html"><rect x="{xp-78}" y="{py[e["id"]]-13:.1f}" width="156" height="26" rx="3"/><text x="{xp}" y="{py[e["id"]]+4:.1f}" text-anchor="middle">{esc(label)}</text></a>')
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
    "palace": ("#e2d4ba", "#9a7b55"), "palace2": ("#d9c6a3", "#9a7b55"), "gallery": ("#f3dcc3", "#c0562c"),
    "court": ("#fbf6ea", "#9a7b55"), "garden": ("#cfd9b8", "#6f8a4f"), "stair": ("#f0c9b4", "#c0562c"),
    "church": ("#dfd0dc", "#7a2f4a"), "street": ("#efe7d6", "#c9b891"), "stucco": ("#c0562c", "#c0562c"),
    "colonnade": ("#f3dcc3", "#c0562c"), "tower": ("#cdb48c", "#6d5230"), "hill": ("#d8cfae", "#b8a878"),
    "fountain": ("#cbdde0", "#4d7a86"),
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
            f'<rect width="1000" height="520" fill="#fbf6ea"/>{"".join(out)}{"".join(badges)}'
            f'</svg>')
