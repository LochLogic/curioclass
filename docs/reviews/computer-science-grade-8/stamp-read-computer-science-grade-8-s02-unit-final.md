STATUS: FAIL
Line: unit computer-science-grade-8 2

Read docs/courses/computer-science-grade-8/s02.md in full with its facts (plan_facts.py). I judged it against the frame's unit 2 row and seams, the scope's unit 2 section and mid-year check, days.csv days 12 to 28, the g8-text-project, g8-attribution and g8-refine-for-users rows and their g7 and g9/g10 neighbors, APPROACH.md, UNIT-PLAN.md and STANDARD.md. As found, the read had one FIRM fault: six error-register letters gave a progression row as their source, but those rows do not describe the errors. The errors are from memory and were not marked so (rule 16). This is now fixed. Everything else agrees with the layers above. The day list matches days.csv cell for cell. The kinds are 4 understanding, 8 application and 1 check. The device days (14, 16, 17, 19, 20 and 22 to 25), the unplugged days (15, 18 and 21) and the paper day 13 match. So do readiness on day 12, retrieval on days 13, 14, 15, 17, 18, 20, 21 and 22, the day 25 rubric and day 26 standing for the end-of-unit assessment. All the keys I traced hold: count_rings prints 3 then 2, `[1]` gives elm, double(4) + 1 = 9, pick_word gives "moss", and the day 13 exit state is `["a","s"]`, 3. All the minute sums add up.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:151,153,154,155,157,158 | FIRM | source claim | Error sources A, C, D, E, G and H cite progression rows (g7-lists, g7-test-refine, g8-attribution, g8-refine-for-users), but those rows' notes do not describe these misconceptions. The errors are from memory and were not marked so (UNIT-PLAN rule 16). | Each cell now reads "From memory (met in row ...)". FIXED. |
| s02.md:3 | SOFT | leftover | The writer's skeleton comment ("Replace every marker line ...") is still in the plan. | Delete line 3. |
| s02.md:60 | SOFT | layer above | The day 20 opener asks for "the confidentiality loss when an intruder reads private text". The days.csv note asks "which side of the triangle does a guessed password hurt?" The row is the same, but the prompt differs. | Use the days.csv prompt for day 20. |
| s02.md:95-96 | SOFT | item wording | In the day 26 trace program, the variable `low` holds the count of sizes at or above 6, which is the large ones. A misleading name adds reading load to an unseen trace. | Rename `low` to `big` in both lines. |
| s02.md:170 | SOFT | link | `TOOL-ASKS.md` does not exist in the course folder, so the link is broken. | Create the course TOOL-ASKS.md (lead), or mark the link pending. |
| s02.md:164 | SOFT | time | Day 27's first five minutes return day 26 comments. The days.csv day 27 note says the minutes go to the sitting. It fits (the sitting is about 20 minutes), but the plan uses another day's opener. | Say "in day 27's settling minutes, before the sitting". |
| s02.md:24 | SOFT | field 3 | The builds-on handoffs are "strong when demonstrated and weak where the slip shows a gap" rather than marked strong or weak per row. | Mark each grade 7 row strong for students who took grade 7 and weak for those entering the elective, as s01 does. |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none
For the layers below: The course TOOL-ASKS.md is missing, and the code-editor asks have no home yet. The day 22 tester rotation (pair n tests project n+1) needs the section plan's device moves for 15 pairs.

Checked:
- Day list copied word for word from days.csv (script comparison, all cells).
- Header kinds; owned codes PD-14 and TR-20; the `~PS-01` and `~RD-17` threads; C1 list days 13, 14, 16, 17 and 20.
- Readiness on day 12 and its six rows; the day 13 reteach placed where the frame puts it; retrieval days and rows against days.csv `retrieves`.
- Practices CT7, CT8, CT9, IC3, IC4, IC5, ESR2 and HCD11, each with its day; the anchor shown on day 13, withdrawn after day 14, first built alone on day 16, back on day 22.
- Every exit and check item traced by hand; the rubric samples; each teacher-judged item with look-fors and meets and miss samples.
- Minutes: device day 3 + 3 + 33 + 2 + 4; day 22 7 + 8 + 8 + 10 = 33; day 25 = 45; day 26 10 + 8 + 7 = 25, matching days.csv; marking 60 and 45; day 28 = 45.
- Safety, privacy and sensitivity lines; technical staff line; cost $5 matches the frame.
- unitplan.py check: PASS for s02.md, before and after the fix.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s02.md field 6 error register, rows A, C, D, E, G and H: the Source cell changed from a bare row id to "From memory (met in row <id>)".
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:computer-science-grade-8:2": {"docs/courses/computer-science-grade-8/s02.md": "e9dbce3580de60e5"}} -->
