STATUS: PASS
Line: ss geometry (trusted final read)

I read all of docs/courses/geometry/scope-and-sequence.md and every row of data/plans/geometry/days.csv (the scope columns only). I judged them against docs/courses/geometry/frame.md, the geometry rows of frames.csv and course-list.csv, and the 28 `geo-` progression rows, plus the assumed rows those name. The two files agreed on unit count, order, names, day spans, weeks, the course-level checks and code placement. All 28 owned rows are taught and assessed. The read found six FIRM faults:
- Unit 1's day structure contradicted the frame. The frame puts its own construction and proof practice day, with the mid-unit assessment, on day 14 and base lessons 14 to 22 on days 15 to 23. The scope and days.csv put base lesson 14 plus the mid-unit on day 14 and the extra day on day 23.
- The focus table's unit 6 and total minutes did not match days.csv.
- Three sets of frame safety controls were missing from days.csv: the compass routine for units 1 and 7, the unit 5 clay and scissors controls, and the day 64 rules on level ground, shadows measured at the same time and not looking at the sun.
- The scope falsely said the frame carries its day 1 readiness placement.

All six are fixed in the scope's home. Two lead follow-ups are also done: source-map.csv days for unit 1, and unit 1 readiness moved to the openings of days 2 and 3 as the frame places it. After the fixes the read passes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv days 14 to 23; scope-and-sequence.md:49, 51, 53, 91, 144, shorter-path fold table and the paragraph after it | FIRM | contradicts frame | The frame (brief line 8, source map Geo.1 row, unit 1 extension "tiling within day 23") puts the extra construction and proof practice day, holding a 20-minute mid-unit assessment, on day 14, after base lesson 13, with base lessons 14 to 22 on days 15 to 23. days.csv had Geo.1.14 plus the mid-unit on day 14 and the extra day on day 23. The scope prose followed days.csv. | Day 14 is now the extra Fluency day: 5 minutes retrieval, 25 minutes paper practice, 20-minute mid-unit with one construction plus reflection and translation prompts. Codes are G-CO.A.4 and G-CO.D.12, focus 15 of 30 with 20 excluded. Base lessons 14 to 22 move to days 15 to 23 (rows moved whole). Day 15 is the rotation lesson with the 5-minute response opening and codes G-CO.A.4 and G-CO.A.5. Day 16 keeps its response opening. Day 17 loses its response opening (45 of 50). Day 23 notes a tiling choice. Unit 1 totals are unchanged (820 of 1140). Scope prose is updated: unit 1 calendar and evidence, the tiling day (23), angle sum (day 22), MP3 (day 20). In the shorter path, the folds become days 13 into 15 and 19 into 18 instead of 18 into 17 and 22 into 23, and the line about which day to preserve now names day 14. |
| scope-and-sequence.md focus table (unit 6, Total) and share line | FIRM | quantity contradicts days.csv | days.csv allocations sum to 725 qualifying of 905 instructional minutes for unit 6 (19 teaching days, minus 45 excluded), not 720 of 900. The total is 4602 of 6519, not 4597 of 6514. | Unit 6 row now reads 725 / 905, the total row 4602 / 6519, and the share line "4602/6519, or 70.59 percent". |
| days.csv compass days of units 1 and 7 (1 to 9, 11, 12, 14, 15, 23, 25, 26, 128 to 133, 136, 137, 140 to 143) | FIRM | safety control missing | The frame's compass routine for units 1 and 7 (demonstrate at the desk, point on the paper, cover before carrying, pass the closed handle first, folded-paper route) was carried into no safety cell. | The safety cell now holds that routine as a four-item list. |
| days.csv days 83, 84, 93, 100 | FIRM | safety control missing | The frame's unit 5 controls (clay sliced with thread only on the table, dough ingredients checked, materials kept out of mouths, switch to paper on irritation, scissors seated, precut paper layers) were absent. | Day 83 safety: the clay and dough controls. Days 84, 93 and 100: "Use scissors seated; offer precut paper layers or pieces". |
| days.csv day 64 | FIRM | safety control incomplete | The safety cell did not include the frame's level ground, both shadows measured at the same time from the ground, and no looking at the sun. | The cell is rewritten to include all three, keeping supervised, marked area, away from traffic and no climbing. |
| scope-and-sequence.md:45 | FIRM | claim the source does not support | "The frame now carries these same operational directions" is false: the frame places unit 1 readiness in the openings of days 2 and 3. | Sentence deleted. "For the lead" now states the conflict and that it belongs to the frame's owner (see below). |
| days.csv day 69 goal | SOFT | spelling | "memorising" is UK spelling. | Not edited (row not otherwise touched). |
| days.csv day 141 goal | SOFT | spelling | "idealised" is UK spelling. | Fixed to "idealized" (row already edited for safety). |
| scope-and-sequence.md cross-subject paragraph | SOFT | precision | "our day 99 completion of N-Q.A.1": day 100's model completes it and day 101 assesses it. The Chemistry comparison work is "days 144 to 155", but the frame gives weeks 29 to 31. | Accepted. |
| days.csv days 34, 40, 46 to 48, 103, 109, 112, 158 | SOFT | consistency | These compass days, outside units 1 and 7, either have no compass safety cell or use a different wording from the frame routine (days 34 and 40). The frame places the routine in units 1 and 7 only. | Accepted. |
| scope-and-sequence.md practices paragraph | SOFT | completeness | The frame's C3 lists MP5 in unit 1, but the scope names MP5 only on days 74 and 133. | Accepted. |

Counts: 6 FIRM, 5 SOFT.

For the layer above: none. (Unit 1 readiness, formerly here, is fixed: see items 7 and 8 below.)

