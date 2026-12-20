# Instructions for AI assistants

This repo is a Rome palazzi visitor guide, built in the style of the owner's Karnak field guide. Read `docs/RECOVERY.md` before doing anything.

## Rules

- Style comes from the Karnak field-guide project only. Do not bring in writing styles, skills or rules from any other project.
- English only.
- Ask the owner instead of guessing. Never present a guess as fact.
- Every fact in an entry is a claim with a certainty label and at least one citation. Disputed claims cite every source that disagrees.
- Never promise opening hours, access or booking rules. Keep `needs_field_check` until they are confirmed in person or by the institution.
- Search-result excerpts are not full reads. Keep `needs_source_check` until a source has been read in full, and record how a source was consulted in `sources.json`.
- No copied photos or plans. Any drawing must be original.
- No promotional headings, no generic narrative padding. Say what the place is, who built it, what to look for, how to visit.
- Run `python scripts/rome.py` and `python scripts/build.py` before saying anything is done.
- Commit locally; the owner pushes from GitHub Desktop unless she asks otherwise.
- Keep chat replies short. Git is the durable record, chat is not: update `docs/RECOVERY.md` and add a log in `docs/logs/` at the end of each session.
