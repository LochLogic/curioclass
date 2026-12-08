STATUS: PASS
Line: section social-studies-grade-1 2.1 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-1/u02-1.md in full and its eight pieces in courses/social-studies-grade-1/u02-1/ (cards-actions-strip, cards-exits-11-13, cards-room4, family, opener, pages-month-and-year-strip, photo-johnston-dog, record), against s02.md, the days.csv rows for days 11 to 13, items.csv and wrongs.csv rows s02-X11, X12, X12b, X13 (and E1 to E3 for the items the section owns), materials.csv rows for unit 2, the progression row ss1-calendar-time, and the frame and scope lines naming unit 2. Verdict as found: one FIRM, a wrong fact in a piece (the month page was specified with five week rows, which cannot hold a 31-day month that starts late in the week, or a 30-day month that starts on Saturday, such as the class's real page some months). Everything else agrees: the days, kinds, goals and codes match days.csv; the exits match items.csv and wrongs.csv; every day sums to 30 minutes and the rotating six fit inside supported work; the safety and sensitivity controls hold (no birthdays, home events or family photographs; Room 4 is said to be pretend; the dog photograph is said to be another school). Fixed; PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-1/u02-1/pages-month-and-year-strip.md:15 | FIRM | wrong fact | "five rows, one for each week": some months span six week rows, so the printed page (and the real class page built on "this same layout") cannot hold them | Changed to "five or six rows as the month needs, one for each week." Done. |
| docs/courses/social-studies-grade-1/u02-1.md:37 | SOFT | assessment case rehearsed | Error A's teaching example uses "the leaf drawing"; leaf drawings are the day 18 item 1 case | Use the sprout or a wind picture in the wrong example. |
| docs/courses/social-studies-grade-1/u02-1.md:41 | SOFT | assessment case near | Error F's example uses December 8, the date of day 18 item 3's music day | Use another December date, such as December 2. |
| docs/courses/social-studies-grade-1/u02-1.md:22 | SOFT | clarity | "a fourth group each day, so four groups of six" reads oddly; it means one group of six on each of days 13 to 16 | "one group of six each day, groups A to D". |
| courses/social-studies-grade-1/u02-1/record.md:13 | SOFT | completeness | The rotation names the six heard on days 11 to 17 and 19 but not day 18 (the day 18 file uses the third six) | Add "the third six on day 18". |
| docs/courses/social-studies-grade-1/u02-1.md:54-83 | SOFT | check script | plan.py shape-note fails on days 11, 12 and 13 (no "Shared shape" note); course-wide (83 lines), in the gate baseline | Add a one-line Shared shape note per day in a course-wide pass. |

Counts: 1 FIRM, 5 SOFT.

Items whose printed task or key changed: none
For the layer above: s02.md field 5 exit table, day 13: the case (bird count February 12, class visit May 7, kite drawing August 19) differs from items.csv s02-X13 (class visit May 7, paper boat drawing August 19, weather chart February 12); suggest the unit plan row copy the item. s02.md field 5 item 3 (puppet show, class walk, seed planting) differs from s02-E3 (music day, first assembly, book swap) and s02-E3b (spelling bee, field trip); suggest the unit plan copy the items.
For the layers below: none

Checked:
- Days 11 to 13 kinds, goals, codes, school days, notes and retrieval task against days.csv and s02.md field 4.
- Exits E11 to E13 against items.csv and wrongs.csv (stems, answers, wrongs, error letters); exit cards against the items.
- Minutes per part (each day 30) and the rotating six inside supported work (6x60 s, 6x80 s).
- Calendar facts on every printed page (same-column dates one week apart: March 2, 9, 16; November 4, 11; June dates).
- Johnston dog photograph caption, date and credit (Library of Congress record 2001703662: "Classroom scenes in Washington, D.C. public schools: studying live dog, 5th Division", 1899?); the fairness line (Washington schools were separated by race; families went to court) is accurate.
- Family note against s02.md field 9 (birthdays optional, no photographs or family history), English and Spanish.
- Action cards: two per part (finished, going on, planned).
- unitplan.py (PASS), plan.py (only shape-note, baseline), printday.py and keypages.py (no FAIL), gate.py.
Not checked: day files.

The read found 1 FIRM. Fixed and re-checked:
1. pages-month-and-year-strip.md line 15: "five rows" changed to "five or six rows as the month needs".
Checks: unitplan.py PASS for s02.md, u02-1.md, u02-2.md; plan.py only the course-wide shape-note lines (baseline); printday.py and keypages.py no FAIL; gate.py 0 failing findings against its baseline, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-1:2.1": {"courses/social-studies-grade-1/u02-1/cards-actions-strip.md": "f7b5d19202deb710", "courses/social-studies-grade-1/u02-1/cards-exits-11-13.md": "87058d86a281d76d", "courses/social-studies-grade-1/u02-1/cards-room4.md": "ab5a7a8f66aca86b", "courses/social-studies-grade-1/u02-1/family.md": "c98e5496b173d7e4", "courses/social-studies-grade-1/u02-1/opener.md": "10f6a342113c4817", "courses/social-studies-grade-1/u02-1/pages-month-and-year-strip.md": "d98230a3bb6a3294", "courses/social-studies-grade-1/u02-1/photo-johnston-dog.md": "343e2ebbf5af6b36", "courses/social-studies-grade-1/u02-1/record.md": "804ef9d9fe5ede76", "docs/courses/social-studies-grade-1/u02-1.md": "2abcf7abeaa04c37"}} -->
