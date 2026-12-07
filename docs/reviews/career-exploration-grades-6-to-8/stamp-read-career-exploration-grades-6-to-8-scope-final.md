STATUS: PASS
Line: ss career-exploration-grades-6-to-8 (trusted final read)

Read cold: docs/courses/career-exploration-grades-6-to-8/scope-and-sequence.md in full and all 96 rows of data/plans/career-exploration-grades-6-to-8/days.csv (scope columns only), against the green frame (frame.md, frames.csv, course-list.csv), the 85 grade 8 rows of data/progressions/cte.csv (cte-excluded.csv has no grade 8 row), cte-edges.md, the lens, STANDARD.md, APPROACH.md, AGENTS.md and data/plans/calendar.csv. The scope and days.csv agree with each other and with the frame on units, order, names, day spans and counts, checks, respond days, readiness and retrieval days, seams, attachments and safety and sensitivity controls. Every owned row and code is taught before it is assessed. The only hard faults were three places where the scope's two-session short path moved work into a different session than the frame's "Shorter path, unit by unit" table names. All three are fixed in the scope. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:245-247 | FIRM | contradicts frame | Short path, unit 2: the wage against costs (day 24, practice 9's second half) is folded into day 27, the field task. The frame's table puts it in Marketing and Sales' explore session. | "and 27 (the wage against costs)" changed to "and 25 (the wage against costs, practice 9's second half, on Marketing and Sales' explore session as the frame sets it)" |
| scope-and-sequence.md:253-254 | FIRM | contradicts frame | Short path, unit 5: all of day 60 and day 61's ALL1.K6 opening are folded into day 59. The frame's table puts ALL1.K4, K6 and ALL2.K2 in the Arts explore session (63). | Day 60 now folds into 59 (ALL1.K2, K3, A3, the habit begun) and 63 (ALL1.K4, ALL2.K2). ALL1.K6 now moves into 63. |
| scope-and-sequence.md:256-260 | FIRM | contradicts frame | Short path, unit 7: the course choices (ALL2.A4) are folded into day 89. The frame's table drafts them on the field task session (91). | Day 86 now folds into 89 (ALL2.K4, K6) and 91 (ALL2.A4). "still fold into day 89" changed to "still fold into days 89 and 91". |
| scope-and-sequence.md:248 | SOFT | wording | "day 33's planning into 31": the planning is on day 32, and day 33 runs the line. | Accepted (the substance, one session that runs and retries the line, matches the frame). |
| scope-and-sequence.md (A year about 10 days short) | SOFT | wording | "as the two-session path does": since fix 2, the two-session path moves ALL1.K6 to 63, not with day 61 into 59. | Accepted (a different path, not set by the frame). |
| days.csv days 67, 93 | SOFT | precision | The frame's "Scored evidence" asks for three to five unseen data items. Days 67 and 93 name two candidates each and do not state a count. They do not contradict the frame. | Logged for the layers below. |
| days.csv day 53 | SOFT | style | Curly apostrophe in "month’s". | Accepted (no edit to days.csv). |

Counts: 3 FIRM, 4 SOFT.

For the layer above: none on the frame or the progression. Tooling note for the lead: the gate's 35 failing lines are all index-reports "resolve" on days.csv. The indexer splits owned cluster codes that contain commas (for example "CTE.Career Clusters.Arts, Entertainment, & Design"). Each of those codes is a whole line in data/standards/cte-career-clusters-2024.txt, so the codes are right and the fault is in the resolver.

For the layers below:
- Units 5 and 7 should give at least three unseen data items on days 67 and 93, as the frame's "Scored evidence" asks.
- The frame says one worker from a group seldom shown in the field is met in every cluster. Unit plans should carry this on every cluster's first explore day; days.csv names it only on days 17, 31, 48 and 63.

Checked:
- Days and school days: 96 rows, days 1 to 96 with no gap. Unit counts are 16/14/15/11/10/16/10 plus 4 check days. Every school_day equals ceil(n x 160 / 96). Unit week spans and check weeks (16 and 32) are right. Packet days and the email fall in weeks 29 and 30.
- Assessments and readiness: 7 `end`, 2 `course` and 7 `readiness` days (1, 16, 30, 47, 58, 68, 84). Day 45 and day 94 have no readiness check, as the frame says. The hook days 17, 31, 48, 59, 69 and 85 are clean. Reteach days are 2, 18, 32, 49, 60, 70 and 86.
- Coverage: all 85 grade 8 rows and their 106 codes are taught on a teaching day before their unit's `end` day and assessed on it. No unowned skill or code appears. Every code on a day belongs to a skill on that day. Every code is a whole line in cte-career-clusters-2024.txt or ncdg-2024.txt. No row has an `assumes`.
- Retrieves: every retrieves id is taught earlier. The m7, g6 and g7 day lists match the scope's table.
- Course-level checks: they sample 13 codes, so 93 of 106 are not sampled on a check. The per-unit list sums to 15+10+17+10+13+15+13 = 93.
- Stagger: checked against calendar.csv. Grade 8 checks fall on PE 73-74, science 75, SEL 78, library 80, and dance, media arts, theater and visual arts 83, so days 77 and 79 are clear.
- Unit 5 habit: it runs from school day 100 to 110. On the short path, plan day 66 is four sessions after 59.
- Short path totals: 11+9+9+7+7+11+8 = 62, plus 4 = 66 sessions, 49.5 hours. Check 1 falls on sessions 30 and 31. The ten-day path saves 450 minutes.
- Facts: 72 sub-clusters - 14 = 58; sub-cluster counts per cluster (6, 5, 4); the seven routes; the frame's safety words on days 33, 34, 50 and 78; Talking Safety, OSHA young workers, WHD Fact Sheet #43 and YouthRules URLs as in the frame; the cpsaat11 and cpsaat37 notes on day 75; health's disclosure steps on every unit 6 day and on day 87; the views rule on day 51; the military line on day 41; the disability and interview lines on days 88 and 90.
- Scripts: sequence.py check gives 0 failures. frame.py check gives 0 failures for this course.

Not checked: unit plans, section plans, days, items.

The read found 3 FIRM. Fixed in the scope and re-checked:
1. scope-and-sequence.md, Shorter path, unit 2: day 24's wage against costs is now folded into 25, not 27.
2. scope-and-sequence.md, Shorter path, unit 5: day 60 now folds into 59 (ALL1.K2, K3, A3) and 63 (ALL1.K4, ALL2.K2), and ALL1.K6 moves into 63.
3. scope-and-sequence.md, Shorter path, unit 7: day 86 now folds into 89 (ALL2.K4, K6) and 91 (ALL2.A4), and the course-choice line reads "days 89 and 91".

SOFT fixes applied: none. Other SOFTs accepted.

sequence.py check: 0 failures.

Gate: it could not compare. No stored baseline exists for this course (build/gates/base-career-exploration-grades-6-to-8 is absent), and it has 2 uncommitted files (frame.md from today's frame fix, and this scope). So it printed "FAIL no baseline" with 35 failing lines. All 35 are index-reports resolve lines on days.csv, a committed file that this read did not edit, so none comes from this read's edits. plan-links lines name only other courses. The lead should commit and re-run the gate to confirm 0 new failing lines. Result after fixes: PASS.

Final message to the lead: STATUS PASS, 3 FIRM (all fixed), 4 SOFT. Changed: docs/courses/career-exploration-grades-6-to-8/scope-and-sequence.md only, in three Shorter path lines (units 2, 5 and 7) brought into line with the frame's table. days.csv is untouched. sequence.py check gives 0 failures. Gate: it could not compare, because there is no stored baseline and frame.md and the scope are uncommitted. Its 35 lines are all index-reports resolve on comma-containing cluster codes in the unedited days.csv, so none comes from this read. Commit, then re-run the gate to confirm.

<!-- read-hashes {"ss:career-exploration-grades-6-to-8": {"docs/courses/career-exploration-grades-6-to-8/scope-and-sequence.md": "f4667a6e57562ff5", "data/plans/career-exploration-grades-6-to-8/days.csv": "18db562bf5012b7f"}} -->
