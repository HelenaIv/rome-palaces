"""Shared loading and validation for the Rome palazzi field guide.

Content lives in content/palazzi/<id>.md (YAML front matter plus a markdown body)
and content/sources.json. Body text cites claims with {{c:claim-id}} markers.
"""
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
ENTRIES = CONTENT / "palazzi"
VILLE = ENTRIES.parent / "ville"
COLLI = ENTRIES.parent / "colli"
HILL_STATUS = {"standing": "Standing", "ruin": "Ruins to see", "lost": "Gone"}
HILL_KINDS = {"built", "lost", "event", "people"}

ACCESS = {"open": "Open to the public", "not-open": "Not open"}
VISIT = [
    "Regular opening",
    "Booked timed entry",
    "Park open, casino by request",
    "Booked guided tours",
    "Limited days",
    "Special programs only",
    "No public visits",
]
CERTAINTY = {
    "established": "Established",
    "interpretation": "Interpretation",
    "disputed": "Disputed",
    "unknown": "Unknown",
}
STATUS = {
    "needs_source_check": "Source check pending",
    "needs_field_check": "Field check pending",
    "source_checked": "Source checked",
    "ready": "Ready",
}
REQUIRED = [
    "id", "title", "access", "visit", "eras", "sortYear", "built",
    "styles", "families", "architects", "area", "summary", "glance",
    "events", "claims", "sources",
]
REQUIRED_HEADINGS = []
# The project is about Rome only. Nothing from unrelated projects may appear.
BANNED_TERMS = ["crocoblock", "jetengine", "wordpress", "elementor", "crocobuilder"]

MARKER = re.compile(r"\{\{c:([a-z0-9-]+)\}\}")


def load_sources():
    data = json.loads((CONTENT / "sources.json").read_text(encoding="utf-8"))
    return {s["id"]: s for s in data["sources"]}, data


def load_map():
    return json.loads((CONTENT / "map.json").read_text(encoding="utf-8"))


def load_photos():
    return json.loads((CONTENT / "photos.json").read_text(encoding="utf-8"))


def load_anatomy():
    return json.loads((CONTENT / "anatomy.json").read_text(encoding="utf-8"))


def load_dynasties():
    path = CONTENT / "dynasties.json"
    return json.loads(path.read_text(encoding="utf-8"))["dynasties"] if path.exists() else []


def load_pictures():
    path = CONTENT / "pictures.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"portraits": [], "arms": []}


def load_schemas():
    path = CONTENT / "schemas.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"note": "", "schemas": {}}


def split_front_matter(text, name):
    if not text.startswith("---\n"):
        raise ValueError(f"{name}: missing front matter")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ValueError(f"{name}: front matter not closed")
    meta = yaml.safe_load(text[4:end])
    body = text[end + 5:].lstrip("\n")
    return meta, body


def load_entries(folder=None):
    entries = []
    for path in sorted((folder or ENTRIES).glob("*.md")):
        meta, body = split_front_matter(path.read_text(encoding="utf-8"), path.name)
        meta["_file"] = path.name
        meta["_body"] = body
        entries.append(meta)
    return entries


def era_order(label):
    m = re.match(r"(\d+)(?:st|nd|rd|th) century", label)
    return int(m.group(1)) if m else 99


