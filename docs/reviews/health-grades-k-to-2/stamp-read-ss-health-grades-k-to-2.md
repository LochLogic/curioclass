STATUS: PASS
Line: delta ss:health-grades-k-to-2

RIPPLE: none

No hard fault. The day 18 visit is now 90 seconds, which is a truer time for two hearings in one visit (the I-statement and "says back"). It cannot hold the whole class in the period, but the row, the scope and the frame all send any child not heard to that week's classroom routine.

**The changes are wider than day 18.** The packet shows 24 changed rows of days.csv and 1 hunk of the scope page, so I cannot confirm that nothing else changed. I read all of them. They are listed under "All changes".

| file:line | FIRM or SOFT | what is wrong | exact fix |
|---|---|---|---|
| data/plans/health-grades-k-to-2/days.csv:19 (day 18, `note`) | SOFT | "Says back" is heard "in the same 90-second visit" as the I-statement. The ten children who said the I-statement on day 17 have no such visit on day 18, yet the goal says every child answers the listening step. The "any child not heard" line covers them only loosely. | After "for the listening step;" add "the ten children heard on day 17 need only the "says back" line, about 30 seconds each;" |
| docs/courses/health-grades-k-to-2/scope-and-sequence.md:27 against days.csv:19 | SOFT | The scope budgets "about a minute each" for the said-aloud hearing. Day 18's visit is 90 seconds because it adds the listening line. The two fit together, but the scope does not say so. | After "about a minute each" add "(90 seconds on day 18, where the visit also hears "says back")". |
| days.csv:10 (day 9, `retrieves`) | SOFT | The list lost its space after the semicolon ("k-phw-hand-washing;k-phw-sleep-rest"). Every other list has one. | Put the space back. |
| days.csv:32 (day 31, `note`) | SOFT | It still says the hearing and vision sentence is kept "if the HECAT PHW read lists it". The same open condition was settled on day 59. This text is older than this change. | Settle it the same way, or drop the condition. |

Counts: 0 FIRM, 4 SOFT.

**All changes in this layer**
- `note`, 17 rows. Mark names only (now "shown, shown with help, not yet seen"): days 5, 13, 24, 32, 38, 45, 50, 61, 66, 74, 78 and also 11 and 29. Day 18: "one-minute visit" becomes "90-second visit", plus the mark name. HECAT ties: days 30 and 31. Day 59: the dentist sentence is settled.
- `goal`, 6 rows: "not yet" becomes "not yet seen" (days 13, 28, 40, 56, 68, 84).
- `skills`, 2 rows: day 8 gains k-fn-water-first, and day 11 gains k-phw-hand-washing.
- `retrieves`, 1 row: day 9, spacing only.
- scope-and-sequence.md:27: the mark names, with "shown with help covers a step seen on some tries or only after a cue". This is word for word frame.md:74.
- The frame did not change since the last read.

**Are they right**
- Day 8: the goal holds a water break and the code S7.2.1 (name healthy habits), so the water skill belongs.
- Day 11: washing is used in the valuing item (s02-E6a and s02-E6b), so the skill belongs.
- Day 30, HBO1 and HBO5: hygiene and stopping the spread of germs. Right for a cough-and-wash day. HBO3 (eyes and ears) was wrong there.
- Day 31, HBO3, HBO4 and HBO5: eyes and ears, sun, and the cough-and-wash card held by pairs. Right.
- Day 59, HBO11: checkups and screenings. Right, and the coverage map lists 11 for unit 12.
- Day 18 codes S4.2.1, S4.2.2 and S4.2.5 match the goal and the frame's unit 3 row.

**Minutes, day 18**
- 30 minutes less about 12 for the pictured scenes and 5 for the response leaves 13. Set-up and collecting take about 2, so 11 are left for hearing.
- 11 minutes at 90 seconds is 7 children. The rest of the class is 20, so 13 are heard later: 13 x 1.5 = 19.5 minutes. The ten from day 17 need "says back" only: 10 x 0.5 = 5 minutes.
- That is about 25 minutes across the week, in short visits by the classroom teacher. At one minute a visit it was 11 in the period and 9 later, so the same routine was already needed. The frame allows it (frame.md:71-72).

**Safety:** nothing changed. The class draws in seats while the teacher sits at a side table in the same room.

**For the lower layers:** nothing found. I looked only at where unit 3's section and items touch these rows.

Not checked: rows and columns the packet does not show as changed.

<!-- read-kind delta -->
<!-- read-hashes {"ss:health-grades-k-to-2": {"data/plans/health-grades-k-to-2/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "ac03b8e11a9c4159", "docs/courses/health-grades-k-to-2/scope-and-sequence.md": "4165f200bb7b2719"}} -->
