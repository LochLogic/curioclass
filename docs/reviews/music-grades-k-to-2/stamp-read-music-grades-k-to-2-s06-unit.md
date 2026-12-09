STATUS: PASS
Line: unit music-grades-k-to-2 6
Reader: gemini (contributor read, not final)

Read `docs/courses/music-grades-k-to-2/s06.md` cold against `frame.md`, `scope-and-sequence.md`, `days.csv`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and `docs/pipeline/briefs/plan-arts.md`.

| Location | Severity | Kind | Finding | Fix |
|---|---|---|---|---|
| `s06.md` | SOFT | sources | Brahms recording URL and unseen day 97 open recording marked `browser check`. | Confirm recording pages in browser before section 6.1 writing. |

For the layer above:
- Section 6.1 runs 16 days (> 15 days in `days.csv`). Proposed breaks: section 6.1 (days 81 to 87, Loudness, speed, and performers' choices) and section 6.2 (days 88 to 96, Picking for a purpose, mapping, and rehearsal).

Check: `python -X utf8 scripts/unitplan.py check music-grades-k-to-2` -> `PASS docs/courses/music-grades-k-to-2/s06.md`.

<!-- read-hashes {"unit:music-grades-k-to-2:6": {"docs/courses/music-grades-k-to-2/s06.md": "acf7e15271ea8677"}} -->
