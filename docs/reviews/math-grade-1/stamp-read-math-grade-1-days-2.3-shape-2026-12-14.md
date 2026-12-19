STATUS: PASS
Line: days math-grade-1 27-32

I read days 27 to 32 (courses/math-grade-1/u02-3/d027.md to d032.md) in full and in order. I judged each day against its section plan block, its days.csv row (all columns), its items.csv and wrongs.csv rows, handbacks.csv, DEFAULTS.md and LESSON-DAY.md "The day shape". I counted every student-page picture in its SVG: 16 stars and 12 moons with one double link (4 extra after the fix); 17 cups and 12 lids (5); 18 shells and 13 pails; 19 triangles and 14 squares with the labels swapped; 18 hats and 14 scarves; 19 beads and 16 strings; 16 suns and 13 moons; 17 cups and 12 lids. Every day runs Warm-up, Teach, Together, On your own, Partners, Exit ticket in its days.csv minutes. Every Together has every child answer on a whiteboard, and every On your own has solo work on the page and a small group picked from the last exit. dayshape.py lists none of these days. Exit items are the row's (X27 to X32), and the S30 and S31 items sit on days 30 and 31. Rule 4 holds: no exit's case or number pair appears in the lesson. Roster groups run 1 to 5 on days 27 to 31 and group 1 on day 32, so all 30 children are heard in the third rotation. At home is 25 to 30 minutes on every day. As found, the read failed on one FIRM, a timing fault in day 29's Together. It is fixed, so the read passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-grade-1/u02-3/d029.md:32 | FIRM | timing | Together is 11 min. As written: boards out 1 + 3 asks x "about 3 minutes" = 9 + "Keep 2 minutes" for reteach = 12 min > 11. | "About 3 minutes an ask" -> "About 2 and a half minutes an ask": 1 + 7.5 + 2 = 10.5 <= 11. Each ask is 2 to 3 pairs linked on the big display, 30 boards up, so 2.5 min is enough. |
| courses/math-grade-1/u02-3/d027.md:50-56 | SOFT | timing | Partners 9 min: compare 3 + roster six (6 x 45 s = 4.5 + 0.5 changeover = 5) + count pieces back 1 = 9, so the Ask has no stated minutes. | Take the Ask inside the 3 compare minutes. |
| courses/math-grade-1/u02-3/d030.md:40,62 | SOFT | one-adult | Teacher work after class is 15 min for exits (30 x 0.5) + 30 min for booklet cues (30 x 1) = 45 min. Day 31 then adds 15 + 40 = 55 min (120 flag pages at 20 s a cue). It fits outside the 60 minutes but is heavy. The booklet's 5 minutes in class (1 hand-out + 4 asks) match the plan's four minutes of asks. | None required. |
| courses/math-grade-1/u02-3/d031.md:44 | SOFT | one-adult | The last 5 min of On your own hold the hand-back of 30 day 30 exits (about 1 min), the reading of item 1 (0.5 min) and the E30 small group. The group gets about 3.5 of the 5 minutes handbacks.csv gives it (16 S31 + 5 = 21, with no slack). | It could hand back the day 30 exits with the S30 pages in the Warm-up. Left as is. |
| courses/math-grade-1/u02-3/d031.md:99 | SOFT | other | Item 1 (s02-P31a) prints "Ring each 2", which names what to ring. The work is tracing the 2 to the spare pegs. There is no peg picture on the page; the pegs card is one per pair. | Consider printing the pegs strip on the page at the next item revision. |
| courses/math-grade-1/u02-3/d032.md:42 | SOFT | other | "Each child alone with a tray of paper squares", but materials list one tray per pair. A child alone builds up to 7 + 5 squares. | Say "each child takes twelve squares from the pair's tray", or list a tray per child. |

Counts: 1 FIRM, 5 SOFT. Per day: day 27, 0 FIRM, 1 SOFT; day 28, 0 FIRM, 0 SOFT; day 29, 1 FIRM (fixed), 0 SOFT; day 30, 0 FIRM, 1 SOFT; day 31, 0 FIRM, 2 SOFT; day 32, 0 FIRM, 1 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead:
- handbacks.csv: `where` own -> warm-up on rows 30,31 (s02-S30a to S30d) and 31,32 (s02-S31a to S31d). d031 and d032 hold these revisions in Warm-up, as the days.csv shows (Warm-up 9 and 10) require. On your own has no room: day 31 16 + 5 = 21; day 32 1 + 4 + 5 + 5 + 5 = 20.
For the layer above: none beyond the section report (s02.md field 4 day 27 probe, U3 rows 27 and 29, register H day 19 case, U10 at home 35 min).
Checked / not checked:
- Checked: every part's minutes against days.csv `shows`; the arithmetic of turns (6 x 45 s + 30 s changeover = 5 min; a 45-second turn each in warm-ups); hand-out and set-up minutes; small groups (one at a time, 5 min; day 28 also has the 10-min spacing group in sequence: 1 + 5 + 10 + 5 = 21; day 32: 1 + 4 + 5 + 5 + 5 = 20).
- Checked: exit judging after class, 30 papers x 0.5 min = 15 min.
- Checked: the hand-off in from d026 (error D retry with P27r, roster group 1) and out to d033 (X32 E and H group, roster group 2); each Tomorrow line against the next day.
- Checked: safety (adult-cut pieces larger than a small-parts tube, trays, count back, no food or staples) on every day; no personal choices or home disclosure (day 29 display invented, "nobody here chose").
- Checked: no child page prints a key; At home minutes.
- Not checked: the blind solve of each item (key read follows); large-print layout.
The read found 1 FIRM. Fixed and re-checked:
1. d029.md:32, Together per-ask time 3 -> 2 and a half minutes (1 + 7.5 + 2 = 10.5 of 11).
daycheck.py after fixes: clean

<!-- read-hashes {"day:math-grade-1:27": {"courses/math-grade-1/u02-3/d027.md": "8f8224ab8302f189"}, "day:math-grade-1:28": {"courses/math-grade-1/u02-3/d028.md": "f26419776f145173"}, "day:math-grade-1:29": {"courses/math-grade-1/u02-3/d029.md": "5453de2f4abd8706"}, "day:math-grade-1:30": {"courses/math-grade-1/u02-3/d030.md": "ffb580e649ebc913"}, "day:math-grade-1:31": {"courses/math-grade-1/u02-3/d031.md": "7d91eceab7f46297"}, "day:math-grade-1:32": {"courses/math-grade-1/u02-3/d032.md": "0a6da624eabed079"}} -->
