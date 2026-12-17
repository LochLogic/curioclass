STATUS: PASS
Line: section math-grade-1 3.3

Read in full: the section plan docs/courses/math-grade-1/u03-3.md and its 13 pieces (opener, take-from-stories, removal-practice, exit-50 to exit-53, key-exits, deck-53, ten-structure-sheet, m1-private-cards, m1-paper-panels, mental-facts-record). I judged them against s03.md, the days.csv rows for days 50 to 53, and the items, wrongs and handbacks rows the section uses. The math is right in every place I checked: all the item keys, the error-letter values, the exit pictures (stick and dot counts, shell panels), the deck cards (no 12 + 4 or 12 + 3) and the M1 facts, which appear nowhere else in the section. Safety is good and no story asks about family or home. I found 2 FIRM, both in the plan's own text, and fixed both.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/u03-3.md:29 | FIRM | content | The T53b shape says "No practice or exit in the unit uses eleven". The plan's own day 52 uses eleven twice (15 − 4 = □, key 11; 14 − □ = 11), and the items.csv s03-T53b row gives a different shape. | Replaced it with the data's words: "No practice draws eleven as a ten-stick and ones; section 3.1 reaches 11 only as sums counted or predicted (2 + 9, 9 + 2, 10 + 1, 8 + 3)." The stem now reads "Then fill the box." |
| docs/courses/math-grade-1/u03-3.md:110 | FIRM | one-adult, timing | Day 53 On your own. (1) The plan runs the F small group first and M1 after it. The days.csv day 53 note puts M1 "in the first 18 minutes of Teen rounds". (2) The arithmetic leaves out collecting T53 and reading the cards: 6 + 1 + 0.5 + 3 + 17.5 = 28 min > 27. | M1 now runs first (0.5 + 17.5 = 18 min) and the F small group takes the last 3 (0.5 + 17.5 + 3 = 21). Each child files T53 in their own folder, so the teacher spends no time collecting. The cards are read once (30 s). |
| docs/courses/math-grade-1/u03-3.md:94-96 | SOFT | rule4 | Day 52 Story 1 (15 − 4) and Story 4 (14 − □ = 11) leave a strip and one piece, which is eleven built as a ten and one. That is close to T53b, though the data's shape allows it (nothing is drawn). | None needed. Optional data change below. |
| docs/courses/math-grade-1/u03-3.md:110 | SOFT | timing | M1 has no slack: 15 × 70 s = 17.5 min. One slower child cuts into the F small group. | Left to the layer above (M1 budget). |

Counts: 2 FIRM, 2 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none required. Optional, to keep eleven out of practice completely: items.csv s03-P52-1 "15 − 4 = □" → "15 − 3 = □" (key 12, compute 15-3); s03-P52-4 "14 − □ = 11" → "14 − □ = 12" (key 2, compute 14-12). Stories 1 and 4 in take-from-stories.md and the plan's day 52 Together and On your own lines would then follow.
For the layer above:
- s03.md "U3. Daily exit questions" rows 50 to 53 (12 + 2; 18 − 4; 15 − 2 and 16 − 2; 15 − 3) are stale. items.csv s03-X50 to s03-X53 hold 13 + 2, 18 − 6, the shell panels 17 − 4 and 13 to 10, and 12 + 4. Replace the rows with the items.csv stems.
- s03.md day list row 53 ("Day list (from days.csv, do not edit)") still says "30 seconds for six facts, 15 for a method sample and 15 to record and switch". days.csv day 53 now says 30/10/30, about 70 s. Regenerate the list.
- s03.md U6 rows 50 to 53 still give the old shape (10/25/10 min). Re-time them to the day shape.
- M1 budgets differ between days.csv day 53 (30/10/30 s, no change-over) and d054 (30/10/20 + 10 change-over). Use one budget for both days. Suggested: 30/10/20/10, which gives 21 min with 0.5 min of slack.
For the layers below: d053 had the same order and timing fault, now fixed (days report).
Checked / not checked:
- Checked: plan fields 1 to 11 against s03.md and days.csv; data copies word for word (E50 to E53, T53, M1); every piece's math and pictures; no key on a child's page; safety.
- Not checked: other sections' pieces, beyond the u03-2 key used on day 50.
The read found 2 FIRM. Fixed and re-checked:
1. u03-3.md:29: the T53b shape now copies items.csv; the stem now reads "Then fill the box."
2. u03-3.md:110: M1 runs first, the F small group the last 3 min, the arithmetic is shown, and children file T53 themselves.
daycheck.py after fixes: clean

<!-- read-hashes {"section:math-grade-1:3.3": {"courses/math-grade-1/u03-3/deck-53.md": "3a771b1140ce79de", "courses/math-grade-1/u03-3/exit-50.md": "a1e0cd7d4f79c745", "courses/math-grade-1/u03-3/exit-51.md": "d7a723b0dbbaac92", "courses/math-grade-1/u03-3/exit-52.md": "5d5ecd5c10d4b793", "courses/math-grade-1/u03-3/exit-53.md": "09eefddc0df01d1e", "courses/math-grade-1/u03-3/key-exits.md": "43e449a7aea9a706", "courses/math-grade-1/u03-3/m1-paper-panels.md": "7b037746856c6c0c", "courses/math-grade-1/u03-3/m1-private-cards.md": "1763546ddae3e534", "courses/math-grade-1/u03-3/mental-facts-record.md": "31841c047520b0cb", "courses/math-grade-1/u03-3/opener.md": "47a59a9cd552cc9c", "courses/math-grade-1/u03-3/removal-practice.md": "a8c8515bdd7ff9eb", "courses/math-grade-1/u03-3/take-from-stories.md": "478f6047f03c72df", "courses/math-grade-1/u03-3/ten-structure-sheet.md": "27cba0a98637780e", "docs/courses/math-grade-1/u03-3.md": "d1c5f678856c919c"}} -->
