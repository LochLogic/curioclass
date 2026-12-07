STATUS: PASS
Line: ss health-grades-k-to-2 (trusted final read)

Read cold: docs/courses/health-grades-k-to-2/scope-and-sequence.md in full and every row of data/plans/health-grades-k-to-2/days.csv (scope columns only), against frame.md, the course's frames.csv and course-list.csv rows, the 54 K to 2 rows of data/progressions/health.csv, the health lens, STANDARD.md, APPROACH.md, health-edges.md, AGENTS.md (read rules), the 33 NHES PreK-2 ids in nhes-2024.txt, SEL STANDARD section 7 (shared cards) and the PE and SEL K to 2 rows of calendar.csv. The scope is sound. It has 17 units in the frame's order with the frame's names and day counts (24 unit days a year), 84 days, 30-minute lessons once a week for 28 weeks, and six course-level checks with a respond day after each, all on the frame's weeks. All 33 owned ids are taught before they are assessed, in their owner grade, and no id from a later grade is claimed (only `~` previews). The sensitive-unit controls match the frame. The read found six FIRM faults. Each was a gap between the frame and the scope or days.csv, or a calendar claim that did not add up. All six are fixed in the scope's two files, so the read passes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 29; scope-and-sequence.md:35, :97 | FIRM | assumes order / frame placement | g1-phw-daily-habits assumes k-phw-hand-washing and k-phw-sleep-rest, and the habits chart starts on day 29. The frame (unit 6, "Why") puts the retrieval of both on day 1 "for the habits chart that starts that day". days.csv and the scope retrieved them only on day 30, after the row starts. | Day 29: `retrieves` gains k-phw-hand-washing and k-phw-sleep-rest. The note's retrieval now sorts the washing steps and the bedtime list among the actions, for the chart that starts today. Scope retrieval table: "retrieval, days 29 and 30". Unit 6 text names the two retrievals. |
| days.csv day 44 | FIRM | scope and days.csv disagree (card control) | The scope (line 23) lists day 44 as the turned-over rehearsal before unit 8's check, which is how the frame says the card is withdrawn. The day 44 note did not say so, unlike every other day on that list. | Day 44 note adds "Last rehearsal before the check: pairs rehearse with the card turned over." |
| days.csv day 39 | FIRM | scope and days.csv disagree (codes sampled) | The scope's course-level table samples S7.2.2 on day 39 from unit 6's record, and the scope says all 33 codes are sampled. Day 39's `codes` left NHES.S7.2.2 out, so no course-level day carried it. Day 83 does list its carried doing code, S6.2.5. | Day 39 `codes` adds NHES.S7.2.2. The note already says the code is carried, not re-scored. |
| days.csv days 25, 26, 51, 52, 53, 54, 79, 80, 81, 82; scope-and-sequence.md:27 | FIRM | frame control not carried | The frame says "Twice a unit the child rates their own use of the steps with a face card". The scope says each unit's notes name those days, but the five two-day units (5, 10, 11, 16, 17) had no self-checks. | First days: "Self-check 1 of 2: face card on ..." (the help steps, choosing respectful words, respecting a limit). Check days: "Self-check 2 of 2, after the check." Scope line 27 adds "a two-day unit holds one on each day". |
| scope-and-sequence.md:257 (twice a week) | FIRM | calendar arithmetic | "Days 77 and 78 are each moved one week later" plus a re-rehearsal does not fit: weeks 17 to 30 already hold exactly 28 lessons, so the extra lessons push day 83 out of week 30. Both moved days would also land in week 28, so there would be no week between the look-back and the check. | Rewritten as a week-by-week list: week 27 holds a re-rehearsal, then day 77; then two lessons a week (78 and 79 in week 28, 80 and 81 in week 29, 82 and 83 in week 30); respond day 84 moves to week 31. Day 83 keeps week 30. |
| scope-and-sequence.md:221, :223 (NHES by unit table) | FIRM | contradicts the frame and the scope itself | Unit 11 was marked "(s)" (sensitive) in the standard 2 and standard 4 rows. The frame and the scope both say unit 11 is an ordinary unit. | Removed "(s)" from "11 p" in both cells. |
| days.csv day 12 | SOFT | check form | The frame's K mid-year check says "sort a new set into helps or hurts". Day 12 uses "pick the one picture that hurts". The scope gives the reason (a different form from day 11 a week earlier), and the code is the same. | Accepted. |
| scope-and-sequence.md:37, days.csv days 35 and 36 | SOFT | retrieval day within unit | The frame names k-t-smoke-and-vapor retrieval on unit 7's day 3. The scope moves the found-vape scene and its retrieval to day 4 (day 36), so the retrieval still comes before the scene that needs it. | Accepted. |
| days.csv day 64 | SOFT | control placement | The fire scene on day 64 does not repeat day 63's "scenes stay calm, never ask a child to retell an emergency". | Accepted; for the unit plan. |
| days.csv day 25 | SOFT | sensitivity detail | APPROACH.md says the teacher page names the 988 crisis line by purpose next to the child abuse hotline. Day 25 names only the hotline, as the frame does. | Accepted; for the unit plan. |

