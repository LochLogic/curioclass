STATUS: FAIL
Line: days math-grade-1 45-49

Second, independent cold read of days 45 to 49 (d045.md to d049.md), each in full, against the section plan blocks, days.csv rows 45 to 49, items.csv, wrongs.csv and handbacks.csv rows, DEFAULTS.md and LESSON-DAY.md, with one-adult timing worked for every part. As found: 2 FIRM. Day 47's At home asked for a bag of 17 with fifteen objects (fixed in the day). Day 46's Practice return retry s03-P46r-1 is □ + 3 = 8 (5 + 3 = 8), the exact fact E46a asks the same day. That breaks LESSON-DAY rule 3, UNIT-PLAN rule 4 and the item's own shape ("never 5 + 3 or 3 + 5"). It needs an items.csv change, so day 46 stays FAIL. Days 45, 47, 48 and 49 pass. Every part fits its minutes with one adult. Hand-offs both ways hold: d044 Tomorrow to day 45, and d050 picks up E49. Safety and privacy are sound. daycheck.py is clean.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-grade-1/u03-2/d046.md:28 | FIRM | rule4 | Practice return retry [[s03-P46r-1]] "Rin made 3 more. Now there are 8", start 5: children act 5 + 3 = 8 forty minutes before E46a asks 5 + 3 = □ as "one new fact". Same numbers (LESSON-DAY rule 3; UNIT-PLAN rule 4); the row's own shape says "never 5 + 3 or 3 + 5"; the plan's E46a shape needs a new fact. | Not fixable in the day (no other fresh missing-start row exists). Data fix 1: s03-P46r-1 becomes "Rin made 4 more. Now there are 9." (9-4 = 5); the day's "Expect: 5." then stays right. Unfixed: day 46 FAIL. |
| courses/math-grade-1/u03-2/d047.md:62 | FIRM | other | At home Swap gives "Fifteen safe objects" for the bag, but the home part uses [[s03-P47-17]], a bag of 17: it cannot be built as written. | Now "Seventeen safe objects too big to fit through a toilet-paper tube..." (fixed) |
| courses/math-grade-1/u03-2/d045.md:36 | SOFT | content | Model step 1 put the flap over an empty panel; step 3 lifts it to find seven counters. | Now "Out of sight, put seven counters on the left panel and the flap over them: the start is hidden." (fixed) |
| courses/math-grade-1/u03-2/d045.md:77 | SOFT | other | Words and supports frame "At the start there were __, because __ and __ make __." is printed on the student page (line 95) only as its first clause (LESSON-DAY: the frame is printed too). | Print the full frame at line 95, or shorten the teacher frame to match. |
| courses/math-grade-1/u03-2/d046.md:76 | SOFT | other | Frame "I used __ because __." is not on the student page. | Add "I used __ because __." under the goal on Side 1. |
| courses/math-grade-1/u03-2/d047.md:24 | SOFT | rule4 | R47b/c (ring ten in twelve loose dots, say what is left) has E47's shape on the same day (ring ten in sixteen loose hearts). Numbers and picture differ, and s03 field 4 requires the retrieval. | Layer above item 5 in the section report; no day change. |
| courses/math-grade-1/u03-2/d048.md:18 | SOFT | other | Before class gives "one tower or folded strip per child and sixteen loose pieces per pair"; materials (line 6) put towers per pair; Teen builds (line 43) say "loose cubes, every cube in sight". It is unclear whether the loose ones are paper pieces or cubes. | Line 43: "one tower and loose pieces, every piece in sight"; line 6: "Per child: one tower or folded strip. Per pair: sixteen loose pieces". |
| courses/math-grade-1/u03-2/d048.md:63 | SOFT | safety | At home "Small safe objects" has no size test, unlike day 47's "too big to fit through a toilet-paper tube". The same wording is on d045:63 and d046:62. | Add "too big to fit through a toilet-paper tube" after "Small safe objects". |
| courses/math-grade-1/u03-2/d049.md:63 | SOFT | safety | Same as above for day 49. | Same fix. |

