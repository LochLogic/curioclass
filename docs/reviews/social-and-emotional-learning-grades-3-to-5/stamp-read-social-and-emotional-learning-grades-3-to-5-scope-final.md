STATUS: PASS
Line: ss social-and-emotional-learning-grades-3-to-5 (trusted final read)

I read docs/courses/social-and-emotional-learning-grades-3-to-5/scope-and-sequence.md in full and all 192 rows of data/plans/social-and-emotional-learning-grades-3-to-5/days.csv, limited to the scope columns. I judged them against the frame, the course's rows in frames.csv, course-list.csv and calendar.csv, the 120 grade 3 to 5 rows of data/progressions/sel.csv, the SEL lens, STANDARD section 7 and AGENTS.md. The sequence is sound in structure: units, day spans, school days, weeks, check placement, skill-to-code mapping, teaching before assessment and retrieval are all correct. The read found 9 FIRM faults: two frame safety controls not carried into the days, two wrong health weeks, a false claim about STANDARD section 7, a wrong week span, and three false tracker-length claims. All 9 are fixed in the scope's two files. Two of the tracker fixes rest on a tension in the frame, which is listed for the layer above.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 54 | FIRM | safety control | The frame's unit 6 limits the practice record to "multiplication facts in class, or a jump-rope count during supervised PE", but the day does not carry the limit, so a unit plan could put jump rope in the classroom. | Note gains "The practice record's skill is multiplication facts in class or a jump-rope count during supervised PE only." The same line is in scope-and-sequence.md unit 6. |
| days.csv days 95, 98 | FIRM | safety control | The frame's unit 10 says "stretches beside desks with room to reach, and a student may choose breathing or counting instead". Day 95 says only "beside desks", and day 98 (the calm-down plan) has no body-tool control. | Day 95: "Body tools beside desks with room to reach, no spiritual framing; a student may choose breathing or counting instead of a stretch." Day 98 gains the same control. |
| days.csv days 165, 182 | FIRM | fact | Both say health grade 5 unit 17 runs "weeks 10 to 14". The frame and calendar.csv say weeks 10 to 13. | Changed to "(weeks 10 to 13)" on both days. |
| scope-and-sequence.md:53 | FIRM | claim the source does not support | The line says "section 7 itself gives a grades 3 to 5 form only for the I-statement". STANDARD section 7 gives grades 3 to 5 forms of all five shared cards. The talk turn quote on line 54 also drops "what you heard". | Line 53 now reads: Quoted as STANDARD section 7 ("Shared steps", grades 3 to 5) and the frame give them. Line 54 quotes "listen, say back what you heard, ask a question, add your idea". |
| scope-and-sequence.md:80 | FIRM | fact | Unit 2 is given as "weeks 6 to 9", but day 19 (school day 47) falls in week 10, as the frame and calendar say. | Changed to "weeks 6 to 10". |
| days.csv day 19; scope-and-sequence.md:82 | FIRM | quantity, contradicts frame and progression | Day 19 says "The log closes today, two weeks after day 12", but school days 29 to 47 are nearly four weeks. The frame and g3-sa-what-interests-me give the log two weeks. | The log now runs two weeks from day 12 (school days 29 to 38). Day 16 picks an entry and day 19 closes the log with its purpose named. Fixed in both files. |
| days.csv day 126 | FIRM | quantity, contradicts frame | Day 117 starts a "two-week practice record", but day 126 (22 school days later) says it "closes today". | Day 126: "The practice record ran its two weeks from day 117 (school days 292 to 301) and is read today." |
| days.csv days 22, 30 | FIRM | quantity | Day 30 says "two weeks after day 22", but it is four weeks (school days 54 to 74). The frame's two-week wall from session 1 would close before group 3 teaches the three-part note on days 28 to 30. | Day 22: the wall runs to day 30, so group 3's notes go on it (scope For the lead 4). Day 30: "The gratitude wall closes today; it started on day 22." The tension is listed for the layer above. |
| days.csv days 75, 82; scope-and-sequence.md:131 | FIRM | quantity | Day 82 says "two weeks after day 75", but it is about three and a half weeks (school days 187 to 204). The frame's two-week project "carries both groups", but group 2 (days 79 to 82) starts at the two-week mark. | Day 75: the project closes on day 82, running four weeks because it carries both groups. Day 82: "it started on day 75". scope-and-sequence.md line 131 matches. New For the lead item 4 records the frame tension. |
| scope-and-sequence.md:247 | SOFT | precision | "Each folded task is repeated on the next Application" lists only the grade 3 and grade 5 days. The grade 4 repeats (days 68, 78, 103, 126) exist but are not named. | Accepted. |
| days.csv day 146 | SOFT | quantity | The four-week goal from day 139 is "judged" on day 146, 17 school days in. Four weeks would end on the Check day. | Accepted. Listed for the layer above. |
| days.csv day 43 | SOFT | wording | The frame's line "substance and body-safety topics are health's" is not restated. The day's school-rule-break cases cover it in practice. | Accepted. |
| days.csv day 149 | SOFT | wording | The moved grade 4 item is called "the claim checked against a second source". The frame calls it a library announcement checked against a dated schedule. | Accepted. |

Counts: 9 FIRM, 4 SOFT.

