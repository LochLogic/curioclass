STATUS: PASS
Line: frame career-exploration-grades-6-to-8 (trusted final read)

Read cold: docs/courses/career-exploration-grades-6-to-8/frame.md in full, against its frames.csv and course-list.csv rows (rows `grade:8`), all 85 grade 8 rows of data/progressions/cte.csv (cte-excluded.csv holds five adult-only codes, none claimed), the career education lens, STANDARD.md, APPROACH.md, cte-edges.md and the AGENTS.md rules. There is no DEFAULTS.md. The frame agrees with frames.csv and the progression. Every owned row is placed exactly once, with every code claimed in its unit. The Seams handoffs match `hands_on` exactly, the counts add up, and the safety and sensitivity controls follow STANDARD.md sections 5 and 6. As found, the read failed on four FIRMs: three places where the frame contradicts itself and one wrong source citation. All four are fixed in frame.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:9 | FIRM | count contradicts own tables | "about 20 days of their own" for the 57 practice and learner-goal rows. The unit tables give 27 such days: unit 1 has 13, unit 7 has 7, units 2 to 6 have 7 between them (92 = 42 cluster sessions + 2 second field task days + 21 closing + 27) | "in 27 days of their own (20 of them in units 1 and 7)" |
| frame.md:95 (Units, unit 1, Why here) | FIRM | self-contradiction | Lists library `g6-lateral-reading` among the "Readiness items in day 1's last ten minutes", but line 17 and Cross-subject say day 1 holds only the two APPROACH items and lateral reading opens day 9 as a retrieval task | "; library `g6-lateral-reading` (grade 6) opens day 9 as a five-minute retrieval task, not in day 1's check." |
| frame.md:25 | FIRM | wrong source title and host | The extension guide is titled "Food Safety in Your School Gardens, Classrooms, and Greenhouses", not "for". The link pointed at a dev. host; the public page is extension.umd.edu (both opened 2026-12-07) | Title "Food Safety in Your School Gardens, Classrooms, and Greenhouses"; URL https://extension.umd.edu/resource/food-safety-your-school-gardens-classrooms-and-greenhouses-fs-1077 |
| frame.md:143 (For the lead, item 5) | FIRM | self-contradiction | Says SEL's units 13, 14 and 18 all come after unit 1 "so unit 1 gives readiness items for them". Cross-subject shows unit 13's g8-rds-careful-thinking comes first, and unit 1 runs its own short versions rather than readiness items; line 17 says day 1's check holds only the two APPROACH items | "SEL 6 to 8 teaches g8-rds-careful-thinking in unit 13, before day 11, and the other grade 8 self-knowledge and goal rows in units 14 and 18, after this unit 1, so unit 1 runs its own short versions of them (Cross-subject);" |
| frame.md:125 (Cross-subject, CS grade 8) | SOFT | precision | "Where that unit runs later than this one": computer science grade 8 unit 3 (school days 72 to 102) always runs after unit 2 (29 to 50), so the fallback is the normal case | "Computer science grade 8 unit 3 (school days 72 to 102) runs after this unit, so unit 2's field task sheet teaches ..." |
| frame.md:109 (check 2) | SOFT | wording | "Samples units 4 to 6" but its items also draw on unit 3 (trade-off) and unit 1 (the plan model) | "Samples mainly units 4 to 6" |
| frame.md:95 (unit 1, column 11) | SOFT | order | The values cards are "ranked privately on the plan page" on day 1 or 2, before the plan's parts are taught (days 4 and 5). This is harmless as a page handed out, but the scope should treat it as a blank plan page, not the plan model | Note for the scope: the values go on a blank plan page; the plan model is introduced on day 4 |
| frame.md:15, 22 | SOFT | clarity | Line 22 says a swap keeps "every owned id still claimed", while STANDARD.md section 5 says the course page names an omitted id as unclaimed. This is consistent, because no owned row is a sensitive sub-cluster, but the reason is unstated | Add "(no owned id sits on a sensitive sub-cluster)" after "still claimed" |

