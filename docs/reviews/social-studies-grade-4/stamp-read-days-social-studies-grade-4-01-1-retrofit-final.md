STATUS: PASS
Line: days social-studies-grade-4 1-4

Read d001 to d004 in full, in order, with their items (items.csv, keys built from wrongs.csv), the pieces they print, the plan's day blocks, days.csv rows 1 to 4 and s01.md fields 4 to 6. Each day runs its engine (`sources`, the default for Understanding and Application) in substance, not only in names: I1 every warm-up is a written retrieval every child does (P1-1 and the Trail Map; the J, M, A, B, C repairs; P3-R; P4-R) and the teacher scans it; I2 every Together has `Show:` (cards on day 1, mark the page on days 2 to 4) and a real move (scan all 30, retrace to the legend or pointer, rematch, recheck); I3 On your own is 10, 15, 15 and 17 minutes of solo paper work a nine-year-old can do, with a five-minute group of up to four named from the last exit from day 2; I4 every exit is paper, every child, before the end, and Tomorrow hands off both ways (the gate passes). Goals, items, exits, sources and hand-offs from days.csv and s01.md are all kept. One FIRM: the day 3 student page carried a parent line and printed s01-P3-E twice. Fixed.

Arithmetic for one adult and 30 children: Partners hearing of six named children is three pairs times two 45-second turns, 4.5 minutes, inside each 5-minute Partners part, while 12 other pairs compare in parallel; day 1's Partners adds a 2-minute class posting, 4.5 + 2 + 0.5 transition = 7. Small groups are one at a time, 5 minutes, at most four children, with the other 26 on named written work. After-class marking is stated (30 x 90 s = 45 min; day 4, 30 x 60 s = 30 min).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-4/u01-1/d003.md:100 | FIRM | other | The student page printed "Match the shapes on the silhouette sheet. Your child writes [[s01-P3-E]] alone.", an At home sentence addressed to a parent, so the child's page talked to a parent and printed item s01-P3-E twice (again at line 102). | Fixed: line now reads "Match the shapes on the silhouette sheet." |
| courses/social-studies-grade-4/u01-1/d001.md:46-47 | SOFT | timing | The day's goal, "write the supporting questions together", gets 2 minutes of whole-class posting inside a Partners part after 4.5 minutes of hearing. It fits only because the five questions are pre-written on the strips (24 seconds each). | None needed. Optionally say "post the five strip questions in the class's words" so a teacher does not try to compose them from scratch. |
| courses/social-studies-grade-4/u01-1/d003.md:28-35 | SOFT | timing | Together has two scanned rounds in 5 minutes: trace about 1 min, walk-scan 30 pages about 30 x 3 s = 1.5 min, match 0.5 min, scan again 1.5 min = 4.5 min, which leaves 30 seconds for any retrace. | Check the desert match by sheets held up (one look) instead of a second walk. |
| courses/social-studies-grade-4/u01-1/d004.md:38 | SOFT | one-adult | "Everyone points west of the prime meridian on the globe": one globe at the front, so 30 children cannot each point on it, and the teacher cannot scan pointing. The real show is the locator mark, which is scanned. | "Everyone points toward the western half of the teacher's globe from their seat, then marks that half on the locator." |

Counts: 1 FIRM, 3 SOFT. Per day: d001 0 FIRM, 1 SOFT; d002 0 FIRM, 0 SOFT; d003 1 FIRM (fixed), 1 SOFT; d004 0 FIRM, 1 SOFT.

Retrofit verdict per day:
- Day 1, sources: better. Every child shows a strip match and works alone before talk; the old Hook/Retrieval split is now one scanned warm-up.
- Day 2, sources: better. Tag and arrow repairs are shown and rechecked by all before solo tracing, and the E1 group is named.
- Day 3, sources: better. The landform trace is checked for every child before the caption and omission work; the student page slip is now fixed.
- Day 4, sources: better. Ten-plus minutes of solo strip work with the E3 group named; the globe step is the only soft spot.

Items whose printed task or key changed: none (s01-P3-E's stem is unchanged; only a stray second print was removed).
Data fixes for the lead: days.csv `check_min` for days 1 to 4 still lists the pre-retrofit parts (for example day 1 "Hook 7; Retrieval 6; Supporting questions 10; Supported work 12; Exit ticket 5"). Minutes still total 40. If the column should mirror the day, set: day 1 "Warm-up 9; Teach 3; Together 6; On your own 10; Partners 7; Exit ticket 5"; day 2 "Warm-up 5; Teach 4; Together 6; On your own 15; Partners 5; Exit ticket 5"; day 3 "Warm-up 5; Teach 5; Together 5; On your own 15; Partners 5; Exit ticket 5"; day 4 "Warm-up 5; Teach 3; Together 5; On your own 17; Partners 5; Exit ticket 5".
For the layer above: none.
Checked / not checked:
- Checked: header fields, leans_on pieces present, every part's text against the plan block, every item id against items.csv and its key, student pages (sides, frames, item order), At home blocks, Tomorrow hand-offs both ways, I1 to I4 in substance, one-adult arithmetic for Partners, groups and exits.
- Checked keys: P1-4 (4 x 50 = 200), P1-5 (north left, east up), F2-2 (arrow down, page-up south), P2-RC (3 x 40 = 120), X2, X3b against the inset labels, X4.
- Not checked: printed side count (lesson.py reports "sides not counted"), SVG coastline accuracy.
The read found 1 FIRM. Fixed and re-checked:
1. d003.md:100, removed "Your child writes [[s01-P3-E]] alone." from the student page.
Checks after fixes: clean (dayshape report names none of days 1 to 4; lesson.py check d001 to d004: 0 failures).

<!-- read-hashes {"day:social-studies-grade-4:1": {"courses/social-studies-grade-4/u01-1/d001.md": "170b78a597c3eff7"}, "day:social-studies-grade-4:2": {"courses/social-studies-grade-4/u01-1/d002.md": "eebe25d4b8e000ea"}, "day:social-studies-grade-4:3": {"courses/social-studies-grade-4/u01-1/d003.md": "30967a80d0dc16f3"}, "day:social-studies-grade-4:4": {"courses/social-studies-grade-4/u01-1/d004.md": "0b6008779cff0640"}} -->
