STATUS: PASS
Line: frame science-grade-5 (trusted final read)

Read in full docs/courses/science-grade-5/frame.md against its frames.csv and course-list.csv rows, all 14 grade 5 rows of data/progressions/science.csv (with grade 4, 6, 7 and 8 rows for `assumes` and hand-offs), the science lens, RUBRIC-SCIENCE.md, AGENTS.md "Reads and stamps" and DEFAULTS.md; no hard fault found, so the frame passes, with six SOFT findings below.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| frame.md:155 | SOFT | check design (Codex open call, decided) | Day 42 counts 5-PS1-2's measuring from the day 16 record. That is the right call: each of 30 children weighing a new sample before and after a melt, freeze or mix on a shared gram scale (2 readings x 30 children at about 1 minute each = 60 minutes) cannot fit a 45-minute day that also holds the 5-PS1-1 storyboards. The wording leaves unclear whether the day 42 graphs use readings the class measures or readings supplied, and it does not say that the measuring part comes from day 16 | Replace "new sealed-melting/heating/cooling/mixing storyboards and graphs, with the unchanged day 16 weighing record" with "new sealed melting, cooling and mixing storyboards, and graphs of supplied before and after readings; the measuring part of 5-PS1-2 is the hands-on day 16 weighing record, carried unchanged and not rescored; on the no-kit route it stays not yet observed" |
| frame.md:159 | SOFT | internal consistency | The reuse rule covers "a record gathered child by child in the previous ten course days". Check 1 reuses the day 16 record 26 course days later, which the rule as written does not cover. (Check 3's day 116 record, 3 days before day 119, is covered.) | After "is reused without collection or scoring again" add: "; check 1 also carries the day 16 weighing record for the measuring part of 5-PS1-2, because a fresh weighing for each child cannot fit the day" |
| frame.md:155 | SOFT | clarity of what is checked | Day 43 checks 5-LS1-1 (plant matter from air and water) "on new unit 1 air/weight cases". An air-weight case alone does not test where plant matter comes from | Replace "on new unit 1 air/weight cases" with "on a new plant-growth case that uses unit 1's air-has-weight evidence" |
| frame.md:145 | SOFT | clarity | "The day 21 fallback uses clearly labeled invented dry plant weights". The class pots are harvested on day 35 and weighed fresh (lines 55 and 145), so nothing on day 21 has class data to fall back from, and "dry" conflicts with the fresh weighing | Replace with "Day 21 practices the comparison on clearly labeled invented bean-pot weights (fresh plant gain, dry-soil change); the class's own readings replace them on days 35 and 37" |
| frame.md:145 | SOFT | source not named | The only direct evidence for the air half, "the published comparison" of seed yield under ordinary and enriched air, names no source, and line 33-36's source list does not include it | Name the study and its open source (for example a named free-air carbon dioxide enrichment field trial report) in the brief's Base text list and in unit 2 |
| frame.md:156 | SOFT | fit in the minutes | Day 82 puts an observed unknown identification (with a teacher-operated conductivity tester) and a collaborative mixing investigation with three trials, goggles and clean-up into one 45-minute day. That is tight but not shown to be impossible | Add "stations by group: identification about 15 minutes, three mixing trials about 20, clean-up 5; the teacher's tester readings supplied to groups that have not reached it" |

Counts: 0 FIRM, 6 SOFT.

Codex's open calls, decided:
- frame.md:155, day 42: graphing and explaining supplied readings, with the hands-on weighing counted from day 16, is accepted (arithmetic above); only the wording needs fixing (SOFT).
- frame.md:63 and :145, s5-plant-matter history of science: correct. Van Helmont's willow went from 5 pounds to about 169 pounds 3 ounces in five years (a gain of about 164 pounds), while 200 pounds of dried soil lost about 2 ounces (one eighth of a pound). He attributed the gain to water alone, and his trial did not separate air from water. The two lines agree with each other and with the s5-plant-matter row. It is placed in unit 2, beside unit 6's repeated trials, which matches the rubric's named nature-of-science places for grade 5 (units 2 and 6). No FIRM finding.

For the layer above: none.

Checked:
- Units 6 and days 120 at 45 minutes, 4 a week over 30 weeks, match frames.csv. Unit days 17+24+17+20+15+18 = 111, plus 9 course-level days (6 check days and 3 respond days) = 120. The unit spans are 1-17, 18-41, 45-61, 62-81, 85-99 and 100-117, with checks on days 42-44, 82-84 and 118-120.
- Week 10 placement: weeks 1-9 hold 38 science days (36 plus extra lessons in weeks 4 and 7), so week 10 holds days 39-43 and days 42 and 43 fall in week 10. The course-list pin 43:50 is consistent. The total is 30x4 + 3 - 3 = 120.
- All 14 grade 5 rows are placed once each. The 13 grade 5 performance expectations in ngss-pes.txt plus 3-5-ETS1-3 make 14. No row of another grade is claimed.
- `assumes` and "comes after" order holds: particles before conserve-weight and plant-matter; matter-movement before food-energy-sun; identify-materials before new-substances; shadows-sky before star-brightness; sphere-interactions before water-distribution, before protect-resources, before design-test.
- Every hand-off in the Seams table names a grade 6, 7 or 8 row that exists and whose `hands_on` or `assumes` agrees. The handoff day numbers (1/2, 17/19, 44/46/52, 61/63, 84/86) match the rows' notes and the frame's readiness rule.
- Facts:
  - The water shares match USGS after Shiklomanov 1993: 96.5 ocean, about 0.9 other saline, 2.5 fresh; 68.7, 30.1 and 1.2 of fresh; lakes 0.26 and rivers 0.006 of fresh.
  - Light takes about 8 minutes from the sun and more than 4 years from the nearest star; the grain-of-sand scale is about 14 km.
  - A pumped ball weighs more, and a large balloon reads lighter (buoyancy).
  - For a fixed clock time during daylight saving, add 1 hour.
  - van Helmont's figures (above).
- Every standard listed as covered matches its unit's stated content (5-PS1-3's property list and the density boundary; 5-ESS2-2 graphed from supplied shares).
- `python -X utf8 scripts/frame.py check`: "frame science-grade-5: 0 failure(s)"; note "6 units, 120 days (111 in units, 9 for checks and respond days)".

Not checked: scope and sequence, days.csv, unit plans, days. Also not checked: the calendar's school-day mapping beyond the 4-a-week arithmetic, and the other subjects' frames named in Cross-subject.
<!-- read-hashes {"frame:science-grade-5": {"docs/courses/science-grade-5/frame.md": "c817540f07c2c1e1"}} -->
