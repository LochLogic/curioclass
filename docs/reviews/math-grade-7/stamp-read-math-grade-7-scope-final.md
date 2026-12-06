STATUS: PASS
Line: ss math-grade-7 (trusted final read)

This read covered all of docs/courses/math-grade-7/scope-and-sequence.md and the 14 scope columns of all 160 rows of data/plans/math-grade-7/days.csv. I judged them against frame.md, the course's frames.csv and course-list.csv rows, the 23 grade 7 rows of data/progressions/math.csv, the calendar and the grade 6 day file where the scope makes claims about them. The read found five FIRM faults:
- The frame's compass and scissors controls were missing from days.csv and the scope.
- Days 140 and 141 credited 7.RP.A.3 retrieval minutes, against the frame's "count only" rule for unit 8.
- Days 156 and 157 carried a stray "15 counted minutes" claim on assessment and response days.
- The focus section reported one count. The frame asks for the three evidence-guide views and the removal of assessment slots inside teaching days.
- Four prerequisite rows gave a wrong first placement or last use.
All five are fixed in the scope's home. Unit structure, day spans, check days, ownership, assessment order, weeks and worked numbers are otherwise sound. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv days 35, 126 to 130; scope.md unit 7 (line 107) | FIRM | safety | The frame's unit 7 compass controls (inspect and remove damaged compasses, demonstrate opening with the point on the surface, cover the point to carry, count back into a closed tray, waiting student takes the digital turn first) were in neither days.csv nor the scope. The safety column was empty on every compass day. | Filled `safety` on days 35 and 126 to 128 with the four controls, and on days 129 and 130 with the same plus the waiting-student rule. Added the controls to the unit 7 paragraph. |
| days.csv day 40; scope.md unit 3 (line 73) | FIRM | safety | Frame unit 3 and m7-circles say to supply precut sectors or supervise cutting, and to pass scissors closed. Day 40 lists scissors with no control. | Filled day 40 `safety`, and added one sentence to the unit 3 paragraph. |
| days.csv days 140, 141 | FIRM | frame contradiction | Frame unit 8: "count only the 15-minute multistep prediction on days 142 to 145 and 147 to 153 toward 7.RP.A.3". Days 140 and 141 each counted 5 minutes of 7.RP.A.3 percent retrieval. | Set both allocations to 0 of 50 and kept the retrieval as unmarked practice. Unit 8's numerator is now 175. |
| days.csv days 156, 157 | FIRM | scope/days contradiction | The assessment and response days said "The 15 counted minutes explicitly compute a predicted count...". The scope says assessment and response contribute no numerator, and these days hold no such block. | Removed that sentence from both notes. |
| scope.md line 140 (Focus) | FIRM | frame contradiction | The frame's focus rule has three parts. (a) It excludes "assessment slots within teaching days". The scope counted day 88's 25-minute S1 production as major and left day 153's 10-minute S153 production in the denominator. (b) It requires three evidence-guide views (units of 8, lessons of 160, minutes of 8,000), each with its numerator, denominator and percentage. The scope reported "one count". (c) It requires naming any numerator the allocations do not establish. | Restated the teaching-time measure as 4,167 minus S1's 25 over 6,390 minus 35: **4,142 of 6,355, 65.2 percent**. Named the saved products whose minutes are still unfixed. Added: units 8 of 8 (100 percent); lessons 139 of 160 (86.9 percent); minutes floor 4,167 of 8,000 (52.1 percent), with the major-cluster share of the 1,150 minutes on 23 major-code assessment and response days not yet established (the 5,200 benchmark needs 1,033 of them). |
| scope.md lines 31, 33, 34 | FIRM | scope/days contradiction | First placements were wrong. m6-expressions-variables is first retrieved on day 85 (scope said 92), m6-equivalent-expressions on day 52 (scope said 77), m6-gcf-lcm on day 55 (scope said 111). | Corrected the three rows to name days 85, 52 and 55 first. |
| scope.md line 44 | FIRM | wrong fact | m5-add-sub-unlike's last use said "Grade 5, used earlier this year". Nothing before day 68 uses it, and line 11 says grade 6 day 60 does not reset it. | Changed to "Grade 5". |
| days.csv days 3 and 6 | SOFT | precision | The frame names IM 7.1.2, 3, 5, 6, 8 and 10 for unit 1 major work. The CSV credits 7.1.7 (day 6), not 7.1.3 (day 3). The frame's "qualifies where explicit" rule allows it, and the total is unaffected in kind. | Accepted. |
| days.csv day 71 | SOFT | kind | The first appearance of 7.NS.A.1d is on a Fluency day (sequence.py note). | Accepted. |
| days.csv day 66 | SOFT | labeling | The scope places MP4 on day 66, but the note has no MP4 label. | Accepted. |

Counts: 7 FIRM, 3 SOFT.

