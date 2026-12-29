# The Site

A static site generated from the catalog data. No server, no database, no npm.

## Build and check

### Run it on your computer

These steps work from a fresh clone on Windows, macOS or Linux. You need Python 3.13 (the version used in `.github/workflows/site.yml`) and git.

1. Create and activate a virtual environment:

   ```bash
   # macOS / Linux
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   ```powershell
   # Windows (PowerShell)
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install the Python packages (`jinja2` and `markdown`, pinned in `requirements.txt`):

   ```bash
   pip install -r requirements.txt
   ```

3. Fetch the Reading Room pictures:

   ```bash
   python -X utf8 scripts/fetch_media.py
   ```

   `library/*/art/` is not in git (6,605 pictures, about 383 MB). You need them only for `--library` builds; without them, `scripts/build_site.py --library` stops with `FileNotFoundError`. Word Wall art is already in git. Run `python -X utf8 scripts/fetch_media.py --check` to see what is missing without downloading.

4. Build and check the site (`dist/` is generated and not committed; `-X utf8` keeps file encoding consistent on Windows):

   ```bash
   python -X utf8 scripts/build_site.py --library --closet
   python -X utf8 scripts/check_site.py
   ```

   To include course pages too (matching the CI deploy build), run `python -X utf8 scripts/lesson.py build` first and pass `--courses` to `build_site.py`.

5. Preview locally at `http://127.0.0.1:8411/` (matches production URLs and the 404 page; pass a port number to use another port):

   ```bash
   python scripts/serve.py
   ```

### Other build and check commands

```
python scripts/check_concepts.py --write   # tool concepts catalog (after editing data/concepts)
python scripts/check_tools.py              # every built tool meets docs/TOOL-CONTRACT.md
python scripts/check_safety.py             # no outside scripts, fonts, images or tracking
python scripts/build_site.py               # core site only -> dist/
python scripts/check_site.py               # no broken internal links, nothing loaded from other hosts
```

## Layout

| Path | What |
|---|---|
| `site/templates/` | Jinja2 page templates (`base.html` frame, `macros.html` cards) |
| `site/templates/pages/` | About, teachers, privacy, accessibility, license |
| `site/assets/` | `curio.css`, self-hosted fonts, icon |
| `site/mockups/` | The original design mockups (reference only) |
| `tools/<id>/` | Built tools (see TOOL-CONTRACT.md) |

## Pages generated

| URL | Page | In sitemap |
|---|---|---|
| `/` | Home | yes |
| `/grades/`, `/grades/<k..12>/`, `/grades/<k-2, 3-5, 6-8, 9-12>/` | Grade and band pages (browse layout: sticky section nav, two-column topics, Ready now shelf, Ready-only filter, jump menu on phones) | yes |
| `/subjects/`, `/subjects/<id>/` | Subject pages | yes |
| `/styles/`, `/styles/<format>/` | Play styles | yes |
| `/collections/`, `/collections/<family>/` | Tool families across grades | yes |
| `/standards/` | Standards index | yes |
| `/standards/<code>/` | Topics, then tools, for one code | no (noindex until more tools are built) |
| `/topics/<id>/` (moved from `/modules/<id>/`, which redirects) | Topic page ("module" in the code, `module_id`): everything for one topic: tools, lesson plans, Supply Closet shelves as they ship | yes once the topic has a built tool |
| `/topics/<id>/words/` | Word Wall print page: wall cards, mini cards, glossary; English, Spanish or both (`?format=`, `?lang=`); built only with `--closet` or `--preview` | yes in closet builds |
| `/closet/word-wall/<grade>/` | Word Wall list for one grade or span (`k`, `3`, `9-12`, `k-12`), topics grouped by subject | yes in closet builds |
| `/closet/`, `/closet/<shelf>/` | Supply Closet (docs/SUPPLY-CLOSET-PLAN.md); built only with `--closet` or `--preview` until Sub Day ships | yes / noindex while a shelf is empty |
| `/topics/<id>/chart/` | Anchor chart (Phase D): finished or fill-in, English or Spanish, one page or tiled 2x2 / 3x3 (`?version=`, `?lang=`, `?size=`); `chart.svg` beside it is the shelf thumbnail | yes in closet builds |
| `/closet/anchor-charts/posters/<id>/` | Year-long poster, same page and options as an anchor chart | yes in closet builds |
| `/closet/game-night/<game-id>/` | Family Game Night card (Phase E) | yes in closet builds |
| `/tools/` | Built tools | yes |
| `/tools/<id>/` | Tool page (built) | yes |
| `/tools/<id>/sub/` | Sub Day packet (Phase B): five Letter pages, shown when `tools/<id>/exit.md` exists; built only with `--closet` | no (noindex; it repeats the plan) |
| `/tools/<id>/` | On the bench page (unbuilt) | no (noindex) |
| `/tools/<id>/<id>.html` | The tool file itself: play and download. The build adds a canonical link to `/tools/<id>/`, share tags, and a "More free tools" link that shows only on curioclass.org, outside embeds, where no control is under it, until the first tap (`scripts/tool_share.py`) | no (canonical) |
| `/tools/<id>/share.jpg` | 1200x630 link preview, made from `preview.svg` at build time; a tool with drawn card art uses `/assets/share.png` | n/a |
| `/recess/` | Recess game shelf (docs/GAMES.md); joins the nav and sitemap once a game is live | yes (noindex until one is live) |
| `/recess/<id>/` | Game page: cover, blurb, Play button, grown-ups' note; built only for a live game | yes |
| `/recess/<id>/play/` | The game itself, full screen | n/a |
| `/search/` | Client-side search over `search-index.json` | no |

