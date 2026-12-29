# Recovery notes

Read this first in any new chat. Last updated 2026-12-21 (redesign).

## What this is

A static website, English only, guiding visitors through the palazzi of Rome. Built by `scripts/build.py` from markdown entries and published with GitHub Pages. Owner: Helena (GitHub: HelenaIv). Repo: https://github.com/HelenaIv/rome-palaces, local copy `C:\Users\Helena\Documents\GitHub\rome-palaces`.

## Where the approach comes from

The owner's Karnak field guide (`C:\Users\Helena\Documents\GitHub\karnak-field-guide`, https://github.com/HelenaIv/karnak-field-guide; the app is `karnak-app`). Use that project only as the model. Nothing from her other work belongs here, and she asked for that explicitly.

Carried over from Karnak: evidence ladder, claims with certainty labels (established, interpretation, disputed, unknown) and citations with locators, entry statuses, "Where you are" and "What to look for" sections, open questions, caveats, source lists, ask rather than guess.

## Design (owner's explicit requirement)

Karnak is the reference for richness and polish only. Do NOT copy its colours, fonts, layout or wording (owner objected twice). Rome's own identity comes from painted Roman façades and white-marble street plaques: marble `#f6f3ec`, ink `#1c1a17`, giallo ochre `#e6ae3a`, rosso `#a63a26`, shutter green `#3f6150` (open = green, closed = red). Fonts: Fraunces (headings), Figtree (body), Marcellus (plaque capitals), via Google Fonts. Signature pieces: the `.plaque` component (double border, screws), the ochre hero with an animated shuttered-façade SVG strip (`art.hero_svg`), photo-first cards with an address plaque. No notes about drawings being original, no research-paper wording anywhere.

**Mobile first (owner requirement).** `site/style.css` is written for phones first, with `min-width:700px` and `min-width:1000px` breakpoints. Phone layout: bottom tab bar (Home / Palazzi / Map / Timeline / More; More opens the menu as a bottom sheet), All/Open/Closed tabs above the cards, filters in a bottom sheet with a live "Show N palazzi" button, sticky pill table of contents on entry pages, photos in a swipe row, HTML timeline bars (`art.timeline_html`), vertical key-date ladder (`art.ladder_html`), wide SVG plans scroll sideways with a swipe hint. Test at 390px width; `scrollWidth` must equal 390.

Sources are folded into accordions (per entry, per claim, and grouped on the Sources page). CSS and JS links carry a content-hash `?v=` so browsers never mix an old stylesheet with new HTML.

Photos: `content/photos.json`, hot-linked from Wikimedia Commons with author, licence and file-page link. Only files whose licence text was seen are listed. See `docs/PHOTOS.md`. Never reuse photos from the Karnak project.

## Owner decisions

| Decision | Detail |
| --- | --- |
| Audience | Visitor guide for travelers |
| Language | English only |
| Categories | Two: open to the public, not open. A second label, visit type, says how |
| Sorting | By era, style, family, architect, area and visit type, plus free-text search |
| Format | Static website she can push and publish; notes live in this repo |
| Unverifiable facts | Mark as needs field check |
| Palazzo list | Chosen by the assistant first; the owner has not yet confirmed or changed it |

Visit types: Regular opening, Booked guided tours, Limited days, Special programs only, No public visits. Booked tours and limited days count as **open**.

## Current state (2026-12-21)

- 24 entries written. Added 2026-12-22 (second batch): Quirinale, Madama, Montecitorio, Chigi, Cancelleria, Altieri, Borghese, Valentini, Palazzo di Giustizia, Palazzo della Civiltà Italiana, Palazzo dei Conservatori with Palazzo Nuovo, Palazzo Senatorio. Earlier 12: Barberini, Doria Pamphilj, Altemps, Spada, Corsini, Venezia, Massimo alle Terme, Braschi (open); Farnese (booked tours), Colonna (limited days); Pamphilj on Piazza Navona and della Consulta (not open). Added 2026-12-22: Corsini, Venezia, Massimo, Braschi, each with photos, map point, plan and sources. Photo method: query the Commons API from a Commons page in the built-in browser (fetch with origin=*), render a contact sheet, pick, then read author and licence from the API.
- 73 sources registered, all consulted through search-result excerpts only. No source has been read in full, so every entry is `needs_source_check` and `needs_field_check`.
- Validator and build pass. The filter page was tested in a headless browser.
- Redesigned with its own Rome identity (see Design): animated hero drawing, schematic map, timeline of dated events (`events:` in each entry), anatomy stepper, families/architects relations diagram, certainty ladder.
- `content/map.json`: palazzo and landmark positions are hand-placed approximations (only Spada and Farnese checked against Wikipedia). Needs verification against a real map.
- `content/anatomy.json`: a generic palazzo anatomy resting on secondary sources and partly Florentine; flagged on the page.
- Photos: 7 licence-checked Commons photos for Spada, Altemps, Barberini and Doria Pamphilj. Farnese, Colonna, Consulta and Pamphilj (Navona) have none yet.
- Not yet done: field check, licence checks for more photos, verified map coordinates.

