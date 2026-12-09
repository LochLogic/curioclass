STATUS: PASS
Line: unit music-grades-k-to-2 3
Reader: gemini (contributor read, not final)

Read `docs/courses/music-grades-k-to-2/s03.md` cold against `frame.md`, `scope-and-sequence.md`, `days.csv`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and `docs/pipeline/briefs/plan-arts.md`.

| Location | Severity | Kind | Finding | Fix |
|---|---|---|---|---|
| `s03.md` | SOFT | sources | Beethoven recording URL marked `browser check` (imslp.org score verified; specific public-domain recording page to be confirmed in browser before section writing). | Confirm recording page in browser before section 3.1 writing. |

For the layer above: none.

Check: `python -X utf8 scripts/unitplan.py check music-grades-k-to-2` -> `PASS docs/courses/music-grades-k-to-2/s03.md`.

<!-- read-hashes {"unit:music-grades-k-to-2:3": {"docs/courses/music-grades-k-to-2/s03.md": "cbb565dcb99fbbe1"}} -->
