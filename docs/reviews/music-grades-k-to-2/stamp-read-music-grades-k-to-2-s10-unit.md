STATUS: PASS
Line: unit music-grades-k-to-2 10
Reader: gemini (contributor read, not final)

Read `docs/courses/music-grades-k-to-2/s10.md` cold against `frame.md`, `scope-and-sequence.md`, `days.csv`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and `docs/pipeline/briefs/plan-arts.md`.

| Location | Severity | Kind | Finding | Fix |
|---|---|---|---|---|
| `s10.md` | SOFT | sources | Recording URLs for Ravel's *Boléro*, Mozart K. 265 variations, Wu Man clip, and Joanne Shenandoah's own song are marked `browser check`. | Confirm recording URLs in browser before section 10.1 writing. |

For the layer above:
- Section 10.1 runs 16 days (> 15 days in `days.csv`). Proposed breaks: section 10.1 (days 145 to 152, Expressive choices and comparing performers) and section 10.2 (days 153 to 160, Choosing, mapping, critique, and rehearsal).

Check: `python -X utf8 scripts/unitplan.py check music-grades-k-to-2` -> `PASS docs/courses/music-grades-k-to-2/s10.md`.

<!-- read-hashes {"unit:music-grades-k-to-2:10": {"docs/courses/music-grades-k-to-2/s10.md": "10f9bb6aace227b4"}} -->