## Next steps

1. Owner reviews the entry list in `docs/RESEARCH_BACKLOG.md` and confirms additions and removals.
2. Owner enables Pages (Settings > Pages > Source: GitHub Actions) and pushes.
3. Read the primary sources in full for each entry and move it to `source_checked`.
4. Field check opening days, hours and booking rules.
5. Write the next batch from the backlog.

## Known disputes recorded in entries

Barberini start 1625 or 1627 and Borromini's role; Altemps founding 1477 or after 1471 and the Soderini purchase 1511 or 1520; Spada start 1540 or 1548; Farnese start 1513, 1514 or 1517 and booking lead time; Colonna gallery completion 1700, 1702 or 1703 and open days; Doria Pamphilj hours; Pamphilj (Navona) gallery attribution and when the Brazilian embassy arrived; Consulta construction 1732–1734 or 1732–1737.

## Single-source facts to confirm

The 1936 French lease of Palazzo Farnese (one travel database only), the Spada perspective dimensions (Wikipedia only), and the Pamphilj (Navona) 1644–1650 dates (Wikipedia marks them as needing a citation).


## Photos update (2026-12-21)

Commons was allowed in the network settings. `content/photos.json` now holds 48 licence-checked photos for all 8 palazzi (see `docs/PHOTOS.md`). Not yet done: looking at each photo, adding more for Altemps, field-checking captions.


## Direction from the owner (2026-12-21), overrides earlier rules

This is a storytelling guide, not a research paper. Tell the story of each palazzo: why it was built, what happened there, its beauty and its people. Do NOT add opening hours, "draft", "field check", caveats, open questions or status chips. Visitors use Google Maps for practical details. Facts still link to sources (in accordions, never prominent). Photos must be good, so look at them before use; unlicensed photos are not used, but any free-to-use source (Unsplash, Pexels, Pixabay, Flickr CC, museum public-domain art) is fine. Barberini (`content/palazzi/barberini.md`) is the model entry; the other seven still need to be rewritten in that style.

## Update 2026-12-21 (stories and photos)

- All twenty-four entries are now written as stories: why the palace was built, who owned it, what happened, what is inside. No hours, no draft wording, no caveats. Barberini was the model; Spada, Farnese, Colonna, Doria Pamphilj, Pamphilj (Navona), Consulta and Altemps follow it. Facts are still cited in the "Evidence behind the numbers" and "Sources" accordions.
- Photos were chosen by looking at contact sheets in the built-in browser (Commons categories, Unsplash for Barberini). `content/photos.json` holds 65 entries; Commons licences were read from the API. Photos are hot-linked, never reused from Karnak.
- Timeline: only construction-era events are listed so every dot sits inside 1450–1800 (`scripts/art.py`).
- Still open: the other palazzi from `docs/RESEARCH_BACKLOG.md`, map coordinates (only Spada and Farnese checked), more photos of the art inside (Barberini gallery, Doria Pamphilj, Colonna).

## Update 2026-12-21 (artwork images, schemas, Galleria Corsini)

