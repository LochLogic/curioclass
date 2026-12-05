STATUS: PASS
Line: ss science-grade-5 (trusted final read)

Read in full: docs/courses/science-grade-5/scope-and-sequence.md and data/plans/science-grade-5/days.csv (120 rows). They were judged against the frame (docs/courses/science-grade-5/frame.md), the course's rows in frames.csv, course-list.csv and calendar.csv, the 14 grade 5 rows of data/progressions/science.csv, and the NGSS PE and dimension files. Calendar claims about other subjects were checked against data/plans/calendar.csv. The scope matches the frame on unit count, order, names, day spans, check and respond days, totals, the pin and the check weeks. All 14 owned rows are taught before they are assessed, all 21 earlier rows are placed where the earlier-row table says, and the water-share and van Helmont facts match their sources. The read found 7 FIRM: two places where the scope and days.csv contradict each other, one assess value that contradicts the scope and frame, and four groups of day safety controls that drop controls the frame and progression rows require. All seven are fixed in the scope's home. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:5 | FIRM | scope vs days.csv | Says `unit` holds `<unit>.1` throughout, but days.csv carries sections 1.1 to 6.6 | Replaced with: "The `unit` column holds the section numbers the unit plans set (for example 1.1 to 1.4); the scope fixes only unit spans." |
| scope-and-sequence.md:43 | FIRM | scope vs days.csv | Gives day 82 the budget of 24 observed, 4 transition and 17 independent minutes. The day 82 row is 4 directions + 28 observed and transition + 10 independent + 3 cleanup | Took day 82 out of the shared sentence and added: "Day 82 keeps the same 24 observed and four transition minutes, with four for directions and safety, ten for independent evidence and three for cleanup." |
| days.csv day 58 | FIRM | days.csv vs scope/frame | `assess=observe` marks an assessment item scored later, but the scope and frame describe day 58 as consolidation and put the unit 3 assessment window on days 59 and 60 only | Set `assess` to blank |
| days.csv days 2, 4, 23 | FIRM | safety vs frame/progression | Children handle soil, but the rows leave out the protective eyewear and aprons that the frame (unit 2) and s5-plant-matter require for damp soil. Day 23 also leaves out gloves | Safety now names protective eyewear, nonlatex gloves and aprons. Supplies add "protective eyewear; nonlatex gloves; aprons" |
| days.csv days 35, 37 | FIRM | safety vs frame/progression | The frame and s5-plant-matter say the teacher alone spreads and weighs dried soil, with dust protection and pupils clear. Day 35 marked only plant separation as teacher-only, and day 37 had no such control | Safety: "plant separation and soil spreading: teacher-only with dust protection and children clear" (35), "dried-soil weighing: teacher-only with dust protection and children clear" (37) |
| days.csv day 48 | FIRM | safety vs frame/progression | The frame and s5-identify-materials say the teacher sets up and operates the tester, for dry samples only, disconnects promptly, and keeps liquids sealed and away from the circuit. The row said only "teacher checks bulb in loop" | Safety rewritten to carry all of those controls |
| days.csv days 62, 64 | FIRM | safety vs frame/progression | The frame and s5-gravity-down require: teacher alone releases the ball, below waist height over a tray; a short cord with an enclosed soft weight, kept still; impact goggles for the teacher and nearby observers; observers behind a marked line. The rows had only "low height in clear space" | Safety rewritten with those controls. Supplies add an enclosed soft weight, a tray, impact goggles and tape for the marked line |
| scope-and-sequence.md:41 | SOFT | product name | "as Codex's practical-evidence fix" names a product in a planning page | Replace with "as the practical-evidence fix" when the line is next edited |
| scope-and-sequence.md:137 | SOFT | precision | 5-LS1-1 teaching is given as "18 to 27", but day 23 lists only 5-LS2-1 | "18 to 22, 24 to 27, 35, 37 and 38" |
| days.csv days 89, 106, 107, 110, 116 | SOFT | precision | Supplies and safety say "gloves"; the frame says nonlatex gloves | Write "nonlatex gloves" |
| days.csv day 48 goal | SOFT | wording | "Compare metals and liquids for ... electrical conduction" reads as if liquids go on the tester; the note says they do not | Unit plan wording; see below |
| scope-and-sequence.md:91 | SOFT | wording | Says W.5.1 is bridged "while ELA unit 3 is only beginning", but day 62 (school day 75) comes before ELA unit 3 (school day 84) | "before and as ELA unit 3 begins" |

Counts: 7 FIRM, 5 SOFT.

