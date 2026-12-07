STATUS: PASS
Line: frame career-pathways-grades-9-to-12 (trusted final read)

I read docs/courses/career-pathways-grades-9-to-12/frame.md in full, without looking at earlier reviews. I judged it against the layers above: its frames.csv row (6 units, 96 days, 45 minutes, 3 a week, 32 weeks, year), its course-list row (`grade:10`) and all 143 grade 10 rows of data/progressions/cte.csv, notes included. I also checked cte-excluded.csv (the 5 adult-only codes), the lens, STANDARD.md, APPROACH.md, cte-edges.md and the AGENTS.md rules. Following the seams one hop, I checked the Exploration frame's unit and day ranges, and I checked the CALENDAR check weeks. As found, the frame failed with 4 FIRMs:
- One claim cites STANDARD.md for something STANDARD.md does not say.
- There are three places where the frame contradicts itself:
  - The readiness count on line 19 says "units 2 and 3", but unit 3 has none of those leans.
  - Unit 2's readiness check lists more items than the frame's own limit of two items beyond the APPROACH pair.
  - Unit 6's readiness check assumes a grade 6 row from the optional library course. This contradicts line 19 (optional-course leans are bridges), the Models table and the row's cross_subject (library `g9-lateral-method`).

Everything else holds: the arithmetic, the placement of all 143 rows, the owned and carried codes, the seams and the safety and sensitivity controls. All 4 FIRMs are now fixed in frame.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:9 | FIRM | claim the source does not support | "STANDARD.md section 3, "Pathways' width", rounds this to about 70": STANDARD.md has no such figure (no "70" anywhere in it or in APPROACH.md) | Changed the parenthesis to "(STANDARD.md section 3, "Pathways' width", sets the three clusters)" |
| frame.md:19 | FIRM | self-contradiction | The math grade 7 and `ss8-public-budget` leans "get readiness items (units 2 and 3)", but no unit 3 row leans on them and unit 3's readiness check holds none of them | Changed to "so unit 2's readiness check covers them (the percent item, read from a budget line where Public Service and Safety is shared, the rate item, and the note for `m7-compare-populations`)" |
| frame.md:141 (unit 2, "Why this unit") | FIRM | self-contradiction | Line 19 caps a readiness check at the two APPROACH items plus at most two more, about two minutes each. Unit 2 lists five items: cluster map, dated figure, percent, rate and budget line (plus `m7-compare-populations` folded in) | Now four items: the cluster map placement, a dated figure, a percent read from a public budget line where Public Service and Safety is shared, and a rate. `m7-compare-populations` is named in the note and taught again on the field task sheets that compare two displays |
| frame.md:170 (Cross-subject, `m7-compare-populations`) | FIRM | self-contradiction (same fault, its other end) | "A readiness item before unit 2", no longer true after the fix above | "Named in unit 2's readiness note (its four items are full); the field task sheets that compare two displays teach it again in context" |
| frame.md:145 (unit 6, "Why this unit") | FIRM | self-contradiction; lean on an optional course | The readiness item assumes "library `g6-lateral-reading`, grade 6". Library is optional (lesson 32, line 19), and the row's cross_subject and the Models table name `g9-lateral-method` | Removed "; library `g6-lateral-reading`, grade 6". The item stays on g8-cd3-3-judge-sources |
| frame.md:10 | SOFT | precision | "one field task session in every other unit (4)": five other units, four of them with a field task (unit 6 has work sessions) | "one field task session in units 1, 3, 4 and 5 (4)" |
| frame.md:144, 145 | SOFT | rule 2 wording | Two readiness lists include rows from the year before (rule 2 makes these retrieval): unit 5 lists `e9-w-informative` (it does mark it retrieval) and unit 6 lists "a link in data that is not a cause" (`alg1-correlation-causation`, also named as retrieval on the evidence day) | Move both out of the readiness lists into the "Retrieval:" sentence |
| frame.md:25 | SOFT | match row notes | Health's disclosure steps are listed for Behavioral and Mental Health, Emergency Response, Judicial Systems and Public Safety. The row g10-sub-healthcare-human-social-services also calls for them when a student raises their own situation | Add "and, when a student raises their own situation, Community and Social Services" |
| frame.md:145 | SOFT | wording | Unit 6 is last because it uses "the stereotype and source checks (units 3 and 6)": a unit cannot come after itself | "(unit 3; the source check is taught here)" |
| frame.md:129 | SOFT | completeness | The job-card "Used again in" list for unit 6 omits g10-cd2-r3-enough-facts (its model_in includes job-card) | Add g10-cd2-r3-enough-facts |
| frame.md:142, 143 | SOFT | match row notes | The note on g10-cd2-r1-decide-review puts its carried K/A part before the student chooses their own cluster (unit 1), but the frame carries CD2.K1 and CD2.A1 only in unit 4 | In unit 1, name the student describing their own way of deciding before the cluster choice (CD2.K1, CD2.A1 retaught) |
| frame.md:141 | SOFT | wording | "the routine is taught twice with the teacher before a student runs it alone" holds only on the full path (once on the short path) | Add "on the full path, once on the short path" |
| frame.md:9 | SOFT | precision | "unit 4 ... and unit 6 ... are the longest": unit 4 (13) ties with unit 5 (13) | "unit 6 is the longest and unit 4 among the next" |
| frame.md:153 | SOFT | redundancy | "the one shared block on the short path (the one block on the 64-session path)" says the same thing twice | Drop the parenthesis |

Counts: 4 FIRM, 9 SOFT.

