STATUS: PASS
Line: unit music-grades-k-to-2 9
Reader: gemini (contributor read, not final)

Read `docs/courses/music-grades-k-to-2/s09.md` cold against `frame.md`, `scope-and-sequence.md`, `days.csv`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and `docs/pipeline/briefs/plan-arts.md`.

| Location | Severity | Kind | Finding | Fix |
|---|---|---|---|---|
| `s09.md` | SOFT | sources | Open/PD recording URLs for Scott Joplin's "The Entertainer" and "Tumbalalaika" verse are marked `browser check`. | Confirm recording URLs in browser before section 9.1 writing. |

For the layer above:
- Section 9.1 runs 16 days (> 15 days in `days.csv`). Proposed breaks: section 9.1 (days 129 to 137, Tonality, meter, and reading cards) and section 9.2 (days 138 to 144, Judging, accompaniment, showing, and check).

Check: `python -X utf8 scripts/unitplan.py check music-grades-k-to-2` -> `PASS docs/courses/music-grades-k-to-2/s09.md`.

<!-- read-hashes {"unit:music-grades-k-to-2:9": {"docs/courses/music-grades-k-to-2/s09.md": "57adca107887182a"}} -->
