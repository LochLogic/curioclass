STATUS: PASS
Line: ss algebra-i (trusted final read)

I read all of docs/courses/algebra-i/scope-and-sequence.md and every row of data/plans/algebra-i/days.csv, limited to the scope columns. I checked them against frame.md, the algebra-i rows in frames.csv and course-list.csv, the 28 alg1- progression rows, RUBRIC-MATH-HS.md, the math lens, DEFAULTS.md and the CCSS code list. Unit order, names, day spans, weeks, the 151 + 9 = 160 total, owned-row placement, end-of-unit and course-level checks, and codes all agree with the layers above. Three FIRM faults were found, all contradictions with the frame. Unit 1 readiness was on the wrong day. The high school focus bar was described as missing and the list as provisional. Both mid-unit assessments sat in different lessons from the ones the frame names. All three are fixed. The mid-unit move landed together with the matching unit 2 and unit 7 plan edits, so the unit-plan gate stays clean.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:15-17, 37, 45, 127; days.csv days 1 to 3 | FIRM | contradicts frame | Unit 1 readiness was in the last ten minutes of day 1. Frame lines 8 and 13 and the Respond source-map row put it in the five-minute openings of days 2 and 3, after day 1's hook, because a full base lesson leaves no ten minutes on day 1. | FIXED. Day 1 has no readiness (assess emptied; the m6/m7 skill tags moved off it). Day 2's opening is readiness part 1 (m6-data-displays). Day 3's opening is readiness part 2 (m7-compare-populations and the box-plot model from m7-random-samples). Reminders run in days 3 and 4. The scope prose, the inventory rows, the opening rule and fold row 3 -> 4 now say this. The assess column stays empty on days 2 and 3: see For the layer above. |
| scope-and-sequence.md:158, 182 (focus account, For the lead 2) | FIRM | false fact; contradicts frame | The scope called its list "provisional ... pending the shared high school bar" and said "the high school mathematics bar is still absent". docs/RUBRIC-MATH-HS.md has been on file since 2026-11-15, and frame line 10 says to use its list. | FIXED. The account now names the rubric's list and notes that S-IC.A.1 has no Algebra I day and that grades 6 to 8 applications are not counted separately. The false sentences are gone. The figure was recounted for the moved readiness minutes: 5,398.33 of 6,780, 79.62 percent. |
| days.csv days 30, 34, 142, 144 (and 31-32, 35-36, 143-146); scope-and-sequence.md:53, 95, 154, 158, 162, 185 | FIRM | contradicts frame | Frame line 8 and source-map rows Alg1.2 and Alg1.7 put the mid-unit assessments in unit 2 base lesson 13 (day 30) and unit 7 base lesson 12 (day 142). On those days the opening, warm-up and cool-down give way to a 20-minute assessment, the activities and synthesis keep the other 30 minutes, and the response sits in the next two openings. The scope uses base lessons 17 (day 34) and 14 (day 144) and keeps a 5-minute opening plus a 25-minute core. | FIXED. days.csv: day 30 Check, assess=mid (A-CED.A.4; A-REI.D.10; A-REI.C.6; A-REI.B.3), day 34 Understanding; day 142 Check, assess=mid (A-REI.B.4; A-SSE.B.3a; A-REI.B.4a; A-REI.B.4b; A-SSE.A.2), day 144 Fluency; response notes moved to days 31-32 and 143-144 (days 35-36 and 145-146 now carry the standard opening note). Scope lines 53, 95, 127, 154, 158, 162, 185 and fold row 32 -> 33 now say days 30 and 142, no opening on a mid day, 20 assessment plus 30 lesson minutes, response in the next two openings. Focus figure unchanged at 79.62 percent (all moved minutes are on-list codes). Unit plans s02.md and s07.md follow: see For the layers below. |
| scope-and-sequence.md:15-35 (inventory day lists) | SOFT | precision | Some grade 6 to 8 day spans no longer match those courses' current days.csv (m8-linear-equations runs 72-81, 90-91; m8-integer-exponents 118-126, 136; m8-function-define 93-96, 103-104, 114). The last-use grade, which is what the ladder rule turns on, is right in every row. | Refresh the spans on the next scope edit. |
| days.csv day 131 note | SOFT | wording | "grade 8 rows receive retrieval, overriding frame readiness wording": the frame now says retrieval for grade 8 rows, so nothing is being overridden. | Delete "overriding frame readiness wording". |
| scope-and-sequence.md:45; days.csv day 15 | SOFT | source use | Frame line 11 says modeling prompt 1 has a public worked model for students to evaluate. Day 15 critiques "an original sample response". That is allowed but differs from the frame's wording. | None needed. Unit 1 may use either. |

Counts: 3 FIRM, 3 SOFT.

For the layer above:
- scripts/sequence.py is not a layer, but it sits above this edit. Its readiness rule (lines 346-371) and rule2_notes allow unit 1 readiness only on day 1 ("lead rule 2026-11-14"). The frame's later placement, the openings of days 2 and 3, fails that check when tagged assess=readiness ("a readiness check that is not on the previous unit's last day..."). So days 2 and 3 carry readiness in their notes with assess left empty. The gate prints one note: "unit 1 (rule 2): m7-random-samples (last used grade 7)". The lead should let sequence.py accept unit 1 readiness in the openings of days 2 and 3, then set assess=readiness on those two days.
- Otherwise none. The frame and the progression rows make the scope reachable.

