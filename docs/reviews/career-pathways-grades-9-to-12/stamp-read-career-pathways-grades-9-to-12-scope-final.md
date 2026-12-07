STATUS: PASS
Line: ss career-pathways-grades-9-to-12 (trusted final read)

I read scope-and-sequence.md in full and every row of days.csv in the scope columns (day, stretch, unit, kind, goal, skills, codes, assess, school_day, note, retrieves). I judged them against the frame, the course's rows in frames.csv and course-list.csv, all 143 grade 10 rows of cte.csv (nothing at grade 10 in cte-excluded.csv, which holds only the five adult-only indicators), STANDARD.md sections 5 and 6, and the AGENTS.md read rules. Units, day spans, checks, the school-day and week arithmetic, row placement and assessment order, the codes, both shorter paths and the grade 12 early-leave path all agree with the frame. The read found 6 FIRM faults. Three readiness checks sampled different grade 8 rows from the ones the frame names. Two packet and block days gave Water Systems a leave-out swap, which contradicts the frame and the scope. Day 12 put unit 2's reteach on the wrong day. Day 54, a unit 3 day, lacked the pay-gap unit's disclosure steps. All five are fixed in the scope's home, so the read passes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 1; scope-and-sequence.md:77 | FIRM | contradicts frame | The frame (Units table, unit 1) names the unit 1 readiness items as the plan's parts and the decision steps (g8-cd1-2-first-plan, g8-cd2-2-decision-steps). The scope sampled the cluster map (g8-cd3-4) in place of the decision steps. | The second item is now "the decision steps (g8-cd2-2-decision-steps)". g8-cd3-4-cluster-map is now taught again in context on day 6 (the sorts), and g8-cd2-2 is no longer listed as taught on day 8. |
| days.csv day 43; scope-and-sequence.md:79 | FIRM | contradicts frame | The frame names the unit 3 who-holds item as g8-cd2-7-stereotypes and g8-cd3-6-uncommon-jobs. The scope used g8-cd3-5-open-jobs in place of g8-cd3-6. | The item now reads (g8-cd2-7-stereotypes, g8-cd3-6-uncommon-jobs). g8-cd3-5-open-jobs is now taught again in context on day 44, and g8-cd3-6 is no longer listed for day 47. |
| days.csv day 54; scope-and-sequence.md:80 | FIRM | contradicts frame | The frame names the unit 4 readiness items as a route's cost and time and a program of study (g8-all2-5, g8-all2-6-programs). The scope sampled a trade-off (g8-cd2-9) in place of the program of study. | The second item is now "a program of study (g8-all2-6-programs)". g8-cd2-9-trade-offs is now taught again in context on day 61, and g8-all2-6 is no longer listed for day 63. |
| days.csv days 28 and 37 | FIRM | sensitivity control; contradicts frame and scope | These notes said that Resource Extraction "and Water Systems ... Each has its leave-out swap, its id named as not claimed". Water Systems is not one of the six sensitive sub-clusters (STANDARD.md section 5; frame), and both the scope (line 152) and day 19 say it has no leave-out. | Water Systems is taken out of the leave-out sentence. Each note now adds: "Water Systems is not sensitive ground: it keeps the views line (the work and dated facts from more than one side, no verdict, a student's own view never graded) with no leave-out." |
| days.csv day 12 | FIRM | internal contradiction | The note said "The reteach models the same readings on day 13". The scope (lines 56 and 109) and day 14's own note put the unit 2 reteach on day 14, and day 13 stays clean for the hook. | Changed to "on day 14". SOFT fix in the same note: the percent item is now "read from a public budget line where Public Service and Safety is a shared cluster", as the frame says. |
| days.csv day 54 | FIRM | sensitivity control | The frame says every section of the pay-gap unit carries health's disclosure steps, and the scope says the flag is on every unit 3 day. Day 54 (unit 3's respond day) did not have the line. | The note now opens with "Pay-gap unit: health's steps for when a student tells you something are on the teacher page; a student never states their own group in class." |
| days.csv day 84 | SOFT | wording | The note speaks of "the same four steps" on a live browser, while the frame's teacher-page wording names three steps. The four steps are the library card's, so this is precision only. | Accepted. |
| days.csv days 17 and 18 | SOFT | lean not named | The frame lists m7-compare-populations for Leadership and Operations, but only Retail (day 14) and Education Administration (day 15) name it in their notes. | Accepted. |
| scope-and-sequence.md:160-162; days 22 and 31 | SOFT | dose | The block 2 and packet explore days compare three figures instead of the frame's five. Hours and conditions move to the job card, so the content is still covered. | Accepted. |
| unit 6 days 81 to 93 | SOFT | return not shown | The frame's "2, 5 and 8 return": practice 5 is not named on any unit 6 day. | Accepted. |

Counts: 6 FIRM, 4 SOFT.