For the layer above: none.
For the layers below:
- s03 / u03-1: the day 48 wording on liquids and conduction should say that liquids are observed sealed and the tester is used on dry samples only.
- Unit plans s01, s02, s04 and their section plans should carry the restored safety controls into each day's Safety and set-up section: soil eyewear and aprons (days 2, 4, 23), teacher-only dried soil (days 35, 37), tester controls (day 48), gravity drop controls (days 62, 64).
- u03-4: no change needed; it already treats the day 58 notebooks as unscored, which now matches days.csv.
- Day 55: the frame asks for refrigerated milk; the day's safety line does not say so. Add it in the unit 3 plan.

Checked:
- Days are numbered 1 to 120 with no gaps, and school days rise strictly. Units span 17/24/17/20/15/18 = 111 days, plus 9 course-level days = 120. 120 days x 45 minutes = 5,400 minutes. Pin: day 43 falls on school day 50. Weeks are school days divided into fives; weekly counts show 5 lessons in weeks 4, 7 and 10, 3 in weeks 11, 17 and 24, and 4 in every other week, as the frame says. All unit and check school-day and week claims match calendar.csv.
- Check weeks are 10, 21 and 30. Other grade 5 checks: ELA 17 and 32, math 11, 22 and 31, social studies 16 and 29, health 14 and 28, SEL 15 and 26. None collide.
- Kinds and assess values are all valid. End days are 16, 39-40, 59-60, 79-80, 98 and 115-116. The one response day per unit is 17, 41, 61, 81, 99 and 117. Readiness falls on days 1, 17, 44, 61 and 84. Course-level days 42-44, 82-84 and 118-120 carry stretch C. The day 43, 83 and 119 partial-code limits match the frame.
- All 14 owned rows are taught before they are assessed, and the coverage-table day ranges match the days.csv codes (one SOFT above). All PE codes exist in ngss-pes.txt. No partial code is claimed as complete.
- SEP, DCI and CCC assignments match ngss-pe-dimensions.csv, including that 3-5-ETS1-3 has no assigned CCC.
- All 21 earlier rows are placed on the days the table states.
- Math and ELA bridge school days match the math and ELA calendar rows: math unit 6 on school days 79-90, unit 8 on 110-118, unit 9 on 119-134, unit 10 on 135-149; ELA units 2, 3 and 4 start on school days 42, 84 and 124.
- Shadow record school days are 4, 24, 42, 63, 83, 104, 125 and 143, about four weeks apart. Soil dries 2 school days before day 4 (school days 3 to 5), and 3 school days between days 35 and 37.
- Observed budgets: 24 + 4 + 17 = 45; day 82 is 4 + 28 + 10 + 3 = 45; day 116 is 24 + 6 + 10 + 5 = 45; day 98 is 15 + 25 + 5 = 45.
- Water shares: 965 + 10 + 25 = 1,000 mL; 69 + 30 + 1 = 100 fresh parts; lake, river and swamp freshwater shares of 0.26, 0.006 and 0.03 agree with the USGS/Shiklomanov table; the day 118 shares of 9,654 + 96 + 250 add to 10,000.
- Van Helmont figures match the frame: 5 to about 169 lb over five years, soil loss about one eighth of a pound. Light travel times of about 8.3 minutes and 4.3 years, and the grain-of-sand scale placing the next star beyond 2 km, are consistent.
- sequence.py check: 0 failures, with two rule-2 notes. frame.py check: science-grade-5 has 0 failures.

Not checked: unit plans, section plans, days, items. s03 and u03-4 were opened only to confirm the day 58 and day 48 findings.

The read found 7 FIRM. Fixed in the scope and re-checked:
1. scope-and-sequence.md line 5: the section-column sentence now matches days.csv.
2. scope-and-sequence.md line 43: day 82's observed budget is stated separately, matching its row.
3. days.csv day 58: `assess` changed from `observe` to blank.
4. days.csv days 2, 4, 23: soil eyewear, nonlatex gloves and aprons added to safety and supplies.
5. days.csv days 35, 37: teacher-only dried-soil handling with dust protection and children clear.
6. days.csv day 48: tester controls from the frame and progression.
7. days.csv days 62, 64: gravity drop and plumb-line controls, plus a tray, impact goggles and a marked line in supplies.
SOFT fixes applied: none. Other SOFTs accepted. Lead fix: line 41 product name removed ("as practical evidence"). sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

Final message to the lead: STATUS: PASS. 7 FIRM found, all fixed; 5 SOFT accepted. Files changed: docs/courses/science-grade-5/scope-and-sequence.md (lines 5 and 43) and data/plans/science-grade-5/days.csv (days 2, 4, 23, 35, 37, 48, 62 and 64 safety, plus supplies on 2, 4, 23, 62 and 64; day 58 assess cleared). The CSV was edited with the csv module and no other rows changed. sequence.py check: 0 failures. Gate: 0 new failing lines against the stored baseline.

<!-- read-hashes {"ss:science-grade-5": {"docs/courses/science-grade-5/scope-and-sequence.md": "0123d1d9764ea5c7", "data/plans/science-grade-5/days.csv": "d263cad904f04bac"}} -->
