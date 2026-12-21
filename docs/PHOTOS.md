# Photos

All photos come from Wikimedia Commons and are hot-linked (`Special:FilePath`), so the repo stays small. Each one shows author, licence and a link to the Commons file page.

## Rules

- Only files with a free licence (CC0, public domain, CC BY, CC BY-SA). No NC, no ND, no unknown.
- The licence is read from the Commons API (`extmetadata`) and recorded in `content/photos.json` with the date in `checked`.
- Captions only repeat what the Commons title or description says. Nobody has looked at every photo yet, so check each one on the page; a wrong one is deleted from `photos.json`.
- If an image fails to load, the page falls back to the original SVG drawing.
- No photos from the Karnak project are reused.

## Current set (2026-12-21)

65 photos, all licences read from the Commons API: Spada 7, Farnese 8, Barberini 7, Doria Pamphilj 7, Colonna 7, Pamphilj (Piazza Navona) 4, Consulta 5, Altemps 3 (Altemps could not be re-listed because of rate limits; its 3 stay).

## How to add more

1. List a Commons category with the API (`generator=categorymembers`, `prop=imageinfo`, `iiprop=extmetadata|size|mime`).
2. Keep JPEGs with a free licence; skip files with a `Restrictions` value unless the note is reflected in the caption.
3. Add an entry to `content/photos.json` (`id`, `palazzo`, `file`, `caption`, `author`, `license`, `license_url`, `checked`), then run `python scripts/rome.py` and `python scripts/build.py`.

## Notes

- The Commons API rate-limits shared IPs (HTTP 429). Use a User-Agent with the repo URL, batch titles (`titles=A|B|C`), and wait 30 s or more between calls.
- `thumb.wikimedia.org` was not reachable from the build sandbox, so photos were not viewed there; the live site loads them in the visitor's browser.
- Julian Lupyan's CC0 photo of the Consulta carries an Italian cultural-heritage notice (`ita-mibac`) on Commons, so it is not used.
- Not used because they show another palazzo: the "Doria Pamphilj" files in the Pamphilj (Navona) category.


## Artwork images (kind: artwork)

Photos of paintings and sculptures discussed in the stories. Same fields as other photos, plus `"kind": "artwork"`. They are placed in the text with `{{img:<id>}}`. Only files with a free licence and no reproduction restriction are used (skip any Commons file marked `ita-mibac`).
