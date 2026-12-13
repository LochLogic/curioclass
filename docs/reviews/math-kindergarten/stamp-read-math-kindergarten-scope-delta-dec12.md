STATUS: FAIL
Small-change read of ss:math-kindergarten

## ss:math-kindergarten

**What changed.** scope-and-sequence.md: the unit 8 nonmajor reserve went from 42 to 62 minutes, so major minutes went from 758 to 738, the totals to 6003.75 to 6155.75 and the share to 83.7 to 85.8 percent. The fold note now says day 26 holds the first structured 5-frame and day 27 the frame rehearsal. days.csv: lane edits to days 1 to 134. They touch supplies, safety, skills, shows, retrieves, codes, notes and assess (83, 103 and 119 become end; 114 becomes observe). Day 101 parts were reordered. Days 128 and 129 now open with Counting 5 (opens_min 37). Days 103, 124 and 130 lost exit ids.

**Checked and sound.** The arithmetic holds. Unit 8 is 800 - 62 = 738, and 62 = 10 + 10 + 2 + 20 + 20, matching s08.md:29. The low total is 6003.75 and the high total is 6155.75 (unit 7 adds 152). 6003.75 / 7174.25 = 83.7% and 6155.75 / 7174.25 = 85.8%. Day 26's goal and note teach the 5-frame structure, and day 27's part is "Rehearsal", so the fold note is right. The assess changes match the scope: 83, 103 and 119 are their units' closing Check days, and day 114 holds the scope's "separate day 114 equation check". Day 130 now has 15 center minutes and days 131 to 133 have 20, which matches the scope's unit 7 roster better than before. Every supply file named in the changed rows exists. The washing minutes fit the parts (23 of 24 pair+center minutes on days 6 to 14, 30 on days 15 to 17). plan.py finds no sequence failures and passes every shows reference except day 124's.

**Verdict: FAIL (one FIRM, not fixable in this node without making the goal test less).**

| file:line | FIRM/SOFT | issue | fix applied |
|---|---|---|---|
| data/plans/math-kindergarten/days.csv:125 (day 124) | FIRM | The lane cut `s07-P124-exitbox-removal` from `exit` (items.csv now gives it check `practice`). But `shows` still traces the goal piece "separating stories about shape pieces" to it. `plan.py check` FAILs: "day 124: shows names s07-P124-exitbox-removal, which is neither an exit of day 124 nor an end-of-unit item of unit 7". No exit or unit 7 end item covers separating: s07-X124 is joining only. Re-pointing `shows` to s07-X124 would make the day test less (AGENTS "Fixes never align down"). Putting the id back in `exit` would not clear the check, because plan.py reads the item's kind from items.csv. | none; stopped and listed for the lead |
| data/plans/math-kindergarten/days.csv:56 (day 55) | SOFT | The note now says "Base K.7.8 and K.7.9", while day 56 is still "Base K.7.9". The source-map count could read K.7.9 twice. Intended as a five-minute capacity introduction. | none |
| data/plans/math-kindergarten/days.csv:32 (day 31) | SOFT | The new note keeps the O31 (and O20) invariance words for day 44. The scope says K.CC.B.4b is carried from days 34 to 39, and its major-work table deducts no listening time on days 20 or 31. This is extra supporting evidence (u02-1, u02-4 and u02-7 already did it), not a conflict. | none |

**For the lead (FIRM above).** Choose one of two fixes:
- (a) Make `s07-P124-exitbox-removal` an exit item again in items.csv, and restore days.csv day 124 `exit` to `s07-X124 s07-P124-exitbox-removal`.
- (b) Have the unit 7 lane add an exit item for separating stories on day 124, then point `shows` at it.

s07.md:206, u07-2.md:27-28, courses/math-kindergarten/u07-2/d124.md, materials.csv and handbacks.csv all still treat the removal Exit box as day 124's evidence.

RIPPLE: yes. s07.md:206 and :212 still list `s07-P124-exitbox-removal` and `s07-P130-exitbox` in the day 124 and day 130 exit columns, and days.csv no longer does. s08.md:29 already carries 62 / 738. s07.md:28 already quotes 83.7 to 85.8 percent.

## For the lower layers
- s07.md:206/212 and u07-2: the exit lists disagree with days.csv for days 124 and 130 (see the FIRM). Day 130 is otherwise fine: its shows use only X130a/b.
- items.csv / item bank: `plan.py check` reports 12 duplicate-stem FAILs (s08-R-*, s08-G135..145-*, sC-E152-*, sC-P154..157-*). These belong to the items layer, not this node.
- Day 18: the safety text says "23 center minutes", but check_min has Familiar centers 10 + Missing observations 40. Wording only.

## Fixed and re-checked
none. Checks run on the current files: `python -X utf8 scripts/plan.py check math-kindergarten` gives sequence 0 failures and items 13 failures (the 12 stem groups plus day 124 shows). `python -X utf8 scripts/unitplan.py check math-kindergarten` passes on every file.

<!-- read-kind delta -->
<!-- read-hashes {"ss:math-kindergarten": {"docs/courses/math-kindergarten/scope-and-sequence.md": "8632cd55859f11a7"}} -->
