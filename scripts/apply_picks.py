"""Replace the photo set of each place named in a picks folder.

Each picks file is <place-id>.json, a list of rows in display order (the first is the hero):
  ["fl", "<server>/<id>_<secret>", author, "licenses/by/2.0", flickr_user, photo_id, caption]
  ["us", "photo-<id>", author, "<unsplash-page-slug>", caption]
  ["cm", "<Commons file name>", author, "<licence short name>", caption]
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PHOTOS = ROOT / "content" / "photos.json"
CC = {"licenses/by/2.0": "CC BY 2.0", "licenses/by-sa/2.0": "CC BY-SA 2.0", "licenses/by/4.0": "CC BY 4.0",
      "licenses/by-sa/4.0": "CC BY-SA 4.0", "publicdomain/zero/1.0": "CC0", "publicdomain/mark/1.0": "Public domain"}
CMURL = {"CC BY-SA 3.0": "https://creativecommons.org/licenses/by-sa/3.0", "CC BY-SA 4.0": "https://creativecommons.org/licenses/by-sa/4.0",
         "CC BY 3.0": "https://creativecommons.org/licenses/by/3.0", "CC BY 4.0": "https://creativecommons.org/licenses/by/4.0",
         "CC BY 2.0": "https://creativecommons.org/licenses/by/2.0", "CC BY-SA 2.0": "https://creativecommons.org/licenses/by-sa/2.0",
         "CC0": "https://creativecommons.org/publicdomain/zero/1.0"}


def rows_to_photos(place, rows, date):
    out = []
    for i, r in enumerate(rows, 1):
        pid = f"{place}-p{i:02d}"
        if r[0] == "fl":
            _, base, author, lic, user, fid, cap = r
            out.append({"id": pid, "palazzo": place, "flickr": base, "source": "Flickr",
                        "page": f"https://www.flickr.com/photos/{user}/{fid}/", "caption": cap, "author": author,
                        "license": CC.get(lic, lic), "license_url": f"https://creativecommons.org/{lic}",
                        "checked": f"Licence read from the Flickr photo page and the photo looked at, {date}"})
        elif r[0] == "us":
            _, pidu, author, slug, cap = r
            out.append({"id": pid, "palazzo": place, "url": f"https://images.unsplash.com/{pidu}", "source": "Unsplash",
                        "page": f"https://unsplash.com/photos/{slug}", "caption": cap, "author": author,
                        "license": "Unsplash License", "license_url": "https://unsplash.com/license",
                        "checked": f"Free Unsplash photo, looked at before use, {date}"})
        elif r[0] == "cm":
            _, f, author, lic, cap = r
            out.append({"id": pid, "palazzo": place, "file": f, "caption": cap, "author": author, "license": lic,
                        "license_url": CMURL.get(lic, ""),
                        "checked": f"Licence read from the Commons API and the photo looked at, {date}"})
    return out


def main(folder, date):
    data = json.loads(PHOTOS.read_text(encoding="utf-8"))
    keep_art = [p for p in data["photos"] if p.get("kind") == "artwork"]
    rest = [p for p in data["photos"] if p.get("kind") != "artwork"]
    replaced = {}
    for f in sorted(Path(folder).glob("*.json")):
        place = f.stem
        rows = json.loads(f.read_text(encoding="utf-8"))
        replaced[place] = rows_to_photos(place, rows, date)
    others = [p for p in rest if p["palazzo"] not in replaced]
    new = others + [p for place in replaced for p in replaced[place]] + keep_art
    data["photos"] = new
    PHOTOS.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    for k, v in replaced.items():
        print(f"{k}: {len(v)} photos")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "2026-12-26")