Counts: 6 FIRM, 4 SOFT.

For the layer above:
- frame.md "For the lead" item 6 says asking for a break joins the calm-down card only if SEL adds it. SEL STANDARD section 7 already has it in the grade 2 form. The scope follows SEL and is right; the frame's note is stale (no contradiction in force).
- STANDARD.md section 4's K to 2 Sexual health cell reads "1, 2, 3 (s)", but section 5 makes unit 11 (SH 2, 3) ordinary. The cell needs updating.
- In health.csv, g2-sh-bodies-grow-respect carries the "send the note directly to a student who is 18 or older" sentence. It is generic text and does not apply to a grade 2 row (harmless).

For the layers below:
- Unit plans 5, 10, 11, 16 and 17: place the new self-checks.
- Unit 13: carry the calm-scene control onto the fire scene on day 64.
- Unit 5 teacher page: name the 988 crisis line by purpose (APPROACH.md).

Checked:
- 84 days, numbered 1 to 84 with no gaps. Unit day spans match the frame: 5, 6, 5, 6, 2 / 4, 6, 5, 5, 2, 2 / 5, 5, 6, 4, 2, 2, which is 24 unit days a year, plus 12 course-level days (frame.py notes agree). Kinds: 51 Understanding, 3 Fluency, 1 Application, 23 Check, 6 Respond.
- Every school_day equals 140y + 5(n - 1) + 3, as the scope says. The checks fall on school days 58, 133, 193, 273, 333 and 413, which are weeks 12/27, 11/27 and 11/27, with respond days in weeks 13/28, 12/28 and 12/28.
- Family notes go home two weeks before each sensitive unit: day 23 for unit 5 (week 25), day 49 for unit 10 (week 23), day 77 for unit 16 (week 23), day 79 for unit 17 (week 25). The body-names note goes on day 1 for a week 3 lesson.
- All 33 owned ids sit in their owner grade: K 10, grade 1 14, grade 2 9. Each is taught before it is assessed. `~` is used only for later-owned previews (days 19, 20, 22, 23, 25). Every code exists in nhes-2024.txt.
- All 54 K to 2 rows are placed. Every `assumes` is retrieved before or on the day its row needs it, after the day 29 fix.
- Lean weeks match calendar.csv: PE units 6, 12, 17, 18, 19 and 22, and SEL units 1, 2, 5, 6, 9, 12, 14, 16 and 17 with their check weeks.
- Shorter path arithmetic: 78 days (26 a year). The twice-a-week check weeks are 20/28, 20/28 and 22/30, all off core and SEL check weeks. The leave-out paths work out: unit 4 runs weeks 19 to 26, unit 9 weeks 18 to 24, unit 14 weeks 13 to 20 or 13 to 22.
- Facts: CDC's figure of 19.8% of US adults using any tobacco product in 2022 supports "most grown-ups do not smoke or vape". Also correct: 20-second hand washing, 911, "get out, stay out", "stop, drop and roll", and the private-part names as the frame and progression set them.
- Safety and sensitivity controls in days.csv match the frame's last column unit by unit: sink, tasting and allergies, active play, helmet, pictures only, paint, sunscreen, phone, disclosure steps, opt-out activity, no home questions.
- sequence.py check: 0 failures. frame.py check: 0 failures for this course.

Not checked: unit plans, section plans, days, items.

The read found 6 FIRM. Fixed in the scope and re-checked:
1. days.csv day 29: added the retrieves and the note retrieval. Scope retrieval table row and unit 6 text updated to match.
2. days.csv day 44: turned-over last rehearsal added to the note.
3. days.csv day 39: NHES.S7.2.2 added to `codes`.
4. days.csv days 25, 26, 51, 52, 53, 54, 79, 80, 81, 82: self-checks 1 and 2 added. Scope line 27 notes that a two-day unit holds one on each day.
5. Scope "Twice a week for half the year": the unit 15 move rewritten as an explicit week list that fits, with day 83 kept in week 30.
6. Scope NHES-by-unit table: "(s)" removed from unit 11 in the standard 2 and standard 4 rows.

SOFT fixes applied: none beyond the unit 6 text line, which was edited as part of fix 1. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:health-grades-k-to-2": {"docs/courses/health-grades-k-to-2/scope-and-sequence.md": "459c98eac7401898", "data/plans/health-grades-k-to-2/days.csv": "3b52ccc2a7ff9187"}} -->
