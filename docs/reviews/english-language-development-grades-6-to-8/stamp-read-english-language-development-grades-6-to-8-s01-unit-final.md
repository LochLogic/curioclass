STATUS: FAIL
Line: unit english-language-development-grades-6-to-8 1

I read docs/courses/english-language-development-grades-6-to-8/s01.md in full, with its data facts (plan_facts.py). I judged it against the frame's unit 1 row, seams, models, checks and cross-subject lines, the scope's unit 1 section and retrieval table, the days.csv rows for days 1 to 30, the eld.csv rows g6-si-narrate, g6-si-inform and g6-la-narrate (one hop to g5 and g7), and the host novella *A Place by the Door* (g6-u1-01). The header counts, day list, codes, assessed days, mid-unit day 15, retrieval on day 2, frame withdrawal days (10 and 27), seams, change of audience, talk about language, self-check page (day 21) and sensitivity controls all agree with the layers above. The host passages the plan names are real: chapter 1 opening and move talk, "The second drawing had started as a joke", the chapter 11 meeting and the chapter 16 opening. The minutes add up on every timed day (15, 28, 29, 30 and the day 2 retrieval). I found one FIRM. The plan said only the school's progress checks change a student's entry point. The frame also allows the move when the sheet shows the look-fors "seen" in the end-of-unit assessment and a course-level check. That FIRM is fixed. Verdict after the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:82 | FIRM | contradicts the layer above (frame "Entry points"; APPROACH field 5) | "the school's progress checks to change entry points" left out the frame's route: look-fors "seen" here and in one course-level check | Replaced with "Use recent classroom evidence to adjust practice supports. Move to the next entry point when the unit look-fors are seen here and in a course-level check, or on the school's own progress check." (done) |
| s01.md:61, 74, 75 | SOFT | wording | The R1 look-for and samples say the narrator "pins" or is "pinning" the pennant. The text says "helped hang" | Change "pin" and "pinning" to "hang" and "hanging" |
| s01.md:60, 63, 66 | SOFT | weak item | The M1 and T1 cards already hold the time phrases ("At lunch", "Later in homeroom", "Later at club time"). A student can meet the "time shift marked" look-for by echoing the card | Give the two events as period labels or pictures without a transition word |
| s01.md:17-19, 84 | SOFT | evidence rule (UNIT-PLAN field 5) | Kept records (day 17 note, day 22 notes, day 27 map) evidence parts with "brief feedback" but no stated chance to revise. The standards are carried, not owned, so it is sampling, not a coverage gap | Add one line naming when each record is revised after written feedback (for example days 20 or 25, and day 30's retries) |
| s01.md:159 | SOFT | sources | Lists the WIDA framework PDF without saying what was read. The frame (For the lead 2) says the 6 to 8 lists were not opened | Add "ids and stored words only; the printed 6 to 8 lists not opened" |
| s01.md:162 | SOFT | scope of note | The sensitivity paragraph sends the reader to check *Yu and the Way to the Sea* against Chinese sources, though no ELD day uses Yu | Cut the Yu sentence or mark it as the host's read |
| s01.md:50 | SOFT | alignment note | The plan keeps day 15's pronoun marking off the self-check page so that day 21 stays its first use. That is right, but it differs from the days.csv note (see For the layer above) | none in the plan |

Counts: 1 FIRM, 6 SOFT.

For the layer above:
- days.csv day 15 note: "while the others mark pronouns in their own scene on the self-check page" conflicts with day 21's "self-check page (first use)" and the scope's "the self-check page's first use, day 21". Suggested: "while the others mark pronouns in their own scene on a practice page".

For the layers below: none. No section plan u01-*.md exists yet.

Late leans:
- g6-si-inform on ela:e6-present-claims (week 16): (d) stands as written. Following the frame's If-later line, the unit teaches its own order-and-audience moves (days 2, 3 and 16, s01.md:31) and does not need the host lesson.
- g6-si-narrate on ela:e6-present-claims (week 16): (d) stands as written, for the same reason.
- g6-la-narrate on ela:e6-narrative-writing (overlap, week 3): (d) stands. ELA unit 1 runs alongside, and ELD's own scene writing starts on day 11 with the teacher.

Checked:
- Header kinds (9, 7, 10, 3, 1) against days.csv. The day list matches days.csv word for word (generated, gate passes).
- Codes per day, the mid-unit day 15, end days 28 and 29, respond day 30. No readiness check (frame: retrieval only), and the day 2 retrieval with its 2 + 6 + 2 = 10 minutes.
- Frame withdrawal days: 5 and 6 on day 10, after first application day 9; 3 and 4, and the 1 and 2 cloze, on day 27.
- Items M1, R1, R2, T1, T2 and W1: one ask each, new cases, taught before assessed, look-fors and two samples per entry point. Error letters are used consistently. The pennant text, stencil, tray and stand cases are not found elsewhere in docs/, data/ or courses/.
- Minutes: day 15 is 5 + 35 + 5. Day 28 is 4 + 8 + 30 + 3 (15 × 2 interviews). Day 29 is 4 + 36 + 5 (34 minutes of writing each). Day 30 is 5 + 24 + 11 + 5. Marking is stated outside class.
- The host novella's passages and point of view (close third person, Mara) and its past perfect lines. Alternate text and family note in English and Spanish, with a flood and move preview and how to ask for the other text.
- APPROACH fields 2 to 10: host-teacher note; newcomer, long-term English learner and disability notes; language need against learning need; sensitive ground; home language and cognates; tools None; paper path.
- Standards words for the four codes. Seams to grade 5 and grade 7. Comes-back days 31, 69, 86, 121, 162 and 186.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s01.md:82: the entry-point move now follows the frame (look-fors seen here and in a course-level check, or the school's own progress check).

unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:english-language-development-grades-6-to-8:1": {"docs/courses/english-language-development-grades-6-to-8/s01.md": "98a7524f9c39c51d"}} -->
