# Site Accessibility Scanner

Local, report-only accessibility scanner for the built Curio Class site in `dist/`. It runs axe-core inside Playwright's local Chromium browser and blocks all non-localhost network requests so nothing leaves your machine.

CI runs it too: the `a11y` job in `.github/workflows/site.yml` scans the key pages on every pull request and push to main with `--strict` (the job fails on any violation, but it is not a required check, so it never blocks a merge). The summary is on the job page and `build/a11y.json` is the run's `a11y-report` artifact.

## Rule set

The scanner runs axe-core with the **WCAG 2.2 AA** tag set (the level the accessibility page promises):

- `wcag2a`
- `wcag2aa`
- `wcag21a`
- `wcag21aa`
- `wcag22aa`

## Prerequisites

1. Build the site into `dist/` from the repository root (see `docs/SITE.md`):

   ```bash
   python -X utf8 scripts/build_site.py --library --closet
   ```

2. Install the scanner dependencies and Playwright's Chromium binary:

   ```bash
   cd scripts/a11y
   npm ci
   npx playwright install chromium
   ```

## Running the scanner

From `scripts/a11y/`:

```bash
# Scan the fixed set of key pages (home, search, 404, one library page; tools, Curiosities and Recess are exempt for now, see EXEMPT_PREFIXES in scan.mjs)
node scan.mjs

# Scan every HTML page in dist/ (skips standalone tool files and .assetsignore entries)
node scan.mjs --all

# Fail with exit code 1 if any violations or page errors are found
node scan.mjs --strict
```

### Options

- `--all`: scan all built HTML pages in `dist/` instead of the fixed key-page list.
- `--strict`: exit with code `1` if any violations or errors are found (default is `0`, report-only).
- `--dist <dir>`: path to the built site directory (defaults to `CURIO_DIST` or `../../dist`).
- `--out <file>`: path for the JSON report (defaults to `../../build/a11y.json`).
- `--base-url <url>`: scan against an already-running local server (for example `python scripts/serve.py`) instead of starting a temporary local server.
- `--concurrency <n>`: number of pages to scan in parallel (default `4`).
- `--limit <n>`: stop after scanning `<n>` pages.

## Output

- Prints a summary line followed by one line per violated rule with the total count, affected page count, and worst pages.
- Writes the full JSON report to `build/a11y.json` (`build/` is git-ignored).
