STATUS: PASS
Line: prog science 7
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/science.csv, the 18 grade 7 rows in full, with the grade 3 to 6 rows they assume and the grade 8 and high school rows they hand on to; data/standards/ngss-pes.txt (MS lines owned at grade 7); `progression.py check science` (237 rows, 0 failures); the latest Codex read v99 and the fixes merged since.

Verdict: The grade 7 rows own their middle school expectations once each (MS-PS1-1, -2, -3, -5, -6, MS-LS1-3, -6, -7, MS-LS2-1 to -5, MS-ESS3-1, -3, -4, -5, MS-ETS1-1 and -4), in the base program's unit order, with correct content at middle school depth (atoms and molecules, conservation, energy released and absorbed, matter cycling and energy flowing, correlation kept apart from cause in the climate row). Science-and-society rows keep to what science describes and leave the "should" to people. Teacher notes cover reactions, plants and indicators, and community water topics. s7-reactions-atoms now assumes the grade 5 conservation row. Every assumes resolves and every hands_on is picked up.

Earlier findings: v99's FIRM rows. Four touch row cells, and none is a hard fault: a prerequisite that is taught but not listed (s7-cell-respiration-growth on s5-matter-movement), handoff sentences that name course days or another row's start (s7-synthetic-materials day 88, MS-LS1-8 in s7-reactions-atoms), and the plate model carried in notes but not in model_out (s7-resource-distribution). They are SOFT below. The rest concern the frame, unit plans and days and are listed below.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/science.csv | s7-cell-respiration-growth | SOFT | prerequisite list | the grade 5 matter-movement model is used and checked but not in assumes | add s5-matter-movement to assumes | none |
| data/progressions/science.csv | s7-resource-distribution | SOFT | model thread | the notes carry the plate model to Biology but model_out gives only cause-effect | add plate-model to model_out | biology frame already names it |
| data/progressions/science.csv | s7-synthetic-materials, s7-reactions-atoms | SOFT | handoff wording | day numbers and a start claim for MS-LS1-8 in the notes; days belong to the scope | keep the handoff kind, drop the day number; record the smell example at both ends or drop the start claim | s04.md:62, :242 |

For the lower layers:
- docs/courses/science-grade-7/s01.md:217, s02.md:136 | electrolysis, gas tests and the commercial heater are supplied observations on every route, as the row and frame.md:61 to :64 say.
- docs/courses/science-grade-7/frame.md:150 | plant stand-ins: room light and loose covers, no sealed jar or lamp, printed indicator observations, as s04.md:187 to :191 say.
- docs/courses/science-grade-7/s01.md:43, :56 | day 5's closed-system boundary is retrieval from grade 5, not new; the grade 7 advance is the atom-level account.
- docs/courses/science-grade-7/s02.md:160 | the invented no-kit table must not give away the proportional answer the row asks students to find.
- docs/courses/science-grade-7/s01.md:85, scope-and-sequence.md:15, :53, :105, :113, s04.md:80 to :125 | settle which day's product counts for the atom model and the ecosystem model.

Counts: FIRM 0. SOFT 3. Lower-layer items 5.

<!-- read-hashes {"prog:science:7": {"data/progressions/science.csv#7": "f95f2e926d9f88e1"}} -->