For the layer above:
- The frame's Units table lists e9-w-informative (unit 5) and "a link in data that is not a cause" (unit 6, alg1-correlation-causation) as readiness items. Its own Readiness bullet and rule 2 make year-before rows retrieval. The scope follows the rule; its For the lead item 1 already logs this.

For the layers below:
- None. No unit plans exist yet.
- Tooling, for the lead: gate.py reported "no baseline" for this course, so it could not split new failing lines from old ones (the brief said a baseline existed). Its 254 failing lines are all index-reports: resolve. That check splits the standard codes that contain commas (for example "CTE.Career Clusters.Arts, Entertainment, & Design...") at the commas. The fault is in the tool, and the same 254 lines are there before and after the edits.

Checked:
- Days run 1 to 96 with no gaps. Unit day counts are 12, 29, 11, 13, 13 and 14 (92 in units) plus 4 course-level days, as in the frame, frames.csv (6 units, 96 days, 45 minutes, 3 a week, 32 weeks) and course-list.csv (rows grade:10).
- Every school_day equals ceil(n x 160 / 96). The week spans in the scope table are right. Check 1 is on school days 70 and 72 (weeks 14 and 15), the panels on school days 152 to 155 (week 31), and check 2 on 159 and 160 (week 32). The grade 12 early-leave path puts days 85 to 87 on school days 142 to 145 and days 89 and 90 on 149 and 150 (week 30).
- Kinds are valid, and assess values line up: 9 end, 2 mid, 6 readiness, 2 course.
- All 143 grade 10 rows are taught before they are assessed, and no row from another grade or course is claimed. Every owned code that is not `~` appears in full on a Check day after it is first taught. All codes resolve in cte-career-clusters-2024.txt or ncdg-2024.txt. Practices stay `~` (carried).
- The readiness checks sit on days 1, 12, 43, 54, 67 and 80, each with at most two items beyond the two APPROACH items. The reteach days are 2, 14, 56 and the second half of days 44, 68 and 81. The retrieval table matches the retrieves column.
- The shorter paths: the 10-day fold, and the 64-session folds of 4, 9, 4, 5, 5 and 5 (32 in all), giving units of 8, 20, 7, 8, 8 and 9 sessions as in the frame's table.
- Timings: check-ins of 15 x 90 s, about 23 minutes. The mock interview at 30 x (70 + 10) s = 40 minutes. Panels at 10 x 4 minutes = 40. Check 2 at six prompts of 6 to 7 minutes, 36 to 42 minutes.
- Safety words for unit 2 (scissors, card and coins, paper-only drone, lighting, machinery, vehicle and dilution tasks, food tasting policy, soil and seeds) and unit 6 (the project test) are carried as the frame gives them.
- Sensitive sub-clusters, the military route, the private plan, the family notes, students under working age and young-worker sources: OSHA young workers, WHD Fact Sheet #43 and its title, YouthRules, and the EEOC preemployment guidance as worded. The proxy blocked dol.gov and eeoc.gov, so these were checked from knowledge only.
- The SIFT steps on the library card.
- sequence.py check: 0 failures. frame.py check: career-pathways-grades-9-to-12, 0 failures.

Not checked: unit plans, section plans, days, items.

The read found 6 FIRM. Fixed in the scope and re-checked:
1. days.csv day 1 and scope line 77: the unit 1 readiness items now match the frame (decision steps in, cluster map taught in context on day 6).
2. days.csv day 43 and scope line 79: the unit 3 item is now g8-cd3-6, and g8-cd3-5 is taught in context on day 44.
3. days.csv day 54 and scope line 80: the unit 4 item is now g8-all2-6-programs, and g8-cd2-9 is taught in context on day 61.
4. days.csv days 28 and 37: Water Systems taken out of the leave-out sentence, with the views line and no leave-out.
5. days.csv day 12: the reteach is now on day 14.
6. days.csv day 54: the pay-gap disclosure line added.
SOFT fixes applied: the day 12 percent item now reads from a public budget line, as the frame says. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines (the verbose output with the edits is identical to the output on the original files; no stored baseline exists). Result after fixes: PASS.

Final message to the lead: STATUS: PASS. 6 FIRM, all fixed; 4 SOFT, 1 fixed. The fixes: three readiness checks now sample the rows the frame names, Water Systems no longer has a leave-out swap, the unit 2 reteach is on day 14, and day 54 carries the pay-gap disclosure steps. Files changed: data/plans/career-pathways-grades-9-to-12/days.csv (days 1, 12, 28, 37, 43, 54) and docs/courses/career-pathways-grades-9-to-12/scope-and-sequence.md (readiness table, lines 77, 79 and 80). sequence.py check: 0 failures. Gate: no stored baseline exists. Its 254 failing lines (index-reports splits comma codes) are the same before and after, so 0 new.

<!-- read-hashes {"ss:career-pathways-grades-9-to-12": {"docs/courses/career-pathways-grades-9-to-12/scope-and-sequence.md": "68347a7a733d3649", "data/plans/career-pathways-grades-9-to-12/days.csv": "6fce14d1d81bb804"}} -->
