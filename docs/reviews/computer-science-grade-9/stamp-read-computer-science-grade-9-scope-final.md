STATUS: PASS
Line: ss computer-science-grade-9 (trusted final read)

Read cold: docs/courses/computer-science-grade-9/scope-and-sequence.md in full and every row of data/plans/computer-science-grade-9/days.csv (scope columns day to retrieves; the file has no day-layer columns yet), against the frame (in full), its frames.csv and course-list.csv rows, the 17 grade 9 rows of data/progressions/computer-science.csv, the edges file, the lens, STANDARD.md and APPROACH.md (How a day opens), sequence-write.md (the `retrieves` field), CALENDAR.md and the CSTA id and statement files for every code named. The scope carries the frame faithfully: six units in order with 13, 12, 7, 8, 11 and 7 days, 64 days, checks and respond days where the frame puts them, every readiness day, worked example day, grade 8 retrieval day, candidate, device-only id, safety line and sensitivity control. Every owned row is taught and then assessed, and every begun id is marked `~` and left unscored. The read found three FIRM faults: a false calendar claim in the scope, six notes whose retrieval opener named a different row from the `retrieves` column, and a 40-minute day 1 variant that adds up to 41 minutes. All three are fixed in the scope's home. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:17-19 | FIRM | wrong fact (calendar) | Says the scope's check weeks miss every grade 9 core check week except week 32 and day 35, but day 24 (unit 2's end-of-unit, week 12) sits in Algebra I's check weeks 12 to 13 (CALENDAR.md). It breaks no rule, since grades 9 to 12 have no stagger rule and it is not a course-level check, but the claim is false | Added "day 24 (unit 2's end-of-unit assessment, not a course-level check) in Algebra I's week 12" to the exceptions |
| days.csv days 16, 20, 22, 28, 32, 39 | FIRM | internal contradiction | Each note names a retrieval opener from a different row than the `retrieves` column: day 16 used day 15's call but retrieves g9-structures-program; day 20 used day 19's cards (g9-modular) but retrieves g9-optimize-procedures; day 22 used day 16's procedure but retrieves g9-structures-program; day 28 used day 27's search (g9-det-vs-prob) but retrieves g9-optimize-procedures; day 32 used day 26's dice rule but retrieves g9-design-with-structures; day 39's note gives no "how" for g9-modular. sequence-write.md says the note must say how the retrieves rows come back, the scope (lines 47-49) says the column names the opener, and APPROACH.md wants the opener from an earlier unit | Notes now name the retrieves row's item: day 16 "(a unit 1 list loop)", day 20 "(day 18's rewritten procedure)", day 22 "(unit 1's list of records)", day 28 "(a unit 2 procedure with a loop)", day 32 "(unit 1's leaderboard design)", day 39 "...; the change task retrieves unit 2's library function (the random library call)." The `retrieves` column is unchanged |
| days.csv day 1 | FIRM | cannot run in its minutes | The 40-minute variant drops the 3-minute trace and takes the hook to 4: 4 + 6 + 17 + 4 + 10 = 41. The scope's sum (line 242) is 4 + 6 + 17 + 3 + 10 = 40 | Note now reads "take the hook to 4 and the exit ticket to 3" |
| days.csv day 30 | SOFT | precision | The opener is "day 27's random pick" while retrieves is g9-modular. It is defensible, since the pick uses unit 2's random library | Accepted |
| days.csv days 7, 9, 10, 11, 18, 21, 23 | SOFT | precision | The openers retrieve same-unit days (retrieves left blank). APPROACH.md says the retrieval trace comes from an earlier unit, which unit 1 cannot do | Accepted, for the day writers |
| scope-and-sequence.md:249 | SOFT | precision | "no modify day is touched" for the four-day fold-in, but day 30 is Fluency (task-card matching, with no make day after it) | Accepted |
| scope-and-sequence.md:231 | SOFT | wording | "the NOAA extract is grade 11's" sits beside noaa.gov as day 62's source and reads as a clash, though it means a different source | Accepted |

Counts: 3 FIRM, 4 SOFT.

For the layer above: none.
For the layers below:
- Frame Models carried says flowchart is used again in unit 3 (where the random choice sits). No unit 3 day names it, so the unit 3 plan should place it on day 27 or 28.
- Days 53 and 63 hold security items. The day writers may want to repeat the toy-systems line there, though the frame asks for it only on device and security days.
- Day 64 hosts day 61's private career note in its last 10 minutes on the short path. The unit plan should keep it private and outside the reteach.