- Masterpieces named in the stories now appear as images inside the text. In `content/photos.json` they have `"kind": "artwork"`; in an entry body a line on its own, `{{img:art-<name>}}`, renders the figure (`artwork_fig` in `scripts/build.py`). The validator rejects unknown image ids. Artwork figures open in the same lightbox as the photos.
- 13 artwork images so far: Barberini (Fornarina, Narcissus, Henry VIII, Beatrice Cenci, Et in Arcadia ego, Cortona's ceiling), Doria Pamphilj (Velázquez, Magdalene, Flight into Egypt), Colonna (Beaneater), Farnese (Bacchus and Ariadne), Altemps (Ludovisi throne, Ares, Dying Gaul). Caravaggio's Judith is skipped on purpose: every Commons file carries the Italian ministry reproduction restriction.
- Schemas: `content/schemas.json` holds one simplified, not-to-scale diagram per entry (shapes + a numbered key). `art.schema_svg` draws it and `build.py` shows it above "Where it is". Every key line cites a claim of that entry; the validator checks the claim ids. Positions are indicative, only the features in the key are sourced.
- Galleria Corsini: the Barberini story now says the national gallery has a second seat in Palazzo Corsini (Via della Lungara 10, Trastevere); sources `wp-gnaa`, `wp-palazzo-corsini`, `cultura-gnaa-corsini`, `tr-corsini-it`. Palazzo Corsini does not have its own entry yet.


## Notes added 2026-12-22

- The card grid is two columns on phones, since 24 cards in one column made the home page far too long.
- The map covers the historic centre only. An entry whose latitude falls below the map bounds (Palazzo della Civiltà Italiana, in EUR) is drawn at the bottom edge with a dashed ring and the note “south of the map, in EUR”, handled in `art.map_svg`.
- The home timeline now runs 1400 to 2000 with ticks every 100 years, because Massimo, Giustizia and Civiltà run past 1800.
- Wikipedia and most sites are blocked from the container shell; only package registries and Commons are reachable, and the Commons API rate-limits hard from here. Use WebFetch/WebSearch for text, and the built-in browser (fetch with `origin=*` from a Commons page) for photo metadata.

## Mobile map and diagram, 2026-12-22

The owner reported that on a phone a tap on a map marker left the page at once, so the only way to find out which palazzo it was was a long press, which opens the browser's own menu. The fix, in `site/app.js`:

- Every `.map-stage` (the home map and the mini map on each entry page) gets the same handler. Where `matchMedia('(hover: none)')` matches, the first tap on a marker calls `preventDefault()`, marks it `.pick`, dims the rest and fills the `.pin-card` beside the map with the number, title, area, access and visit, plus an "Open the story" button. A second tap on the same marker follows the link. On a pointer device nothing changes: hover still lights the list and a click still navigates.
- `.pin-card` is a fixed bottom sheet above the tab bar on phones and an ordinary block at 1000px and up. Opening it scrolls the page just enough to keep the whole map above the sheet.
- `panzoom()` drives the SVG `viewBox`: drag to pan, two-finger pinch, and +, − and Fit buttons. `touch-action` is `pan-y` at fit zoom, so the page still scrolls over the map, and `none` once zoomed in, so gestures belong to the map; Fit restores it.
- Markers carry `data-title`, `data-visit`, `data-area`, `data-access` and `data-n` so the card needs no second data source, and each one has an invisible `circle.hit` whose radius is half the distance to its nearest neighbour (15 to 36 units, set in `art.map_svg`), which is what stops a tap landing on the wrong marker in the dense middle. The nudge that separates markers now uses 38 units instead of 30.
- The relations diagram on "Who built what" keeps its full 1000px width on phones so the labels stay readable, and scrolls sideways. A tap on any node lights its links and opens the same bottom sheet: a palazzo lists its families and architects with an "Open the story" button, a family or architect lists its palazzi as links. The nodes carry `data-full` so the sheet can show the full title where the diagram shows a short label.

## The family-trees chapter, 2026-12-25

A chapter of its own: `dynasties.html` is the index and `famiglie/<id>.html` is a page per family, nineteen in all.

- `content/dynasties.json` holds each family: `origin`, `lede`, the palazzi it owns, an optional `claimed` ancestor, `people`, `facts`, `gallery` and its own `claims` and `sources`. A person has a `row`, a list of `of` parents, a `kind` of `direct`, `later` or `nephew`, an optional `spouse`, and `pal` when they are tied to a palazzo here.
- `art.tree_svg` lays the tree out top to bottom, at most two people a row, in a 560-unit viewBox. That is the whole mobile strategy: one layout that scales to any screen instead of a wide diagram that needs panning. Roles are wrapped at 28 characters and capped at four lines, so keep a `role` under about 112 characters or it will be cut.
- Line styles carry the relationship: solid is parent to child, dashed skips generations, dotted is a nephew, niece or adoption, a double line is a marriage. A dot in the corner of a box marks someone tied to a palazzo. The legend is printed under every tree.
- `content/pictures.json` holds portraits and coats of arms, hot-linked from Commons like the photographs. Arms mostly come from the uniform `Coa fam ITA <name>.jpg` series by the Commons user Massimop, which is why nineteen families look like one set. `gallery` on a family lists portrait ids.
- Only three families claim descent from ancient Rome (Colonna, Massimo, Altieri), and they carry `ancientClaim: true`, which drives the sentence on the index. All three claims are filed as `disputed`. Most of these houses came to Rome from outside within the last five hundred years, and the chapter says so.
- Family names on a palazzo entry link to the family page through `DYN_BY_NAME` in `build.py`.

## The villas chapter, and interiors everywhere, 2026-12-26

Three things landed together.

**Interiors.** The entries were façade-heavy, which was the fair complaint. `content/photos.json` gained about 60 interior and detail photographs across the palazzi: staircases, vestibules, courtyards, painted ceilings, chamber rooms. They were found by crawling the Commons category tree (root category plus two levels of subcategories), filtering filenames and subcategory names against a keyword list (sala, scalone, cortile, soffitto, affresco, galleria and the rest), then checking licence and size through the API and looking at every thumbnail in a contact sheet before writing it in. A few palaces have almost nothing but exteriors on Commons, which is a fact about Commons rather than about the building: Palazzo Valentini, Palazzo Pamphilj on Piazza Navona and the Palazzo della Civiltà Italiana.

**The villas chapter.** `content/ville/*.md` uses the same front matter and validation as the palazzi, loaded through `load_entries(VILLE)`; `rome.py` validates both folders but `validate()` returns only the palazzi, so the index, map and timeline are unaffected. Villas are exempt from the map-position check, since most of them sit outside the schematic map. `ville.html` and `ville/<id>.html` are built by `build_ville_index` and `render_villa`, which are deliberately separate from `render_entry`: a villa page is a hero, a glance strip, prose, a gallery and a file, with no plan drawing and no map.

The chapter looks different on purpose. `<body class="ville">` swaps the palette to garden green and terracotta, sets headings in Marcellus rather than Fraunces, and gives cards and photographs an arched top instead of the palazzi's rectangles. The whole override is one block at the end of `style.css`, so the two chapters cannot drift apart by accident.

**Places the visitor adds.** The last block of `app.js` keeps a visitor's own entries in `localStorage` under `rome.places.v1` for 30 days, then drops them on the next load. They are rendered with the same markup and data attributes as the built cards and pushed into the same array, so search, filters and sorting work on them without special cases. The site is static, so this is per browser and per person: nothing is sent anywhere, and there is no shared list. A shared one would need a backend, which this repo does not have.

## Palace photography redone, 2026-12-26

Every palazzo's photos were replaced with picks from Flickr (CC BY / BY-SA / CC0 / PDM only), Unsplash and the best Commons interiors. Picks live as rows in one JSON file per place and are applied with `python3 scripts/apply_picks.py <folder>`, which replaces that place's photos (artwork entries are kept). Row formats are documented at the top of the script. `photo_src` in build.py serves Flickr by size suffix (_n/_z/_c/_b). Before shipping, every photo was loaded at lightbox size in a browser contact sheet. Where a palace has no free interior photos (Pamphilj on Navona, Valentini, Giustizia, Civiltà), the gallery uses details and the places tied to its story instead: Sant’Agnese and the Four Rivers fountain for the Pamphilj, Trajan’s Column for Valentini, sculpture for Giustizia and EUR.

## Want-to-go list, 2026-12-26

Visitors no longer add places into the guide's grids. Every card (palazzi and villas) has a heart, and every entry and villa page has an "Add to my want-to-go list" button. Saved items and the visitor's own places live on `list.html` only ("My list" in the menu and the bottom tab bar, with a count). Storage is localStorage key `rome.list.v1` = `{refs:[{ref:"p:<id>"|"v:<id>", saved}], own:[{id,title,kind,address,access,era,style,note,photo,saved}]}`; items expire 30 days after they were saved or last edited. Places saved with the old `rome.places.v1` feature are moved into `own` automatically. `build_list()` in build.py embeds a small catalogue (title, kind, link, photo, area, access, summary, Maps link) as JSON in list.html.

## The hills chapter, 2026-12-26

`content/colli/*.md` holds ten hills: the seven (group `seven`, `order` 1–7 gives the Roman numeral) and the Janiculum, Pincian and Vatican (group `beyond`). Each has `glance`, dated `events` (year negative for BC, `circa`, optional `alts`, `kind` built/lost/people/event, linked to a claim), `buildings` (status standing/ruin/lost), optional `related` links to guide pages, claims with citations, and a story body with at least three `##` sections. `rome.py` validates them. Pages: `colli.html` (relief map, cards, one shared timeline with a lane per hill; tapping a lane reads every event under the finger) and `colli/<id>.html` (hero, glance, story, dark timeline sidebar, “What stands, what stood”, gallery, map with the hill highlighted, evidence). Design register: body class `colli`, night blue, tufo and terracotta with contour lines in the paper. The map comes from `map.json` keys `colliBounds`, `colliRiver`, `colli` (centre, half-axes in metres, rotation, label offset) and `colliLandmarks`; positions are schematic. Hill photos use the place key `colle-<id>` in photos.json (picks applied with `apply_picks.py`). Hills can be hearted onto the want-to-go list (`h:<id>`).

## Illustrations in the text, bold, Maps links (pk24)
- Any photo can be placed inside a story: put `{{img:<photo-id>}}` on its own line (add `|wide` for full width). `build.py` (`inline_figs`) turns it into a figure, and that photo is then left out of the gallery below so it is not shown twice. `rome.py` checks the id exists.
- Key words in stories are in **bold** (markdown `**…**`).
- Hill building cards end with a Google Maps link. The query is the building name plus ", Roma", or the optional `maps:` field on the building when the name alone would not find the place (lost temples, ruins).
- Sources is no longer in the top menu, only in the footer.
- Hill heroes (first photo) must be an outdoor view of the hill, never an interior. Celio, Esquiline, Aventine, Pincio and Viminal photo sets were re-picked mostly from Flickr; the hill stories were rewritten as stories with new sourced claims.

## Ukrainian version (/uk/)

The site is built twice: `build_site("en")` writes `public/`, `build_site("uk")` writes `public/uk/`. Every page has an EN/УКР switch in the header and hreflang links.

- `content/uk/strings/*.json` – plain `{"English": "Українською"}` maps, one file per entry plus `ui.json`, `common.json`, `schemas.json`, `dynasties-*.json`, `photos-*.json`, `data-misc.json`. They are all merged; the file split is only for editing.
- `content/uk/bodies/<palazzi|ville|colli>/<id>.md` – translated story bodies. Keep the same `{{c:…}}` and `{{img:…}}` markers as the English body.
- `scripts/i18n.py` – `deep()` translates frontmatter and JSON data before render (keys in `SKIP_KEYS`, e.g. id, claim, source, k/t/a in schemas, are never touched); `translate_html()` translates the finished UK pages (text nodes and alt/title/aria/data attributes) and applies `PATTERNS` for dates, centuries, counts and source lines.
- `site/app.js` – `T()` and the `UKW` table translate strings created in the browser.
- After a build, `uk-leftovers.json` (repo root, not committed) lists English text still visible on UK pages. Source titles, addresses, photo credits and Italian/Latin names stay in the original on purpose.
- Ukrainian floor numbering: English ground floor = «перший поверх», first floor = «другий поверх».
- When an English text changes, change the Ukrainian string or body too, or the English version shows through on the UK page.

## Hero photos must show the building (pk26)

The hero of every palace and villa page is the first photo of that entry in `content/photos.json` that is not used inline in the story. It must be an outside view of the building. Ids ending `-ext1`, `-ext2` are the exterior shots added on 2026-12-27. Two or more `{{img:…}}` paragraphs in a row are now set side by side in a `.fig-row` instead of floating in a column.

## Navigation and home page (pk27)

- `NAV` in build.py lists every section with an icon and whether it shows in the desktop header. Desktop header: Palazzi (its own page, `palazzi.html`), Villas, Hills, Families, Map, Timeline, Anatomy, My list. Who built what, How it works and Sources are in the mobile More sheet and the footer.
- Mobile tab bar: Palazzi, Villas, Hills, My list, More. The More sheet shows the remaining sections as tiles (`.nl` links; `.in-tab` ones are hidden there because they are already in the tab bar).
- Detail pages pass `current` so the right tab lights up: palazzo pages → Palazzi, villa pages → Villas, hill pages → Hills, family pages → Families.

## Home page as a front door (2026-12-29, replaces the pk27 home)

Owner: the home page must show everything the site has, with palazzi central but not taking it over.

- `build_index()` = home. Order: hero with four photo doors (palazzi biggest, then villas, hills, families) -> seven palazzo stories (`HOME_PALAZZI`: photo, hook, line) -> villas in arches (`HOME_VILLE`) -> hills (relief map plus ten rows) -> wall of family portraits -> the Farnese thread through all four chapters -> one map with All / Palazzi / Villas / Hills layers -> tools.
- `build_palazzi_index()` = `palazzi.html`: the full list with tabs, search, filters, the synced map and the timeline. Old links `index.html#browse` and `#timeline` redirect there.
- Hooks only use facts already told in the entries. Their Ukrainian versions are in `content/uk/strings/ui.json`.
- Villa markers now open the preview card on touch screens too, on every map.

## Layout rules learned the hard way (2026-12-29)

- The hero sign is sized from its own column (container units), so it cannot run under the photo doors. The painted façade is always shown whole on desktop. Test the hero with the real web fonts (live page), not only with sandbox fallbacks, at 390 to 2240 px.
- Story photos are never floated or squeezed beside text: up to 1040 px wide on palazzo and villa pages, full column on hill pages, edge to edge on phones.
- `i18n.leftovers()` ignores `<small>`, so check small captions on the Ukrainian pages by eye.

## Ready for any hosting (2026-12-29)

- `build.py` now writes the finished site to `public/`, and `public/` IS committed (it used to be `dist/`, ignored). After any change to content, site or scripts: rebuild and commit `public/` too.
- `site.json` holds the site address (canonical, hreflang, sitemap, robots, link previews). Change it when the owner buys a domain, then rebuild.
- `hosting/` holds `.htaccess` and `404.html`, copied to the root of `public/`. `robots.txt` and `sitemap.xml` are generated.
- Fonts are self-hosted from `site/*.woff2`. Photos are still loaded from Flickr, Unsplash and Commons.
- Owner deploys from GitHub. Root `.htaccess`, `index.html` (fallback redirect), `netlify.toml` and `vercel.json` make a whole-repo deploy work; keep them.
- Live address: https://romatales.eu/ (Hostinger, copies the whole repo from GitHub `main` into `/domains/romatales.eu/public_html/`; the root `.htaccess` serves `public/`). GitHub Pages stays as a second copy, with canonical links pointing to romatales.eu.

## Sharing previews (2026-12-29)

- Home and chapter pages use the drawn card `site/share-en.jpg` / `share-uk.jpg` (1200x630, window opening onto Galleria Colonna). Source: `scripts/share/make.py`; run it only to change the design. Story pages (palazzo, villa, hill, family) share their own first photo.
- Titles and lines for the home card are `SHARE` in `scripts/i18n.py`. After a change, Facebook and others need a re-scrape (Sharing Debugger) because they cache.
- Owner's workflow: every change arrives as a commit in her local repo; she pushes from GitHub Desktop and Hostinger updates. Always rebuild and commit `public/`.

## Installable app and offline reading (2026-12-29)

- `app.html` ("Get the app") installs the guide and saves it. Linked from the home strip (`.app-strip`), the More sheet and the footer.
- `hosting/sw.js` = service worker (pages network first, photos from the saved copy). `site/offline.js` = install button, saving with progress, quiet updates. `build_offline()` writes the two manifests and `offline.json` (every file with a fingerprint, every photo with one address of about 800-960 px).
- Photo keys must match in three places: `photoKey()` in sw.js, `offline_photo()` in build.py, and the photo addresses from `photo_src()`. If photos ever move to our own hosting, simplify all three.
- Saving is only on request (about 110 MB). `OFFLINE_MB` in build.py is the number on the button; update it when many photos are added.
- Someone who saved it gets changed files on their next online visit.