Counts: 4 FIRM, 4 SOFT.

For the layer above: none

For the layers below: the scope and sequence should place `g6-lateral-reading` retrieval on day 9 (not in day 1's readiness check), and the unit 1 values-card day should use a blank plan page before the plan's parts are taught. Neither was confirmed against the scope and sequence.

Checked:
- frames.csv: 7 units, 96 days, 45 minutes, 3 a week, 32 weeks, year. All match the frame. course-list `rows` = `grade:8`.
- Unit days 16+14+15+11+10+16+10 = 92, plus 4 check and respond days = 96. Course day ranges and school days follow ceil(n x 160 / 96) for every boundary (2, 27, 29, 50, 52, 75, 77, 79, 80, 97, 99, 114, 115, 140, 142, 157, 159, 160). Unit 5's course days 60 and 66 fall on school days 100 and 110. Unit 1's day 11 falls on school day 19.
- Each unit's internal day list adds to its count (unit 1: hook, inventory, map, plan parts, first plan, information, job study x2, sources on day 9, table on day 10, decision steps on day 11, facts, field task, closing x3).
- Short path: 11+9+9+7+7+11+8 = 62, plus 4 = 66, with 30 folds. The never-fold sessions are 21 + 16 + 14 + 4 = 55, which leaves 5 for unit 1 on the 64-session floor.
- 85 owned rows, each in exactly one unit. All 106 codes are claimed in the right unit, giving 40 cluster and practice codes and 66 indicators on 45 rows. No grade 8 row has `assumes`. The cte-edges model rows are all in unit 1. Model order within units holds. Every Seams `hands_on` set matches exactly. 72 sub-clusters, so 58 are not studied at depth. The six sensitive sub-clusters are as in STANDARD.md section 5. No excluded code is claimed.
- Practice-evidence attachments cover all 12 practices with no double count.
- Calendar: grade 8 core check weeks (ELA 18, 25 to 26, 32; math 14, 24, 32; science 15, 32; social studies 10, 20, 29 to 30). No other mid-year check falls on school day 77 or 79. The CS 8, ELA 8, civics, library and SEL unit school days cited match calendar.csv. The math 7 day ranges match.
- Facts, opened 2026-12-07: BLS cpsaat11 gives percent women only, and its 2025 averages are 11-month averages without October 2025. cpsaat37 breaks down by sex, race and Hispanic or Latino ethnicity. The UMD FS-1077 title and host are now corrected.
- Other facts: O*NET is CC BY 4.0. The OSHA young workers page, the DOL Fact Sheet #43 and YouthRules URLs are right. Under the ADA, no disability questions are allowed before an offer, and reasonable accommodation is stated plainly. FLSA limits for workers under 16 and under 18 are named, with stricter state laws applying.
- Cross-subject lean ids all exist in their progressions.
- No em dashes, "Curio Class" is in full, no product names, no UK spellings found.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. Line 9: "are taught inside those days and in 27 days of their own (20 of them in units 1 and 7)."
2. Line 95, unit 1 Why here: "...`m7-compare-populations` for the table); library `g6-lateral-reading` (grade 6) opens day 9 as a five-minute retrieval task, not in day 1's check."
3. Line 25: "Food Safety in Your School Gardens, Classrooms, and Greenhouses (University of Maryland Extension, FS-1077, https://extension.umd.edu/resource/food-safety-your-school-gardens-classrooms-and-greenhouses-fs-1077)".
4. For the lead, item 5: "SEL 6 to 8 teaches g8-rds-careful-thinking in unit 13, before day 11, and the other grade 8 self-knowledge and goal rows in units 14 and 18, after this unit 1, so unit 1 runs its own short versions of them (Cross-subject);"
`frame.py check`: 0 failures. Status flipped to PASS.

<!-- read-hashes {"frame:career-exploration-grades-6-to-8": {"docs/courses/career-exploration-grades-6-to-8/frame.md": "d31184e1b6fc340a"}} -->
