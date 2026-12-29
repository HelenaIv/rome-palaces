"""Ukrainian version of the site.

How it works
- content/uk/strings/*.json hold {"English text": "Ukrainian text"}. One map for everything:
  frontmatter strings, JSON data (captions, families, anatomy, plans) and the words of the
  interface found in the built pages. A string with no translation stays in English.
- content/uk/bodies/<palazzi|ville|colli>/<id>.md hold the translated stories (markdown only,
  same {{c:...}} and {{img:...}} markers as the English).
- build.py renders the site twice: English into public/, Ukrainian into public/uk/.
  After rendering, postprocess() translates the interface text left in each Ukrainian page
  and adds the language switch to every page in both languages.
"""
import html as _html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UK = ROOT / "content" / "uk"
SITE_URL = json.loads((ROOT / "site.json").read_text(encoding="utf-8"))["url"].rstrip("/") + "/"

SKIP_KEYS = {"id", "claim", "certainty", "source", "sources", "href", "access", "kind", "group", "status",
             "maps", "file", "url", "page", "flickr", "license", "license_url", "author", "checked",
             "palazzo", "family", "locator", "consulted", "accessed", "publisher", "title_src", "src",
             "img", "image", "portrait", "arms", "entry", "entries", "link", "ref", "sortYear", "year",
             "years_raw", "parent", "parents", "spouse", "children", "dynasty", "by", "ids", "k", "t", "a"}

_MAP = None


def strings():
    global _MAP
    if _MAP is None:
        _MAP = {}
        d = UK / "strings"
        if d.exists():
            for f in sorted(d.glob("*.json")):
                _MAP.update(json.loads(f.read_text(encoding="utf-8")))
    return _MAP


def tr(s):
    if not isinstance(s, str):
        return s
    m = strings()
    if s in m:
        return m[s]
    st = s.strip()
    if st and st in m:
        return s.replace(st, m[st])
    for rx, rep in _PAT:
        if st and rx.match(st):
            return s.replace(st, rx.sub(rep, st))
    if ", " in st and all(p in m or any(rx.match(p) for rx, _ in _PAT) for p in st.split(", ")):
        return s.replace(st, ", ".join(tr(p) for p in st.split(", ")))
    return s


def deep(obj, key=None):
    """Translate every string value of a data structure, leaving ids, links and file names alone."""
    if key in SKIP_KEYS:
        return obj
    if isinstance(obj, dict):
        return {k: deep(v, k) for k, v in obj.items()}
    if isinstance(obj, list):
        return [deep(v, key) for v in obj]
    return tr(obj)


def entry(e, folder):
    """Ukrainian copy of a palazzo, villa or hill: translated fields and, if present, translated story."""
    out = deep({k: v for k, v in e.items() if k != "_body"})
    out["_body"] = e["_body"]
    p = UK / "bodies" / folder / f'{e["id"]}.md'
    if p.exists():
        out["_body"] = p.read_text(encoding="utf-8")
    out["_en_title"] = e["title"]
    return out


# ------------------------------------------------------------------ built pages

PATTERNS = [
    # (regex on a whole text node, replacement)
    (r"^(\d+) BC$", r"\1 до н. е."),
    (r"^c\. (\d+) BC$", r"бл. \1 до н. е."),
    (r"^AD (\d+)$", r"\1 н. е."),
    (r"^c\. AD (\d+)$", r"бл. \1 н. е."),
    (r"^c\. (\d+)$", r"бл. \1"),
    (r"^(\d+)(st|nd|rd|th) century$", r"\1 століття"),
    (r"^(\d+)(st|nd|rd|th) century BC$", r"\1 століття до н. е."),
    (r"^(\d+) listed$", r"\1 у списку"),
    (r"^(\d+) places?$", r"\1 місць"),
    (r"^(\d+) palazzi$", r"\1 палаців"),
    (r"^(\d+) of (\d+) palazzi$", r"\1 з \2 палаців"),
    (r"^(\d+) villas, houses and castles$", r"\1 вілл, будинків і замків"),
    (r"^(\d+) hills$", r"\1 пагорбів"),
    (r"^(\d+) families$", r"\1 родин"),
    (r"^(.+) · accessed (\d{4}-\d\d-\d\d) · cited by( –)?$", r"\1 · переглянуто \2 · посилання:\3"),
    (r"^(\d+) villas?$", r"\1 вілл"),
    (r"^(\d+) of (\d+) places$", r"\1 з \2 місць"),
    (r"^(\d+) claims?$", r"\1 тверджень"),
    (r"^(\d+) sources?$", r"\1 джерел"),
    (r"^(\d+) photos?$", r"\1 фото"),
    (r"^(\d+) photographs$", r"\1 фотографій"),
    (r"^(\d+) generations$", r"\1 поколінь"),
    (r"^(\d+) people$", r"\1 осіб"),
    (r"^(\d+) events?$", r"\1 подій"),
    (r"^(\d+) buildings?$", r"\1 будівель"),
    (r"^b\. (\d+)$", r"нар. \1"),
    (r"^d\. (\d+)$", r"пом. \1"),
]
_PAT = [(re.compile(a), b) for a, b in PATTERNS]
ATTRS = ("alt", "aria-label", "title", "placeholder", "content", "data-l", "data-h", "data-title",
         "data-area", "data-visit", "data-cap", "data-y")