For the layers below:
- DONE: the mid-unit fix landed in one change with the unit-plan edits below (script /tmp/scope-reads/alg1_edit_mid.py, checked against frame line 8 and source-map rows Alg1.2 and Alg1.7, then run; days 145 and 146 notes tidied to the standard opening note). Units 2 and 7 plans were edited only to follow days.csv and wait for their re-read.
  - days.csv day 30 becomes Check, assess=mid. Goal: "...check the resulting pair, then complete the mid-unit assessment". Codes: A-CED.A.4; A-REI.D.10; A-REI.C.6; A-REI.B.3. Covers equations, formulas, graph meaning and graphed systems. Substitution is taught that day; elimination is not assessed.
  - Day 34 becomes Understanding, no assess. Codes: A-REI.C.6; A-REI.D.10.
  - The response openings move from days 35-36 to days 31-32.
  - Day 142 becomes Check, assess=mid. Codes: A-REI.B.4; A-SSE.B.3a; A-REI.B.4a; A-REI.B.4b; A-SSE.A.2. Covers roots, zero product and factoring; completing the square is not assessed.
  - Day 144 becomes Fluency. Codes: A-REI.B.4a; A-REI.B.4b.
  - The response openings move from days 145-146 to days 143-144.
  - Mid days use 20 minutes of assessment plus 30 of lesson, with no opening.
  - Scope lines 53, 95, 154, 158 (mid days count 30 lesson minutes), 162 and 185 are updated to match. The focus figure stays 79.62 percent.
  - DONE s02.md: day list rows 30-36 refreshed from days.csv; kinds count (understanding 11, fluency 7); mid-unit items M1-M4 on day 30 for A-CED.A.4, A-REI.D.10, A-REI.C.6 (graphed systems only; substitution and elimination not sampled) and A-REI.B.3 (equations only); day 30 timing (no opening, 30 lesson minutes, 20 assessment as the exit); marking after day 30, response in the openings of days 31 and 32; goal-map and exit rows moved from day 30 to day 34; U6 tool and prerequisite-minute rows for days 30-36 (total still 1,232 of 1,267, 97.24 percent).
  - DONE s07.md: day list rows 142-146 refreshed; kinds count (understanding 10, fluency 6) and rigor percentages; mid-unit items on day 142 for A-REI.B.4 (parts), A-SSE.A.2 (new M1, difference of squares), A-REI.B.4b (inspection and square roots), A-SSE.B.3a, and an A-REI.B.4a row stating it is not sampled at mid-unit and is assessed on day 156; sitting and timing note; marking after day 142, response in the openings of days 143 and 144; goal-map and exit rows moved from day 142 to day 144; U6 rows 142-146 (prerequisite total still 970 of 995).
- s01.md section 4 and its day 1 timing ("day 1, the last ten minutes") must move readiness to the openings of days 2 and 3, and its day 2 reminder must follow the new notes. The day-table copies of days 1 to 3 need the new notes.

Checked:
- Units 17, 29, 13, 21, 24, 20 and 27 days sum to 151. Checks and respond days at 60-62, 108-110 and 158-160 add 9, for 160. Each unit's span and weeks match the frame (for example day 63 falls in week 13 and day 111 in week 23). Check weeks are 12-13, 22 and 32.
- Base lessons: 16 + 26 + 10 + 18 + 21 + 17 + 24 = 132. Unit 1 has 16 lessons in 14 meetings. Each unit adds one modeling, one end and one respond day.
- Every frame-owned code is assessed on its unit's end day after teaching. F-LE.A.3 is completed on day 129, as the frame says. All 63 codes in days.csv exist in ccss-math-standards.txt.
- Every one of the 28 alg1- rows is placed.
- Ladder rule: m6 and m7 rows get readiness; m8 rows get retrieval only. Last-use grades were confirmed against the grade 6, 7 and 8 days.csv files.
- Minute budgets add up: day 6, days 53-58, day 114, the end days, course-check days 158-159 (5+35+10, and 5+25+10 for 40-minute periods), response days, and every 40-minute shorter-path budget (cohorts of 11, 9 and 10 at 3 minutes fill 33, 27 and 30 minutes).
- Fold arithmetic: 10 x 50 = 500 and 8,000 -> 7,500; 10 x 40 = 400 and 6,400 -> 6,000.
- Focus account rebuilt by script. The old text's 5,408.33 / 6,780 = 79.77% reproduced exactly. After the readiness move it is 5,398.33 / 6,780 = 79.62%.
- Cross-subject day and week claims for Biology units 5, 9 and 10 and ELA unit 6 match the frame.
- Safety cells are empty, as math requires. Privacy controls (anonymous data, given money amounts) match the frame.

Not checked: unit plans, section plans, days, items.

The read found 3 FIRM. Fixed in the scope and re-checked:
1. Unit 1 readiness moved from day 1's last ten minutes to the openings of days 2 and 3 (days.csv days 1-3; scope lines 15-17, 37, 45, 127; fold row 3).
2. The focus account now uses the rubric list on file, with no "provisional" or "bar absent" claims, and the recounted figure of 79.62 percent (scope lines 158 and 182).
3. Mid-unit placement moved to day 30 (unit 2 base lesson 13) and day 142 (unit 7 base lesson 12), as the frame says: days.csv days 30-36 and 142-146; scope lines 53, 95, 127, 154, 158, 162, 185 and fold row 32 -> 33. Unit plans s02.md and s07.md follow and wait for their re-read.

SOFT fixes applied: none. The other SOFTs are accepted. sequence.py check: 0 failures, plus one rule-2 note on m7-random-samples. frame.py check: algebra-i 0 failures. Gate: 0 new failing lines (after the mid-unit move: sequence.py check 0 failures; gate 0 failing, one pre-existing rule-2 note). Result after fixes: PASS

<!-- read-hashes {"ss:algebra-i": {"docs/courses/algebra-i/scope-and-sequence.md": "155dd84e4e6f2862", "data/plans/algebra-i/days.csv": "1241546bfa425535"}} -->
