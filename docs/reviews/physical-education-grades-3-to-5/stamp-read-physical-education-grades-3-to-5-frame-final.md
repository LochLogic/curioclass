STATUS: PASS
Line: frame physical-education-grades-3-to-5 (trusted final read)

Read docs/courses/physical-education-grades-3-to-5/frame.md in full against its frames.csv and course-list rows, the 49 owned rows of data/progressions/physical-education.csv (grades 3, 4 and 5), the edges file, the PE lens, STANDARD.md, APPROACH.md (Pacing) and the AGENTS.md bullets named in the brief. Codes were checked in shape-pe-2024.txt. The frame agrees with frames.csv: 24 units, 240 days, 35 minutes, 96 weeks, a year term, and 74 unit days plus 6 check and respond days in each year. Every owned row is placed once. All 57 span-5 indicators are owned once and fit the content, and the `~` codes are named as begun toward or used in new settings. The seams, readiness checks and handoffs to grades 6 to 8 match the rows, and the day and week references fall inside their units. As found, the read was FAIL on four FIRMs: one count that contradicts the frame's own Fluency rule, mat work in units 15 and 24 with no mats control and no safety read, and two places where the frame's sensitivity-source rule was not met (unit 11, and the disability adaptations). All four are fixed in frame.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:155 | FIRM | self-contradiction | The shorter path says "about 30 of the 74 unit days" in grades 3 and 4 and "about 25" in grade 5 are Fluency. Day kinds (line 75) says Fluency is two fifths (grades 3 and 4) or a third (grade 5) of a unit's *teaching* days, and each year has 56 teaching days, which gives about 22 and 19 (the scope and sequence finds the same shortfall) | "(about 22 of the 56 teaching days in grades 3 and 4, about 19 in grade 5)" |
| frame.md:113, 182, 297, 306 | FIRM | safety | Unit 15 redoes unit 14's in-place sequence (rolls and feet-to-hands shifts), and unit 24's review stations and the grade 3 and 4 year-end checks include rolls and shifts. None of these is in the Required access mats list or the safety read's mats list, and the unit 15 and unit 24 rows name no mats | Added "and the mat parts of units 15 and 24 (and of the grade 3 and 4 year-end checks)" to both lists, and a mats line with "safety read (mats)" to the last column of units 15 and 24 |
| frame.md:179 | FIRM | self-contradiction | The frame says the disability adaptations in every unit name their sources in the last column, but no unit's last column does | The sentence now says the disability adaptations name their sources in each unit plan, as the K to 2 frame does |
| frame.md:293 | FIRM | self-contradiction / sensitivity | Sensitivity reads (line 179) lists unit 11 among the units with emotion content that name their sources in the last column. Unit 11's last column names none, though it has left-out players, calm steps and heated games | Added an emotions control and "Sensitivity read sources: the national child mental health center's pages on children's self-calming" |
| frame.md:224 | SOFT | precision | "every grade 5 row [assumes] grade 4 rows ... except" leaves out g5-water-skills, which assumes only g2-water-skills (the table above gives it correctly) | Add "g5-water-skills (above)" to the exceptions |
| frame.md:325 | SOFT | assessment | In the grade 4 year-end check, the "conduct" mark is "says how a left-out player sees a game", which is a knowledge task, not conduct | Make the conduct item "decides roles with the group (unit 11, S3)" and move the S3.5.1 item to knowledge |
| frame.md:283 | SOFT | wording | Unit 1 lists "dynamic and static stretch types by name" as Out (grade 6), but the row's `words` (dynamic; static), which the unit teaches, include those names | Say the words are met and the stretch types are classified in grade 6 |
| frame.md:182 | SOFT | consistency | The safety read covers "flying objects" in units 2 and 12, but not units 5, 10, 16 and 18 (kicks, passes, shuttlecocks), which have the same hazard | Name the criterion as striking tools and nets, or add those units |
| frame.md:299 | SOFT | wording | Unit 17: "a check in the warm-up of every unit day from day 4 to day 11, so a dropped day never takes the week's check and a bar graph..." runs two clauses together. Also, on the short path, up to 3 dropped days could bring the goal under four weeks | Put a comma after "check"; let the scope and sequence confirm that the goal keeps about four weeks on the 64-session path |
| frame.md:101, 199 | SOFT | sibling seam | The frame says g1-heart-muscle needs no readiness check (retrieved on K to 2 day 164). The K to 2 frame's Handed on table still says "two grades on: readiness in grade 3". The row's note supports this frame's reading | The K to 2 frame should be brought in line at its next pass |

Counts: 4 FIRM, 6 SOFT.

