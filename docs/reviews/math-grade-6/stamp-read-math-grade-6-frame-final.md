STATUS: PASS
Line: frame math-grade-6 (trusted final read)

I read the whole frame against frames.csv, course-list.csv, all 26 grade 6 rows of data/progressions/math.csv, and the grade 5 and grade 7 rows plus the older rows they connect to. Units, days, minutes, row placement, owned codes and hand-offs all check out. Two FIRM faults remain: one false fact about where a prerequisite was last used, and one unit 2 note that says unit 2 covers standards that unit 3 actually teaches.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/math-grade-6/frame.md:74 (and :45, :128) | FIRM | wrong fact; contradicts the layer above | The seam says m4-factors-multiples is "grade 4, across grade 5 on purpose", and line 45 calls it "Older". But data/progressions/math.csv shows m5-add-sub-unlike (grade 5) listing m4-factors-multiples in `assumes`, and m4-factors-multiples listing m5-add-sub-unlike in `hands_on`. So the row was last used in grade 5. Under the frame's own rule (line 15: last used in g gives retrieval in g+1 and readiness in g+2 or later) and RUBRIC-MATH-K8 Gateway 3, grade 6 owes it retrieval, not a readiness check. | Line 74: change "Factors and multiples (grade 4, across grade 5 on purpose)" to "Factors and multiples (grade 4; last used in grade 5 by m5-add-sub-unlike)" and call the day 119 / day 136 work retrieval: "retrieval in day 119's last ten minutes and targeted rebuild on day 136". Line 45: move m4-factors-multiples out of the "Older" sentence and count it with the rows that get retrieval: "All 23 grade 5 prerequisites, and m4-factors-multiples (last used in grade 5), receive retrieval; m4-factors-multiples is retrieved in day 119's last ten minutes and rebuilt in day 136's first GCF activity." Line 128: change "readiness on m4-factors-multiples is day 119" to "retrieval of m4-factors-multiples is day 119". |
| docs/courses/math-grade-6/frame.md:123 (last cell) | FIRM | standard listed as covered that the stated content does not cover; self-contradiction | Unit 2's teacher-notes cell says "Standards in full: 6.RP.A.3b, 6.RP.A.3c, 6.RP.A.3d." Elsewhere the frame uses "in full" to mean "covered completely" (6.EE.B.5 and 6.EE.B.6 in unit 6, 6.G.A.3 in unit 7). Unit 2's content has no percent (3c) and no unit conversion (3d), and it only starts unit rates (3b). Its own text and line 22 say parts b, c and d finish in unit 3. | Replace "Standards in full: 6.RP.A.3b, 6.RP.A.3c, 6.RP.A.3d." with "6.RP.A.3b, 6.RP.A.3c and 6.RP.A.3d are taught in full in unit 3." |
| docs/courses/math-grade-6/frame.md:24-26 | SOFT | clarity | The sentence on the "Check set adds" column is garbled: "...as detailed in the scope and sequence, the Progressions check for the unit and one extension (...)". | Rewrite as: "Each Check set adds cell records a settled disposition: the unit's progression comparison and at most one extension (several from IM's optional lessons, named in the source map's cut rows)." |
| docs/courses/math-grade-6/frame.md:14, :27 | SOFT | vacuous provision | "Where days allow, one mixed-practice day" and "A mixed day counts once": the source map's day sums (lines 205 to 220) leave no unit with a mixed-practice day. | Either drop the mixed-practice clause, or say "no unit has a mixed-practice day; mixed practice runs in the daily openings." |
| docs/courses/math-grade-6/frame.md:27 | SOFT | major-work count | "Including unit 1 gives 6/8 (75%)" counts a supporting-cluster unit as major. The honest unit measure is 5/8 (62.5%), below the 65% line, and the time measure is marked unverified (line 179). The lesson measure (71.9%) carries the claim. | State the unit measure as 5/8 (62.5%), with unit 1 noted as supporting work that practices 6.EE, and say the lesson measure is the one that clears 65%. |
| docs/courses/math-grade-6/frame.md:122 | SOFT | wording | "The unit ends with IM 6.1.19" is not literal: the end-of-unit assessment and its respond day (days 17 and 18) come after it (day 16). | "The unit's last lesson is IM 6.1.19, Designing a Tent (day 16)". |
| docs/courses/math-grade-6/frame.md:127 vs :213 | SOFT | internal day reference | The Check set cell puts the hourly-pay comparison "within day 115", but the source map puts the hourly-pay table in IM 6.6.18, adapted on day 114. | Use one day number in both places. |
| docs/courses/math-grade-6/frame.md:128 | SOFT | standard limits not stated | The unit 7 text leaves out 6.NS.B.4's limits (GCF of numbers up to 100, LCM of numbers up to 12) and says only implicitly that 6.NS.C.7c's absolute value means the size of a quantity, such as a debt. The row notes carry both. | Add "(GCF of numbers to 100, LCM of numbers to 12)" and "absolute value as the size of a debt or depth". |

