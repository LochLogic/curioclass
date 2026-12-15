STATUS: PASS
Line: days social-studies-kindergarten 27-33

Read in full, in order: courses/social-studies-kindergarten/u03-4/d027.md to d033.md with their pieces. Days 27 and 28 run `sources` in substance (Warm-up with a mark every child makes; `Show: mark the page` with a check of every mark and retry; 10 minutes alone with the last exit's group; an exit every child answers). Day 29 is the Check (no I1, I2 or exit, as the engine says) in the unit plan's minutes. Day 30 runs `respond` (sort with `Show: cards`, four tables, 13 minutes alone, exit for all). Days 31 and 32 are course-level Check days. As found, day 33 (course-level Respond) did not run its engine: no On your own and no Exit ticket, and the 25 children not heard during its 10-minute hearing had no named work; and lesson.py failed d031, d032 and d033. All fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-kindergarten/u03-4/d031.md:23 | FIRM | mechanical | lesson.py FAIL: the ledger records the rule reason and "I think, because" (day 9, unit 1) as review, and the page teaches it as new. | Directions and Hearing now say it is review of rules and reasons from day 9 and unit 1. |
| courses/social-studies-kindergarten/u03-4/d032.md:23 | FIRM | mechanical | lesson.py FAIL: room-map position words and map or globe (unit 3) are review, not said so. | Directions: "We review where things are and maps, with new cards." |
| courses/social-studies-kindergarten/u03-4/d033.md:21 | FIRM | mechanical | lesson.py FAIL exit-slot: exit items sc1-X33a to sc1-X33f but no Exit part. | Added "2 min. Exit ticket": every child circles the shell on the ledge card (sc1-X33a) and lays a left or right arrow by the stone (sc1-X33a2); scanned and collected. Ledge card and arrow added to materials and print. |
| courses/social-studies-kindergarten/u03-4/d033.md:33 | FIRM | engine, one-adult | Respond engine (Groups, On your own at least 6 min, Exit ticket) not met: parts were Reconnect, groups and a 10-minute hearing of five children with nothing named for the other 25. | Parts now: "Groups: return and sort" (`Show: cards`, each child lifts the group picture the record names, scanned and redirected), "Groups: three groups, and pairs", "13 min. On your own: fresh tries" (each child draws a parallel case alone while the teacher hears five on the fresh cards, 5 x 2 min = 10 min), Exit ticket. Day is now 25 minutes like days 31 and 32. |
| courses/social-studies-kindergarten/u03-4/d031.md:31 (and d032.md:31) | SOFT | one-adult | Only six children are heard per check day, so most children's spoken "why" waits for one fresh card on days 33 to 36. | Hear more children at shorter turns (12 minutes is about 24 s a child for all 30). |
| courses/social-studies-kindergarten/u03-4/d029.md:42 | SOFT | timing | 30 x 20 s claims with full scribing and no transition (from s03). | Scribe key words within the turn. |
| courses/social-studies-kindergarten/u03-4/d030.md:37 | SOFT | one-adult | Seven minutes of fresh tries read "one task at a time" to five different subgroups; each waits for its prompt. | Read all five prompts in the first two minutes, by table. |

Counts: 4 FIRM, 3 SOFT. d027: 0, 0. d028: 0, 0. d029: 0 FIRM, 1 SOFT. d030: 0 FIRM, 1 SOFT. d031: 1 FIRM (fixed), 1 SOFT. d032: 1 FIRM (fixed), 1 SOFT (same as d031). d033: 2 FIRM (fixed), 0 SOFT.
Retrofit verdict per day:
- d027, sources: better than a plain lesson; town then state is marked by every child before the solo sort.
- d028, sources: better; every child marks dot then building before the scored redraw and private location practice.
- d029, check: same; it was already a whole-class check; the engine does not change it.
- d030, respond: better; the sort is shown by every child and every child takes the exit.
- d031, check: same (course-level check; only review wording changed).
- d032, check: same.
- d033, respond: better after the fix; before it, it was worse than a plain lesson for most of the class (25 children with no task for 10 minutes and no exit).
Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: s03 field 5 day 29 closing-claim timing (see the section report).
Checked / not checked:
- Checked: goals, items and hand-offs against days.csv (d026 to d027, d028 to d029, d030 to d031, d032 to d033 hand-back of day 32's assessment, d033 to d034 and days 34 to 36 taking the unfinished list); minutes; addresses and capitols; no home address; check_min for days 29, 31 and 32.
- Not checked: verified maps; item keys beyond those that looked wrong (none did).
The read found 4 FIRM. Fixed and re-checked:
1. d031.md lines 23 and 31: review wording.
2. d032.md line 23: review wording.
3. d033.md: Exit ticket part added (sc1-X33a, sc1-X33a2), materials and print updated.
4. d033.md: parts rebuilt to the respond engine with 13 minutes of named solo work; hand-back of day 32's assessment kept; prose under the 375-word cap at 25 minutes.
Checks after fixes: clean

<!-- read-hashes {"day:social-studies-kindergarten:27": {"courses/social-studies-kindergarten/u03-4/d027.md": "40a82edac25232e2"}, "day:social-studies-kindergarten:28": {"courses/social-studies-kindergarten/u03-4/d028.md": "a607a94eec82e1d3"}, "day:social-studies-kindergarten:29": {"courses/social-studies-kindergarten/u03-4/d029.md": "0eb8e2dada815ee3"}, "day:social-studies-kindergarten:30": {"courses/social-studies-kindergarten/u03-4/d030.md": "b48608445ea3762c"}, "day:social-studies-kindergarten:31": {"courses/social-studies-kindergarten/u03-4/d031.md": "68953f5c62a114b0"}, "day:social-studies-kindergarten:32": {"courses/social-studies-kindergarten/u03-4/d032.md": "dfafbaced1db03d0"}, "day:social-studies-kindergarten:33": {"courses/social-studies-kindergarten/u03-4/d033.md": "0fdd0ee5268de9e8"}} -->