For the layer above: none.
For the layers below:
- For the scope and sequence: unit 2's readiness check now has four items, with `m7-compare-populations` handled in the note. The Leadership and Operations, Retail and Customer Experience and Education Administration and Leadership field task sheets must teach comparing two displays again in context.
- For the scope and sequence: the CD2.K1 and CD2.A1 part of g10-cd2-r1-decide-review ("before choosing their own cluster") needs a place in unit 1 (SOFT above).

Checked:
- frames.csv: 6 units, 96 days, 45 min, 3 a week, 32 weeks, year; course-list `grade:10`.
- Unit days: 12+29+11+13+13+14 = 92, plus 4 course-level days = 96.
- Short path: 8+20+7+8+8+9 = 60, folds 4+9+4+5+5+5 = 32. Floor: 18 closing days (units 1 and 3 to 6) + 20 + 4 + 18 = 60.
- Unit 2: blocks on days 13 to 21 and 22 to 30, packet 31 to 38, plan day 39, assessment 40, respond 41; plan days 20, 29 and 39. Every unit's internal day count was rebuilt from its "In this order" text and matches.
- Every course day mapped to its school day with ceil(n x 160 / 96): units on school days 2-20, 22-69, 74-90, 92-112, 114-134 and 135-157; check 1 on 70 and 72 (weeks 14 and 15); check 2 on 159 and 160; panels on 152-155; grade 12 fold on days 80-88, panels on school days 142-145, check 2 on 149 and 150; progress check in weeks 19 to 23.
- CALENDAR.md grade 10 core check weeks (ELA 9/18/32, geometry 10/21/32, chemistry 11/20-21/32, world history II 8-9/18-19/32); grade 9 placement (ELA grade 9 respond day 66, Algebra I weeks 12-13 and 22, biology week 16); grade 11 Algebra II weeks 14-15.
- All 143 grade 10 rows placed exactly once (no missing row, duplicate or extra id). Each unit's Owned standards cell equals its rows' non-`~` codes, and each "Carried from grade 8" list equals its rows' `~` codes.
- Code counts: 64 owned and 66 carried indicators on 45 rows; 58 owned and 14 carried sub-clusters; 57 learner-goal and practice rows, 6 of them in unit 2; a full-path student meets 72 to 78 rows (three clusters of 4 to 6 sub-clusters each).
- All CTE codes exist in cte-career-clusters-2024.txt; the 5 adult-only exclusions match cte-excluded.csv; there are no intra-grade `assumes` and no `hands_on`.
- Seams: every g8 row named matches the Exploration frame's unit and day ranges (units 1-16, 17-30, 31-45, 48-58, 59-68, 69-84, 85-94). Models carried match model_in and model_out.
- Timings: check-ins 15 x 90 s ≈ 23 min; device turns 15 pairs x 5 min over 3 sessions; mock interview 30 x 80 s = 40 min; panels 10 x 4 min = 40 min; printing 3,470 pages ≈ $174 (unit 6's sheets 180 pages = $9).
- Lean timing: ELA 9 units 4 and 7 (67-84, 117-130), Algebra I units 1, 3 and 5, CS 9 and CS 10 unit placements and school days, library 9 to 12 units 1, 3 and 4 (school days 9-63 and 89-143), civics unit 7.
- Facts: the BLS sources (cpsaat11 gives sex as percent women; the cpsaat37 and cpsaat39 earnings tables), O*NET under CC BY 4.0, the ADA rule against disability questions before a job offer and on reasonable accommodation, the 1:12 ramp, the federal remote pilot certificate, the six sensitive sub-clusters and the leave-out wording matching STANDARD.md section 5.
- The safety controls (card and coins, paper-only drone, lighting, machinery and vehicle tasks, dilution series with no biological materials, no tasting, soil and seed handling) match the row notes.
- No em dashes, no UK spellings, no product names.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. frame.md:9: the unsupported attribution is replaced. The text now reads: "(STANDARD.md section 3, "Pathways' width", sets the three clusters)".
2. frame.md:19: the line now reads: "are two or more grades back, so unit 2's readiness check covers them (the percent item, read from a budget line where Public Service and Safety is shared, the rate item, and the note for `m7-compare-populations`);"
3. frame.md:141: the line now reads: "Readiness items in the last ten minutes of unit 1's respond day, four in all: placing a job on the cluster map and reading a dated figure (...), a percent, read from a public budget line where Public Service and Safety is a shared cluster (`m7-percent-problems`, grade 7, three grades back; `ss8-public-budget`, grade 8), and a rate (`m7-unit-rate-fractions`, grade 7); the note names `m7-compare-populations` (grade 7), taught again in context on the field task sheets that compare two displays." frame.md:170, the matching cross-subject row, now reads: "Named in unit 2's readiness note (its four items are full); the field task sheets that compare two displays teach it again in context".
4. frame.md:145: the line now reads: "checking a source laterally (g8-cd3-3-judge-sources, Exploration unit 1) and a link in data that is not a cause".

`frame.py check`: 0 failures. Status flipped to PASS.

Final message to the lead: The read found 4 FIRMs and all 4 are fixed in frame.md, so STATUS: PASS. There are 9 SOFTs. The FIRMs were:
- a claim citing STANDARD.md for an "about 70" figure it does not contain;
- the readiness count on line 19 naming unit 3 by mistake;
- unit 2's readiness check going over the frame's own item limit (now four items, with `m7-compare-populations` in the note);
- unit 6's readiness check assuming the optional library row `g6-lateral-reading` (removed).

frame.py check shows 0 failures. For the layer above: none.

<!-- read-hashes {"frame:career-pathways-grades-9-to-12": {"docs/courses/career-pathways-grades-9-to-12/frame.md": "c10d827368375617"}} -->