For the layer above:
- In the frame's unit 3, the gratitude wall "starts on session 1 and runs two weeks", while SO5's three-part note (which g3-soc-thankful says each wall note uses) is taught in group 3 (sessions 7 to 9). In unit 8, the "two-week team project" "carries both groups", while group 2 starts at session 5, the two-week mark. Both cannot hold at once. The scope runs both for the whole unit, closing before the Check. The frame could call them unit-long or move their start.
- In the frame's unit 14, the four-week goal starts on session 1 and is "judged before the Check session". Four weeks from day 139 end on the Check day itself, so it can only be judged after about three and a half weeks.

For the layers below: none. No unit plans, section plans or days exist yet.

Checked:
- Units, names and order: 18 units match the frame (6, 6, 6). Spans and counts match: grade 3 11, 10, 11, 10, 11, 11 with checks on days 20/21 and 52/53; grade 4 10, 10, 10, 11, 11, 12 with checks on 93/94 and 115/116; grade 5 10, 10, 10, 11, 12, 11 with checks on 157/158 and 180/181. Totals are 192 days, 30 minutes, 2 a week, 64 a year. The calendar.csv rows agree.
- school_day: all 192 rows recomputed with the scope's formula, and all match. Weeks recomputed for every unit span and check: g3 10/11 and 26/27, g4 15/15 and 26/26, g5 15/15 and 26/27. Unit 10's and unit 16's Checks fall in week 20.
- All 120 owned rows are taught on an Understanding day before any Fluency, Application or Check day. Each is assessed on its unit's Check, or on its course-level check's note mapping.
- Every skill maps to its row's standard, and the codes column matches exactly. Grades 3 and 4 use the `~` form and grade 5 the plain form, with the three AASL codes on units 14 and 17. Every code exists in casel-5.txt.
- Every retrieves id exists. In-year returns are taught earlier. Prior-grade forms sit on Understanding days.
- Course-level checks: the frame's samples are placed and every page holds five items at most. The 43 grade 5 codes split into 11 sampled and 32 with reasons (4 + 7 + 6 + 8 + 2 + 5 = 32).
- Short year: 12 fold days, 360 minutes, 192 to 180. Once-a-week path: 32 sessions a year in each grade, and its check weeks (11/27, 15/26, 15/27) agree with the frame.
- Health, PE and computer science weeks checked against the health frame and calendar.csv (health checks 15/29, 14/29, 14/28).
- The shared cards were checked against STANDARD section 7.
- Leave-out bridges named on days 1, 12, 22, 33, 43, 60, 65, 75, 79, 95, 98, 109, 112 and 188 were each confirmed in the days.
- Safety and sensitivity: disclosure, no clinical words, the teacher or a card playing unkind parts, no student asked about their own move, family or culture, private logs and plans, unit 6 tower, unit 7 build, unit 13 body tools, unit 17 and 18 pick-up and grounds controls, and the Brown v. Board sourcing (1954; job loss and refused loans only). All are carried as the frame places them, after the fixes above.

Not checked: unit plans, section plans, days, items.

The read found 9 FIRM. Fixed in the scope and re-checked:
1. days.csv day 54: the supervised-PE-only jump-rope limit added; scope-and-sequence.md unit 6 line likewise.
2. days.csv days 95 and 98: room to reach and the breathing or counting choice added.
3. days.csv days 165 and 182: health grade 5 unit 17 corrected to weeks 10 to 13.
4. scope-and-sequence.md lines 53 and 54: the false STANDARD section 7 claim removed, and the talk turn quote made exact.
5. scope-and-sequence.md line 80: unit 2 corrected to weeks 6 to 10.
6. days.csv day 19 and scope-and-sequence.md line 82: the interest log set to two weeks from day 12, closing on day 19 with its purpose.
7. days.csv day 126: the practice record kept to its two weeks from day 117.
8. days.csv days 22 and 30: the wall's true span stated (days 22 to 30).
9. days.csv days 75 and 82 and scope-and-sequence.md line 131: the project's true span stated (days 75 to 82). New For the lead item 4 records the frame tension behind fixes 8 and 9.

SOFT fixes applied: the talk turn quote (line 54), next to fix 4. Other SOFTs accepted. sequence.py check: 0 failures; frame.py check: 0 failures for this course. gate: no baseline was stored for this course, so one was made from the pre-edit files at commit 3a62d2c18, and the edits were put back. Against it: 0 failing, 0 new failing lines. Result after fixes: PASS.

Final message to the lead: STATUS: PASS. 9 FIRM, 4 SOFT, all FIRM fixed. Fixes: jump-rope (unit 6) and body-tool (unit 10) controls carried into the days, health grade 5 unit 17 weeks corrected, a false STANDARD section 7 claim corrected, unit 2 weeks corrected, and three false tracker-length claims corrected. Files changed: data/plans/social-and-emotional-learning-grades-3-to-5/days.csv (days 19, 22, 30, 54, 75, 82, 95, 98, 126, 165, 182) and docs/courses/social-and-emotional-learning-grades-3-to-5/scope-and-sequence.md. sequence.py and frame.py: 0 failures. The gate had no stored baseline, so one was made from the pre-edit files: 0 new failing lines. For the layer above: the frame's two-week wall (unit 3) and project (unit 8) cannot carry their later groups, and the unit 14 four-week goal cannot be judged before the Check.

<!-- read-hashes {"ss:social-and-emotional-learning-grades-3-to-5": {"docs/courses/social-and-emotional-learning-grades-3-to-5/scope-and-sequence.md": "62be94a48e23d547", "data/plans/social-and-emotional-learning-grades-3-to-5/days.csv": "6f37613a4d4aa0da"}} -->
