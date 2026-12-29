# Rome palazzi field guide

A static visitor guide to the palaces of Rome, in English and Ukrainian. Every palazzo is either **open to the public** or **not open**, and the site lets visitors sort and filter by era, style, family, architect, area and visit type.

The approach follows the Karnak field guide: claims carry a certainty label and citations, every entry has a status, and nothing about opening hours or access is promised until it has been checked in the field.

## Start here in a new chat

Read `docs/RECOVERY.md` first. It has the current state, the decisions already made and the next steps, so the earlier chats do not need to be read again.

## Layout

| Path | Purpose |
| --- | --- |
| `content/palazzi/<id>.md` | One entry per palazzo: YAML front matter plus a markdown body |
| `content/sources.json` | Registry of every source an entry can cite |
| `scripts/rome.py` | Loading and validation (run it directly to validate) |
| `scripts/build.py` | Builds the finished site into `public/` after validating |
| `site/` | `style.css`, `app.js` and fonts, copied to `public/assets/` |
| `.github/workflows/pages.yml` | Builds and publishes to GitHub Pages on every push to `main` |
| `docs/` | Project notes, standards, backlog and session logs |

## Commands

```
pip install -r requirements.txt
python scripts/rome.py        # validate content, exit 1 on errors
python scripts/build.py       # validate, then build into public/
```

Open `public/index.html` in a browser to preview. `public/` is committed, so the repo always holds a ready site. Never edit it by hand: change `content/`, `site/` or `scripts/`, then rebuild.

## Putting it on a hosting

**The finished website is the `public/` folder.** Nothing to install: no PHP, no database, no build on the server.

1. Upload everything *inside* `public/` (including the hidden `.htaccess`) to the web folder of the hosting, usually `public_html`, `www` or `htdocs`. `index.html` must sit directly in that folder.
2. If the hosting deploys from GitHub, choose this repo and branch `main`, no build command.
   - It asks for a publish / output folder: `public` (Netlify and Vercel read it from `netlify.toml` and `vercel.json`).
   - It has no such setting and copies the whole repo into the web folder: that works too, the root `.htaccess` serves everything from `public/`.
3. Turn on the free SSL certificate and "force HTTPS" in the hosting panel.
4. Put the real address in `site.json` and run `python scripts/build.py`. It is used in the sitemap, language links and link previews. The pages themselves work at any address.

Photos load from Flickr, Unsplash and Wikimedia Commons, so visitors need no extra files from this repo.

## GitHub Pages

Settings > Pages > Source: **GitHub Actions**, then push to `main`. The workflow validates, builds and deploys.

## Design

Own Rome identity (travertine, terracotta, arches) with original SVG drawings from `scripts/art.py` and credited Wikimedia Commons photos listed in `content/photos.json`. See `docs/RECOVERY.md` and `docs/PHOTOS.md`.
