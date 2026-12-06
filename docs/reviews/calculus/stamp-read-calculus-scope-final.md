STATUS: PASS
Line: ss calculus (trusted final read)

Read cold: docs/courses/calculus/scope-and-sequence.md in full and every row of data/plans/calculus/days.csv (scope columns only), judged against docs/courses/calculus/frame.md, the calculus rows of data/plans/frames.csv and data/plans/course-list.csv, the 30 calc- rows of data/progressions/math.csv, and CUR-CA.1 to CUR-CA.30 (data/standards/curio-math-electives.txt) with G-GMD.A.2 (ccss-math-standards.txt). The scope and days.csv agree with each other and with the frame on unit count, order, names, day spans (14, 22, 14, 15, 16, 9, 9, 17, 10, 12, 13; 151 + 9 = 160), weeks, checks, readiness, retrieval, modeling drafts and revisions, and the minutes line. Every owned row is taught and then assessed on its unit's end day. The read found 2 FIRM. Both came from the scope contradicting the frame: day 89's kind, and where the day 142 fold-in goes. Both are fixed in the scope's home.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 89; scope-and-sequence.md:72 | FIRM | contradicts frame | The frame (Day kinds bullet) says choosing an integration method is "first taught on day 89, an Understanding day (it is a CUR-CA.17 clause)". Under the frame's definitions, the first teaching of a method is an Understanding day. days.csv and the scope type day 89 as Application. | days.csv day 89 kind Application -> Understanding, and its note "so Application, not Fluency" -> "so Understanding, not Fluency". Scope line 72 "an Application day" -> "an Understanding day". |
| scope-and-sequence.md:126 | FIRM | contradicts frame | The frame's trim order (A tight course, step 2) folds day 142 "into the openings before its end-of-unit assessment". The scope folds it into "the openings of days 143 to 147", which is the end day, the respond day and three unit 11 days, all at or after the assessment. | Changed to "The openings of days 138 to 141, before the day 143 assessment". |
| days.csv day 11 | SOFT | day kind | The CUR-CA.3 clause "choose a constant to make a piecewise function continuous" first shows up on an Application day. It reads as using day 10's definition on a new case, so it is accepted. | none |
| days.csv day 5 (alg2-rational-functions) | SOFT | retrieval placement | The progression says calc-limits-meaning opens with this retrieval. The scope puts the task on day 5, the first calc-limit-techniques day, and practices rational graphs in day 2's opening. The frame names no day, so it is accepted. | none |
| scope-and-sequence.md:78 | SOFT | wording | "slope fields take two teaching days and separable models four, as the rows' loads (4 and 5 of the unit's 9) ask" leaves out day 94 and the assessment and respond days, so the numbers are loose. | none |

Counts: 2 FIRM, 3 SOFT.

For the layer above: none
For the layers below: no unit plans exist yet (docs/courses/calculus has no sNN.md). When s06 is written, it should type day 89 as Understanding. A unit 10 short path should fold day 142 into the openings of days 138 to 141.

Checked:
- Unit spans and counts match the frame and frames.csv: 11 units, 160 days, 50 minutes, 5 a week, 32 weeks. Checks are on days 82 to 84, 120 to 122 and 158 to 160. Weeks follow ceil(day/5) for every unit and check (for example, 81 falls in week 17 and 120 to 121 in weeks 24 to 25).
- Days are numbered 1 to 160 with no gaps, and the kinds are valid. Each unit has its end on the second-last day and its respond day on the last. All 30 calc- rows are taught before their end day, and every code on a Check day is taught earlier (script).
- The modeling draft-to-revision gaps are at least two nights: 43 to 45, 61 to 63, 98 to 100 and 107 to 110. No revision falls on an end day, a respond day or a first-teaching day.
- Readiness checks sit on days 1, 36, 50, 65 and 102, and the retrieval days match the frame's Seams tables. The seven rule 2 notes are the expected accelerated-path rows.
- Minutes: 50 + 50 + 270 + 375 = 745 of 7,550, which is 9.9 percent. The cap is 15 percent, about 1,132. 17 + 10 = 27 retrieval tasks, matched to days.csv.
- Math: x^(-1/2) on (0,1] gives 2. x^(-2) on [1,infinity) gives 1. 1/x diverges at both ends. The semicircle arc from x = 0 to r/2 is pi r/6. Logistic growth is fastest at K/2. The Cavalieri comparison of a hemisphere with a cylinder minus a cone is correct, and the napkin ring's volume depends only on its height.
- Check codes on days 82, 83, 120, 121, 158 and 159 match the scope's check table and the frame.
- Fold-in list: 10 days, 500 minutes, leaving 150 course days. The first five follow the frame's trim order and its Grade 12 calendar.
- Base-text section numbers match the frame's Source map and source-map.csv (5.5, 8.6, 9.1 to 9.4, 10.3.5, 12.1 and 12.2).
- sequence.py check calculus: 0 failures, 7 expected rule 2 notes. frame.py check: calculus 0 failures.

Not checked: unit plans, section plans, days, items.

The read found 2 FIRM. Fixed in the scope and re-checked:
1. data/plans/calculus/days.csv day 89: kind changed to Understanding, and the note changed to match. The edit used the csv module and changed only that row. docs/courses/calculus/scope-and-sequence.md line 72 now calls day 89 an Understanding day.
2. docs/courses/calculus/scope-and-sequence.md Shorter path table: day 142 now folds into the openings of days 138 to 141, before the day 143 assessment.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:calculus": {"docs/courses/calculus/scope-and-sequence.md": "a9bcdeecdb191047", "data/plans/calculus/days.csv": "dd96fb22f45aea29"}} -->