Counts: 2 FIRM, 6 SOFT.

For the layer above: none. The progression is consistent: m4-factors-multiples hands_on and m5-add-sub-unlike assumes agree with each other. The frame is what misreads them.

Checked:
- frames.csv row 65 (8 units, 160 days, 50/50 minutes, 5 a week, 32 weeks) matches the frame. Unit days 18+21+20+20+14+22+22+16 = 153, plus 7 course-level days (1+1, 1+1, 2+1) = 160. 160 / 5 = 32 weeks. The day ranges on lines 141 to 143 match.
- course-list.csv row 8 (math-grade-6, math-k8, year, active) matches.
- Source map: all 147 IM lessons are placed or cut (6.1 19, 6.2 to 6.4 17 each, 6.5 15, 6.6 19, 6.7 19, 6.8 18, 6.9 6). Per-unit IM day counts (16, 17, 17, 17, 12, 19, 19, 14) plus Curio days match the unit totals.
- The 26 grade 6 rows are each placed exactly once (2+3+3+2+2+5+5+4). No other grade's row is claimed. Every unit's owned-standard list matches its rows' non-~ codes. The 47 grade 6 CCSS codes are confirmed in data/standards/ccss-math-standards.txt.
- No grade 6 row assumes another grade 6 row, so no unit order is forbidden.
- Each unit's stated content covers its owned codes (spot-checked against the standard text for 6.RP.A.3d, 6.NS.B.4 and 6.NS.C.7c). The fault is the unit 2 note.
- The 23 grade 5 prerequisites are all named in Seams. m3-scaled-graphs is truly older: no grade 4 or 5 row assumes it, and its readiness falls on day 141, the respond day that closes unit 7.
- The hand-off rows match hands_on and the grade 7 and grade 8 assumes.
- Models-carried rows agree with model_in / model_out.
- Cluster weights match ccss-math-focus.csv. Practices tally: all eight are placed, and the line 37 list matches the C3 cells.
- Arithmetic checks out: 62.5%, 75%, 115/160 = 71.9%, the per-unit sum 108 + 7 = 115, 4,045/6,110 = 66.2%, 8,000 - 6,110 = 1,890. Check 2 is 45 + 5 = 50 minutes and day 119 is 40 + 10 = 50 (35 + 10 = 45 on the short path). Check 3's day 158 is 10+10+15+10 + 5 = 50.
- `python -X utf8 scripts/frame.py check`: "frame math-grade-6: 0 failure(s)"; note "8 units, 160 days (153 in units, 7 for checks and respond days)".

Not checked: scope and sequence, days.csv, unit plans, days. Also not checked: the day-level source-map.csv, the other courses' frames behind the cross-subject day numbers, the IM optional-lesson labels (6.1.16, 6.3.2, 6.5.2, 6.6.11, 6.6.18), and the days.csv-based lesson counts on line 27. These need the IM store or a lower layer.

## Fixes after this read (Claude, cloud)

The read found 2 FIRM. Both fixed in the frame and re-checked:
1. m4-factors-multiples was last used in grade 5 (math.csv: m5-add-sub-unlike assumes it), so grade 6 owes retrieval, not readiness. Lines 45, 74 and unit 7 now say retrieval on days 119 and 136.
2. Unit 2 no longer claims 6.RP.A.3b-d in full; it says they are taught in full in unit 3, matching line 22 and unit 3.
No other line changed. The other m3 seam (m3-scaled-graphs) was checked: no grade 4 or 5 row uses it, so its readiness check stands. `frame.py check`: 0 failures. Result after fixes: PASS.
<!-- read-hashes {"frame:math-grade-6": {"docs/courses/math-grade-6/frame.md": "ad99f8bdd706f98b"}} -->