def validate():
    errors, warnings = [], []
    sources, _ = load_sources()
    palazzi = load_entries()
    entries = palazzi + (load_entries(VILLE) if VILLE.exists() else [])
    seen_ids = set()

    for sid, s in sources.items():
        for key in ("title", "publisher", "url", "kind", "accessed"):
            if not s.get(key):
                errors.append(f"sources.json: {sid} missing {key}")
        if s.get("url") and not s["url"].startswith("https://"):
            errors.append(f"sources.json: {sid} url is not https")

    artwork_ids = {ph.get("id") for ph in load_photos()["photos"] if ph.get("kind") == "artwork"}
    for e in entries:
        name = e["_file"]
        for key in REQUIRED:
            if key not in e:
                errors.append(f"{name}: missing field '{key}'")
        if any(k not in e for k in REQUIRED):
            continue
        if e["id"] != Path(name).stem:
            errors.append(f"{name}: id '{e['id']}' does not match the file name")
        if e["id"] in seen_ids:
            errors.append(f"{name}: duplicate id")
        seen_ids.add(e["id"])
        if e["access"] not in ACCESS:
            errors.append(f"{name}: access must be one of {list(ACCESS)}")
        if e["visit"] not in VISIT:
            errors.append(f"{name}: visit must be one of {VISIT}")
        if e["access"] == "not-open" and e["visit"] == "Regular opening":
            errors.append(f"{name}: a not-open palazzo cannot have regular opening")
        if not isinstance(e["sortYear"], int):
            errors.append(f"{name}: sortYear must be an integer")
        for s in e.get("status", []):
            if s not in STATUS:
                errors.append(f"{name}: unknown status '{s}'")
        for era in e["eras"]:
            if era_order(era) == 99:
                errors.append(f"{name}: era '{era}' must look like '16th century'")
        for fam in e["families"]:
            if not (isinstance(fam, dict) and fam.get("name") and fam.get("role")):
                errors.append(f"{name}: each family needs name and role")
        for g in e["glance"]:
            if not (isinstance(g, dict) and g.get("label") and g.get("value")):
                errors.append(f"{name}: each glance item needs label and value")

        claim_ids = set()
        cited = set()
        for c in e["claims"]:
            cid = c.get("id")
            if not cid or cid in claim_ids:
                errors.append(f"{name}: missing or duplicate claim id '{cid}'")
            claim_ids.add(cid)
            if c.get("certainty") not in CERTAINTY:
                errors.append(f"{name}: claim {cid} has bad certainty")
            if not c.get("text"):
                errors.append(f"{name}: claim {cid} has no text")
            cites = c.get("citations") or []
            if not cites:
                errors.append(f"{name}: claim {cid} has no citation")
            if c.get("certainty") == "disputed" and len(cites) < 2:
                warnings.append(f"{name}: disputed claim {cid} cites fewer than two sources")
            for cit in cites:
                if cit.get("source") not in sources:
                    errors.append(f"{name}: claim {cid} cites unknown source '{cit.get('source')}'")
                if not cit.get("locator"):
                    errors.append(f"{name}: claim {cid} has a citation without locator")
                cited.add(cit.get("source"))


        for ev in e["events"]:
            if not isinstance(ev.get("year"), int):
                errors.append(f"{name}: event year must be an integer")
            if ev.get("claim") not in claim_ids:
                errors.append(f"{name}: event '{ev.get('label')}' points at unknown claim '{ev.get('claim')}'")
            if ev.get("certainty") not in CERTAINTY:
                errors.append(f"{name}: event '{ev.get('label')}' has bad certainty")
            if not all(isinstance(a, int) for a in ev.get("alts", [])):
                errors.append(f"{name}: event alts must be integers")
        for sid in e["sources"]:
            if sid not in sources:
                errors.append(f"{name}: lists unknown source '{sid}'")
        for sid in cited:
            if sid not in e["sources"]:
                errors.append(f"{name}: source '{sid}' is cited but not in its sources list")
        for sid in e["sources"]:
            if sid not in cited:
                warnings.append(f"{name}: source '{sid}' is listed but no claim cites it")

        body = e["_body"]
        used = set(MARKER.findall(body))
        for cid in used - claim_ids:
            errors.append(f"{name}: body cites undefined claim '{cid}'")
        for cid in claim_ids - used:
            warnings.append(f"{name}: claim '{cid}' is not cited in the body (it still appears under Evidence)")
        for iid in re.findall(r"\{\{img:([a-z0-9-]+)\}\}", body):
            if iid not in artwork_ids:
                errors.append(f"{name}: body uses unknown image '{iid}'")
        if body.count("\n## ") + (1 if body.lstrip().startswith("## ") else 0) < 3:
            errors.append(f"{name}: the story needs at least three '## ' sections")


    colli = load_entries(COLLI) if COLLI.exists() else []
    hill_ids = set()
    for h in colli:
        name = "colli/" + h["_file"]
        for key in ("id", "title", "italian", "latin", "group", "order", "tagline", "summary", "glance",
                    "events", "buildings", "related", "claims", "sources"):
            if key not in h:
                errors.append(f"{name}: missing field '{key}'")
        if any(k not in h for k in ("id", "claims", "events", "buildings", "sources")):
            continue
        if h["id"] != Path(h["_file"]).stem:
            errors.append(f"{name}: id does not match the file name")
        hill_ids.add(h["id"])
        if h.get("group") not in ("seven", "beyond"):
            errors.append(f"{name}: group must be seven or beyond")
        cids, cited = set(), set()
        for c in h["claims"]:
            cid = c.get("id")
            if not cid or cid in cids:
                errors.append(f"{name}: missing or duplicate claim id '{cid}'")
            cids.add(cid)
            if c.get("certainty") not in CERTAINTY:
                errors.append(f"{name}: claim {cid} has bad certainty")
            for cit in c.get("citations") or []:
                if cit.get("source") not in sources:
                    errors.append(f"{name}: claim {cid} cites unknown source '{cit.get('source')}'")
                if not cit.get("locator"):
                    errors.append(f"{name}: claim {cid} has a citation without locator")
                cited.add(cit.get("source"))
            if not c.get("citations"):
                errors.append(f"{name}: claim {cid} has no citation")
        for ev in h["events"]:
            if not isinstance(ev.get("year"), int):
                errors.append(f"{name}: event year must be an integer")
            if ev.get("claim") not in cids:
                errors.append(f"{name}: event '{ev.get('label')}' points at unknown claim")
            if ev.get("kind") not in HILL_KINDS or ev.get("certainty") not in CERTAINTY:
                errors.append(f"{name}: event '{ev.get('label')}' has bad kind or certainty")
        for b in h["buildings"]:
            if b.get("status") not in HILL_STATUS or b.get("claim") not in cids:
                errors.append(f"{name}: building '{b.get('name')}' has bad status or claim")
        for sid in cited - set(h["sources"]):
            errors.append(f"{name}: source '{sid}' is cited but not listed")
        for sid in set(h["sources"]) - cited:
            warnings.append(f"{name}: source '{sid}' is listed but not cited")
        used = set(MARKER.findall(h["_body"]))
        for cid in used - cids:
            errors.append(f"{name}: body cites undefined claim '{cid}'")
        for cid in cids - used:
            warnings.append(f"{name}: claim '{cid}' is not cited in the body")
        if h["_body"].count("\n## ") + (1 if h["_body"].lstrip().startswith("## ") else 0) < 3:
            errors.append(f"{name}: the story needs at least three '## ' sections")
        low = (h["_body"] + json.dumps([h["claims"], h["summary"]])).lower()
        for t in BANNED_TERMS:
            if t in low:
                errors.append(f"{name}: banned term '{t}'")
    seen_ids |= {"colle-" + x for x in hill_ids}

    mp = load_map()
    villa_ids = {e.get("id") for e in (load_entries(VILLE) if VILLE.exists() else [])}
    for e in entries:
        if e.get("id") in villa_ids:
            continue
        if e.get("id") not in mp["palazzi"]:
            errors.append(f"map.json: no position for '{e.get('id')}'")
    for sid in mp["palazzi"]:
        if sid not in seen_ids:
            errors.append(f"map.json: position for unknown entry '{sid}'")
    pids = set()
    for ph in load_photos()["photos"]:
        for key in ("id", "palazzo", "caption", "author", "license", "checked"):
            if not ph.get(key):
                errors.append(f"photos.json: '{ph.get('id')}' is missing '{key}'")
        if not (ph.get("file") or ph.get("url") or ph.get("flickr")):
            errors.append(f"photos.json: '{ph.get('id')}' needs a file (Commons) or a url")
        if ph.get("palazzo") not in seen_ids:
            errors.append(f"photos.json: '{ph.get('id')}' points to unknown entry '{ph.get('palazzo')}'")
        if ph.get("id") in pids:
            errors.append(f"photos.json: duplicate id '{ph.get('id')}'")
        pids.add(ph.get("id"))
    entry_claims = {e.get("id"): {c.get("id") for c in e.get("claims", [])} for e in entries}
    pics = load_pictures()
    por = {x["id"] for x in pics.get("portraits", [])}
    for x in pics.get("portraits", []) + pics.get("arms", []):
        for key in ("caption", "file", "author", "license", "checked"):
            if not x.get(key):
                errors.append(f"pictures.json: an entry is missing '{key}'")
    for d in load_dynasties():
        where = f"dynasties.json:{d['id']}"
        cl = {c["id"] for c in d["claims"]}
        pid = {p["id"] for p in d["people"]}
        for c in d["claims"]:
            if c["certainty"] not in CERTAINTY:
                errors.append(f"{where}: unknown certainty {c['certainty']}")
            for ci in c["citations"]:
                if ci["source"] not in sources:
                    errors.append(f"{where}: unknown source {ci['source']}")
        for s_ in d["sources"]:
            if s_ not in sources:
                errors.append(f"{where}: unknown source {s_}")
        for pp in d["people"]:
            if pp.get("claim") and pp["claim"] not in cl:
                errors.append(f"{where}: {pp['id']} cites unknown claim {pp['claim']}")
            if pp.get("pal") and pp["pal"] not in seen_ids:
                errors.append(f"{where}: {pp['id']} points to unknown entry {pp['pal']}")
            for o in pp["of"]:
                if o != "__claimed" and o not in pid:
                    errors.append(f"{where}: {pp['id']} has unknown parent {o}")
            if pp.get("spouse") and pp["spouse"] not in pid:
                errors.append(f"{where}: {pp['id']} has unknown spouse {pp['spouse']}")
        for g in d.get("gallery", []):
            if g not in por:
                errors.append(f"{where}: unknown portrait {g}")
        for f_ in d.get("facts", []):
            for m in MARKER.findall(f_):
                if m not in cl:
                    errors.append(f"{where}: a fact cites unknown claim {m}")
        for pal in d["palazzi"]:
            if pal not in seen_ids:
                errors.append(f"{where}: unknown palazzo {pal}")
        for m in MARKER.findall(d["body"]):
            if m not in cl:
                errors.append(f"{where}: body cites unknown claim {m}")
        if d.get("claimed") and d["claimed"]["claim"] not in cl:
            errors.append(f"{where}: claimed ancestor cites unknown claim")

    for sid, sp in load_schemas()["schemas"].items():
        if sid not in seen_ids:
            errors.append(f"schemas.json: unknown entry '{sid}'")
            continue
        for k in sp.get("key", []):
            if k.get("claim") not in entry_claims[sid]:
                errors.append(f"schemas.json: {sid} key cites unknown claim '{k.get('claim')}'")
        nums = {s["n"] for s in sp["shapes"] if s.get("n")}
        for k in sp.get("key", []):
            if k.get("n") and k["n"] not in nums:
                errors.append(f"schemas.json: {sid} key item {k['n']} has no numbered shape")
    for step in load_anatomy()["steps"]:
        for cit in step["citations"]:
            if cit["source"] not in sources:
                errors.append(f"anatomy.json: unknown source '{cit['source']}'")
    for path in list(CONTENT.rglob("*")) + list((ROOT / "scripts").glob("*.py")):
        if not path.is_file() or path.name == "rome.py":
            continue
        text = path.read_text(encoding="utf-8", errors="ignore").lower()
        for term in BANNED_TERMS:
            if term in text:
                errors.append(f"{path.relative_to(ROOT)}: contains '{term}', which does not belong in this project")
    return palazzi, errors, warnings


if __name__ == "__main__":
    _, errs, warns = validate()
    for w in warns:
        print("warning:", w)
    for e in errs:
        print("ERROR:", e)
    sys.exit(1 if errs else 0)
