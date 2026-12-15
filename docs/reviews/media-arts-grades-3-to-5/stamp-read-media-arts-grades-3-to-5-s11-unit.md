STATUS: PASS
Line: unit media-arts-grades-3-to-5 11

Read `docs/courses/media-arts-grades-3-to-5/s11.md` cold via `plan_facts.py` against `frame.md`, `scope-and-sequence.md`, `days.csv` (days 165 to 176), `data/progressions/arts.csv` (`ma-g4-make`, `ma-g4-judge`, `ma-g5-make`, `ma-g5-judge`, `ma-g6-make`, `ma-g6-judge`), `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, and `docs/agents/lenses/arts.md`, and verified all source URLs live. The read found 2 FIRM faults in Field 8's Safe use day ranges (missing days 166 and 168 on filming/recording consent and missing days 165, 167, and 169 on the pencils-away-from-faces rule) and 0 SOFT issues; both FIRM faults were fixed in `s11.md` and re-verified cleanly.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/media-arts-grades-3-to-5/s11.md:117 | FIRM | safety | Filming and recording consent listed `(170 to 176)`, omitting days 166 and 168 where a shared device can capture shot strips. | Expanded the day range to `(166, 168, 170 to 176)`. |
| docs/courses/media-arts-grades-3-to-5/s11.md:117 | FIRM | safety | Pencils-away-from-faces rule listed `(166, 168, 170 to 176)`, omitting days 165, 167, and 169 where students write exit lines with pencils. | Expanded the day range to `(165 to 176)`. |

Counts: 2 FIRM, 0 SOFT.

For the layer above: none.
For the layers below: none.

Checked:
- Day span (165 to 176), kinds, codes, Day list word-for-word match with `days.csv`, day 166 retrieval (`ma-g4-make`, `ma-g4-judge`), and day 170 same-year warm-up (`ma-g5-craft`).
- Making arc (the cut, cut-in close-up, continuity on paper strips), two works studied (*One Week* 1920 public domain and *Bread and Alley* 1970 described and linked) with all source URLs verified HTTP 200 today, and day 173 viewing timing (4 + 24 + 6 + 3 + 3 = 40 min).
- End-of-unit checks on days 174 (4 + 10 + 5 + 15 + 3 + 3 = 40 min) and 175 (4 + 20 + 5 + 3 + 8 = 40 min), unseen six-frame sequence on day 174, four look-fors, two-level samples, error letters A to H, home paper group-reading chart (day 167 candidate kept), and Goal map (days 165 to 173).
- All frame safety rules copied word for word across days 165 to 176 (including no stunt re-enactment and dog-afraid stills option), English and Spanish family note with 18+ consent and unclaimed ids, and `APPROACH.md` compliance.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. Expanded filming/recording consent in Field 8 (line 117) to `(166, 168, 170 to 176)`.
2. Expanded the pencils-away-from-faces rule in Field 8 (line 117) to `(165 to 176)`.
unitplan.py check: 0 failures on s11.md. Result after fixes: PASS.

<!-- read-hashes {"unit:media-arts-grades-3-to-5:11": {"docs/courses/media-arts-grades-3-to-5/s11.md": "dceb607132e5ec57"}} -->
