STATUS: PASS
Line: unit math-grade-2 07 (trusted final read)

Read docs/courses/math-grade-2/s07.md in full against the frame (unit 7 row, MP homes, source map, year-end check), the scope and sequence's unit 7 section and course-level checks, days.csv days 111 to 133, progression rows m2-add-within-1000, m2-subtract-within-1000, m2-explain-strategies and m2-mental-ten-hundred (with m1-add-within-100 and m1-ten-more-less one hop back), and the CCSS text of 2.NBT.B.7, B.8 and B.9. The mathematics is sound: every worked number, answer and error-letter wrong answer was recomputed and is right (P 625 and 357 with A 615, B 525, C 443, D 367; Graph 264 and 25 with 254 and 35; S1 to S5 477, 633, 383, 626, 733, 392, 235, 255 with F 504, K 833, A 373, D 636, B 633, C 412, J 781; M 602, 592, 538, 438 with H and I). Coverage of day 131 matches the scope (no exchange, ten, hundred, both, across zero, unknown addend, model-to-written reasons, mental task M in four minutes), and day 131's 25 fresh minutes add up (4+4+4+6+3+4). As found, the plan contradicted days.csv on minutes: day 111 and 112 allocations, the day 129 conference and exit minutes, and two stale rows in the copied Day list. All three FIRMs are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-2/s07.md:50 | FIRM | contradicts days.csv | Day 111 given as "teaching and synthesis twenty-seven, and exit five"; days.csv by_hand is Workshop 25, Exit ticket 7. Day 112 given as forty teaching minutes and five exit with a conditional repair; days.csv is Retrieval repair 5, Workshop 33, Exit ticket 7, and "Ten retrieval repair minutes use Warm-up and Retrieval repair" (always). | Fixed: day 111 now "workshop twenty-five, and exit seven"; day 112 "five retrieval-repair minutes, a thirty-three-minute workshop and seven exit minutes"; the conditional repair sentence replaced by "Day 112's five-minute warm-up and five-minute retrieval repair give ten repair minutes to children who missed a day 111 retrieval task, before the workshop; the others practice mixed facts then." |
| docs/courses/math-grade-2/s07.md:158-159 | FIRM | mechanical copy differs from data | Day list ("from days.csv, do not edit") notes for days 111 and 112 carried old minute splits (teaching and synthesis 27 / exit 5; teaching and practice 40 / exit 5) not in days.csv. | Fixed: both rows recopied from days.csv (kind, goal, codes, note). No generator block exists for this table, so it was copied by hand. |
| docs/courses/math-grade-2/s07.md:61, 81 | FIRM | contradicts days.csv; time | Day 129 given thirty conference minutes and five exit minutes; days.csv day 129 is Paper 20, Independent 28, Exit ticket 7 (5+20+28+7=60). Thirty conference minutes do not fit in a 28-minute independent block. | Fixed: line 61 "within twenty-eight teacher minutes"; line 81 "twenty-eight conference minutes ... and seven exit minutes". Fifteen children at most two minutes each fit in 28 minutes because two minutes is a ceiling, not a fixed length. |
| docs/courses/math-grade-2/s07.md:79 | SOFT | item give-away | In M, the second arrow starts at 602, the first arrow's answer, and the fourth starts at 538, the third's answer. A child can read the first and third answers off the next arrow. | Section plan: use unrelated starts for each arrow (for example 592 + 10, 815 - 10, 438 + 100, 760 - 100). |
| docs/courses/math-grade-2/s07.md:69 | SOFT | practicality | A single-unit-grid bar graph that reaches 151 is very tall on paper. The labeled endpoints carry the task, but the drawing is impractical. | Section plan: state a scale or use an unmarked bar with labeled endpoints. |
| docs/courses/math-grade-2/s07.md:110 | SOFT | time | The day 130 exit "writes and solves a question from a different bar graph" has two exit minutes (days.csv), which is tight for writing a question and doing a three-digit calculation. | Section plan: give a written question with one calculation, or let the Graph task itself stand as the evidence. |
| docs/courses/math-grade-2/s07.md:107 | SOFT | exit kind | Day 127's goal is choose and justify, but the exit is recognize (ticks a digit feature). This is a weaker measure of "justify". | Section plan: one spoken or written reason in place of the tick. |
| docs/courses/math-grade-2/s07.md:118, 150 | SOFT | source citation | Error C cites Base Ten progression draft page 7, but field 10 says pages 8 to 11 were read. The PDF could not be fetched (proxy 403), so this was not verified. | Make field 10 read pages 7 to 11, or move the citation to a page that was read. |
| docs/courses/math-grade-2/s07.md:112-126 | SOFT | frame wording | The frame says the common error "forgetting to decompose after subtracting in the ones" is named in advance. C and D cover it, but neither names it in those words. | Add the phrase to C's "What it shows" when this line is next edited. |
| docs/courses/math-grade-2/s07.md:50 | SOFT | routing | Unresolved day 130 graph needs are routed to day 132's response block, which days.csv says "repairs three-digit subtraction". | Fit graph repair inside that subtraction work (graph-context differences), or route it to day 133. |

Counts: 3 FIRM, 7 SOFT.

For the layer above: none
For the layers below: u07-*.md and the days should carry the days.csv minutes for days 111, 112 and 129 (workshop 25 and exit 7; retrieval repair 5, workshop 33 and exit 7; conference within 28 minutes and exit 7); use unrelated M starts; check that the day 130 exit fits two minutes; day 127's exit should ask for a reason, not a tick.

Checked:
- Day span 111 to 131, sections, kinds (14/5/1/1), goals and codes against days.csv; assessed days 129 and 130 (observe) and 131 (end); response on days 132 and 133.
- Focus ledger: 18 x 55 = 990 of 1080, 91.7 percent; days 129 to 131 excluded as the scope requires.
- Every number, key and error-letter wrong answer recomputed; 2.NBT.B.8 starts inside 100 to 900; within 1000; no standard algorithm required.
- Model withdrawal and return against days.csv holds (pieces, lines, drawings).
- Scope coverage for day 131; the three-addend extension dropped as the scope settles; MP.3 on day 128 and MP.7 on day 118.
- Safety: adult pre-cut paper units, no calculators, no small objects; no sensitive contexts.
- Timing of each assessment day sums to 60 against days.csv.
- unitplan.py check.

Not checked: section plans, days, items. The Base Ten progression page citations (PDF unreachable).

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s07.md:50, the day 111 and 112 minute splits and the repair rule now match days.csv.
2. s07.md:158-159, the Day list rows for days 111 and 112 recopied from days.csv.
3. s07.md:61 and 81, day 129 conference within 28 minutes and exit 7 minutes.
unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-2:7": {"docs/courses/math-grade-2/s07.md": "1d7a9b0d89568ade"}} -->
