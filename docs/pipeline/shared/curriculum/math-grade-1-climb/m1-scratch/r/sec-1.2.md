STATUS: PASS
Line: section math-grade-1 1.2

Read cold: the section plan docs/courses/math-grade-1/u01-2.md in full and its 13 pieces in courses/math-grade-1/u01-2/ (opener, cards-comparison, cards-shapes, category-mats, color-slips, display-sheet, retrieval-mat, practice-puzzles, exit-07 to exit-10, key-exits), against the unit plan s01.md (in full), the days.csv rows of days 7 to 10, the items.csv, wrongs.csv, handbacks.csv, materials.csv and errors.csv rows the section uses, DEFAULTS.md, UNIT-PLAN.md (section plan fields, the rules), LESSON-DAY.md (incl. "The day shape"), the math lens and AGENTS.md read rules. Verdict as found: FAIL on 3 FIRM. The day 7 Together tray in the plan was a stale copy of the item data. The small-group line used part names from the old day shape. The day 7 On your own line could not hold both the day shape and the plan's own rule 4 guard for s01-X7b. All three are fixed in the plan. Exit pictures were counted against their keys, and so were the shape cards against s01-P8, the comparison deck against the s01-P10 cards and the practice puzzles: all right. No child's page prints a key.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/u01-2.md:67 | FIRM | content | Day 7 Together tray "2 spoons, 3 dotted cloth squares and 1 dotted strip", checks "2, 3, 1; 4, 2; 3, 3, 1" contradict items.csv s01-T7a to T7c (5 dotted cloth squares; 2, 5, 1; 6, 2; 3, 5, 1) and d007. The plan was a stale copy of the data. | Now "5 dotted cloth squares", "by kind, 2, 5, 1; by dotted or plain, 6, 2; one more spoon, by kind, 3, 5, 1". This also keeps the 3 and 3 split, which is E7's pattern answer, out of Together. |
| docs/courses/math-grade-1/u01-2.md:46 | FIRM | other | "Reserve five minutes ... in Sort and count, Fill the display, Gather choices, Check records and retry" names parts of the old shape: Gather choices is now in Together, and Check records and retry no longer exists. "Others use the register moves in pairs" contradicts the plan's own day blocks and LESSON-DAY "The day shape": the small group runs during On your own while the others work alone. | Now "Reserve five minutes for other needs in the small group during On your own on days 7 to 10 (day 11 in its own section). One group works with the teacher while the others keep working alone." |
| docs/courses/math-grade-1/u01-2.md:68 | FIRM | rule4 | The day 7 On your own line said "sketches the piles on their own mat and writes each count on the mat". The day shape puts solo work on the student page, and the plan's own Shape line (71) says "Practice writes counts on movable mats only" to keep practice off the s01-X7b shape. The day carried the counts onto the student page. | Now "writes each count on their own category mat beside its pile, and sketches the piles on the student page." The day (d007:52) now follows it. Nothing tested is reduced. days.csv goal: "Choose a sorting rule and count the objects in each group." Plan line: "Sort and count, each child alone." |
| docs/courses/math-grade-1/u01-2.md:128 | SOFT | timing | Field 8 says the continuation and fact run "in five minutes". The day 8 to 10 blocks give retrieval 2 or 3 minutes, with the 5 going to repair or a repeat. | Say "in the minutes each Warm-up gives (2 to 5)". |
| docs/courses/math-grade-1/u01-2.md:147 | SOFT | other | "To make: folded display sheets, mats, shape pictures for E7 and E8, and the pretend slips" is stale: all of these now exist as pieces. | Say "Made: display-sheet, category-mats, exit-07, exit-08, color-slips; pretend slips are hand-made." |
| courses/math-grade-1/u01-2/opener.md:12 | SOFT | other | "Re-establish count routines whose earlier ledger entry is planned only" is pipeline jargon on a teacher page. | Say "Count routines from kindergarten are re-taught, not assumed." |
| courses/math-grade-1/u01-2/retrieval-mat.md:11 | SOFT | other | The plan (line 65) and d007 materials give each child two paper circles and four paper squares "on" the mat. The mat already prints the six shapes and two boxes, so it is unclear whether children move pieces or draw them. Collected mats keep only drawn work. | Say on the plan line that children draw each pictured shape in its box, with no loose pieces. |

Counts: 3 FIRM, 4 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead:
- items.csv s01-P7, `steps` cell: "the mat sketch is drawn after the real piles are made" becomes "counts are written on the category mat beside the real piles; the sketch of the piles goes on the student page". This matches the fixed plan line 68 and d007. A note only: stem and key unchanged.
- handbacks.csv row 7,8,s01-Ret7a; s01-Ret7b; s01-Ret7c (own): "at most 15 of 25 minutes total" becomes "at most 15 of 20 minutes total". Day 8 On your own is now 20.
- handbacks.csv row 8,9,s01-P8 (own): "This is inside the 15-minute part." becomes "This is the first 5 minutes of the 18-minute On your own."
For the layer above:
- s01.md:179-187 (U6): the "Middle 45 minutes" table and "Reserve ten minutes at the end for synthesis and the exit" still give the old day shape. For example, day 9 has model 10, gather 15, record 15, matching 5. The re-timed days.csv check_min for days 7 to 10 and LESSON-DAY "The day shape" (Lemay, 2026-12-14) say otherwise. Change: re-time U6 to the check_min rows, or point U6 at days.csv check_min.
- s01.md:216 (U10): "At home, use a 35-minute path" breaks DEFAULTS.md "At home. 15 to 30 minutes". Change it to a 30-minute path: retrieval 5, model 5, paper practice 10, talk 5, exit 5. The section plan field 10 and days 7 to 10 already use 30.
For the layers below:
- d007 On your own wrote counts on the student page against plan line 71. Fixed (see the days report).
- d010 On your own did not order the teacher-read cards and the 5-minute small group. Fixed (see the days report).
Checked / not checked:
- Checked: header kinds and counts; standards' share, verb and limits; exits E7 to E10 word for word against items.csv and wrongs.csv; the key against the plan and data; rule 4 (exit numbers and pictures against Teach, Together, practice, repairs and the D1/D2 samples); every count in plan, cards, puzzles and exit pictures (SVG shapes counted); safety and sensitivity lines; the rotating six covering 30 names by day 10; tool minutes against the parts.
- Not checked: a blind solve of every item (left to the key read); other sections' pieces beyond the u01-1 record and handoff lines; gate lines about later units.
The read found 3 FIRM. Fixed and re-checked:
1. u01-2.md:67, the Together tray and checks now match s01-T7a to T7c and d007.
2. u01-2.md:46, the small-group reserve now sits in On your own, with the others working alone.
3. u01-2.md:68, counts go on the category mat and the sketch on the student page (d007:52 matches).
daycheck.py after fixes: clean