For the layer above:
- frame.md source map: the merge budgets for IM 7.1.3 to 4 and 7.1.11 to 12 add to 45 minutes (5 + 30 + 5 + 5; 5 + 15 + 15 + 5 + 5), not 50. Days.csv uses 10-minute syntheses to reach 50. Not edited.

For the layers below:
- s08.md "Rigor and focus" gives 185 major minutes, which includes days 140 and 141. It should give 175, with day 140 and 141 retrieval counted as unmarked practice.
- s07.md does not exclude its saved-product minutes (days 128 to 131 and 136) from its teaching-time figures, as s04, s05, s06 and s08 do. Its unit plan should fix and exclude them.
- s03 and s07 should carry the scissors and compass controls into their day plans.

Checked:
- Units, names, order and spans match the frame and calendar: 12+21+11+22+23+27+18+19 = 153, plus 7 course-level days = 160. Course-level days are 45, 46, 119, 120 and 158 to 160.
- Unit weeks match the calendar: 1-3, 3-7, 7-9, 10-14, 14-19, 19-24, 25-28, 28-32. Check weeks 9, 10, 24 and 32 are right.
- Days run 1 to 160 with no gaps. Kinds: 64 Understanding, 48 Application, 16 Fluency, 17 Check, 15 Respond.
- Source map arithmetic: 125 retained lessons (12+15+9+16+17+23+16+17) and 20 cut make 145. Three merges give 122 base days, plus 38 original allocations, makes 160.
- All 23 owned rows are taught and assessed: end windows on days 11, 32, 43, 67, 90, 117, 137, 155 and 156. Partial ~7.NS.A.2d and ~7.EE.A.2 are not counted as complete. Every `assumes` row is retrieved or readiness-checked before first use. Readiness days (1, 68, 120) and rebuilds (2, 71, 122, 126, 132) are where the frame puts them.
- Each assessed code is taught before it is assessed (e.g. 7.SP.B.4 taught on day 154 before day 155; 7.RP.A.2d before day 45). Course check codes match the frame exactly.
- Major minutes recomputed from the notes: 180, 765, 120, 810, 882, 1,120, 115, 185 = 4,177 over 128 × 50 − 10 = 6,390 (before the fixes).
- Day budgets each total 50 minutes: days 3, 10, 69, 71, 88, 89, 122, 146, 154 and 155, plus day 153's 20-minute block.
- Shorter path: 45-minute plans total 45. Folds give day 42, day 110 and days 148 to 150.
- Worked numbers are correct: 12/40 → 180 of 600 and 225 of 750 (45 more); 2:1 boxes → 6 of 9; 100 + 20 = 20(5 + 1).
- Calendar claims are correct: ELA 57-58 and 109-110, science 67, social studies 63-64 and 116-117, science unit 2 on days 24 to 41.
- Grade 6 last-use days 16-17, 37-38, 57-58, 77-78, 93-94, 115-116, 139-140 and 155-156 are end assessments in the grade 6 days.csv.

Not checked: unit plans, section plans, days, items.

The read found 7 FIRM. Fixed in the scope and re-checked:
1. days.csv safety added on days 35, 40 and 126 to 130; scope units 3 and 7 now state the controls.
2. days.csv days 140 and 141 major allocation set to 0. Scope unit 8 numerator changed to 175.
3. days.csv days 156 and 157: stray counted-minutes sentence removed.
4. Scope Focus paragraph: assessment-slot exclusion applied (4,142 of 6,355, 65.2 percent). Three evidence-guide views added, and the unestablished numerator named.
5. to 7. Scope prerequisite rows corrected: m6-expressions-variables, m6-equivalent-expressions, m6-gcf-lcm and m5-add-sub-unlike.

SOFT fixes applied: the Focus opener now reads "The Curio Class teaching-time measure divides..." rather than "uses one count". Other SOFTs accepted. sequence.py check: 0 failures (4 notes, unchanged); frame.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

Final message to the lead: STATUS: PASS. 7 FIRM (all fixed), 3 SOFT. Changed: docs/courses/math-grade-7/scope-and-sequence.md and data/plans/math-grade-7/days.csv (11 rows: compass and scissors safety, days 140 and 141 major minutes set to 0, stray sentence removed on days 156 and 157). Focus now applies the frame's assessment-slot exclusion (4,142 of 6,355, 65.2 percent) and reports the three evidence-guide views. sequence.py check 0 failures; gate 0 new failing lines. Lower layers: s08 should say 175, not 185; s07 should exclude saved-product minutes; s03 and s07 should carry the safety controls.

<!-- read-hashes {"ss:math-grade-7": {"docs/courses/math-grade-7/scope-and-sequence.md": "d3220de605c65619", "data/plans/math-grade-7/days.csv": "d1cbab7f91681148"}} -->
