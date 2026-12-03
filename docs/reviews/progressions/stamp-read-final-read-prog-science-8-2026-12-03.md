STATUS: PASS
Line: prog science 8
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/science.csv, the 26 grade 8 rows in full, with the grade 3 to 7 rows they assume and the high school rows they hand on to; data/standards/ngss-pes.txt (MS lines owned at grade 8); `progression.py check science` (0 failures); the latest Codex read v92 and the fixes merged since.

Verdict: Every grade 8 row owns or completes its middle school expectation once (MS-PS2-1 to -5, MS-PS3-1, -2, ~-5, MS-PS4-1, -2, MS-ESS1-1 to -3, MS-LS1-2, -4, -5, -8, MS-LS3-1, -2, MS-LS4-1 to -6, MS-ETS1-2, -3), in the base unit order (8.1 forces and design, 8.2 waves and senses, 8.3 fields, 8.4 sky, 8.5 genes, 8.6 evolution). Content is correct at middle school depth: equal and opposite collision forces, seasons from tilt and not distance, gene to protein to trait, no Hardy-Weinberg, gross-anatomy embryo boundary. The long skips across grades 4 to 7 (heredity, fields) are named, with readiness checks. Safety and family-privacy notes (magnets and pacemakers, no tracing of a student's own family traits, origins taught as the evidence shows with no belief asked) are in the rows. Every assumes resolves and every hands_on is picked up.

Earlier findings: v92's twelve FIRM rows. Four touch row cells. s8-inheritance states the asexual and sexual reasons but the student task names only prediction (SOFT, wording). s8-electromagnetic-forces promises "amount of charge" though tape gives no known magnitude (SOFT, a qualitative fix). s8-growth-factors and s8-anatomical-relationships give the wrong "last used" grade (SOFT, handoff history). The other eight are day and unit content (eclipse light, decision-matrix confound, invented instrument data, scattering, unscored society part, indicator direction, a gravity model as evidence, untaught "genetically identical") and are listed below.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/science.csv | s8-inheritance | SOFT | standard performance | MS-LS3-2 asks students to develop and use a model of why the two kinds of reproduction give identical or varied information; the task sentence names only predicting chances | notes: "Students develop and use a model (diagrams, Punnett squares, simulations) to describe why asexual offspring match the parent and sexual offspring vary, and use it to predict the chances of a trait." | unit 8.5 check |
| data/progressions/science.csv | s8-electromagnetic-forces | SOFT | feasibility wording | "how the amount of charge ... changes the electric force" asks for a quantity tape cannot give | "more or less charge (compared by number of rubs or supplied records with known amounts)" | s03.md:128 |
| data/progressions/science.csv | s8-growth-factors | SOFT | handoff history | "last used in grade 5"; grade 7 unit 3 last used growth-with-resources evidence | "last used in grade 7 (s7-cell-respiration-growth, unit 7.3)"; the readiness check can then be a short retrieval | none |
| data/progressions/science.csv | s8-anatomical-relationships | SOFT | handoff history | "last used in grade 4"; grade 6 explains exposed marine fossils | "last used in grade 6 (s6-geologic-time)" | scope line 117 |

For the lower layers:
- docs/courses/science-grade-8/s04.md:200 | day 96 exit: sunlight reaching the Moon passes through Earth's atmosphere; the Moon is not in it.
- docs/courses/science-grade-8/s04.md:115 | day 93: light scattered sideways is redirected, not absorbed or reflected from a surface; add scattering as its own choice.
- docs/courses/science-grade-8/s04.md:75, :167 | the gravity argument needs real or supplied measured data; model outputs illustrate the rule, they are not evidence for it.
- docs/courses/science-grade-8/s04.md:179, frame.md:146 | invented instrument outputs are fine for scale practice, but name them as invented; add one real dataset.
- docs/courses/science-grade-8/s01.md:198 | day 22: C versus T changes thickness, piece count and stiffness together; it cannot isolate thickness.
- docs/courses/science-grade-8/s03.md:91, :73 | day 73 model answer cites a direction reversal the case never shows.
- docs/courses/science-grade-8/s05.md:83 | P3: score the effects on society, which the row and scope require.
- docs/courses/science-grade-8/s05.md:38 | day 104 readiness check uses "genetically identical", not taught before unit 5; say "plants grown from cuttings of one parent".

Counts: FIRM 0. SOFT 4. Lower-layer items 8.

<!-- read-hashes {"prog:science:8": {"data/progressions/science.csv#8": "51a8b5fbefaa9ccc"}} -->