Timing (one adult, 30 children, 60 minutes), all fit:
- Day 45: Retrieval 5 = 0.5 hand-out + about 1 story and R45a + 1 R45b + 1.5 R45c while the teacher ticks 30 strips at 3 s (90 s) + collect. Practice return 10 = 2 look + 3 retry, then 5 R45 group with the teacher while pairs play cards. Model 10. Story rounds 25 = 4 stories x 5 (all 15 pairs at once, teacher reads) + 5 set-up and count-back. Synthesis 6 x 45 s = 4.5 of 5. Exit 5, marked after class (30 x 15 s = 7.5 min). Total 60.
- Day 46: 5 + 5 (2 look + 3 retry) + 5 (3 routines x about 1.5) + 35 (2 puppet + 3 rotations x 10 + 3 set-up and count-back) + 5 (4.5 heard) + 5 = 60.
- Day 47: 5 + 5 + 15 + 25 (2 or 3 bags x 8, count-back inside; 15 bags prefilled before class, 234 pieces) + 5 + 5 = 60; exit marking 30 x 20 s = 10 min after class.
- Day 48: 5 + 15 (5 E47 + 10 R47 rebuild, handbacks.csv 5 + 10) + 10 + 20 (3 teens x 2 children x 2.5 = 15, + 5 set-up) + 5 + 5 = 60.
- Day 49: 5 + 5 + 10 + 25 (5 cards x 2 children x 2 = 20, + 5) + 5 talk + 5 + 5 = 60.
- No part asks the teacher to hear two children at once. Synthesis hears six per day: rosters 1-6, 7-12, 13-18, 19-24, 25-30 reach all 30 children by day 49. At home is 20 minutes every day (15 + 5).

Counts: 2 FIRM, 7 SOFT. Day 45: 0 FIRM, 2 SOFT. Day 46: 1 FIRM (unfixed), 1 SOFT. Day 47: 1 FIRM (fixed), 1 SOFT. Day 48: 0 FIRM, 2 SOFT. Day 49: 0 FIRM, 1 SOFT.
Items whose printed task or key changed: none (s03-P46r-1 is proposed as a data fix, not changed)
Data fixes for the lead:
1. items.csv s03-P46r-1: stem "Rin had some paper stars. Rin made 4 more. Now there are 9. How many at the start?", compute 9-4, value 5, answer 5, raise version; wrongs.csv s03-P46r-1: shown "13, adding both numbers", compute 9+4, value 13. This clears the day 46 FIRM with no day edit.
2. days.csv day 48 note: "The model covers ones only for fifteen and sixteen." -> "The model shows eighteen and covers the ones only for sixteen."
3. items.csv steps "(15 and 16)" -> "(18 and 16)" on s03-P48w-1, -P48w-2, -P48w-3, -P48r-1, -P48r-2, -P48r-3, -P48-12, -P48-14.
For the layer above: see the section report (s03 error register B example; s03 U3 and U6 rows 45 to 49; s03 U10 35-minute home path; day 47 retrieval shape).
Checked / not checked:
- Checked: each day against its plan block, days.csv row (minutes by part, notes, supplies, safety) and its items; every [[id]] exists and is used on its own day; At home items are on the student page or exit; exit items are the row's (s03-X45, X46a/b, X47, X48, X49); rule 4 numbers across the section; hand-offs to d044 and d050; handbacks.csv routing; deck contents (no 5 + 3 or 3 + 5 card); materials and print lines.
- Checked: safety (paper pieces above small-parts size, cubes on trays under an adult, no scissors for children, no food) and that no child is asked about family, home or money.
- Not checked: the blind key solve of every item (key read follows); the gate.
The read found 2 FIRM. Fixed and re-checked:
1. d047.md:62 At home Swap: fifteen -> seventeen objects.
(d046.md:28 not fixed: needs data fix 1.)
daycheck.py after fixes: clean

<!-- read-hashes {"day:math-grade-1:45": {"courses/math-grade-1/u03-2/d045.md": "8311dbe4c2d3e91f"}, "day:math-grade-1:46": {"courses/math-grade-1/u03-2/d046.md": "3a0a9cba65077163"}, "day:math-grade-1:47": {"courses/math-grade-1/u03-2/d047.md": "d48c9e27c5a200c1"}, "day:math-grade-1:48": {"courses/math-grade-1/u03-2/d048.md": "94bb70775e56ef28"}, "day:math-grade-1:49": {"courses/math-grade-1/u03-2/d049.md": "98c5c002c167d5e1"}} -->
