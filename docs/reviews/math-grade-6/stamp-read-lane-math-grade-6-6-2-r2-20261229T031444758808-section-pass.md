STATUS: PASS
Line: section math-grade-6 6.2

I read `u06-2.md` in full, all eight supporting pieces, the unit plan, the applicable course and engine rules, and the relevant data rows. The section preserves its mathematical goals, assessment ownership and sequence. The fraction and percent diagrams represent the intended quantities correctly. The diagnostic separates the packet expression from the equation that could disclose it. I found four SOFT issues. The missing changed retry on the receiving day is counted once in the days report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-2.md:111,135` | SOFT | engine | The students attending the five-minute repair have less independent solving time than the 18-minute heading suggests. Day 101 gives 4 + 7 = 11 minutes before two minutes of board comparison. Day 102 gives 7 + 4 = 11 in `d102.md:53`. Marking against displayed answers does not count as solo solving under lessons.txt 19. That leaves 22% of the 50-minute block, within the five-point SOFT tolerance in `ENGINES.md:81`. | Reserve the final two minutes for an independent verification before displaying answers. On day 101 have students reconstruct the grouped product and check the quotient by multiplication. On day 102 have them independently verify both proposed totals. Open Partners with the board comparison. Carry the same division of time into both day pages and retain the independent checks on the short paths. |
| `u06-2.md:49,67` | SOFT | handoff | The plan gives other flagged students a board contrast, but does not provide the individual one-line correction on each remaining missed slip described in lessons.txt 65. The stated marking budget is entirely used by collection and sorting, 1 + 30 × 20/60 = 11 minutes. Those students still have a repair slot. | Add a written step cue to the non-group slips. Budget up to 20 seconds per additional cue, report the additional marking minutes in the section and day headers, and tell students to use that cue before comparing with the assigned contrast. |
| `key-103.md:20` | SOFT | key | The M5 short key identifies the terms, factors, coefficient and quotient. The outer sum and grouped product have their own response boxes on `paper-103-2.md:64` but are left implicit in the key. The complete teacher key in `items.csv:963` supports both. | Add “Outer sum 4(r + 9) + 3w + s/7. Grouped product 4(r + 9).” Retain the teacher judgment of the explanation. |
| `u06-2.md:49` | SOFT | other | “More than ten of thirty” gives the correct threshold for this class size, but `UNIT-PLAN.md:114` requires the proportional wording throughout. The opener and day pages already use it. | Replace “more than ten of thirty” with “more than a third of the class.” |

Counts: 0 FIRM, 4 SOFT

Data fixes for the lead: none.

For the layer above: none.

For the layers below: Day 103 sends M4b error I to day 105, where the promised changed grouped-product retry is missing. See the days report. Carry the independent verification and slip-cue improvements above into the corresponding teaching days.

Checked / not checked:

- Read `s06.md`, `DEFAULTS.md`, the relevant frame and scope and sequence lines, the specified planning and engine rules, all four `days.csv` rows and the associated item, wrong-answer, standards-part, handback, material, error, ledger, source and hard-to-see rows.
- Checked `opener.md`, `bar.md`, `contrasts.md`, `jobs.md`, both diagnostic sheets, `strip.md` and `key-103.md`. The bar puts a above b. The poster tape gives the 54-poster portion 216 of 480 units of width, exactly 45%.
- Verified the cited preparation pages and their attribution notices against [Lesson 5, A New Way to Interpret a over b](https://im.kendallhunt.com/MS/teachers/1/6/5/preparation.html), [Lesson 6, Write Expressions Where Letters Stand for Numbers](https://im.kendallhunt.com/MS/teachers/1/6/6/preparation.html) and [Lesson 7, Revisit Percentages](https://im.kendallhunt.com/MS/teachers/1/6/7/preparation.html). The section's error predictions are marked from memory. Its classroom timings remain untested estimates.
- Both requested `dayshape.py report` commands returned zero off-engine plans. `frame.py check math-grade-6` returned zero failures.
- `lesson.py check` stopped because the read-only sandbox had no usable temporary directory. Direct in-memory `check_piece` and `new_piece_gates` checks returned no failures for all eight pieces. Printed pagination and physical writing space were not verified.
- No earlier reviews, prohibited directories or Git history were consulted. No edits were made.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:6.2": {"courses/math-grade-6/u06-2/bar.md": "df5ca6573e0f7d8d", "courses/math-grade-6/u06-2/contrasts.md": "e540e9039f3d1e72", "courses/math-grade-6/u06-2/jobs.md": "131a141ce9d0ff8b", "courses/math-grade-6/u06-2/key-103.md": "d708b293f7a3684c", "courses/math-grade-6/u06-2/opener.md": "5314f1b3c586f559", "courses/math-grade-6/u06-2/paper-103-1.md": "59d3049f7b7157ef", "courses/math-grade-6/u06-2/paper-103-2.md": "c6b8260189efb61b", "courses/math-grade-6/u06-2/strip.md": "0c28bc1458b80aba", "docs/courses/math-grade-6/u06-2.md": "0beab1598367a36a"}} -->
