STATUS: PASS
Line: unit theater-grades-9-to-12 12

**This is a small-change read**, a confirmation of the ten swaps from `reads/theater-12-small3.md`. The plan is byte for byte the output of that `fix.py`. The reader who wrote the swaps also did this check, so it is not a fresh pair of eyes. Each swap was followed through the clocks, feedback line, evening table, roster, scoring guide, owed-work rule, leave-out rows, short path, short year and field 7. Both FIRMs are closed, and nothing is newly contradicted on either path.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s12.md:261 | SOFT | wording (from the last fix) | "If a piece marked not yet": in this plan a "piece" is one of the five things to find; what is marked met, partly or not yet is the part (days.csv, day 361: "the parts marked not yet"). | "If a part marked not yet has a starred change from day 360," |

Counts: 0 FIRM, 1 SOFT.

For the layer above: none
For the layers below: none

The fix is in `tmp/r2-read-th12/fix2.py <in> <out>`, run on a copy: 1 swap, unitplan.py check passes. It is optional.

Checked, swap by swap:
- **Critiques (line 147):** full path 340, 341 and 344, ten each, 15 minutes; short path 340 and 344, fifteen each, 23. Evening 341 had no other row, and day 341 is not a short-year fold-in day. The critiques stay with the teacher until day 360 (line 155), so no day between needs them.
- **Play ideas (lines 150, 168):** full path 356 and 357, fifteen each. Short path, 22 on day 356 and eight in day 358's 8 minutes, which makes 30. Day 357 is not on the short path, and the row does not use it there. The ideas are self-scored on day 356 before either reading. The roster line already names day 358.
- **Slips (lines 148, 167, 168):** 20 at 45 seconds take 15 of 16 minutes; ten take seven and a half of 8. Changed slips not reached fall to the evening of day 342, when all slips are in, so "already read (day 343)" in line 169 holds. The student's own score on day 340 still comes first.
- **Order of mending (lines 167, 176):** agrees with the hand-in days: critiques 340, notes 342 and 343, ideas 356, portfolios 358. The day 360 row lets a note be reworked until day 358; no conflict.
- **A critique not finished on day 340:** it is an open task under step 2 of the one rule, and day 344 is the next owed-work session on both paths, before that evening's marking. A few late ones add a minute and a half each.
- **Day 339, short path (line 145):** ten at two minutes, 20. All are back in day 340's set-up, as line 167 says.
- **Starred change first (line 261):** agrees with "a starred page can only raise a mark" and "the better mark counts". Starred pages nobody needs that day still come in at the end of day 361 and go back on day 366 (short path, 375). The three tables keep their 24 minutes.
- **Field 7 (line 260):** agrees with the table, which states every longer evening: 342 on both paths; 339, 340, 344 and 356 on the short path.
- **Clocks:** no block changed length; 340, 342, 356, 358 and 361 still add to 45 on both paths.
- **Leave-out rows:** the Enfield company's slips are read at its own stage on day 340 and its notes still come in on day 343. No row names a changed evening.
- Pages opened: none; no swap makes an outside claim.

Not checked: the marking rates in a real class; section plans, days, items (none written).

unitplan.py check: 0 failures on s12.md.

<!-- read-hashes {"unit:theater-grades-9-to-12:12": {"docs/courses/theater-grades-9-to-12/s12.md": "36da4a38ae23e01e"}} -->
