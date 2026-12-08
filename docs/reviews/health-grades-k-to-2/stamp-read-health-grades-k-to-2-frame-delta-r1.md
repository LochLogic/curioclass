STATUS: PASS
RIPPLE: none
Line: delta frame:health-grades-k-to-2

The parent diff shows two whole slices as new (earlier text not recorded): data/progressions/health.csv grade K (20 rows) and data/progressions/physical-education.csv grade 2 (15 rows), so every row in both was treated as possibly changed. Read docs/courses/health-grades-k-to-2/frame.md in full (344 lines) against those current rows, with AGENTS.md, the health lens and the health STANDARD.md for context, and checked the PE K to 2 frame's unit numbers and weeks for the PE rows this frame names. Every kindergarten row the frame places exists with the id, standard (owned or ~ practice) and limits the frame states: the 10 owned kindergarten indicators match the frame's count; units 1 to 5 hold all 20 rows in 24 days; the seams to grade 1 match each row's hands_on cell; the models (influence-check, goal-plan, i-statement, listening-steps, help-steps, decision-steps) start where the rows' model_out cells start them. The body-names row's rules (the four private part words said once, words only, family note first with preview and a quiet opt-out, person read before publishing, duty-to-report teacher note, body safety linked in teacher notes only) are all kept by the frame, and nothing in it contradicts them. The sensitive k-v-body-safety row is removable and the frame's leave-out note matches. The PE grade 2 rows that name health (g2-foods-energy, g2-water-skills, g2-talk-problems) agree with the frame's Cross-subject table: health first for energy foods (unit 12) and water rules (unit 13), PE first for the conflict steps in health's words (unit 14 opens them as retrieval). PE unit numbers and weeks (17, 18, 19, 22) match the PE frame. No row was added or removed. Timing is unchanged. Verdict: PASS with no hard fault.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| docs/courses/health-grades-k-to-2/frame.md:94 | SOFT | k-phw-body-names now says "no pictures, diagrams, body outlines or pointing"; the frame says only "words only, no pictures". The general support at line 104 ("every rehearsal and check item can be done by pointing") could be read as covering this day | At line 94, after "words only, no pictures", add "diagrams, body outlines or pointing" |
| docs/courses/health-grades-k-to-2/frame.md:244 | SOFT | k-phw-pick-a-habit's safe list now includes "asking for help". Unit 2 narrows the list to "what the class has learned" (washing, water, a sleep routine, time outside). Asking for help comes in unit 4, so leaving it out is sound, but the frame does not say it is left out on purpose | Optional: add "(asking for help joins the list after unit 4)" |
| docs/courses/health-grades-k-to-2/frame.md:246 | SOFT | k-s-safety-gear-and-cars has children practice buckling as well as fitting a helmet on a doll or partner. Unit 4 lists the helmet and doll but does not name the buckling practice ("Out: car-seat fitting" is consistent) | Optional: add "buckling practiced on a doll or a chair belt" in unit 4's learn cell |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the layers below: the unit 1 day 3 plan and script should keep the row's "no diagrams, body outlines or pointing" rule; the unit 4 plan should hold the buckling practice the row names.
The read found 0 FIRM. Fixed in the frame and re-checked: none

<!-- read-hashes {"frame:health-grades-k-to-2": {"docs/courses/health-grades-k-to-2/frame.md": "394f5d3c16feca11"}} -->
<!-- read-kind delta -->