For the layer above: none. (frames.csv `per_week` 3 with 96 weeks and 240 days reads as the upper bound of "two or three a week", as in K to 2. frame.py agrees, so nothing is raised.)
For the layers below:
- The scope and sequence's note 1 (only 12 to 14 droppable Fluency days in grades 3 and 4) is now matched by the frame's corrected figure. The frame already allows Application days to be dropped in every grade.
- The unit 15 and unit 24 plans and days must put unit 14's redone sequence and the roll and shift review stations on mats, with the safety read.
- The unit 11 plan carries its sensitivity source.

Checked:
- Unit days by year: grade 3: 11+11+10+10 = 42, then check days 43 and 44 and respond day 45; 9+8 = 17 (days 46 to 62), then 63, 64 and 65; 7+8 = 15 (days 66 to 80). Grades 4 and 5 follow the same 42/17/15 split (10+11+11+10, 9+8, 8+7; 14+13+9+6, 9+8, 7+8). Each year is 74 + 6 = 80, and 240 in all. frame.py check gives 0 failures.
- Check days: units over 10 days have 2 (1, 2, 10, 11, 17, 18) and all others have 1. Each unit has one respond day. Teaching days are 56 a year.
- Readiness days: day 73 is unit 15's last day, day 36 is unit 19's last day, day 45 is the mid-year respond day and day 65 is the year-end respond day. All four rows are three grades back, or two for g3-strike-tools.
- Weeks are course day × 2 / 5: days 43 to 45 fall in week 18 and days 63 to 65 in week 26. Neither week is on any core check week listed for grades 3, 4 or 5. Unit 5 falls in weeks 19 to 22, unit 11 in weeks 9 to 13, unit 18 in weeks 6 to 11, unit 16 in weeks 30 to 32 and unit 7 in weeks 27 to 29, all matching Cross-subject.
- Rows: 18, 17 and 14 placed once each. Assumes and hands_on, the K to 2 unit numbers in Seams, and the grades 6 to 8 unit numbers (from the 6 to 8 frame) all match. There are no intra-grade assumes.
- Codes: S1 has 12+9+1 = 22, S2 5+6+7 = 18, S3 2+3+2 = 7 and S4 4+4+2 = 10, so 57 in all, each fitting its indicator text. The grade outcomes' code and unit lists match the table.
- Costs: grade 3 35+30+75+60+20 = $220, grade 4 75+15+25 = $115, grade 5 5+15+3+20+100 = $143 (about $145). The band total is about $480, as decided.
- Health, exercise science and safety facts are right: SHAPE's 150 minutes a week for elementary school, a 10-second pulse count, the health-related and skill-related fitness parts, FITT, water before, during and after activity, the reach and throw rescue from a lying or kneeling base, a life jacket's fit (not riding up past the chin), static stretching only after a warm-up, no inverted balances, no elimination, no human targets, private fitness data, and no body or diet talk.
- Cultural picks are kept as candidates pending the agent's confirmation at a community source. Standard leans are right: 4-LS1-1, 5.G.A.2 and 3.MD.B.3.
- The frame has no em dashes, no UK spellings and "Curio Class" in full throughout.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. Shorter path (line 155): now reads "Fluency days first (about 22 of the 56 teaching days in grades 3 and 4, about 19 in grade 5)".
2. Mats (lines 113, 182, 297, 306):
   - Required access now reads "(units 3, 13, 14, 22, and the mat parts of units 15 and 24 and of the grade 3 and 4 year-end checks: mats ...".
   - Safety read now reads "mats and floor work (units 3, 13, 14, 22, and the mat parts of units 15 and 24)".
   - Unit 15's last column adds "Unit 14's sequence redone on mats (Required access; the standing version where a child's guidance excludes rolls); safety read (mats)."
   - Unit 24's last column adds "Roll and feet-to-hands stations on mats (Required access); safety read (mats)."
3. Disability sources (line 179): now reads "Units with emotion, body, fitness-data or food content (4, 6, 9, 11, 17, 20, 24) name their sources in the last column; the disability adaptations name theirs in each unit plan."
4. Unit 11 (line 293): the last column adds "Emotions: a left-out or heated moment is talked through in general terms, never about a named child. Sensitivity read sources: the national child mental health center's pages on children's self-calming."

`frame.py check`: 0 failures. Status flipped to PASS.

Final message to the lead: STATUS: PASS. 4 FIRM found and 4 fixed in frame.md:
- the short-path Fluency count contradicted the frame's own two-fifths rule (30 corrected to 22 of 56 teaching days, and 25 to 19 in grade 5);
- mat work in units 15 and 24 and in the grade 3 and 4 year-end checks was outside the mats lists and the safety read;
- the frame claimed disability-adaptation sources in every unit's last column, but none were there;
- unit 11 named no sensitivity source although the frame lists it as an emotion-content unit.

6 SOFT. Nothing for the layer above. One sibling note: the K to 2 frame still gives g1-heart-muscle a readiness check in grade 3.

<!-- read-hashes {"frame:physical-education-grades-3-to-5": {"docs/courses/physical-education-grades-3-to-5/frame.md": "e51c384736a1bbb7"}} -->
