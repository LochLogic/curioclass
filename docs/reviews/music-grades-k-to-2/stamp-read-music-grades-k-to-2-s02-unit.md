STATUS: PASS
Line: unit music-grades-k-to-2 2
Reader: gemini (contributor read, not final)

Read `docs/courses/music-grades-k-to-2/s02.md` cold against `frame.md`, `scope-and-sequence.md`, `days.csv`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and `docs/pipeline/briefs/plan-arts.md`.

| Location | Severity | Kind | Finding | Fix |
|---|---|---|---|---|
| `s02.md` | SOFT | sources | Grieg recording URL marked `browser check` (imslp.org score verified; specific public-domain recording page to be confirmed in browser before section writing). | Confirm recording page in browser before section 2.1 writing. |

For the layer above:
- Section 2.1 runs 18 days (> 15 days in `days.csv`). Proposed breaks: section 2.1 (days 19 to 25, Voice quality, loudness, and speed) and section 2.2 (days 26 to 36, Listening log, choosing, and rehearsal).

Check: `python -X utf8 scripts/unitplan.py check music-grades-k-to-2` -> `PASS docs/courses/music-grades-k-to-2/s02.md`.

<!-- read-hashes {"unit:music-grades-k-to-2:2": {"docs/courses/music-grades-k-to-2/s02.md": "0c52a4b1d71f51af"}} -->
