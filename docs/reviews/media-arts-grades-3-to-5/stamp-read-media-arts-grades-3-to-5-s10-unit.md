STATUS: PASS
Line: unit media-arts-grades-3-to-5 10

Read `docs/courses/media-arts-grades-3-to-5/s10.md` cold via `plan_facts.py` against `frame.md`, `scope-and-sequence.md`, `days.csv` (days 145 to 162), `data/progressions/arts.csv` (`ma-g4-ideas`, `ma-g4-craft`, `ma-g5-ideas`, `ma-g5-craft`, `ma-g6-ideas`, `ma-g6-craft`), `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, and `docs/agents/lenses/arts.md`, and verified all seven work and biography URLs live. The read found 2 FIRM faults (ambiguity fitting the 12-minute *Animando* inside day 147's 10-minute window and omitting day 156 from the filming/recording consent line in Field 8) and 0 SOFT issues; both FIRM faults were fixed in `s10.md` and re-verified cleanly.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/media-arts-grades-3-to-5/s10.md:19 | FIRM | timing | Lists *Animando* as a 12-minute animation kept for 10 minutes on day 147 without clarifying that an excerpt or work card is studied inside the 10 minutes, and omits "no death date" in the living-maker note. | Clarified "excerpt or work card studied in 10 minutes on day 147, candidate kept" and added "no death date" to the December 2026 living check. |
| docs/courses/media-arts-grades-3-to-5/s10.md:121 | FIRM | safety | The filming and recording consent line listed `(146, 149, 152, 153, 155, 157 to 162)`, skipping day 156 (wash-frame drill) where a shared device can capture frames. | Updated the day range to `(146, 149, 152, 153, 155 to 162)`. |

Counts: 2 FIRM, 0 SOFT.

For the layer above: Section 10.1 spans 18 days (145 to 162, over the 15-day guideline); `s10.md` proposes breaking it into 10.1 (days 145 to 153) and 10.2 (days 154 to 162) without editing `days.csv`.
For the layers below: none.

Checked:
- Day span (145 to 162), kinds, codes, Day list word-for-word match with `days.csv`, and retrieval on day 146 (`ma-g4-ideas`, `ma-g4-craft`).
- Making arc (object stop-motion and wash animation), three works studied (*Western Spaghetti*, *Where Is Mama*, *Animando*) with all seven source URLs verified HTTP 200 today, living-maker December 2026 checks for PES and Marcos Magalhães, and day 159 showing timing (5 + 21 + 7 + 4 + 3 = 40 min).
- End-of-unit checks on days 160 (4 + 5 + 21 + 5 + 5 = 40 min) and 161 (4 + 10 + 5 + 15 + 3 + 3 = 40 min), unseen tool-use card, five look-fors, two-level samples, error letters A to J, and Goal map (days 145 to 159).
- All frame safety rules copied word for word across days 145 to 162, English and Spanish family note with 18+ consent and unclaimed ids, and `APPROACH.md` compliance.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. Clarified on line 19 that *Animando* (12 minutes) is studied by excerpt or work card within day 147's 10-minute window and noted no death date on the verified pages.
2. Added day 156 to the filming and recording consent day list in Field 8 (line 121).
unitplan.py check: 0 failures on s10.md. Result after fixes: PASS.

<!-- read-hashes {"unit:media-arts-grades-3-to-5:10": {"docs/courses/media-arts-grades-3-to-5/s10.md": "1b472221cb2531b9"}} -->
