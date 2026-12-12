STATUS: PASS
Line: unit health-grades-9-to-12 21

I read docs/courses/health-grades-9-to-12/s21.md in full, together with its plan_facts rendering. I checked it against the frame (unit 21 row, readiness rule for grades 10 to 12, sensitive-unit, leave-in, sensitivity and expert-read lines, SEL lean), the scope and sequence (unit 21 section, earlier-grade table, course-level checks, leave-out path, short path), and days.csv rows 59 and 75 to 80. I also read the progression rows g9-meh-suicide-and-self-harm-help, g8-meh-suicide-help and g9-meh-help-and-concern, plus APPROACH, UNIT-PLAN, the lens, STANDARD sections 5 and 6, and DEFAULTS. The day list matches days.csv word for word. The plan follows the layers above on span, kinds, codes (practiced, none owned), retrieval and the grades 10 to 12 readiness on day 75, the check contents, self-checks, the leave-in day, the help line and adult plan on the first page, disclosure steps, the 18-or-over rule, safe messaging and the unit 8 extension. Facts F1 to F3 match NIMH FAQ (NIH Pub. 23-MH-6389, revised 2023), which I opened today. All timings add to 45 and to 40. The end test (9 short written items in 31 minutes) fits. Verdict as found: PASS, with no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/health-grades-9-to-12/s21.md:68 | SOFT | goal map | Day 76 goal verb "Say and tell" differs from the U6 goal "I can choose what to say and when to tell an adult." | Write "Choose and say" in the Goal verb cell; a two-verb cell may take produce. |
| docs/courses/health-grades-9-to-12/s21.md:124-125 | SOFT | exit | Both exits are multi-part (question, action, reason; day 77 also asks for two locations), not one ask. | Trim each to one ask, or score the parts separately. |
| docs/courses/health-grades-9-to-12/s21.md:58 | SOFT | item | Item 7's Meets answer nearly repeats the line modeled on day 76 (line 147), so recall of the model can pass it. | Change the modeled self-request at line 147 or vary item 7's look-for to require the setting-specific helper. |
| docs/courses/health-grades-9-to-12/s21.md:96 | SOFT | response | The day 80 retry is framed as "boundary practice for a worried set designer," which mixes the S4.12.4 boundary skill with the help and concern steps being retried. | Use "a help and concern retry for a worried set designer." |
| docs/courses/health-grades-9-to-12/s21.md:140 | SOFT | day | "Ordinary help practice" (day 77, for students with no unit 20 retry) is not defined. | Name it, for example "a new unit 8 help request in a new channel." |
| docs/courses/health-grades-9-to-12/s21.md:102-108 | SOFT | family note | Field 9 holds both full notes, where UNIT-PLAN field 9 asks for a one- or two-sentence summary with the notes in family.md. | Move the notes to family.md when it is written. |
| docs/courses/health-grades-9-to-12/s21.md:108 | SOFT | wording | The Spanish note switches from ustedes ("sigan") to tú ("Lee", "elijas"). | Keep one register, or mark the line as addressed to the student. |

Counts: 0 FIRM, 7 SOFT.

For the layer above: in data/plans/health-grades-9-to-12/days.csv, the day 78 note says "marked sheets return with a 5-minute re-try of one not-yet step on the next unit's second day". No unit follows unit 21, so that day does not exist. The plan returns the sheets on day 80, and day 80's own note does not hold those 5 minutes. Suggested change to the day 78 note: "marked sheets return privately on day 80 with a 5-minute re-try of one not-yet step on a non-sensitive case". Suggested addition to the day 80 note: "plus unit 21's 5-minute private re-try for participants".
For the layers below: none. There is no u21 section file, and unitplan.py printed no uNN lines for unit 21.

Checked:
- Day list against days.csv (gate PASS), plus header span, kinds, codes and HECAT outcomes.
- Retrieval on day 76. Grades 10 to 12 readiness on day 75, which frame lines 107 to 108 and scope line 374 both place. Fallback page.
- Day 78 check against the days.csv note: one facts-in-use item per fact (items 1, 6, 8), a valuing item scored on the fact (item 9), every part of S4.12.3 and S4.12.10 asked, look-fors and two samples on every item, taught before assessed, and new cases throughout.
- Step card held on days 76 and 77 and withdrawn before day 77's exit and on day 78. Self-checks on days 77 and 78.
- Time: 45 and 40 minutes on all three days, the 15 and 12 pair splits, and 90 minutes of marking.
- Safety: help line and adult plan first, disclosure steps, counselor on call, no method detail or death stories, no personal questions, written scripts only, home hotlines, leave-out note fields (STANDARD 5.5), the 18-or-over rule, the unit 8 extension, and the leave-in day (frame line 158).
- APPROACH unit fields: standards in our own words, behavior outcomes, three objectives, skill steps, dated facts, five situations, teacher-views note, home task, EL words and frames.
- F1 to F3 checked against the NIMH FAQ (revised 2023).
- unitplan.py check.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s21.md. Result after fixes: PASS.

<!-- read-hashes {"unit:health-grades-9-to-12:21": {"docs/courses/health-grades-9-to-12/s21.md": "e0017b261514ebbd"}} -->
