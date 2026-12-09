STATUS: PASS
Line: unit music-grades-k-to-2 5
Reader: gemini (contributor read, not final)

Read `docs/courses/music-grades-k-to-2/s05.md` cold against `frame.md`, `scope-and-sequence.md`, `days.csv`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and `docs/pipeline/briefs/plan-arts.md`.

| Location | Severity | Kind | Finding | Fix |
|---|---|---|---|---|
| `s05.md` | SOFT | sources | Vivaldi "Spring" recording URL and unseen day 79 open recording marked `browser check`. | Confirm recording pages in browser before section 5.1 writing. |

For the layer above:
- Section 5.1 runs 16 days (> 15 days in `days.csv`). Proposed breaks: section 5.1 (days 65 to 72, Beat, melody direction, and picture-notation reading) and section 5.2 (days 73 to 80, Connections, "Sakura Sakura" accompaniment, and showing).

Check: `python -X utf8 scripts/unitplan.py check music-grades-k-to-2` -> `PASS docs/courses/music-grades-k-to-2/s05.md`.

<!-- read-hashes {"unit:music-grades-k-to-2:5": {"docs/courses/music-grades-k-to-2/s05.md": "2e277840d4ea62f5"}} -->
