STATUS: PASS
Line: ss computer-science-grade-3 (trusted final read)

I read the whole of docs/courses/computer-science-grade-3/scope-and-sequence.md and every row of the scope columns of data/plans/computer-science-grade-3/days.csv. I judged them against the frame, the course's frames.csv and course-list.csv rows, the 15 grade 3 rows of data/progressions/computer-science.csv, the edges file, the lens and the E3 standards files. The unit count, order, names, day spans, check and respond days, totals and standards placement all match the frame and the progression. The read found 5 FIRM faults. Three are places where the scope and days.csv contradict each other. Two are frame or progression controls that days.csv did not carry (the one-screen solo-turn rule and the day 2 device safety line; the dated family case on day 4). I fixed all five in the scope's home, so the read passes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:96-97; days.csv day 20 | FIRM | contradicts frame | With one screen, the scope and the day 20 note send children not reached in days 20 and 21 to the no-device path ("part met without a device"). The frame (Units, unit 3) instead runs the remaining solo turns one child at a time during unit 4's paper work on days 22 to 25. | Scope and day 20 note now say: one child at a time through days 20 and 21, and the remaining turns during the paper work of unit 4's days 22 to 25. The day 22 note now carries the one-screen line. |
| scope-and-sequence.md:46-47 (and :15) | FIRM | scope vs days.csv | The scope says days 20 and 31 open with a retrieval (a choice card; two algorithms), but days.csv opens both check days with settling and no retrieval. The scope also says "every session from day 2 on" opens with retrieval, which is false for check days. The list also left out day 2, the benefit-risk-chart on days 10 and 30, and the two-algorithms retrieval on day 24. | Rewrote the sentence to match the `retrieves` column. Added "The end-of-unit sittings (days 5, 20 and 31) open with settling, not retrieval." Changed line 15 to "Every teaching session". |
| scope-and-sequence.md:31 | FIRM | scope vs days.csv | The table lists a g2-io-parts retrieval on days 1 and 2. Day 2's `retrieves` is g3-software, since the row was already used on day 1. | Cell now reads "1 (day 2 retrieves day 1's system-diagram)". |
| days.csv day 2 | FIRM | safety control not carried | The frame counts day 2 (one screen) as a device session and copies the two-hands and cords line into each device day. The day 2 note carried only the act-out line. | Added "The class screen's cords stay behind the table and the device is carried with two hands." |
| days.csv day 4 | FIRM | frame/progression element missing | g3-benefits-risks and the frame (unit 1 session 4) need a dated family case: when video calls newly let families far apart see each other, with one dated source. The day 4 note named only the two map views. | Added: "and the family case is dated with one source on when video calls newly let families far apart see each other". |
| days.csv day 19 | SOFT | wording | "Start with the combined program on both period lengths" is unclear. | Accepted. |
| days.csv day 2 | SOFT | completeness | The progression notes offer a seated chain for the act-out, and the day 2 note does not mention it. | Accepted (unit plan can carry). |
| scope-and-sequence.md:22 | SOFT | precision | The day-kind list mixes the designs/weighs reason with first teachings. | Accepted. |

Counts: 5 FIRM, 3 SOFT.

For the layer above: none
For the layers below: unit 3's plan (s03) and unit 4's plan should write the one-screen solo-turn schedule across days 22 to 25. The unit 1 plan should carry the dated family-case source for day 4 and the seated-chain option for day 2.

Checked:
- Units 1 to 5 span days 1-6, 7-10, 13-21, 22-25 and 28-32. They teach on 4, 4, 7, 4 and 3 days, 22 in all. Checks fall on days 11 and 26, respond days on 12 and 27, for 32 days in total. This matches frames.csv (5 units, 32 days, 40 minutes, 1 session a week, 32 weeks).
- school_day = 5n for every day, so day n falls in week n. Days 20 and 31 sit in core check weeks, as end-of-unit assessments only.
- All 15 grade 3 rows are placed and assessed after they are taught. All 14 assumed grade 2 rows appear in `retrieves` on the first day of use (edges file agrees). The in-grade order make-improve, read-code, variable-trace, debug-combo holds.
- All 19 E3 codes exist in the ids file and none is a Specialty id. No `~` partial codes are used. E3-PRO-PD-04 on the no-device path is recorded as "part met without a device", as the frame says.
- Course-level check samples and the rule 3 list of unsampled codes match the frame. The year-end sitting splits about 18 + 7 = 25 minutes.
- Shorter path: 30 - 3 - 4 = 23 teaching minutes. The two folds save 2 x 40 = 80 minutes and keep trace before modify before make, and the checks stay in weeks 11 and 26.
- Device count: 11 pair-device days (1, 13 to 21, 23) plus day 2 on one screen makes 12, as the frame says.
- Solo-turn arithmetic: 30 children x 5 minutes = 150 minutes. With few devices (5 stations) that is 30 minutes, which fits in day 20 plus half of day 21. On one screen it does not fit in days 20 and 21, hence the frame's days 22 to 25.
- Base lesson placements match the frame's source map. Science, math and ELA lean weeks match the frame's Cross-subject tables.
- Safety and sensitivity: the act-out is at a walk, health's steps are copied word for word on day 3, nothing is asked about home or family jobs, surveys are anonymous with an opt-out box, the sorter uses insects and spiders only, the voice helper's accessibility claim is kept only with a dated source, and no products are named.
- The grade 5 cross-reference on day 25 (pairs build and split their own sets on days 22 and 23) is true.
- sequence.py check: 0 failures. frame.py check: 0 failures for this course (1 Pending marker for the base text).

Not checked: unit plans, section plans, days, items.

The read found 5 FIRM. Fixed in the scope and re-checked:
1. One-screen solo turns: scope-and-sequence.md unit 3 bullet, days.csv day 20 note, and a new line in the day 22 note now follow the frame (remaining turns run during days 22 to 25).
2. Retrieval summary: scope-and-sequence.md lines 15 and 46-48 now match `retrieves` and the check-day openers.
3. g2-io-parts row in the scope's retrieval table: day 1 only, with day 2's retrieval of g3-software noted.
4. Day 2 note: the device safety line was added.
5. Day 4 note: the dated family-case source was added.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 failing lines for the course before and after the edits. The gate also printed "no baseline for computer-science-grade-3" because of uncommitted files, so it could not split new lines from old. Result after fixes: PASS.

Final message to the lead: STATUS: PASS. 5 FIRM (all fixed), 3 SOFT (accepted). Files changed: docs/courses/computer-science-grade-3/scope-and-sequence.md and data/plans/computer-science-grade-3/days.csv (notes on days 2, 4, 20 and 22 only). sequence.py check: 0 failures. Gate: 0 failing lines for the course, but it reported no stored baseline (uncommitted frame.md, so it cannot split new from old). Please commit and re-baseline.

<!-- read-hashes {"ss:computer-science-grade-3": {"docs/courses/computer-science-grade-3/scope-and-sequence.md": "f1ed180a8f3e0deb", "data/plans/computer-science-grade-3/days.csv": "7ecb39cc77078a28"}} -->
