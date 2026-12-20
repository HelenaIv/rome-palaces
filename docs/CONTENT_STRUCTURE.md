# Content structure

Each entry is `content/palazzi/<id>.md`. The file name stem must equal `id`.

## Front matter

| Field | Type | Notes |
| --- | --- | --- |
| `id` | string | Lowercase, hyphenated |
| `title` | string | Shown as the page heading |
| `access` | `open` or `not-open` | The two top-level categories |
| `visit` | one of the visit types | `not-open` cannot be "Regular opening" |
| `visitNote` | string | One line, never a promise |
| `eras` | list | Century labels like "17th century", used for sorting and filtering |
| `sortYear` | integer | Year the building began, for chronological sort |
| `built` | string | Human-readable dates, including disputes |
| `styles` | list | Architectural styles |
| `families` | list of `{name, role}` | Builders, owners, residents |
| `architects` | list | Names only; caveats go in claims |
| `area`, `address` | string | `address` is optional |
| `status` | list | `needs_source_check`, `needs_field_check`, `source_checked`, `ready` |
| `summary` | string | One sentence |
| `glance` | list of `{label, value}` | Short facts for the summary panel |
| `claims` | list | `id`, `text`, `certainty`, `citations: [{source, locator}]` |
| `questions` | list | Open questions |
| `caveats` | list | How the entry was built and what is weak |
| `sources` | list | Every source cited by a claim |

## Body

Required headings: `## Where you are`, `## Who built it and who changed it`, `## What to look for`, `## Visiting`. Cite a claim with `{{c:claim-id}}` at the end of the sentence it supports. The build turns markers into numbered links to the Evidence list.

## Sources

`content/sources.json` holds `id`, `title`, `publisher`, `url`, `kind`, `accessed` and `consulted` for every source. Add the source there before citing it.

## Validation

`python scripts/rome.py` checks required fields, enums, claim and source ids, citation coverage, required headings and that no text from unrelated projects has crept in.

## Added in the redesign

- `events:` block in each entry, before `claims:`. Each event: `year`, `alts` (alternative years), `label`, `claim` (an existing claim id), `certainty`, `note`. Drives the timelines. Validated by `scripts/rome.py`.
- `content/map.json`: `bounds`, `river`, `landmarks`, and `palazzi` positions as [lon, lat]. Every entry needs a position. Approximate and hand-placed.
- `content/anatomy.json`: steps with text, certainty and citations; rendered as the layered anatomy diagram.
- `scripts/art.py`: original SVG generators. `scripts/rome.py` also bans terms from other projects in content and scripts.
- `content/photos.json`: photos with `palazzo`, Commons `file`, `caption`, `author`, `license`, `license_url`, `checked`. Only licence-checked files.
