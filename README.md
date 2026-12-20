# Rome palazzi field guide

A static visitor guide to the palaces of Rome, in English. Every palazzo is either **open to the public** or **not open**, and the site lets visitors sort and filter by era, style, family, architect, area and visit type.

The approach follows the Karnak field guide: claims carry a certainty label and citations, every entry has a status, and nothing about opening hours or access is promised until it has been checked in the field.

## Start here in a new chat

Read `docs/RECOVERY.md` first. It has the current state, the decisions already made and the next steps, so the earlier chats do not need to be read again.

## Layout

| Path | Purpose |
| --- | --- |
| `content/palazzi/<id>.md` | One entry per palazzo: YAML front matter plus a markdown body |
| `content/sources.json` | Registry of every source an entry can cite |
| `scripts/rome.py` | Loading and validation (run it directly to validate) |
| `scripts/build.py` | Builds the site into `dist/` after validating |
| `site/` | `style.css` and `app.js`, copied to `dist/assets/` |
| `.github/workflows/pages.yml` | Builds and publishes to GitHub Pages on every push to `main` |
| `docs/` | Project notes, standards, backlog and session logs |

## Commands

```
pip install -r requirements.txt
python scripts/rome.py        # validate content, exit 1 on errors
python scripts/build.py       # validate, then build into dist/
```

Open `dist/index.html` in a browser to preview. `dist/` is not committed.

## Publishing

Settings > Pages > Source: **GitHub Actions**, then push to `main`. The workflow validates, builds and deploys.

## Design

Own Rome identity (travertine, terracotta, arches) with original SVG drawings from `scripts/art.py` and credited Wikimedia Commons photos listed in `content/photos.json`. See `docs/RECOVERY.md` and `docs/PHOTOS.md`.
