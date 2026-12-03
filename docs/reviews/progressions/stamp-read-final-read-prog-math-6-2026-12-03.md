STATUS: PASS
Line: prog math 6
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/math.csv, the 26 grade 6 rows in full, with the grade 3 to 5 rows they assume and the grade 7 and 8 rows they hand on to; the grade 6 Common Core list (6.RP, 6.NS, 6.EE, 6.G, 6.SP); `progression.py check math`; the latest Codex read v113 and the fixes merged since.

Verdict: Every grade 6 standard has one full owner, with the lettered parts of 6.RP.A.3, 6.NS.C.6, 6.NS.C.7, 6.EE.A.2 and 6.SP.B.5 placed and the partial marks closed. Ratios and rates come before division of fractions and the number system, expressions before equations and inequalities, and statistics close the year, as in the base course. The grade 5 coordinate plane is extended to four quadrants, and fraction addition's skip across grade 6 is named on the grade 5 side. Every assumes resolves and every hands_on is picked up.

Fixed in this read (punctuation only, as a regreen allows): the one gate failure in math. m6-four-quadrants' cross_subject cell had a semicolon inside its parenthesis, so the checker read a second lean with no subject. The semicolon is now a comma; no word changed. `progression.py check math` now has 0 failures. The cell's wording ("math introduces ... x-then-y order", which grade 5 already teaches) is a SOFT item below and waits for the owner's OK, as AGENTS.md asks for row changes.

Earlier findings: v113's seven FIRM rows. Beyond the gate cell, three touch row wording and are SOFT below: the GCF input range leaves out zero, m6-inequalities prescribes a ray where a context can bound the solutions, and m6-one-step-equations claims 6.EE.B.6 in full without "write an expression". The frame's unit 2 completion claim, the day 119 readiness check and the day 152 symmetric example are course items.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/math.csv | m6-four-quadrants | fixed here | cell format | a semicolon inside the parenthesis broke the subject:code check | semicolon to comma (done) | none |
| data/progressions/math.csv | m6-four-quadrants | SOFT | content precision | "math introduces signed Cartesian coordinates and x-then-y order": grade 5 already teaches x-then-y | "math extends the grade 5 first-quadrant plane to signed axes" | none |
| data/progressions/math.csv | m6-gcf-lcm | SOFT | limit wording | "positive whole-number inputs" drops 0, a whole number in 6.NS.B.4's domain | owner call: keep the course limit and say "zero is left out on purpose here", or allow GCF(0, n) = n | unit 7 s07.md:21 |
| data/progressions/math.csv | m6-inequalities | SOFT | content precision | "an open or closed circle and a ray" for every context; a length or a count can bound the set | "... and a ray, then ask whether the context limits the solutions (a length cannot be negative; a count takes only whole numbers)" | s07.md:241 already does |
| data/progressions/math.csv | m6-one-step-equations | SOFT | standard wording | 6.EE.B.6 also asks students to write an expression to solve a problem | add "write an expression with a variable for a problem (packets of n stickers)" before "write an equation" | s06.md:54 already checks it |

For the lower layers:
- docs/courses/math-grade-6/frame.md:123 | 6.RP.A.3b, c and d complete in unit 3, as the rows and scope say, not unit 2.
- docs/courses/math-grade-6/frame.md:45, :136, scope-and-sequence.md:40, :97, :114, s07.md:32, :41, days.csv:120 | settle whether the grade 4 factors readiness check runs on day 119; the row asks for one.
- docs/courses/math-grade-6/s08.md:195 | day 152: 4, 5, 5, 6, 6 is not symmetric; use 4, 5, 5, 5, 6.

Counts: FIRM 0 (one cell-format fault fixed in this read, punctuation only). SOFT 4. Lower-layer items 3.



<!-- read-hashes {"prog:math:6": {"data/progressions/math.csv#6": "fcd58360f96228ec"}} -->
