STATUS: PASS
Line: days math-grade-1 7-10

Read cold: courses/math-grade-1/u01-2/d007.md to d010.md in full, in order, against the section plan blocks (u01-2.md), the days.csv rows (all columns), the items, wrongs and handbacks rows they name, the pieces they use, d006 Tomorrow and the d011 Warm-up for the hand-offs, and LESSON-DAY "The day shape". All four days are in the day shape and their minutes match check_min. dayshape.py does not list them. Verdict as found: FAIL on 2 FIRM. On day 7, On your own had the child write counts on the student page, against the plan's rule 4 guard for s01-X7b. On day 10, the teacher had to read the cards aloud and run the small group in the same 20 minutes, with no order given. Both are fixed in place. Every count, every expected board answer and every key line looked at is right. Exits are the rows' items. At home is 30 minutes on each day.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d007.md:52 | FIRM | rule4 | "sketches the piles on the student page and writes each count" contradicts plan line 71: "s01-X7b numbers the loops made by the child. Practice writes counts on movable mats only". It also contradicts the s01-P7 note ("the mat sketch"). Practice took the exit's shape: drawn groups numbered on paper. days.csv goal: "Choose a sorting rule and count the objects in each group." | Each child now sorts onto their category mat and writes each count in the mat's strip. Then they sketch the piles on the student page, so solo work stays on the page. Line 54: "mats and student pages stay in the folder". The test is unchanged. Two informational sentences were cut to stay under the 900-word cap (901, then 896). |
| d010.md:52-54 | FIRM | one-adult | The cards are read aloud "one card at a time, about two minutes a card" and need the teacher's voice, since grade 1 children cannot read the card stems. The 5-minute small group came with "The rest keep working" and no order. One teacher cannot pace 30 children through the cards and run a side table at once. Arithmetic: cards 5 x 2 = 10, puzzles 4, small group 5, clean-up 2 = 21 if run in sequence, more than the 20 minutes; overlapping is possible only during the puzzles. | Now the small group runs "only after the five cards are read", while the others do the puzzles (4 minutes) and rebuild one card to check (1 minute). Shown on the page: cards 10 + puzzles and small group 5 + squares back 2 = 17 of 20, with 3 minutes for asks and moving. |
| d007.md:24 | SOFT | timing | Day 6 exits and partner records go back "privately as children sit, one minute". That is 60 papers in 60 seconds, which works only if they were placed on desks beforehand. | Add "placed face down on each desk before class" to Before class. |
| d007.md:62 | SOFT | other | "Others show a partner their sketch", but the student pages went into the folder at the end of On your own. | Say "take the page back out of the folder". |
| d008.md:48, 110 | SOFT | other | Rounds 2 and 3 are done on two loose display sheets. The student page's {sketch} under s01-P8 is never used. | Name the student page as round 2's sheet, or drop the box. |
| d009.md:52 | SOFT | one-adult | Fifteen children fill their sheets from one set of group mats "seated where they can see" them. At 2.5-inch slips, children at the far end may not be able to count. | Seat each group of 15 around its mats in two rows, or let children walk up to recount. |
| d009.md:58 | SOFT | other | "Check that each color has the same count" holds only if both partners are in the same group of 15. | Say "partners from the same group". |
| d010.md:96 | SOFT | handoff | Tomorrow names two repairs (A or C; F or B) for day 11's one Warm-up repair and does not say "one letter only; the other goes to the small group". d011 handles it ("If error F or error B was missed most instead"). | Add "One letter only; the other goes to day 11's small group." |

Counts: 2 FIRM, 6 SOFT. Day 7: 1 FIRM, 2 SOFT. Day 8: 0 FIRM, 1 SOFT. Day 9: 0 FIRM, 2 SOFT. Day 10: 1 FIRM, 1 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead:
- items.csv s01-P7, `steps` cell: "the mat sketch is drawn after the real piles are made" becomes "counts are written on the category mat beside the real piles; the sketch of the piles goes on the student page". A note only.
- handbacks.csv 7,8 Ret7 row: "15 of 25 minutes" becomes "15 of 20 minutes".
- handbacks.csv 8,9 s01-P8 row: "inside the 15-minute part" becomes "the first 5 minutes of the 18-minute On your own".
For the layer above: see the section report: s01.md U6 is in the old shape, and the U10 home path is 35 minutes against DEFAULTS' 15 to 30.
Checked / not checked:
- Checked: each part's minutes against check_min and the plan block. Timing arithmetic for every part: hand-outs, 15 x 20 s slip drop = 5 min, sorting 30 slips in 2 min, 6 x 45 s = 4.5 min hearing, about 20 s a slip after class. Names 7 to 30 heard on days 7 to 10 (1 to 6 on day 6). Small-group order on days 7 and 8: 10 + 5 + circulate 5, and 2 + 10 + 5 + 2. Every Together has all children answering on boards. Every On your own has solo work. Exits are the days.csv rows. Every repair names its own day's items. Hand-offs: d006 Tomorrow to d007, through to the d011 Warm-up. Safety (paper pieces too large for a small-parts tube, spoons used by the teacher only, no food) and anonymous optional choices. At home is 30 minutes on each day.
- Not checked: a blind solve of every item (left to the key read); the build of student pages.
The read found 2 FIRM. Fixed and re-checked:
1. d007.md:52 and :54: counts on the category mat strip, sketch on the student page, mats kept in the folder. Prose is 896 words.
2. d010.md:52-54: the small group now runs after the cards, during the puzzles, with the minute arithmetic on the page.
daycheck.py after fixes: clean

<!-- read-hashes {"day:math-grade-1:10": {"courses/math-grade-1/u01-2/d010.md": "9d9bd75c2a0a005c"}, "day:math-grade-1:7": {"courses/math-grade-1/u01-2/d007.md": "9186e73948f85988"}, "day:math-grade-1:8": {"courses/math-grade-1/u01-2/d008.md": "054a0263b91cac4e"}, "day:math-grade-1:9": {"courses/math-grade-1/u01-2/d009.md": "3af3a8d7c20d2ae9"}} -->
