STATUS: PASS
RIPPLE: yes
# Delta fix and read: science-grade-4 layer-above notes from the unit reads
## Changed
1. s02 note, day 36 stations. Real fault: the scope said six groups of five rotate through stations; days.csv day 36 (four consecutive whole-class adult demonstrations) agrees with the frame (rotate only student-operated tasks; adult-only tasks stay with the adult). Scope fixed to days.csv. docs/courses/science-grade-4/scope-and-sequence.md:58, now: "For 30 students, the day runs four consecutive five-minute adult demonstrations, each seen in two seated waves of fifteen, then five minutes for the generator record and five to locate portfolio evidence, with three minutes to launch, seven to synthesize and five to clean up."
2. s03 note, day 55 scored work. Real fault: the scope described new scored work on day 55; days.csv scores the revised day 46 and day 53 records and leaves day 55's fresh cases unscored (the frame is silent on day 55). Scope fixed:
   - scope-and-sequence.md:72, paragraph opening now: "Day 55 first scores the individual day 46 wave revision and day 53 code-comparison transfer records, both unfamiliar when first answered and revised after written feedback, plus the design portfolio; its fresh wave and code cases are unscored practice for day 56."
   - same line, budget: "three minutes to launch, 15 for unscored wave practice, 20 for unscored code and digital practice, four to identify individual portfolio evidence and three to collect."
   - coverage rows, End slot: scope-and-sequence.md:117 (4-PS4-1) "55, revised day 46 record"; :118 (4-PS4-3) and :119 (3-5-ETS1-2) "55, revised day 53 comparison plus portfolio".
3. s04 note, unit 4 slope versus water amount. Real fault in the frame. Against the s4-weathering-erosion row: it allows "slope, water amount or plant cover changed one at a time", and its two-slope erosion-rate comparison with equal water delivery and time, a marked source bank and repeated whole-centimeter readings is met on day 71 (six groups measure two slopes). The row's line plot of each class trial is met on day 62 (day 60 water-amount trials). days.csv deliberately keeps slope for day 71 so the end task uses a case the class has not met (the frame's own storyline rule; u04-1 plan point). So days.csv and the scope are right and the frame described a course that does not run. docs/courses/science-grade-4/frame.md:162 (unit 4 row), now: "Repeat trials at two water amounts at equal slopes with equal observation time (day 60). Measure how far each bank edge retreats from its starting mark in whole centimeters. Record the trials in a table, plot the retreat distances by water amount on whole-centimeter line plots (day 62) and compare retreat over the common interval. The day 71 assessment changes only slope, with equal water delivery and equal observation time, so its two-slope comparison is new to the class."
4. s06 note (optional), day 93. Real fault (ambiguous; the frame and day 94 place the retrieval on day 94). data/plans/science-grade-4/days.csv day 93 note now reads "...s1-light-materials retrieves this year's day 18 work on day 94." Copied word for word into docs/courses/science-grade-4/s05.md:160 (Day list row 93) and docs/courses/science-grade-4/s06.md:32 (quoted day 93 note).
5. US spelling (found while fixing note 3; the lint baseline listed it): "centimetres" to "centimeters" and "millilitres" to "milliliters" in frame.md:159, 162 (two), 186, 198, and scope-and-sequence.md:80 ("whole centimeters without conversion"). No unit plan copies.
## Not changed
none (every note was acted on).
## For the owner
- Spelling only, optional: the s4-weathering-erosion row of data/progressions/science.csv has "millilitres" and "centimetres" in its cross_subject field. They are rendered into s04 and are the two lint lines the gate still lists for this course. Fixing them needs a progression row edit.
## For the layers below
- None required by these changes. (The s04 and s06 readers' own notes for the layers below are unchanged: u06-5.md item 2 needs the second information type; the u06 day 105 section plan should show the sourced whole-plant diagram with both inputs.)
## Checks
- python -X utf8 scripts/frame.py check: science-grade-4 0 failures (exit 0).
- python -X utf8 scripts/sequence.py check science-grade-4: 0 failures (the same three notes as before).
- python -X utf8 scripts/unitplan.py check science-grade-4: all PASS (exit 0).
- python -X utf8 scripts/gate.py --course science-grade-4: not blocking. Lint failing lines fell from 5 to 2. The 2 lines it marks FAIL-NEW are the old s04 render UK-spelling lines with lower counts ("centimetres" x3 to x1, "millilitres" x2 to x1), which come from the progression row. The 3 new note lines are word-count notes for s05/s06 and the changed lint count. No new real failures.
## Files changed
docs/courses/science-grade-4/frame.md
docs/courses/science-grade-4/scope-and-sequence.md
data/plans/science-grade-4/days.csv
docs/courses/science-grade-4/s05.md
docs/courses/science-grade-4/s06.md

<!-- read-kind delta -->
<!-- read-hashes {"frame:science-grade-4": {"docs/courses/science-grade-4/frame.md": "dc815f89219842d9"}, "ss:science-grade-4": {"docs/courses/science-grade-4/scope-and-sequence.md": "5e4931fe31e56f1b", "data/plans/science-grade-4/days.csv": "52bf17119ede3138"}, "unit:science-grade-4:5": {"docs/courses/science-grade-4/s05.md": "c19429cea1d70579"}, "unit:science-grade-4:6": {"docs/courses/science-grade-4/s06.md": "90ce7d524f278d97"}} -->