For the layers below:
- data/plans/geometry/source-map.csv: days now fixed (item 7). The unit 1 "ours" row's title and goal still describe a synthesis/argument-repair day, not the day 14 practice day with the mid-unit; left as the lead limited the edit to days cells.
- docs/courses/geometry/s01.md: the Day list is refreshed from days.csv (the only edit; it was needed to keep the gate at 0 new lines). Its prose still follows the old numbering:
  - the day 14 sitting (25-minute rotation lesson);
  - exits for days 15 to 23, each one day early;
  - day 19 (withdraw tracing), day 22 (pattern record) and day 23 (argument repair, recipe cards end, MP3);
  - the header's section ranges (1.2 is now days 10 to 19, 1.3 days 20 to 26).
  - section 4 (Readiness check) and the day 1 opening table still place readiness in day 1's last ten minutes; it is now day 2's opening (m7-triangle-conditions, m8-angle-facts) and day 3's (m8-rigid-motions, m8-transformations-coordinates).
  Its unit plan read should take these.
- docs/courses/geometry/s07.md: its Day list mirror still says "idealised" for day 141. Regenerate with `unit_skeleton.py --day-lists geometry`; I left s07 untouched.
- s01.md and s03.md contain "centre" (pre-existing gate lint lines).

Checked:
- Unit day counts 26, 19, 19, 14, 21, 21, 17 and 14 total 151; 9 course-level days; 160 days in all.
- Unit spans and weeks against the frame (unit 1 weeks 1 to 6 through unit 8 weeks 29 to 32; checks in weeks 10, 21 and 32).
- Unit makeup: base lessons plus model, end and respond days, with the extra day in units 1, 2 and 6.
- All 28 geo- rows are taught before and assessed on a mid, end or course day.
- The `assumes` rows are all placed in the readiness or retrieval table, with last-use grades checked. The grade 7 days.csv does label days 1, 13 and 34 as unmarked m6 retrieval.
- Course-level check codes match between the scope table and days.csv.
- No assessed code comes before its teaching.
- Focus allocations recomputed per day: each one's qualifying plus remaining minutes equal its instructional minutes, and instructional plus excluded equal 50. The unit 1 totals are unchanged after the restructure.
- The Chemistry day ranges (17 to 31, 42 to 53, 88 to 99, 131 to 143) were checked against the chemistry days.csv.
- Source-map counts: 124 lessons, 11 prompts and 163 rows.
- sequence.py check geometry: 0 failures. frame.py check: geometry 0 failures.

Not checked: unit plans, section plans, days, items.

The read found 6 FIRM. Fixed in the scope and re-checked:
1. Unit 1 now follows the frame: the extra practice day with the mid-unit is day 14 and base lessons 14 to 22 are on days 15 to 23. This was done in days.csv and scope-and-sequence.md (calendar, evidence, candidates, unit 6 theorem day, practices, shorter-path folds).
2. Focus table unit 6 and the total corrected to match days.csv (725 of 905; 4602 of 6519; 70.59 percent).
3. The frame's compass routine is added to every unit 1 and unit 7 compass day in days.csv.
4. The unit 5 clay, dough and scissors controls are added on days 83, 84, 93 and 100.
5. The day 64 outdoor control is completed (level ground, both shadows measured at the same time from the ground, no looking at the sun).
6. The false frame claim at scope line 45 is deleted.
7. source-map.csv: IM Geo U1 L14 to L22 now days 15 to 23 (their why text's "for day N" updated to match); the unit 1 ours row is day 14. Edited with the csv module; every other row byte-identical.
8. Unit 1 readiness follows the frame, as Algebra I does: day 1's assess cell is blank with the note "No readiness today: the full lesson is the hook; readiness follows in the openings of days 2 and 3" and keeps its Algebra I retrieval opening. Day 2's opening is readiness part 1 (m7-triangle-conditions, m8-angle-facts); day 3's is part 2 (m8-rigid-motions, m8-transformations-coordinates). Focus allocations: day 1 20 of 50 (0 excluded), day 2 20 of 45 and day 3 40 of 45 (5 excluded each); unit and course totals unchanged. scope-and-sequence.md readiness table rows, the readiness paragraph, unit 1 evidence and "For the lead" updated. s01.md Day list regenerated (s07 change from the tool reverted). sequence.py: 0 failures, with three rule 2 notes for unit 1 (as Algebra I has one); gate: 0 failing findings, 3 new note lines (those notes).

SOFT fixes applied: "idealised" changed to "idealized" on day 141. The scope's safety sentence now names the compass and unit 5 rules. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

Final message to the lead: PASS, with 6 FIRM (all fixed) and 5 SOFT.
- Unit 1 is restructured to the frame: day 14 is the extra day holding the mid-unit, base lessons 14 to 22 are on days 15 to 23.
- Unit 6 focus minutes are corrected.
- The frame's compass, clay/scissors and outdoor safety controls are added to days.csv.
- The false frame claim is removed.
- source-map.csv unit 1 days fixed; unit 1 readiness moved to the openings of days 2 and 3, matching the frame.

Files changed: data/plans/geometry/source-map.csv (unit 1 days), docs/courses/geometry/scope-and-sequence.md, data/plans/geometry/days.csv, and docs/courses/geometry/s01.md (Day list refresh only). Gate: 0 new failing lines.

Needs you: nothing open. (Both former items, source-map days and unit 1 readiness, are fixed.)

Lead fix (2026-12-06): source-map.csv's unit 1 ours row (day 14) now names the practice and mid-unit day and its codes. sequence.py notes rule 2 for the unit 1 rows now checked on days 2 and 3 (notes only, as in Algebra I).

<!-- read-hashes {"ss:geometry": {"docs/courses/geometry/scope-and-sequence.md": "60597da9a890ba26", "data/plans/geometry/days.csv": "2e839e093ce2a90c"}} -->
