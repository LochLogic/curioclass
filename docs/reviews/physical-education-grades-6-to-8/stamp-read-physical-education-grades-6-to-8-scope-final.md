STATUS: PASS
Line: ss physical-education-grades-6-to-8 (trusted final read)

Read cold: docs/courses/physical-education-grades-6-to-8/scope-and-sequence.md in full and all 288 rows of data/plans/physical-education-grades-6-to-8/days.csv (scope columns only). Judged them against the frame (frame.md in full, its frames.csv and course-list.csv rows, including pins 50:77 96:160 146:237 192:320 242:394), the 58 grade 6 to 8 rows of data/progressions/physical-education.csv, the PE lens, STANDARD.md, APPROACH.md, the edges file and the AGENTS.md read rules. No DEFAULTS.md exists. The scope agrees with the frame on units, day counts, spans, checks, retrieval and the 64-session path. The read found 3 FIRM faults. Two came from today's frame fixes that days.csv had not picked up: unit 1 never named the buddy rule or what to do near water, and day 258 still allowed climbing above a low traverse when staff were present. The third was a wrong school-day and week span for unit 15 in the scope. All three are fixed in the scope's own two files, and the read passes after the fixes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 1 (unit 1, days 1 to 13); scope-and-sequence.md unit 1 | FIRM | safety control / frame not carried | The frame's unit 1 (S3.8.7) and row g6-rules-safe now include the buddy rule and what to do near water, but no unit 1 day names them. The frame also says health's outcome 6 (staying safe while active) is taught in units 1 and 20, and unit 1 never named it. | Day 1 goal adds: "safe behavior named for activity: water in warm weather, the buddy rule, and what to do near water (stay with a buddy and an adult, call for help, never go in after someone)". Day 1 note adds: "Health's physical activity outcome 6 (staying safe while active) begins here and returns in unit 20." The scope's unit 1 paragraph now says day 1 names the buddy rule and what to do near water, and that health's outcome 6 begins there. |
| days.csv day 258 note (unit 20) | FIRM | safety control contradicts frame | The note said "No climbing above a low traverse height without the school's trained staff and equipment", which implies higher climbing is fine with staff. The frame and rows g8-outdoor-form and g8-outdoor-safety now say climbing is only a low traverse, with no climbing above traverse height. | Note now reads: "Climbing is only a low traverse, on the school's own wall or bar with its trained staff and equipment; no climbing above low traverse height. A school with none uses paddling strokes on dry land." The goal now says "Paddling strokes on dry land ..., or a low traverse". |
| days.csv days 256 to 267, safe-space note | FIRM (same fault) | safety control | The shared note said "climbing only on the school's own wall or bar" with no height limit, and "strokes on land" where the frame says dry land only. | Changed to "broom-handle paddles for strokes on dry land; climbing only as a low traverse on the school's own wall or bar with its trained staff". The scope's unit 20 day 66 line now says "paddling strokes on dry land or a low traverse on the school's own wall or bar with its trained staff, never higher". |
| scope-and-sequence.md unit 15 heading line | FIRM | wrong school-day and week claim | The scope said "school days 2 to 16, weeks 1 to 4". In days.csv, day 202 is grade 8 school day 15 (week 3), and unit 16 starts on school day 17. | Now reads "school days 2 to 15, weeks 1 to 3". |
| days.csv days 23, 35, 64, 78, 92, 119, 160 | SOFT | code notation | Each of these same-year end-of-unit check days writes the reviewed S3 conduct code without `~`, while the day that records the conduct uses `~`. The codes are owned in that year, so nothing is wrongly claimed. Only the wording of the `~` rule in "How the band runs" is loose. | Accepted. |
| days.csv school_day spread (weeks 5, 9, 13 and others in each year) | SOFT | calendar approximation | The frame.school_day spread puts 4 sessions in some weeks and 2 in others against 3 a week. The scope says the mapping is approximate ("about 5d/3"). | Accepted. |
| scope-and-sequence.md "The 45 minutes" | SOFT | minutes | With every part at the top of its range the total is 48 minutes. The ranges trade against each other, and typical days fit in 45. | Accepted. |
| days.csv day 231 | SOFT | day pattern | Unit 18's hook day also holds a retrieval task, though the frame keeps unit first days clean. | Accepted. |

Counts: 3 FIRM, 4 SOFT.

For the layer above:
- frame.md unit 15 says its 10 days run in "weeks 1 to 4". days.csv puts them in weeks 1 to 3 (school days 2 to 15). This is an approximation and does no harm.
- The lint's UK spelling line "centre" in frame.md is the proper name "Injury Prevention Centre". It is part of the stored baseline.

