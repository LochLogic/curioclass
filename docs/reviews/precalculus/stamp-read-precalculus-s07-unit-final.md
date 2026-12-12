STATUS: PASS
Line: unit precalculus 7

Read docs/courses/precalculus/s07.md in full with its facts from data (plan_facts.py), against the frame (unit 7 row, Seams, Models carried, Readiness after a gap, Devices, Modeling, Sensitivity), the scope (unit 7 section, minutes account, course-level checks, Calculus handoff), days.csv days 101 to 114, the progression rows pc-matrix-operations, pc-matrix-transformations, pc-matrix-systems and one hop to geo-rigid-motion-definitions, geo-dilations and alg1-linear-systems, plus RUBRIC-MATH-HS, the math lens, APPROACH-MATH, UNIT-PLAN and DEFAULTS. Verdict as found: the plan agrees with every layer above, every worked number and key is correct, every part fits its minutes, and no FIRM fault was found. Tooling note for the lead (not this plan's fault): plan_facts.py renders the field 10 base-text line as "Illustrative Mathematics K-12" for this course, whose base text is OpenStax Precalculus 1st edition.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/precalculus/s07.md:95 | SOFT | item measures goal | Item 7 composes three diagonal matrices, which commute, so it cannot show whether a student applies the right factor first, which day 109 teaches. | Replace the reflection with the quarter turn with rows (0,−1),(1,0) applied first and recompute the combined matrix, image and area, or add "Does the order matter here? Why?" |
| docs/courses/precalculus/s07.md:91-93 | SOFT | one ask | Items 3, 4 and 5 each bundle several asks, and items 4 and 5 reuse item 3's A and B, so one slip carries forward (follow-through credit on line 148 softens this). | Split each into lettered parts with its own answer space, as unit 8 does. |
| docs/courses/precalculus/s07.md:49-51 | SOFT | wording | "Use each day's five-minute mixed warm-up and the next five minutes" and "Day 102 ... Pose the hook first" leave the order of the hook and the repair on day 102 unclear. | On line 51 write "After the hook, use the next ten minutes." |

Counts: 0 FIRM, 3 SOFT.

For the layer above: data/plans/precalculus/source-map.csv row OSP 9.2 has decision "keep", where the frame's Source map gives "merge" and days.csv day 110's note says "(merged)". Suggested change: set that row's decision to "merge". (OSP 9.5 and 9.7 are "split" there and "keep" in the frame. The day spans make "split" accurate, so the frame's word may be the one to update.) This does not affect the unit plan.
For the layers below: none.

Checked:
- Header: days 102 to 114, weeks 21 to 23, sections 7.1 to 7.3 and their days, kinds (8 understanding, 3 application, 1 check, 1 respond) all match days.csv and the scope.
- Day list matches days.csv word for word (13 rows; script compare).
- Codes per day, assessed days (113 end, 114 respond), and readiness on day 101's last ten minutes, with its note quoted exactly. Retrieval on day 110 matches the frame's Seams and the scope's table.
- Readiness items and the day 110 retrieval keys: (11,8); (39,−27); (13,10); (10,−1).
- Math: day 106 network square (1,1,2),(1,1,0),(0,2,2); the ranking A 3, C 2, B 1; the closure square (0,0,2),(1,1,0),(0,2,1). Day 109: the 30° rotation squared is the 60° rotation, determinant 1. Day 111: the inverse and (7,10,4), and the singular row (1,1,5). Day 112: mixture (4,6,6), determinant 2. Items 1 to 9b were all recomputed, including the 3 by 3 adjugate, determinant 3, solution (2,3,5) and wrong answer (24,15,15).
- Minutes: readiness 10. Days 106, 109, 111, 112 (25 + 25), 113 (40 item budget; 7-minute device turns, 33 paper minutes) and 114 all total 50. The earlier-course count is 95 (10 + 30 + 5 + 50).
- Error register: one mistake per letter, and each wrong answer is filed under a letter that describes it. Teacher-judged items 4, 5 and the report each have look-fors and two samples.
- Modeling cycle: all seven steps, draft on day 106, feedback, revision on day 112 (an Application day), scored after revision.
- Language goals, practices (MP2 102, MP4 106, MP7 109, MP8 103), extensions (days 109, 112) and sensitivity (points only, invented labels) match the scope.
- Tools per days.csv. A-REI.C.9 has a device route and records the part unfinished without one (frame Devices). Cost about $29.
- APPROACH-MATH fields: progression cited, model tied and withdrawn days, 15 percent count, accommodations, family note, sources with the OpenStax credit line.
- unitplan.py check precalculus: PASS on s07.md, no lines naming u07-*.md.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.

<!-- read-hashes {"unit:precalculus:7": {"docs/courses/precalculus/s07.md": "5c2e98af33379229"}} -->
