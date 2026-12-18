STATUS: PASS
Line: days math-grade-1 79-81

Read cold: d079, d080 and d081 in full and in order, against the u04-3.md Day blocks, the days.csv rows 79 to 81 and their items.csv rows, LESSON-DAY "The day shape", and DEFAULTS.md. Read as found: the parts, minutes, order, exits, rosters and hand-offs match the plan and data (78 to 79 names A and B, 79 to 80 names E and B, 80 to 81 names E, 81 to 82 names E and B, and d082 picks them up). The timings add up and none of the days is off the day shape. The read found five FIRM faults: (1) a rule 4 or reserve breach on day 79, (2) a reserve breach on day 80, (3) a one-adult overlap on day 81, (4) a safety count on day 81 that cannot run in its time, and (5) the day 79 Longer line, which repeats fault 1. All five are fixed in the days.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d079.md:50 | FIRM | rule4 | Done early, "start at 5 and add a ten three times", lands on 35 (15, 25, 35). 35 is the E81 tag, and the plan's E81 shape and the s04-P79 shape cells say "no 35". | Now "start at 2 and add a ten three times" (12, 22, 32). |
| d079.md:88 | FIRM | rule4 | Longer has the same 5 to 35 run. | Now "start at 2 ... the ones digit stays 2". |
| d080.md:78 | FIRM | rule4 | Longer: "a card of its own from 11 to 89". Pairs can then write cards on 67 (the same day's exit), on 35 (E81), or on the P numbers (48, 83, 66 and their answers), which plan field 3 says no practice card may start at or land on. | Now "a ten-more card of its own from 12 or from 14" (22, 24). |
| d081.md:46 | FIRM | one-adult | The small group ran "ten minutes, from the start", but On your own runs 0-2 reading side 1 aloud, 2-10 side 1, 10-12 reading side 2 aloud, 12-19 side 2, then 19-21 retries. One teacher cannot read to the class and run a group at once (0-2 and 10-12 overlap). | The group now runs eight minutes (4 + 4), from 2 to 10, between the two read-alouds. The teacher circulates after side 2. |
| d081.md:58, 62 | FIRM | safety/timing | "Last half minute: an adult counts the sticks back in": 15 pair trays of 18 pieces is 270 pieces in 30 s, 2 s a tray, while the teacher has just heard the roster. | Partners now ends with the trays covered. The count moves into the exit's three silent minutes: 15 trays at about 12 s each is 3 min. |
| d080.md:6, d081.md:6 | SOFT | other | Teach and Together build 15, 22, 14, 95, 98 and 87 "under a cover at the front", but the per class materials listed no tray or cover (95 needs 9 sticks). | Added "a tray of nine sticks and nine singles with a sheet to cover it" to Per class (done). |
| d080.md:46 | SOFT | other | The small group also pulls the error B (15) children but runs only the error E repair. The plan pulls E only. | None. |
| d080.md:52 | SOFT | timing | Count-back takes the last minute: 15 trays at 4 s each. That is a glance count, tight but possible. | None. |
| d079.md:36-38, 68 | SOFT | rule4 | The exit (31 plus two tens) repeats Teach's move (22 plus two tens) with new numbers. The plan and the unit goal map set this. | None (section report, layer above). |

Counts: 5 FIRM, 4 SOFT. Day 79: 2 FIRM, 1 SOFT. Day 80: 1 FIRM, 3 SOFT (one shared with day 81). Day 81: 2 FIRM, 1 SOFT (shared).
Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: see the section report (s04.md U3 row 81 does not match s04-X81).
Checked / not checked:
- Checked: the minutes in every part, with the arithmetic (d079 10/10/8/20/7/5, d080 10/5/10/15/7/13 with the 6 x 2 x 45 s = 9 min side table, d081 10/5/12/21/7/5); one-adult overlaps; every number in prose and items against the exit and P reserve; E and B wrong examples (87, 3, 21; 23, 13, 94; 11, 88); hand-offs both ways; safety and trays; At home 20, 25 and 25 min.
- Not checked: a blind solve of every item; the printed page layout beyond daycheck.
The read found 5 FIRM. Fixed and re-checked:
1. d079.md:50, Done early now starts at 2.
2. d079.md:88, Longer now starts at 2.
3. d080.md:78, the Longer card is limited to 12 or 14.
4. d081.md:46, the small group now runs 8 min between the two read-alouds.
5. d081.md:58 and 62, the tray count moved to the exit (3 min).
daycheck.py after fixes: clean (NOTEs only on order)

<!-- read-hashes {"day:math-grade-1:79": {"courses/math-grade-1/u04-3/d079.md": "de35d6dd83d96372"}, "day:math-grade-1:80": {"courses/math-grade-1/u04-3/d080.md": "5face2162ead5ca4"}, "day:math-grade-1:81": {"courses/math-grade-1/u04-3/d081.md": "8499aef057eb61a4"}} -->
