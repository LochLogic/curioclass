STATUS: PASS
Line: unit health-grades-6-to-8 8

I read s08.md in full with its facts view. I checked it against the frame's unit 8 row, its seam and carried-model lines, the scope's unit 8, 9 and 10 sections and its shorter-period rule, days.csv rows 37 to 41 and 47, the three owned progression rows and their grade 5 and grade 7 handoffs, the health APPROACH and UNIT-PLAN fields, and the named NHES and HECAT entries. I also read the three earlier contributor reports. Every FIRM those reports found inside s08.md has been fixed and does not come back. Each report failed the unit only on two conflicts in the layers above, and both still stand. In both, the unit follows the governing layer: the frame's own day-kinds rule and the scope for kinds, and the frame's math seam for counts only. So neither is a fault in s08.md. They are listed below for the layer above. As found, the plan is sound: the goal steps are taught and rehearsed, the step card is withdrawn before days 40 and 41, the five-item check fits its minutes, and the safety controls are in place. Verdict: PASS. No FIRM is in s08.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s08.md:52 | SOFT | Valuing evidence | Item 5 asks about Val again, so a student can copy the room request from item 3. | Give item 5 a different access decision (for example, where Val's crew should hold a cast warm-up) and keep scoring the reason alone. |
| s08.md:68 | SOFT | Exit cue | Jules "wishes for a pause from the tablet," which nearly names the goal area. | Keep the tired eyes after long drawing sessions and drop the stated wish. |
| s08.md:42 | SOFT | Item cue | "Only the director can book that room" points straight to "with help" on item 3. | Move the booking fact into a crew role list (who sets scenery, who books rooms) so the student has to infer it. |
| s08.md:16 | SOFT | Day 39 coherence | The behavior-outcome paragraph adds a handwashing goal on day 39, but the day 39 sort (line 12) lists only three other goals. | Name the handwashing goal among the day 39 sort goals, or say it is the teacher's second worked example. |
| s08.md:109 | SOFT | Wording | "Not inspected for this contributor read" is read-process language inside a plan. | Reword it as a to-make item: "Check the full HECAT PHW and PA modules 6 to 8 at the expert read." |

Counts: 0 FIRM, 5 SOFT.

For the layer above:
1. docs/courses/health-grades-6-to-8/frame.md:341, the unit 8 row: change "Day 2 (Application)" to "Day 2 (Understanding)" and "Day 3 (Fluency)" to "Day 3 (Understanding)". This matches the frame's own day-kinds rule (first teaching of a row is always Understanding; GLOSSARY wins), scope-and-sequence.md:133 and days.csv.
2. data/progressions/health.csv:130, g6-pa-habits-supports-barriers cross_subject: change it to "math:6.SP.B.5 (summarize a behavior log; health reads counts only when math is later)". This is the frame's For the lead 5 pick and matches the frame seam at line 397. It needs the owner's decision. The facts view repeats the old wording because the generator reads the row (generator note, not a unit fault).

For the layers below: none.

Checked:
- Header: days 37 to 41, school days 124 to 137, weeks 25 to 28, three 45-minute lessons every two weeks, section 8.1 for all five days, kinds 3/1/1. All of these match days.csv and the scope.
- Day list: a script compared all five rows (school day, kind, goal, codes, note) with days.csv, and they match word for word.
- Retrieval: day 37 g5-pa-habit-practice, day 38 g5-phw-goal-reflect, day 39 g5-phw-goal-track, as days.csv says. No readiness check is placed before unit 8, which the "Retrieval only" line states correctly. The 40-minute split (7 and 3) matches scope line 345.
- Skill arc: the goal-plan steps (goal, steps, block and plan, check) are modeled on day 39 with pair rehearsal and a self-check, then withdrawn before days 40 and 41. The plan has knowing, valuing and doing objectives. Day 37's log teaches all five factors (time, access, friends, weather, cost) by counts only.
- Check: two reserved cases. Items 1 to 5 cover all three codes, with one facts-in-use item and one valuing item scored on the reason. Every item has look-fors and two sample answers, and errors A to D map to the register. Day 41 timing: 3+7+18+4+10+3 = 45 and 2+6+16+4+9+3 = 40. Thirty first slips at 30 s = 15 min fit inside the 18 (or 16) minutes. The other marking is 60 minutes after class.
- Exits on days 37 to 40 each use a new case with a key, and the goal map has one row per teaching day.
- HBOs PHW.HBO1, HBO2, HBO7 and PA.HBO1, HBO2, HBO5, and NHES S7.8.1, S6.8.1 and S6.8.2, all against the local entries.
- Safety: goals stay on the safe list, with no body measures or food limits. The self-check is private and kept by the student, and character alternatives are offered. Seated movement is an option. Students may switch cases or see the nurse or counselor, and the plan has disclosure steps. There is a bilingual home task, with a school adult as an option. The unit 9 note goes out on day 38 (leave-out extends unit 7) and the unit 10 note on day 41 (leave-out extends unit 1), with the age-18 route.
- Handoffs: unit 1 day 4, units 2 and 6, PE unit 7, SEL unit 6, grade 7 day 71 and days 81 to 84, grade 8 days 125 to 128, and the day 47 sampling all agree with days.csv and the frame.
- Source: the PAG 2nd edition (2018) access fact is named with its year. I did not use WebFetch, because the fact is well established and earlier reads confirmed it against the CDC's 2025 access guidance.
- unitplan.py check: PASS docs/courses/health-grades-6-to-8/s08.md, with no u08 lines.
- No DEFAULTS.md exists for the band, and the plan makes no false "missing" claim.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none.
unitplan.py check: 0 failures on s08.md. Result after fixes: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:health-grades-6-to-8:8": {"docs/courses/health-grades-6-to-8/s08.md": "c0d532503c89954f"}} -->
