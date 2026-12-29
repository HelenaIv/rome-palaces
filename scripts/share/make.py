"""Draw the social sharing cards (1200x630) into site/share-en.jpg and site/share-uk.jpg.

Needs playwright and pillow; run by hand only when the design changes, then rebuild the site.
"""
import io
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
SITE = HERE.parents[1] / "site"
TEXT = {
    "en": ("Rome", "behind its doors", ["Palaces", "Villas", "Hills", "Families"], "Photo: Kent Wang, CC BY-SA 2.0"),
    "uk": ("Рим", "за дверима", ["Палаци", "Вілли", "Пагорби", "Родини"], "Фото: Kent Wang, CC BY-SA 2.0"),
}


def shutter(x, y, w, h):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#3f6150"/><rect x="{x+9}" y="{y+10}" width="{w-18}" height="{h-20}" fill="#36564a"/>'
    for part in range(2):
        top = y + 16 + part * (h / 2)
        for k in range(int((h / 2 - 26) // 13)):
            s += f'<path d="M{x+14} {top+k*13:.0f}H{x+w-14}" stroke="#274236" stroke-width="5"/><path d="M{x+14} {top+3+k*13:.0f}H{x+w-14}" stroke="#527a67" stroke-width="1.5"/>'
    return s


def card(lang):
    big, small, kinds, credit = TEXT[lang]
    L, T, W, H = 676, 142, 372, 420  # window opening
    dent = "".join(f'<rect x="{x}" y="34" width="13" height="15" fill="#f6f3ec"/>' for x in range(6, 1200, 28))
    svg = f'''<svg width="1200" height="630" style="position:absolute;inset:0">
<defs><radialGradient id="wall" cx=".25" cy=".1" r="1.1"><stop offset="0" stop-color="#f1c566"/><stop offset=".55" stop-color="#e4aa38"/><stop offset="1" stop-color="#cf8c20"/></radialGradient>
<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="#4a2a00" flood-opacity=".45"/></filter>
<radialGradient id="in" cx=".5" cy=".6" r=".8"><stop offset=".55" stop-color="#1c0f00" stop-opacity="0"/><stop offset="1" stop-color="#1c0f00" stop-opacity=".5"/></radialGradient></defs>
<rect width="1200" height="630" fill="url(#wall)"/>
<rect width="1200" height="24" fill="#f6f3ec"/><rect y="24" width="1200" height="8" fill="#d9d2c3"/>{dent}
<g filter="url(#sh)">{shutter(L-128, T-6, 108, H+14)}{shutter(L+W+20, T-6, 108, H+14)}
<path d="M{L-40} {T-18}L{L+W/2} {T-84}L{L+W+40} {T-18}Z" fill="#f6f3ec"/><path d="M{L-4} {T-27}L{L+W/2} {T-68}L{L+W+4} {T-27}Z" fill="#e3dccb"/>
<rect x="{L-20}" y="{T-18}" width="{W+40}" height="{H+30}" fill="#f6f3ec"/><rect x="{L-42}" y="{T+H+12}" width="{W+84}" height="18" fill="#f6f3ec"/></g>
<image href="colonna.jpg" x="{L}" y="{T}" width="{W}" height="{H}" preserveAspectRatio="xMidYMax slice"/>
<rect x="{L}" y="{T}" width="{W}" height="{H}" fill="url(#in)"/><rect x="{L}" y="{T}" width="{W}" height="{H}" fill="none" stroke="#5a3a10" stroke-opacity=".5" stroke-width="3"/>
</svg>'''
    kinds = "<i></i>".join(f"<span>{k}</span>" for k in kinds)
    fam = "Marcellus" if lang == "en" else "Forum"
    return f'''<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:Marcellus;src:url(../../site/marcellus-latin-400-normal.woff2)}}
@font-face{{font-family:Forum;src:url(forum-cyrillic-400-normal.woff2)}}
@font-face{{font-family:Figtree;font-weight:300 900;src:url(../../site/figtree-latin-wght-normal.woff2)}}
body{{margin:0;width:1200px;height:630px;position:relative;overflow:hidden;color:#1c1a17}}
.l{{position:absolute;left:52px;top:142px;width:452px;text-align:center}}
.p{{position:relative;background:#f6f3ec;border-radius:7px;padding:30px 0 34px;font-family:{fam};text-transform:uppercase;box-shadow:inset 0 0 0 5px #f6f3ec,inset 0 0 0 8px #1c1a17,0 14px 28px rgba(74,42,0,.42)}}
.p b{{display:block;font-weight:400;font-size:{'106' if lang == 'en' else '146'}px;line-height:1;letter-spacing:.04em}}
.p em{{display:block;font-style:normal;font-size:{'29' if lang == 'en' else '42'}px;letter-spacing:.16em;margin:14px -.16em 0 0}}
.p::before,.p::after{{content:"";position:absolute;top:50%;margin-top:-12px;width:24px;height:24px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#a9a397 70%);box-shadow:0 1px 3px rgba(0,0,0,.5)}}
.p::before{{left:20px}}.p::after{{right:20px}}
.k{{margin:32px -14px 0;font:700 25px Figtree,Inter,sans-serif;display:flex;justify-content:center;align-items:center;gap:11px;white-space:nowrap}}
.k i{{flex:none;width:7px;height:7px;background:#a63a26;transform:rotate(45deg)}}
.d{{display:inline-block;margin-top:28px;background:#a63a26;color:#fff;font:800 29px Figtree;padding:13px 28px;border-radius:7px}}
.c{{position:absolute;right:14px;bottom:8px;font:500 12px Figtree,Inter,sans-serif;color:#4a2f06}}
</style><body>{svg}<div class="l"><div class="p"><b>{big}</b><em>{small}</em></div><div class="k">{kinds}</div><div class="d">romatales.eu</div></div><div class="c">{credit}</div>'''


if __name__ == "__main__":
    with sync_playwright() as p:
        b = p.chromium.launch()
        for lang in TEXT:
            tmp = HERE / f"_{lang}.html"
            tmp.write_text(card(lang), encoding="utf-8")
            pg = b.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=1)
            pg.goto(tmp.as_uri())
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(300)
            Image.open(io.BytesIO(pg.screenshot())).convert("RGB").save(SITE / f"share-{lang}.jpg", quality=88, optimize=True, progressive=True)
            tmp.unlink()
        b.close()