SUFFIXES = [(" – Palazzi of Rome", " – Палаци Риму")]
PREFIXES = [
    ("Open photo larger: ", "Відкрити фото: "),
    ("Open larger: ", "Відкрити більше: "),
    ("Want to go: ", "Хочу побачити: "),
    ("Photo: ", "Фото: "),
    ("Earliest date here: ", "Найраніша дата тут: "),
    ("Claimed ancestor: ", "Легендарний предок: "),
]


def _t_text(s):
    st = s.strip()
    if not st or not re.search(r"[A-Za-z]", st):
        return s
    m = strings()
    if st in m:
        return s.replace(st, m[st])
    raw = re.sub(r"\s+", " ", _html.unescape(st))
    if raw in m:
        return s.replace(st, _html.escape(m[raw], quote=False))
    if " · " in raw:
        parts = [_t_text(x) for x in raw.split(" · ")]
        if parts != raw.split(" · "):
            return s.replace(st, _html.escape(" · ".join(parts), quote=False))
    for rx, rep in _PAT:
        if rx.match(raw):
            return s.replace(st, rx.sub(rep, raw))
    for suf, rep in SUFFIXES:
        if raw.endswith(suf) and raw != suf:
            head = raw[: -len(suf)]
            return s.replace(st, _html.escape(m.get(head, head) + rep, quote=False))
    if ", " in raw:
        t = tr(raw)
        if t != raw:
            return s.replace(st, _html.escape(t, quote=False))
    for a, b in PREFIXES:
        if raw.startswith(a):
            rest = raw[len(a):]
            return s.replace(st, _html.escape(b + _t_text(rest), quote=False))
    return s


def _t_attr(m):
    name, q, val = m.group(1), m.group(2), m.group(3)
    raw = _html.unescape(val)
    new = _t_text(raw)
    if new == raw:
        return m.group(0)
    return f'{name}={q}{_html.escape(new, quote=True)}{q}'


_TAG = re.compile(r"(<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)", re.S)
_ATTR = re.compile(r'\b(%s)=(")([^"]*)"' % "|".join(re.escape(a) for a in ATTRS))


def translate_html(doc):
    parts = _TAG.split(doc)
    out = []
    for p in parts:
        if not p:
            continue
        if p.startswith("<script") or p.startswith("<style"):
            out.append(p)
        elif p.startswith("<"):
            out.append(_ATTR.sub(_t_attr, p))
        else:
            out.append(_t_text(p))
    return "".join(out)


_KEEP = re.compile(r"(<ul class=\"cites\">.*?</ul>|<small>[^<]*(?:<a [^>]*>[^<]*</a>[^<]*)*</small>|<li class=\"src[^\"]*\".*?</li>)", re.S)


def leftovers(doc):
    """English text still visible in a Ukrainian page (for checking). Source titles and photo credits stay in their own language."""
    found = []
    doc = _KEEP.sub("", doc)
    for p in _TAG.split(doc):
        if p and not p.startswith("<"):
            st = _html.unescape(p.strip())
            if re.search(r"[A-Za-z]{3,}", st) and not re.search(r"[А-Яа-яІіЇїЄєҐґ]", st):
                found.append(st)
    return found


def switch(rel, lang):
    """Language switch for the page at dist-relative path rel (e.g. 'palazzi/x.html')."""
    depth = rel.count("/")
    if lang == "uk":
        return '<a class="lang-sw" href="%s%s" hreflang="en" lang="en" title="English">EN</a>' % ("../" * (depth + 1), rel)
    return '<a class="lang-sw" href="%suk/%s" hreflang="uk" lang="uk" title="Українською">УКР</a>' % ("../" * depth, rel)


def postprocess(path, rel, lang, base_url=SITE_URL):
    doc = path.read_text(encoding="utf-8")
    if lang == "uk":
        doc = translate_html(doc)
        doc = doc.replace('<html lang="en">', '<html lang="uk">', 1)
    page = "" if rel == "index.html" else rel
    here = base_url + ("uk/" if lang == "uk" else "") + page
    title = re.search(r"<title>(.*?)</title>", doc, re.S).group(1)
    desc = re.search(r'<meta name="description" content="([^"]*)"', doc).group(1)
    img = re.search(r'<img src="(https://[^"]+)"', doc)
    alt = (f'<link rel="canonical" href="{here}"><link rel="alternate" hreflang="en" href="{base_url}{page}">'
           f'<link rel="alternate" hreflang="uk" href="{base_url}uk/{page}"><link rel="alternate" hreflang="x-default" href="{base_url}{page}">\n'
           f'<meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">'
           f'<meta property="og:url" content="{here}"><meta property="og:locale" content="{"uk_UA" if lang == "uk" else "en_GB"}">'
           + (f'<meta property="og:image" content="{img.group(1)}"><meta name="twitter:card" content="summary_large_image">' if img else ""))
    doc = doc.replace("</title>", "</title>\n" + alt, 1)
    doc = doc.replace("<!--LANG-->", switch(rel, lang), 1)
    path.write_text(doc, encoding="utf-8")
    return leftovers(doc) if lang == "uk" else []
