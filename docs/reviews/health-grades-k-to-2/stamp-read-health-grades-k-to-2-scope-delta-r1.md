STATUS: PASS
RIPPLE: none
Line: delta ss:health-grades-k-to-2

The stamp shows no change to the scope itself and none to the frame since the scope's full read. The delta frame read made no frame edits. The progression rows that changed are all of health.csv grade K and physical-education.csv grade 2, both shown as whole new slices, so every row was treated as possibly changed. Read docs/courses/health-grades-k-to-2/scope-and-sequence.md in full (293 lines). Read data/plans/health-grades-k-to-2/days.csv for kindergarten days 1 to 28 and for days 60, 64 and 72, the grade 2 days that the PE rows name. Both were checked against the frame and the current rows. Every kindergarten row is placed in its frame unit with the right owned or ~ codes: S8.2.1, S1.2.3 and S4.2.3 are begun with ~ on days 19, 20, 22, 23 and 25, as the rows' standard cells give them. Day 3 copies the body-names row's current limits word for word: penis, vulva, breasts and bottom; words only, with no pictures, diagrams, body outlines or pointing; the family note in week 1 with a quiet opt-out; person read before publishing; duty to report; no later item asks for the names. The sensitive unit 5 days keep the row's leave-out and disclosure rules. The retrieval table matches the grade 1 hands_on links. The PE grade 2 leans agree with the current g2-foods-energy, g2-water-skills and g2-talk-problems notes, with PE units and weeks as the PE frame gives them: day 60 is health first on energy foods, day 64 is health first on water rules, and day 72 opens PE's team talk as retrieval. `python3 -X utf8 scripts/sequence.py check health-grades-k-to-2`: 0 failures. No unit plan or day file exists for this course yet, so no days.csv cell is quoted below. Verdict: PASS, no hard fault.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| data/plans/health-grades-k-to-2/days.csv day 10 (note) | SOFT | k-phw-pick-a-habit's safe list now includes "asking for help". Day 10's list is "washing, water, a sleep routine, time outside". Leaving out asking for help is sound because it is taught in unit 4, after day 10, but the note does not say so | Optional: add "(asking for help joins the list after unit 4)" to the note |
| data/plans/health-grades-k-to-2/days.csv day 22 (goal) | SOFT | k-s-safety-gear-and-cars has children practice buckling as well as fitting a helmet. Day 22 shows a helmet fitted on a doll and teaches the seat-belt fact, but names no buckling practice | Optional: add "and practice buckling a doll or a chair belt" to the goal |
| docs/courses/health-grades-k-to-2/scope-and-sequence.md:83 (Unit 4 paragraph) | SOFT | Same buckling point. Day 22 is described only as gear under "leave it and tell" | Optional, with the day 22 change |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the layers below: the unit 2 plan may add "asking for help" to the safe list once unit 4 has taught it, at the grade 1 retrieval. The unit 4 plan should hold the buckling practice that k-s-safety-gear-and-cars names. The unit 1 day 3 plan keeps the no-pointing rule that is already in days.csv.
The read found 0 FIRM. Fixed in the scope and re-checked: none

<!-- read-hashes {"ss:health-grades-k-to-2": {"data/plans/health-grades-k-to-2/days.csv": "3b52ccc2a7ff9187", "docs/courses/health-grades-k-to-2/scope-and-sequence.md": "459c98eac7401898"}} -->
<!-- read-kind delta -->
