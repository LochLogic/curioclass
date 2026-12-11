STATUS: FAIL
Line: unit computer-science-grade-10 1

Read docs/courses/computer-science-grade-10/s01.md in full with its plan_facts view, against the frame's unit 1 row, Seams and carried-model lines, the scope's unit 1 section, "Every day" and course-level check lines, days.csv days 1 to 11, the progression rows g10-analyze-code and g10-apis-docs (one hop to g8-evaluate-ai-code, g8-attribution, g9-modular, g9-structures-program, g11 handoffs), APPROACH.md, the lens and the CSTA statements for HS-PRO-RD-17 and HS-PRO-PD-13. The plan is sound: the day list matches days.csv word for word, every program shown traces correctly (Lantern Shelf prints 52; Scoreboard Calls gives 65; Stock Count returns 138 at line 3; readiness R1 and R4 keys right; day 5 sample cases right), all timed days add to 45, and every APPROACH field is present. One FIRM was found: respond day 11 opened with no retrieval trace, which the scope's "Every day" line requires from day 2 on. Fixed; PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/computer-science-grade-10/s01.md:123 | FIRM | contradicts layer above | Day 11 opened with "3 minutes to return work and group by the first gap", with no three-minute retrieval trace, which scope "Every day" requires on every lesson from day 2 (check sittings excepted by APPROACH, respond days not) | Now: "Day 11 returns marked work as students do a three-minute retrieval trace of a new list call, then groups them by the first gap; then two 7-minute repair rounds ..." (minutes unchanged, 45) |
| s01.md:53 | SOFT | timing | Day 10 gives 3 minutes to both device setup and directions; the first-turn student at B gets no off-screen read of the reference before the device turn, the second does | Name the order of turns and let the first-turn student read the B1 page during A's last minutes |
| s01.md:53 | SOFT | timing | A1 (a full explanation) plus A2 (a full trace) in 12 minutes is tight for written answers | Say the off-device minutes during the partner's B turn may also finish A |
| s01.md:83 | SOFT | item | B1 bundles several asks (find, add, run, credit, record) in one item | Split the record line into its own lettered part |
| s01.md:38 | SOFT | timing | Four readiness items in day 1's ten minutes, R1 with two cases and a verdict, is tight | Trim R1 to one case plus the verdict |
| s01.md:21 | SOFT | wording | Anchor withdrawn after day 4 yet day 8's practice debugs "an anchor bug" | Say day 8 uses an anchor bug as the shared debug example, not a worked model |
| s01.md:147 | SOFT | wording | Day 8 teacher sheet is said to cover errors A, B and C (student misreadings), while days.csv names the anchor's three commonest bugs | Name the three anchor bugs the sheet covers |

Counts: 1 FIRM, 6 SOFT.

For the layer above: frame.md unit 1 row, sensitivity cell: "The guessing game uses numbers only, no names." is stale (scope and days.csv day 1 say the unit is not a guessing game). Suggested change: "The timetable uses invented times only, no names." Not a fault in the unit plan.
For the layers below: none (unitplan.py check shows no section-file lines for unit 1). Generator note: plan_facts.py says the day 1 readiness note "budgets its own minutes (three minutes)", but days.csv gives it the last ten minutes; the view misreads the note.

Checked:
- Day list against days.csv (script compare: school day, kind, goal, codes, note all identical).
- Days, kinds, assessed days (10 end, 1 and 11 readiness), retrieval days 1, 2, 3, 7 and day 11's unit 2 readiness against frame, scope and days.csv.
- Seams: grade 8 readiness for all, grade 9 retrieval and readiness, worked examples on days 2 and 3; handoffs to days 13, 15, 30, 33, 46, 47 and grade 11.
- Every program and key traced by hand: hook times, R1 to R4, day 5 cases and exit, Lantern Shelf (15 lines, line 12 the call), B1, B2, day 9 samples.
- Minutes: day 2 readiness reteach 10, day 9 45, day 10 45, day 11 45; room rotation 3 devices x 5 slots = 15 pairs in 25 minutes.
- APPROACH fields 2, 5, 6, 8, 10; unplugged days 2 and 6 named; device safety lines on device days; paper path marked part met without a device.
- Codes grepped in csta-2026-statements.txt; Python doc links; practices CT6, CT7, CT9, ESR2, IC5 match frame.
- unitplan.py check before and after.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s01.md:123, field 7 Response: day 11 now opens with a three-minute retrieval trace of a new list call while work is returned; arithmetic unchanged (3 + 7 + 7 + 10 + 6 + 2 + 10 = 45).
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:computer-science-grade-10:1": {"docs/courses/computer-science-grade-10/s01.md": "cbe89788a0550e1f"}} -->