Checked:
- Units, order, names and day spans: 1-13, 14-25, 26-32, 36-43, 44-54, 55-61. Counts 13+12+7+8+11+7 = 58, plus checks 33, 34, 62, 63 and respond days 35, 64, makes 64. Teaching days are 11, 10, 7, 6, 9 and 7, 50 in all. frames.csv: 6 units, 64 days, 45 minutes, 2 a week, 32 weeks.
- school_day: for every row, 5(w-1)+2 for odd days and +4 for even days, with w = ceil(n/2). Days run 1 to 64 with no gaps. Weeks: day 12 is week 6, 24 is 12, 33-34 are 17, 35 is 18, 42 is 21, 53 is 27, 62 is 31, 63-64 are 32. Algebra I's check weeks are 12 to 13 (CALENDAR.md line 210).
- Readiness on days 1, 13, 25, 35, 43 and 54. Worked examples on 1, 14, 26, 36, 44 and 55. Grade 8 retrieval days match the frame's Seams. Chance readiness for every student is on day 25.
- Kinds: the frame's Fluency days 9, 16, 18, 21, 30 and 39 match. Modify comes before make for each construct (6 after 2 and 4; 11 after 9; 22 after 21; 40 after 39).
- Ownership: the 12 owned ids are each taught and then assessed (12, 24, 33, 34, 42, 53, 62, 63). The six begun ids are marked `~` and never scored. All 18 codes exist in csta-2026-ids.txt and none is a Specialty id. 10 of the 12 owned ids are sampled on a check day. The two device-only ids are assessed on days 42 and 53.
- Check minutes:
  - Day 1: 45.
  - Day 12: 8+4+15+10+3 = 40.
  - Day 24: 35.
  - Day 33: 25+5.
  - Day 34: 10+8+12 = 30.
  - Day 42: 35.
  - Day 53: 38.
  - Day 62: 5+12+12 = 29.
  - Day 63: 8+7+7+8 = 30.
  - Bridge budget: 6+12+5+12+5 = 40.
  - Fold-ins: 4 days x 45 = 180 minutes; 10 days x 45 = 450 minutes, leaving 54.
- Device days: 17 (2, 4, 6, 11, 16, 18, 21, 22, 23, 27, 38, 39, 40, 46, 47, 48, 51). Each carries the four ways, roles, 3 and 4 minutes, screen break and cords. Day 47 carries the board limits. Days 50 to 52 carry the toy-systems rule and health's disclosure steps. Day 41 carries the transit controls. Day 56 carries the 1983 airliner control. Day 61 is private.
- Facts: GPS began as a 1970s defense program; civilian access was promised after the 1983 airliner shootdown; Selective Availability was turned off in 2000; NIST's post-quantum standards were published in 2024; the first computer weather forecasts were in the 1950s. The qubit wording is accurate. The random-pick search claim (no faster on average only when positions are equally likely) is correct.
- sequence.py check computer-science-grade-9: 0 failures, before and after. frame.py check: computer-science-grade-9 has 0 failures.

Not checked: unit plans, section plans, days, items.

The read found 3 FIRM. Fixed in the scope and re-checked:
1. scope-and-sequence.md lines 17-20: day 24 in Algebra I's week 12 is named among the exceptions.
2. days.csv days 16, 20, 22, 28, 32 and 39: each note's opener now matches its `retrieves` row (edited with the csv module; only those rows changed).
3. days.csv day 1: the 40-minute variant cuts the exit ticket to 3, so it sums to 40.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures. Gate: 0 failing lines for computer-science-grade-9 now. The gate found no stored baseline (it printed "no baseline ... 3 uncommitted files"), so it could not sort new lines from old, but with 0 failing lines there are no new ones. Its index-reports and plan-links gates exited non-zero, and neither names this course. Result after fixes: PASS.

Final message to the lead: STATUS PASS. 3 FIRM fixed, 4 SOFT accepted. Changed docs/courses/computer-science-grade-9/scope-and-sequence.md (day 24 is in Algebra I's week 12, which the scope said no check was) and data/plans/computer-science-grade-9/days.csv (notes on days 16, 20, 22, 28, 32 and 39 now match their retrieves rows; day 1's 40-minute variant now sums to 40). sequence.py: 0 failures. Gate: 0 failing lines for the course, but no stored baseline was found, despite the brief, so the lead should store one. Backups of both files are in /tmp/scope-reads/cs9-*.bak.*.

<!-- read-hashes {"ss:computer-science-grade-9": {"docs/courses/computer-science-grade-9/scope-and-sequence.md": "36419a0fd2338992", "data/plans/computer-science-grade-9/days.csv": "0994539252ce4500"}} -->