## How a concept becomes a built tool

1. Build the tool as one HTML file following docs/TOOL-CONTRACT.md.
2. Put it in `tools/<id>/` with `tool.json` (and ideally `notes.md` and `preview.svg`), where `<id>` is the concept's `tool_id`.
3. Run the checks and the build. The bench page becomes a full tool page, it moves into the sitemap, and it shows up on the shelf everywhere.

## Deploy

Live at https://curioclass.org since 2026-10-23. Served by Cloudflare Workers static assets (Cloudflare has folded Pages into Workers). `dist/` is the site; a small Worker (`worker/index.js`) serves only the pictures, from the R2 bucket `curioclass-media` (since 2026-11-03, for the 20,000-file asset limit). `scripts/sync_media.py` uploads new pictures; `data/media-manifest.txt` lists what is in the bucket.

**From GitHub (since 2026-12-01):** `.github/workflows/site.yml` deploys every push to `main` that passes the gate,
with no step on the home PC. The gate job runs `gate.py --all` on the pushed commit and on the commit that is live
(the `live` tag) and fails only on new failing lines (when the merged pull request already ran every gate on exactly
these files, main compares that run instead of making it again: `scripts/gate_reuse.py`); a commit that fails stays on `main` but is not deployed. The
deploy job fetches the Reading Room pictures from the live site (`scripts/fetch_media.py`; `library/*/art/` is not in
git), runs `lesson.py build`, builds with `--library --closet --courses` (course pages upload only for the
courses listed in `course_pages.SHOWN_COURSES`), runs `check_site.py`, `sync_media.py` and `wrangler deploy`, then moves the
`live` tag. Python packages are pinned in `requirements.txt`; wrangler is pinned in the workflow. It needs the
repository secrets `CLOUDFLARE_API_TOKEN` (Workers Scripts edit, Workers R2 Storage edit, D1 edit, Zone Workers Routes
edit for curioclass.org) and `CLOUDFLARE_ACCOUNT_ID`.

Still on the PC: new pictures and voice are made there (local models). A new Reading Room picture must reach R2 once
with `sync_media.py` from the PC, and its line committed in `data/media-manifest.txt`, before GitHub can build with it.

**By hand (the old way, still works):**

```
python scripts/build_site.py --library --closet && python scripts/check_site.py && python scripts/sync_media.py && npx wrangler deploy
```

- Config: `wrangler.jsonc` (worker `curioclass`, custom domain `curioclass.org`, 404 page, auto trailing slash)
- Cloudflare serves `x.html` at `x`, so tool pages link to `/tools/<id>/<id>` and Download uses `download="<id>.html"`
- `_headers` is generated by the build: nosniff, referrer policy, permissions policy (microphone allowed for our own pages only: the Desk Dock and Beat Lab use it), long cache on fonts. No X-Frame-Options, because embedding is a feature.
- `_redirects` is generated by the build from `data/redirects.csv` (old,new; one row per old path, both with and without the trailing slash, and the tool file at `/tools/<old>/<old>` and `.html`). Every row is a 301. Use it whenever a tool is renamed; `check_site.py` fails if a target is missing or an old path is still built.
- New files can take a minute to show up live after `wrangler deploy` (edge propagation); check with a `?x=` cache-buster.
- www.curioclass.org redirects to curioclass.org by a Cloudflare redirect rule and a proxied DNS record (2026-12-21); http redirects to https
- Local preview that matches production URLs: `python scripts/serve.py` (port 8411)

## Not done yet

- Dark mode
- Preview images for future tools (cards fall back to a format pattern)
