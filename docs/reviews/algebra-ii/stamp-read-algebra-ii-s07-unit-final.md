STATUS: PASS
Line: unit algebra-ii 07 (trusted final read)

Read docs/courses/algebra-ii/s07.md in full against the frame's unit 7 row and every line naming unit 7 (seams, sensitivity, cross-subject ELA, Government and the electives), the scope and sequence's unit 7 section, ledger rows, evidence reservations for days 155 and 156 and course-level checks, days.csv days 136 to 157, and the four progression rows (alg2-study-design-randomness, alg2-normal-distributions, alg2-sample-estimates-margin, alg2-experiments-significance). Day span, sections, kinds (11 understanding, 1 fluency, 7 application, 1 check, 1 respond), codes, readiness on day 136 (four rows), the opening rotation, tools, supplies, sensitivity controls (supplied anonymous data, no pulse or health disclosure, no polls) and the focus count (208 of 900, 23.11 percent) agree with the data. Every key was recomputed, and both seeded simulations were rerun exactly as the plan states: seed 702 reproduces the E1 reassignment table (7 of 200 at absolute difference 4), and seed 701 reproduces the E2 spreads (0.06955 and 0.11785; 193 of 200 means fall in 1.06 to 1.54, "about 190"). The normal-table values, E5 areas (77.45 and 6.68 percent) and E6 tail are right. As found, one FIRM: the E3 to E7 sheet prints E2's estimates and margins, which E2 scores in the same sitting, with no instruction to collect E2 first. Fixed. Verdict after the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/algebra-ii/s07.md:98 and 107 | FIRM | item gives away a scored answer | E3's sheet prints 1.30, 0.50, 0.236 and 0.140 at the top, the answers E2 scores on day 156; nothing keeps E2 and that sheet apart. | In the day 156 sitting line, add: "Collect each student's E2 before handing out the E3 to E7 sheet, since it prints E2's estimates and margins." (done) |
| docs/courses/algebra-ii/s07.md:41 to 46 | SOFT | timing | The four readiness items take 2 + 2 + 3 + 3 = 10 minutes, the whole slot, leaving no launch or collection time (units 4 and 5 allow two or three). | Cut item 4 to two minutes and item 3 to two, leaving two to launch and collect. |
| docs/courses/algebra-ii/s07.md:102 | SOFT | load | E2 asks for two estimates, a simulation model, a worked run, a dot-plot reading, two margins, two intervals and a one-line replacement note in 20 minutes; tight for 30 students. | Drop the dot-plot range comparison or move it to E3's time. |
| docs/courses/algebra-ii/s07.md:67 | SOFT | wording | alg1-quadratic-equations-reasoning is labeled "(course fluency)"; it is not one of the four named fluencies. | Write "(Algebra I skill under the fluencies)". |

Counts: 1 FIRM, 3 SOFT.

For the layer above: none
For the layers below: none found (section plans not opened). Day 154's original simulated health outcomes are still to make and need the frame's sensitivity read.

Checked:
- Day span 137 to 157, sections 7.1 to 7.4, kinds, goals and codes; S-IC.B.5 scored on day 155 only; day 156 items cover S-IC.A.1, S-IC.B.3, S-ID.A.4, S-IC.A.2, S-IC.B.4 and S-IC.B.6 with the parts the scope names (all three study types, selection versus assignment, rejection of skewed and bimodal shapes, simulation margins for both a mean and a proportion).
- Readiness items and gap repairs; retrieval of Geometry sample spaces on day 140 and ELA grade 10 on day 153; the opening rotation for days 137 to 154, including two-minute warm-ups on days 140, 144, 148 and 152.
- All arithmetic in readiness, retrieval keys, E1 to E7; both seeded simulations rerun; sitting minutes (5 + 45; 5 + 20 + 25) and respond-day minutes.
- Revisits S-ID.A.1 and S-ID.A.2 (day 141); limits (simulation, no formula inference, no calculus); practices MP3, MP4, MP5; added days 140 and 145; modeling prompt day 155; sensitivity reading list matches the frame's four kinds of source; no exercise, pulse or ingestion.
- unitplan.py check: PASS on s07.md before and after.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s07.md section 5, day 156 sitting (line 107): E2 collected before the E3 to E7 sheet is handed out.
unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.

<!-- read-hashes {"unit:algebra-ii:7": {"docs/courses/algebra-ii/s07.md": "d7f90ed36cef827d"}} -->
