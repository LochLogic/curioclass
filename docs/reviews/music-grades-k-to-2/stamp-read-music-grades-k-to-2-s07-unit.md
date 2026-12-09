STATUS: PASS
Line: unit music-grades-k-to-2 7
Reader: gemini (contributor read, not final)

Read `docs/courses/music-grades-k-to-2/s07.md` cold against `frame.md`, `scope-and-sequence.md`, `days.csv`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and `docs/pipeline/briefs/plan-arts.md`.

| Location | Severity | Kind | Finding | Fix |
|---|---|---|---|---|
| `s07.md` | SOFT | sources | Strauss II and Mahler recording URLs marked `browser check`. | Confirm recording pages in browser before section 7.1 writing. |

For the layer above: none.

Check: `python -X utf8 scripts/unitplan.py check music-grades-k-to-2` -> `PASS docs/courses/music-grades-k-to-2/s07.md`.

<!-- read-hashes {"unit:music-grades-k-to-2:7": {"docs/courses/music-grades-k-to-2/s07.md": "64cefb2c965003fc"}} -->
