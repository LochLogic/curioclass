STATUS: PASS
Line: ss health-grades-3-to-5 (trusted final read)

Read cold: docs/courses/health-grades-3-to-5/scope-and-sequence.md in full and every row of data/plans/health-grades-3-to-5/days.csv (scope columns only), against frame.md, the course's frames.csv and course-list.csv rows, the 60 owned progression rows (health.csv grades 3 to 5), STANDARD.md section 5 and the codes named in nhes-2024.txt. Units, order, day spans (26/26/25 unit days, 90 days), weeks, school_day arithmetic, course-level checks and respond days, owned-row placement and the ladder all hold. Seven FIRM faults were found, all where the scope lagged the frame's 2026-12-03 fixes: unit 7's removable section, unit 14's grade 2 retrieval, the unit 12 and 18 spoken-record days, and unit 20's practiced codes. All seven are fixed in the scope's home, and the read passes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md unit 7 (l.149-151); days.csv days 27, 28 | FIRM | contradicts frame/progression | Said unit 7 has "no leave-out note and no longer family note". Frame unit 7 and g3-sh-respect-all-people (owner decision 2026-12-03) make its one section on gender and who a person likes removable, with a leave-out note and family note before it, disclosure steps as in unit 6, and a check that never samples it | Unit 7 text rewritten to the frame. Day 27 note now names the removable section, its leave-out note, the family note (sent on day 23) and the disclosure steps. Day 28 note: the check never samples the section |
| days.csv day 23; scope unit 5 and Shorter path | FIRM | contradicts frame | The removable section's family note was never sent | Sent on day 23 with unit 6's note (four weeks ahead, the same pattern as unit 14's note on day 53); scope says so in two places |
| days.csv day 27 retrieves; scope readiness table and Shorter path | FIRM | contradicts frame Seams | Core unit 7 retrieved sensitive g2-sh-bodies-grow-respect. The frame says that row skips grade 3, goes to unit 14 only (sensitive to sensitive), and that unit 7 picks up g2-meh-people-are-different | Day 27 retrieves = g2-meh-people-are-different, opener reworded. Readiness table rows and the leave-out bridge paragraph fixed |
| days.csv day 57; scope readiness table | FIRM | frame retrieval not carried | Frame unit 14 day 1 opens with retrieval of g2-sh-bodies-grow-respect (stated if K to 2 unit 17 was left out); days.csv omitted it | Day 57 retrieves adds g2-sh-bodies-grow-respect, note adds the opener in the bridge's form; table row added |
| days.csv days 52, 53; scope unit 12 (l.186) and Shorter path | FIRM | contradicts frame | Frame unit 12 hears the refusal from a third on day 4 (day 53). Scope and days.csv put it on day 52 | Refusal record moved to day 53 (goal, note, skills + g4-t-saying-no, codes + NHES.S4.5.5); removed from the day 52 note; scope text fixed and the hearing-day list changed to 53 |
| days.csv days 77, 78, 79; scope unit 18 (l.229) and Shorter path | FIRM | contradicts frame | Frame unit 18 hears the conflict steps from half the class on day 2 (78) and the rest on the check day (79). Scope and days.csv had 77 and 78 | Day 77 hearing removed. Day 78 hears half the class (card withdrawn). Day 79 hears the rest, and its note now says the record closes that day. Scope and the hearing-day list (78) fixed |
| days.csv days 84, 85 | FIRM | wrong code | Day 84 listed NHES.S4.5.6 (conflict); frame unit 20 and g5-v-body-safety practice S4.5.4 and S3.5.1; day 85 lacked S3.5.1 | Both days' codes = NHES.S4.5.4; NHES.S3.5.1. The scope's unit 20 text names them |
| days.csv day 80 note; scope l.92 | SOFT | placement | Frame unit 19 day 1 names the W.4.1 retrieval. The scope moves it to day 81's draft-day opener and says so; it still comes before its use and the frame's ELA table pins no day | Accepted |
| days.csv day 28 | SOFT | completeness | Core-unit check lacked the family home task line every other core check carries | Added (a line already being edited) |
| days.csv day 59 note | SOFT | wording | "Not sampled on a course-level check: ... (sampled at the mid-year check)" reads as a contradiction; it means not sampled at this check | Accepted |
| STANDARD.md section 5 rule 1 | SOFT | stale context | Still cites the 2026-11-26 decision (no leave-out for unit 7). The frame and progression row carry the 2026-12-03 owner decision, which this read followed | Not this layer's file; see For the layer above |

Counts: 7 FIRM, 4 SOFT.

For the layer above: none that blocks. Note only: docs/courses/health/STANDARD.md section 5 rule 1 predates the 2026-12-03 unit 7 decision that the frame and g3-sh-respect-all-people carry. Also, `sequence.py check` prints a rule 2 note: unit 14 retrieves g2-sh-bodies-grow-respect, last used in grade 2, by retrieval and not a readiness check. That is the frame's own "no readiness check" choice, and it is a note, not a failure.
For the layers below: unit plans s07, s12, s14, s18 and s20 (none exist yet) must take the removable section, its family note on day 23, the day 57 grade 2 opener, the hearing days 53 and 78/79, and unit 20's codes as now set.

Checked:
- Units: 21, frame order and names. Day spans 1-4, 5-9, 10-14, 17-21, 22-24, 25-26, 27-28 (26 days); 31-34, 35-39, 40-43, 46-49, 50-54, 55-56, 57-58 (26); 61-64, 65-69, 70-74, 77-79, 80-83, 84-85, 86-87 (25). 90 days, 13 course-level days.
- Weeks: school_day = (y-1)x150 + (w-1)x5 + 3, checked at sample days. Days 70/71 at 347/349 (both week 10), 75 at 368 (week 14, pin), 76 at 378 (week 16), 88 at 438 (week 28), 59 at 293 (week 29); no lesson in grade 5 week 15.
- Course-level check codes on days 15, 29, 44, 59, 75 and 88 match the frame's table. Respond days are 16, 30, 45, 60, 76, 89 and 90.
- All 60 owned rows are placed. Every owned (non-~) code is taught on a non-assessed day before its first assessed day (script). Every code in days.csv exists in nhes-2024.txt. Sensitive units list practiced codes "not scored", matching the progression rows (6: S3.5.1/S4.5.4; 13, 14: S4.5.4/S4.5.3; 20: S4.5.4/S3.5.1; 21: S4.5.4/S1.5.7; 7: S4.5.2/S4.5.4).
- Retrieval days against the frame Seams for grades 2 to 3, 3 to 4 and 4 to 5.
- Safety and sensitivity controls in the notes match the frame's teacher-notes column: no home questions, card plays pressure, disclosure steps, paper phone, pictures only, food and allergy rules, private route for units 14/21, family notes two or four weeks ahead on non-removable days.
- Facts: CDC children's activity guideline (60 min, vigorous and muscle/bone-strengthening 3 days); CDC uniform bullying definition; 988 call or text. The NYTS figures were taken as recorded by the frame read.

Not checked: unit plans, section plans, days, items.

The read found 7 FIRM. Fixed in the scope and re-checked:
1. Unit 7 removable section: scope unit 7 text; days.csv days 27, 28 notes.
2. The section's family note: days.csv day 23; scope unit 5 and the Shorter path's family-note sentence.
3. Unit 7 retrieval: days.csv day 27 retrieves = g2-meh-people-are-different; scope readiness rows (grade 3) and the leave-out bridge paragraph.
4. Unit 14 retrieval: days.csv day 57 retrieves + g2-sh-bodies-grow-respect and opener; scope readiness intro and grade 4 row.
5. Unit 12 refusal record: from day 52 to day 53 (goal, note, skills, codes); scope unit 12 and the hearing-day list.
6. Unit 18 conflict record: days 78 (half) and 79 (rest); day 77 cleared; scope unit 18 and the hearing-day list.
7. Unit 20 codes: days 84 and 85 = NHES.S4.5.4; NHES.S3.5.1; scope unit 20 names them.
SOFT fixes applied: the day 28 family home task line. Other SOFTs accepted. sequence.py check: 0 failures (one rule 2 note, the frame's own choice); frame.py check: health-grades-3-to-5 0 failures; gate: 0 new failing lines (0 failing findings against the baseline, not blocking). Result after fixes: PASS.

Final message to the lead: STATUS: PASS. 7 FIRM (all fixed), 4 SOFT. The FIRMs were all scope lag behind the frame: unit 7's removable section (leave-out and family notes, the day 23 send, the check never samples it); unit 7 wrongly retrieving g2-sh-bodies-grow-respect, which now opens unit 14 on day 57; unit 12 refusal hearing moved to day 53; unit 18 conflict hearing moved to days 78/79; unit 20 codes now S4.5.4 and S3.5.1. Files changed: docs/courses/health-grades-3-to-5/scope-and-sequence.md, data/plans/health-grades-3-to-5/days.csv. sequence.py 0 failures; frame.py 0 for this course; gate 0 new failing lines.

<!-- read-hashes {"ss:health-grades-3-to-5": {"docs/courses/health-grades-3-to-5/scope-and-sequence.md": "c4c26e3e297ecdbd", "data/plans/health-grades-3-to-5/days.csv": "77dcb80aa1a6b51c"}} -->
