STATUS: PASS
Line: ss social-and-emotional-learning-grades-6-to-8 (trusted final read)

I read scope-and-sequence.md in full and all 192 days.csv rows (scope columns only). I judged them against frame.md in full, the course's frames.csv and course-list.csv rows, the 120 owned rows of data/progressions/sel.csv (grades 6, 7 and 8), the SEL lens, STANDARD, APPROACH, sel-edges.md and the AGENTS.md "Reads and stamps" bullets. The two files match the frame on most points: units, order, day spans, sizes, check and respond days, school days, weeks, minutes and sessions. Every owned row is taught on an Understanding day and assessed before or on its evidence point, and the codes match the rows. The read found four FIRM faults: one wrong quantity in the scope, one contradiction with a progression row and the frame, one contradiction between days.csv and the scope, and one false calendar fact. All four were fixed in the scope's home. Verdict after the fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:10 | FIRM | wrong quantity / contradicts frame | "four 11s, two 10s or 9s and two 8s" gives eight units a year and does not match the frame's Units table (grade 6: 10, 11, 8 + 2, 11, 11, 9 + 2, and so on). | Replaced with the frame's shape: four three-group units of 11 and two two-group units of 10, the third and sixth showing 8 or 9 days with the check and respond carrying 2, plus the per-year sizes for grades 6, 7 and 8. |
| days.csv day 54 (note); day 56 (goal, note); scope-and-sequence.md:75 | FIRM | contradicts progression row and frame | Day 54 says the audience is "a grade team or the principal, not the student council", and days 56 and line 75 keep only those two. But g6-sm-have-a-say and frame unit 6 name "a short talk to the student council" as one of the two ways to present, and the frame's safety line names the student council. | Day 54: ", for the student council, a grade team or the principal." Day 56 goal and note: "the student council, the grade team or the principal". Line 75: "for the student council, a grade team or the principal". |
| days.csv day 159 (skills) | FIRM | days.csv contradicts scope and itself | The grade 8 mid-year check lists g8-sm-plan-and-tidy (SM5) in skills, but its codes leave out SM5. Its own note and scope line 137 say SM5 is judged on day 158 and the page holds six items without it. | Removed g8-sm-plan-and-tidy from day 159's skills. Codes unchanged. |
| scope-and-sequence.md:188 | FIRM | false fact | "Weeks 16 and 17 hold no core check of grades 6 to 8" is false: CALENDAR puts grade 6 math's check in week 16 (math 6 day 80). The short path's own checks are still clear: grade 6 and 7 in week 17, grade 8 in week 16. | "These weeks hold no core check of their grade (CALENDAR: grade 6 math's week 16 check is clear of grade 6's week 17)". |
| scope-and-sequence.md:72 | SOFT | precision | "after health units 7 and 8 (weeks 22 to 28)": the frame says health unit 8 runs alongside, nearly done (day 54's note has this right). | Accepted (could read "after health unit 7, with unit 8 alongside"). |
| scope-and-sequence.md:145 | SOFT | wording | Run-on sentence: "using fresh cases on day 179 and rehearses it aloud with a partner playing the friend". | Accepted. |
| days.csv day 178 (goal) | SOFT | precision | In a Fluency rehearsal, "Partners switch roles" for the costly ask, while row g8-rel-ask-offer-help has the teacher play the adult. Day 179 keeps the teacher, so the assessed path is intact. | Accepted. |

Counts: 4 FIRM, 3 SOFT.

For the layer above: none. A minor point the frame's owner may want to know: frame unit 6's Candidate cell asks for the proposal "scoped to what a class can do in two Application sessions", and the scope settled it to three (days 56, 59 and 62). That is a settled candidate, not a fault.
For the layers below: the gate's 2 baseline lines are "centre" in the proper name "Deaf-Hearing Communication Centre" in frame.md and scope-and-sequence.md. It is a proper name, so it is left as is (pre-existing, not new).

Checked:
- Days 1 to 192 have no gaps. Stretch and unit values match the 18 units and their groups. Kinds are valid. Each two-group unit runs 2 × (U, F, F, A) and each three-group unit 3 × (U, F, A), then Check and Respond, or the course-level check for units 3, 6, 9, 12, 15 and 18.
- Unit sizes and spans match the frame for every unit (10/11/8/11/11/9; 11/10/8/11/11/9; 10/11/9/11/10/9). Each unit's skill set equals the frame's Skills cell. Totals: 192 sessions, 30 minutes, 2 a week, 96 weeks (frames.csv).
- school_day equals 160·i + ceil(2.5·s) on all 192 rows. Every Check, mid-year and year-end day, and the weeks named in the scope and frame, match (75/78 weeks 15/16; grade 8 78/80 week 16; 158/160 week 32; day 110 = school day 115, week 23; the career table's school days 3 to 25, 28 to 53, 55 to 75 and 135 to 155).
- Codes: each day's codes equal its skills' row standards, except day 159, which is now fixed. Grades 6 and 7 use `~` on every row and grade 8 on none. Every CASEL code exists in casel-5.txt. AASL.V.D.1, V.D.2 and III.D.2 appear only on the grade 8 owner rows' days.
- All 120 owned rows are placed. Every Fluency, Application, Check and Respond skill comes after its Understanding day. Every non-grade-5 retrieval was taught earlier.
- Course-level check samples match the frame: RS8+SA5, RS6+RD7, SA1+RS6, SA4+RS5, RD4+SA4, SO6+RS5. Item counts are 5 or 6. Each unit's evidence points in the scope match the days' notes and the frame's owner splits (units 13 to 18).
- Carriers: the carry-out cue and disclosure line sit on each unit's first day, and the family activity on each Respond day. The leave-out bridges match the frame's list.
- Facts: the Nineteenth Amendment was ratified August 18, 1920. The ADA was signed July 26, 1990. Section 504 dates to 1973. The Indian Citizenship Act was 1924. SEL 3 to 5 day 170 matches the step-up claim. ELA 6 first teaches discussion norms on day 5. Health 6 to 8's mid-year checks fall in week 17, and grade 6 social studies' check is on days 71 and 72, clear of SEL's day 75.
- Safety controls match the frame and rows: no student plays the pusher or the target; private pages for SA7 and SA9; no clinical words; health owns substances, sleep and mental health; no real app or person is named; no simulation of hearing loss; projects stay inside the school day with an adult present.
- sequence.py check: 0 failures. frame.py check: 0 failures for this course.

Not checked: unit plans, section plans, days, items.

The read found 4 FIRM. Fixed in the scope and re-checked:
1. scope-and-sequence.md line 10: the year shape restated from the frame's Units table.
2. days.csv days 54 (note) and 56 (goal and note), and scope-and-sequence.md line 75: the student council restored as a presentation audience, per g6-sm-have-a-say and frame unit 6.
3. days.csv day 159: g8-sm-plan-and-tidy removed from skills, so it agrees with its codes, its note and scope line 137.
4. scope-and-sequence.md line 188: the false "weeks 16 and 17 hold no core check" claim corrected.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

Final message to the lead: STATUS: PASS. 4 FIRM (all fixed), 3 SOFT (accepted). Files changed: docs/courses/social-and-emotional-learning-grades-6-to-8/scope-and-sequence.md (lines 10, 75 and 188) and data/plans/social-and-emotional-learning-grades-6-to-8/days.csv (days 54, 56 and 159; line-level edits, quoting kept, no other rows touched). No baseline was stored, despite what the brief said, so the gate stored one from the committed state and I compared against that: 0 new failing lines. The 2 standing lines are "centre" in the proper name Deaf-Hearing Communication Centre. sequence.py and frame.py: 0 failures.

<!-- read-hashes {"ss:social-and-emotional-learning-grades-6-to-8": {"docs/courses/social-and-emotional-learning-grades-6-to-8/scope-and-sequence.md": "fa7c31f25f2037af", "data/plans/social-and-emotional-learning-grades-6-to-8/days.csv": "5664029df7f9116d"}} -->
