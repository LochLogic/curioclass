STATUS: PASS
Line: unit music-grades-k-to-2 1
Reader: gemini (contributor read, not final)

Read `docs/courses/music-grades-k-to-2/s01.md` cold against `frame.md`, `scope-and-sequence.md`, `days.csv`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and `docs/pipeline/briefs/plan-arts.md`.

| Location | Severity | Kind | Finding | Fix |
|---|---|---|---|---|
| `s01.md` | SOFT | sources | Haydn recording URL marked `browser check` (imslp.org score verified; specific public-domain recording page to be confirmed in browser before section writing). | Confirm recording page in browser before section 1.1 writing. |

For the layer above:
- Section 1.1 runs 18 days (> 15 days in `days.csv`). Proposed breaks: section 1.1 (days 1 to 9, Beat, singing voice, and sound contrasts) and section 1.2 (days 10 to 18, Listening judgment, "Kye Kye Kule," and showing).

Check: `python -X utf8 scripts/unitplan.py check music-grades-k-to-2` -> `PASS docs/courses/music-grades-k-to-2/s01.md`.

<!-- read-hashes {"unit:music-grades-k-to-2:1": {"docs/courses/music-grades-k-to-2/s01.md": "b209177e36501735"}} -->
