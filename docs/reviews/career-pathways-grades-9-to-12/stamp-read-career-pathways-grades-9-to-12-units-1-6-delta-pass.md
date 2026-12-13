STATUS: PASS
Small-change read of unit:career-pathways-grades-9-to-12:1, :2, :3, :4, :5, :6

## unit:1 (s01.md)
Changed: items 10 and 11 reworded (flyer correction; blank six-step record with worked totals in the key); exit tasks for rows 2 and 8.
Verdict: PASS. Item 11 key re-checked: 3×4+1×2=14, 1×4+4×2=12. Rows 2 and 8 still fit days.csv days 2 (dated goals, steps taken, check date) and 8 (ballot argument and tally).

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| none | | | |

## unit:2 (s02.md)
Changed: Emergency response replacement item now asks for the change in combined backlog.
Verdict: PASS. 23+16=39, 18+27=45, up 6 is correct. "Down 6 reverses the years" sits under miss A (date or population lost), which is acceptable.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| none | | | |

## unit:3 (s03.md)
Changed: readiness item 3, end-test items A and C reworded; exit tasks for days 45, 48 and 49.
Verdict: PASS. Item C arithmetic checked: 48.2/440.9 is 10.9%, 0.8/40.5 is 2.0%; the misses 9.9% and 1.9% use the later base. Item A key stays inside the estimate's scope. The exits still match the days.csv goals for 45, 48 and 49.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| none | | | |

## unit:4 (s04.md)
Changed: items 62 and 63 reworded; section 7 readiness line and respond-day paragraph; section 8 short-session timing.
Verdict: PASS. Day 67 adds up to 5+10+15+5 = 35 minutes plus 10 for readiness, which is 45. The readiness line points to s05 item 3, which exists and matches the days.csv day 67 note (job search step and a resume line). Session 3 adds up to 30+10+5 = 45, and the 25 device minutes fall inside it. Item 62 gives 50−48 = 2 mm.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| s04.md:142 | SOFT | "At home work the missed case together" reads oddly in a group-respond paragraph. It follows the home-learner phrasing used in s03 and s05 | none |

## unit:5 (s05.md)
Changed: readiness item 3; end-test items 2, 3, 4, 5, 7 and 8a/8c recast as questions with fields.
Verdict: PASS. The codes, look-fors, keys and miss letters are unchanged. Key 8c (25% of 24) still holds.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| none | | | |

## unit:6 (s06.md)
Changed: "up to 30" qualifier; plan for 31 to 40 students (fourth panel, nine-meeting plan with meetings 1 to 4); day 83 exit prompt.
Verdict: PASS. Meetings 1 to 4 each add up to 45. Inside meeting 2, 8+6 = 14 for checks and test, and 10 teams × 45 s fits in 8 minutes. Meeting 3 has 3 sources × 4 = 12. The fourth panel is taken from work time, as frame unit 6 requires. The early-senior mapping covers nine meetings on days 80 to 88. The day 83 key is correct: both carts reach the center on turn 1, and holding the north cart moves it to turn 2.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| s06.md:57 | SOFT | On the full path (three meetings a week), "the extra meeting immediately before the regular three" does not name which work session gives way, and day 90 (plan day) is the meeting right before 91 | none |
| s06.md:129 | SOFT | "Regular plan day split" is not given anywhere else in s06. The numbers stand on their own (sum 45) | none |

RIPPLE: none

## For the lower layers
- u06-1 and the day pages for 81 to 90 should carry the 31-to-40 nine-meeting plan and say which full-path work session becomes the fourth panel.
- Day 83 page: use the new timing-diagram prompt and key.
- Day 67 page: the readiness check uses s05 item 3 in its reworded form.

## Fixed and re-checked
none. `python -X utf8 scripts/unitplan.py check career-pathways-grades-9-to-12`: all PASS (s01 to s06, u01-1 to u06-1).

<!-- read-kind delta -->
<!-- read-hashes {"unit:career-pathways-grades-9-to-12:1": {"docs/courses/career-pathways-grades-9-to-12/s01.md": "731f15842300dde0"}, "unit:career-pathways-grades-9-to-12:2": {"docs/courses/career-pathways-grades-9-to-12/s02.md": "449b6b3721d04e28"}, "unit:career-pathways-grades-9-to-12:3": {"docs/courses/career-pathways-grades-9-to-12/s03.md": "0477d33c9a8efd39"}, "unit:career-pathways-grades-9-to-12:4": {"docs/courses/career-pathways-grades-9-to-12/s04.md": "fa9a484de791afd9"}, "unit:career-pathways-grades-9-to-12:5": {"docs/courses/career-pathways-grades-9-to-12/s05.md": "516a2465fd5b0a6e"}, "unit:career-pathways-grades-9-to-12:6": {"docs/courses/career-pathways-grades-9-to-12/s06.md": "ef5b24c762a44ca9"}} -->