For the layers below:
- When unit plans are written, s01 must carry day 1's buddy rule and near-water steps, and s20 must keep climbing to a low traverse only and paddling strokes to dry land only.
- `sequence.py` gives a note (not a failure) for unit 19: "g6-catch-form (last used grade 6)". The checker counts last use by progression rows. The scope keeps the row in use on days 102 and 138 (on the 64-session path, days 105 and 141), as the frame asks. This needs no action.

Checked:
- Days run 1 to 288 with no gaps. Kinds: 70 Understanding, 71 Fluency, 68 Application, 51 Check, 28 Respond. The check count is 17 two-day units x 2 + 5 one-day units + 12 course-level days = 51.
- Unit day counts match the frame: 13, 11, 12, 12, 14, 14, 14; 12, 12, 12, 12, 14, 13, 15; 12 (10 + held check + respond), 15, 13, 8, 12, 12, 7, 11. That is 90 unit days a year and 270 in all, plus 18 check and respond days, for 288.
- Pins hold: school days 76/77/79 in grades 6 and 7 and 73/74/76 in grade 8, and 157/159/160 at every year end. school_day rises on every row. Every scope span (school days and weeks) was checked against days.csv; only unit 15 was wrong.
- All 61 owned span-8 codes are taught and then assessed in their owner's year. No code is assessed before it is taught. No owned code appears in the wrong year, and every `~` is a begun-toward or review use. All 58 rows are placed, and every code exists in shape-pe-2024.txt.
- Every row's `assumes` is retrieved or readiness-checked before or on its first skill day. Readiness checks fall on days 1, 174, 267 and 274. The rule 2 retrievals fall on days 25, 81, 135 and 151.
- The frame's per-unit Ends match days.csv: baseline cue, check tasks, closure watches, conduct (with S3 review codes), knowledge tasks, and the unit 15 held check on day 239 with collect once on days 241 and 242. The six course-level checks match the frame's table. The lists of owned codes that no course-level check samples are right for each grade.
- 64-session path: 32 days dropped in each year, matching the per-unit tables. No check, respond, baseline, closure or conduct day is dropped. The only Understanding days dropped are 83, 113 and 178. Each unit keeps its last Fluency and last Application day, and every named fold is present. The short-year folds (18 days) are each named.
- Safety: one throwing direction and no human targets; power jumps on a dry floor; neck pulse taken gently on one side only; no maximum lifts; sticks below the knee; water work on dry land only with real life jackets (fit snug, not riding up past the chin); reach and throw steps match the Palm Beach County "Reach, Throw, Don't Go" source; outdoor checks include ratio, buddy, whistle and meeting point; no weighing, BMI, calorie or diet talk; fitness results private.
- Cultural facts: kolo is on UNESCO's list since 2017, the capoeira circle since 2014 and Naadam since 2010. Cumbia is described as a dance of Colombia's Caribbean coast and is still flagged as a candidate.
- Team talk wording matches health 3 to 5 day 77.

Not checked: unit plans, section plans, days, items.

The read found 3 FIRM. Fixed in the scope and re-checked:
1. days.csv day 1 goal and note, and scope-and-sequence.md unit 1 paragraph: the buddy rule, what to do near water, and health's outcome 6 added.
2. days.csv day 258 goal and note, the safe-space note on days 256 to 267, and scope-and-sequence.md unit 20 paragraph: climbing limited to a low traverse with nothing higher, and paddling strokes on dry land.
3. scope-and-sequence.md unit 15: school days 2 to 15, weeks 1 to 3.

All days.csv edits were made with Python's csv module. Column order, minimal quoting and LF line endings are kept, and only rows 1 and 256 to 267 changed.

SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures (one existing rule 2 note, explained above); frame.py check: 0 failures for this course; gate: 0 new failing lines. Result after fixes: PASS.

Final message to the lead: STATUS: PASS. 3 FIRM (all fixed), 4 SOFT (accepted). Two FIRMs were today's frame fixes missing from days.csv: unit 1 had no buddy rule or near-water steps, and unit 20 climbing was not limited to a low traverse (with paddling on dry land only). The third was unit 15's school-day and week span in the scope. Files changed: docs/courses/physical-education-grades-6-to-8/scope-and-sequence.md and data/plans/physical-education-grades-6-to-8/days.csv (rows 1 and 256 to 267). sequence.py: 0 failures; frame.py: 0 failures; gate: 0 new failing lines.

<!-- read-hashes {"ss:physical-education-grades-6-to-8": {"docs/courses/physical-education-grades-6-to-8/scope-and-sequence.md": "7952e2939e926121", "data/plans/physical-education-grades-6-to-8/days.csv": "6e28523b060907ef"}} -->
