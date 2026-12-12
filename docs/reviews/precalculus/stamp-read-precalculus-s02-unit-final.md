STATUS: PASS
Line: unit precalculus 02

I read docs/courses/precalculus/s02.md in full along with its facts (plan_facts.py), and checked it against the frame (the unit 2 row, Seams, models carried, source map, the fluency line, the Grade 12 calendar), the scope's Unit 2 section, the minutes line, check 1 and the Calculus handoff table, the days.csv rows for days 17 to 32, the progression rows pc-polynomial-complex-zeros and pc-rational-functions-inequalities with their assumes, and the standards lines for N-CN.A.3, N-CN.C.8, N-CN.C.9, A-APR.D.7, CUR-PC.2 and CUR-PC.3. The following all match the layers above:
- day span, sections, kinds (11 Understanding, 2 Fluency, 1 Application, 1 Check, 1 Respond) and codes
- the day 31 end and day 32 respond
- retrieval only on days 17, 18, 20 (opening), 24 and 27
- the practices (MP8 day 18, MP3 days 20 and 25, MP1 day 22, MP7 day 28) and the four language goals
- the extensions (degree 5 on day 23 for 15 optional minutes; cost per item on day 30)
- the line saying no complex-number progression was found
- the openings from day 20 and day 26
- the tools on days 18, 21 to 23, 27 to 30 and 31

The day list matches days.csv word for word. I re-solved every key, retrieval prompt and practice number, and all are correct. The minutes add up: sitting 5 + 2 + 40 + 3 = 50 with items summing to 40, respond = 50, and earlier-course minutes 150 + 50 + 5 + 7 = 212. Verdict as found: no FIRM, so PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/precalculus/s02.md:62 | SOFT | stem gives the method | The stem of item 4 lists every step (partner, divide, candidates, synthetic test, factor theorem), so it does not show the perseverance (MP1) it is tagged with. | Give P(x) and the zero 3i only, and ask for all exact zeros and the complete linear factorization. Keep the key. |
| docs/courses/precalculus/s02.md:60 | SOFT | stem gives the method | Item 2 says "using a difference of squares", which hands over the move N-CN.C.8 asks the student to make. | Ask "Write x² + 49 as a product of complex linear factors and multiply back." |
| docs/courses/precalculus/s02.md:65 | SOFT | tight minutes | Item 7 asks for zeros, the hole, both asymptotes, a sign chart, the inequality and a graph check in 5 minutes. It can be done, but it is the tightest item in a 40-minute sitting of 9 items. | Move 1 minute from item 2 (2 minutes is ample) to item 7, or drop the graph comparison from item 9. |
| docs/courses/precalculus/s02.md:93 | SOFT | one ask | The day 30 exit has two asks: an unfamiliar rational inequality with a hole, and a fresh average-cost inequality. | Keep one as the exit and move the other to practice. |
| docs/courses/precalculus/s02.md:120 | SOFT | marking load | Teacher marking of every paper (120 minutes overnight) replaces field 7's standard self-marking step. That is heavy for a teacher with no prep time. | Students self-mark keyed items 1, 2, 4, 5 and 7 to 9 against the key at the start of day 32. The teacher reads items 3 and 6 after class. |
| docs/courses/precalculus/s02.md:133 | SOFT | field 8 form | The tool verdicts link to data/instruments.csv, not to a course TOOL-ASKS.md (rule 10). The ideal instrument is not named first. | Name the ideal instrument in one clause and link docs/courses/precalculus/TOOL-ASKS.md once it exists. |

Counts: 0 FIRM, 6 SOFT.

For the layer above: none
For the layers below:
- Tooling (plan_facts.py), not this plan: the rendered field 2 says CUR-PC.2 and CUR-PC.3 are "code not found", but curio-math-electives.txt lines 7 and 8 have them. The same script names the base text as Illustrative Mathematics, as in unit 1.
- No unit 2 section plans (u02-*.md) exist yet.

Checked:
- Header and weights against ccss-math-focus.csv (N-CN.A and N-CN.C additional; A-APR.D wap).
- Field 2 against the frame row and progression limits: integer coefficients, degree up to 4, degree 5 only as an option, no root bounds, no Descartes' rule, no cubic or quartic formulas, partial fractions left to Calculus. The number-line model is tied on days 28 and 29 and withdrawn on day 30.
- Field 3: the progression is cited, and handoffs are marked strong or weak. The come-back days (47 and 48, 122, 152 and 153) were checked against days.csv.
- Field 4: all five prompts re-solved: (6i)² = −36; x³ − 10 ÷ (x − 2) = x² + 2x + 4 remainder −2; (x − 5)² − 4; x = 11; the hole (16, 1/26).
- Field 5: all nine keys re-solved:
  - (8 + i)/(5 − 2i) = (38 + 21i)/29, with modulus √29
  - (x² + 9)(2x² − 3x + 1) expands to P(x)
  - the four operations on U and V, with their restrictions
  - R: hole (−5, 9/7), sign pattern + + − +
  - the slant division x − 2 − 12/(x − 3), sign pattern − + − +
  - {−7} ∪ [8,∞)
  - day 30: n ≥ 24
  - Items 3 and 6 have look-fors and two samples each. Every code and part has an item (N-CN.C.9 is stated and shown).
- Field 6: one misconception per letter. Field 7: 50 minutes and four groups. Field 8: days, paper path and cost ($36). Field 9 present in English and Spanish. Field 10: sources and the OpenStax 1st edition credit. The print shop is labeled invented.
- unitplan.py check precalculus: PASS on s02.md.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:precalculus:2": {"docs/courses/precalculus/s02.md": "1f5adb800cbf6acd"}} -->
