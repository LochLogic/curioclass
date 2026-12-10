STATUS: FAIL
Line: unit social-and-emotional-learning-grades-3-to-5 1

Read docs/courses/social-and-emotional-learning-grades-3-to-5/s01.md in full with its plan_facts output, against the frame (unit 1 row, seams, models carried, safety, disclosure, cross-subject, short path), the scope (unit 1 section, How every unit runs, course-level checks, shorter path), days.csv days 1 to 11 (and the later days the plan names: 13 to 20, 23, 24, 79, 95, 98, 120), the six g3 progression rows and their g2/g4 neighbors, and the SEL STANDARD, lens, APPROACH and UNIT-PLAN. As found the plan was sound in content and safety but had four FIRMs: a crisis link carrying a tracking parameter, four end-of-unit items owned by the wrong section, a scored plan card with no minutes for its revision, and a short-path watched rehearsal that could not fit its minutes. All four are fixed in the unit plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:44 | FIRM | house rule (links) | The 988 crisis link carried a tracking parameter: `tel:988?oai_link_source=model_response_hotline`. | Changed to `[988](tel:988)`. |
| s01.md:80-83 | FIRM | item owned by the wrong section | Every item was owned by 1.1. But SM1 and SM2 (rehearsal, plan card) are taught in 1.2 (days 4 to 6), and RD5 and RD6 (item 4, choice slip) in 1.3 (days 7 to 9). Unit 2's own sample row already names SM1 as "unit 1 section 1.2". | Set the owner to 1.3 for RD5 (item 4) and RD6, and to 1.2 for SM1 and SM2. |
| s01.md:85, 87 | FIRM | time / scored part | The revised plan card is scored on day 10, but no session gave minutes to revise it: "revise it before day 10", while day 10's 5 minutes were for the choice slip only. UNIT-PLAN field 5 and the frame need a revision before scoring. | Line 85 now reads: "Give a brief written note on the plan on day 6 and a written note on the choice slip on day 9. Revise both at the start of day 10." Line 87 now gives "5 to revise the plan card and the choice slip". Day 10: 2 + 5 + 16 + 5 + 2 = 30. |
| s01.md:89 | FIRM | time (short path) | Session four gave "17 to rotate through the brief pair rehearsals", for all 15 pairs at the plan's own 2 minutes a pair: 15 x 2 = 30 > 17. Session five watched no pairs. | Session four now watches eight pairs at 2 minutes each (16 of its 17 minutes): 3 + 8 + 17 + 2 = 30. Session five watches the other seven pairs beside the page (14 of its 15 minutes): 2 + 4 + 15 + 7 + 2 = 30. 8 + 7 = 15 pairs. This matches the scope's "Every Check keeps its page and its watched rehearsal". |
| s01.md:50 | SOFT | completeness | "Comes back" lists unit 2's retrievals as days 13 to 15 and 18. Days 17 (good-for-us) and 19 (stop-think-choose) also retrieve unit 1 rows. | "days 13 to 15 and 17 to 19". |
| s01.md:55 | SOFT | wording | "use the last three minutes for the listed return" can be read as the session's last three minutes. days.csv puts the return inside the five-minute opening. | "use the opening's last three minutes for the listed return". |
| s01.md:80 | SOFT | item design | Item 4 makes three asks: which step, how it would help here, and a home use. | Split it, or keep it with a look-for per part. |
| s01.md:81 | SOFT | item design | The rehearsal card says "Sol is frustrated", so the "name it" step can be copied from the card. | Show a body clue on the card, without the feeling word. |
| s01.md:81, 87 | SOFT | security of the unseen card | One card (*The Bent Corner*) serves pairs on day 9 and on day 10, so it can leak overnight. | Write a second card of equal demand for day 10. |
| s01.md:83 | SOFT | new case | The day 9 choice slip is "the recess choice" (finish a game indoors, or play with a classmate who is alone). Frame, progression and days.csv also place this case in the day 7 teaching, so the slip may not be new. The meets sample is also first person ("I'd go outside"). | Have day 7 model a different recess choice (see layers below). Write the sample in the third person. |
| s01.md:87 | SOFT | consistency | Day 10's "2 minutes to settle" does not name the calm-down routine that days.csv gives as the opening. | "2 for the calm-down routine". |
| s01.md:150 | SOFT | source | The "US crisis line listing" has no named page or link. | Name the 988 line's own page or mark it "source to check". |

Counts: 4 FIRM, 8 SOFT.

For the layer above: optional wording only. The frame (The course in brief, Evidence) says "On the short path ... the rehearsal is marked in the Application session". At 2 minutes a pair, 15 pairs need 30 minutes, which is a whole session that must also draft products. Suggested: "the rehearsal is marked in the Application session and, for pairs not yet seen, beside the page in the shared Check and Respond session" (the scope's short path already says every Check keeps its watched rehearsal). This does not block the unit.
For the layers below: section 1.3 day 7 should model a recess choice other than the day 9 slip's case. Unit 1 sections should write a second unseen rehearsal card for day 10. No uNN section files exist yet.

Checked:
- Header, sections, days by kind (3 U, 3 F, 3 A, 1 C, 1 R) and weeks against the frame, scope and days.csv.
- Day list against days.csv for days 1 to 11 (school day, kind, goal, codes, note), word for word: match.
- Field 4 retrieval rows against days.csv `retrieves` for days 1 to 9: match. No readiness check. The no-SEL-K-to-2 bridge on day 1 matches the frame.
- Codes and parts against casel-5.txt. Skills against the six g3 rows (cases, cards, value step, plan card, recess choice). Handoffs to the g4 days (79, 95, 98, 120) and unit 3 days 23 and 24.
- Skill arc: cards modeled on days 1, 4 and 7, held by pairs on 2, 5 and 8, withdrawn on 3, 6 and 9.
- Items: one per code on invented cases, look-fors and two samples each, error letters. Products get feedback and revision before scoring. Nothing is scored on its first day.
- Timing re-added after the fixes: day 9 = 30, day 10 = 30, day 11 = 30, short path session four = 30 and session five = 30. 15 pairs at 2 minutes = 30 minutes across both windows.
- Safety and sensitivity: character feelings only, "test it" on characters, a card plays the ball grab, body tools beside desks or seated with no spiritual framing, no clinical words, the disclosure route and the home route. Hotline number 1-800-422-4453 is correct.
- APPROACH fields: carry-out cue, family activity (English and Spanish), leave-out line, self-check (day 11), fidelity checklist, sources, no claim of effect, logic model pointer.
- Links clean. No em dashes. US spelling.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. s01.md:44, the 988 link's tracking parameter removed (`tel:988`).
2. s01.md:80 to 83, owners: RD5 and RD6 set to 1.3, SM1 and SM2 set to 1.2.
3. s01.md:85 and 87, the plan card is revised with the choice slip in day 10's 5-minute revision (day 10 still sums to 30).
4. s01.md:89, short path: eight pairs watched in session four and seven beside the page in session five (each session still sums to 30).
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-3-to-5:1": {"docs/courses/social-and-emotional-learning-grades-3-to-5/s01.md": "c1024fcd881569f4"}} -->
