STATUS: PASS
Line: unit math-grade-7 08 (trusted final read)

Read docs/courses/math-grade-7/s08.md (unit 8, Probability and sampling, days 139 to 157) cold against the frame row and its checks, sensitivity and Source map lines, the scope's unit 8 section and course-level and focus lines, days.csv rows 139 to 157, and the progression rows m7-chance-probability, m7-probability-models, m7-compound-events, m7-random-samples and m7-compare-populations. Every key re-solves. That includes A3 (means 22 and 28, both MAD 2, both IQR 4, gap 3 MADs or 1.5 IQRs, aligned plot positions), B2 (0.405; 189; 226.8; 37.8) and the S147 sample (16 of 40 blue, 10 of 20 successes, 0.48 model). It also includes exit 147's 7/27 model, about 0.26, and all exits and error examples. Every U6 day totals 50 and both assessment days total 50. As found, the read FAILED on three FIRMs. The "do not edit" day list was stale against days.csv for days 140, 141, 156 and 157: it still credited 5 major minutes on 140 and 141 and carried a stray prediction-block sentence on 156 and 157. The focus line claimed 185 major minutes against the data's 175 and called the unit "zero of one units", against the scope's 8 of 8. The plan also named section 8.1 as the only recorded section and every item owner, though days.csv has 8.1 to 8.4. All three are fixed in s08.md only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-7/s08.md:164, 165, 180, 181 | FIRM | day list wrong against data | Notes for days 140 and 141 said "5 of 50 minutes, 7.RP.A.3" (days.csv: 0 of 50, retrieval unmarked); 156 and 157 carried a "15 counted minutes" sentence absent from days.csv | Rows replaced with the days.csv notes, by hand (plan.py tables not run, to leave other units untouched) |
| docs/courses/math-grade-7/s08.md:20 | FIRM | wrong count; contradicts the scope | "185 of 770 ... 24.0 percent" (days.csv sums to 175, the scope's numerator); the denominator kept S147's day 148 revision and S153's feedback and revision, which the scope removes; "zero of one units is major" against the scope's 8 of 8 | "175 of 760 instructional minutes, 23.0 percent, after excluding forty assessment minutes (S147 20 on day 147 and revision 5 on day 148; S153 10, feedback 3, revision 2 on day 153) ... the unit counts among the scope's 8 of 8 units with named major-cluster minutes" |
| docs/courses/math-grade-7/s08.md:7, 53 to 70 | FIRM | contradicts data and itself | "Section 8.1 remains the recorded section" and every owner "section 8.1", while the header and days.csv give 8.1 to 8.4 and the blocks on line 7 differ from those sections | Line 7: "Section plans follow the days.csv sections 8.1 to 8.4 in the header, not these blocks."; owners now 7.SP.A.1 and B.3 section 8.3, A.2 and B.4 section 8.4, C.5, C.6 and C.7a section 8.1, C.8, C.8a and C.8b section 8.2 |
| docs/courses/math-grade-7/s08.md:54 | SOFT | time and preparation | S153 has each student draw three samples of ten from 200 folded slips, unfold, read, refold and compute in 10 minutes, but the bag count is never stated. At about 1.5 minutes a sample (4.5 drawing) plus about 4 computing, it fits only with one bag per student (30 x 200 = 6,000 slips). Pairs sharing a bag need about 9 minutes of drawing plus computing, which is over 10. | State one bag per student or use face-down labels without folding; or supply a smaller printed population |
| docs/courses/math-grade-7/s08.md:227 | SOFT | supplies | Day 143 drops paper cups; days.csv lists the opaque cup only as a bag stand-in | Name "paper cup (household)" for the drop in field 8 |
| docs/courses/math-grade-7/s08.md:53 to 70 | SOFT | wording | "Part (own words)" cells quote the standards verbatim | Paraphrase in own words |
| docs/courses/math-grade-7/s08.md:156 | SOFT | frame ask | No list of the people and places the problems show (none are named) | Add "People and places: none named; settings are object stocks, a warehouse and packing models." |
| docs/courses/math-grade-7/s08.md:183 | SOFT | structure | U3 to U11 are merged into the unit plan as for one section, but data has four | Split into section plans when they are written |

Counts: 3 FIRM, 5 SOFT.

For the layer above: none.
For the layers below: section plans u08-*.md do not exist yet; when written, carry the 8.1 to 8.4 split, the 175-minute major count and the S153 bag allocation.

Checked:
- Header, day span, sections, kinds, codes, goals and the 19-row day list against days.csv (scripted compare: four stale rows, now all match).
- Major minutes per day (142 to 145 and 147 to 153 at 15, 146 and 154 at 5; 175 total) against the scope.
- Retrieval openings and keys; no readiness due (all grade 6 rows).
- Every assessment item, the S147 and S153 conditional keys, all exits and error examples A to O re-solved; plot positions checked character by character.
- Minutes per day in U6, days 155 and 156, and response day 157 (30-minute response).
- Sensitivity controls (no betting, family-sex model replaced, object data only, no personal surveys) and calculator days 148 to 155 against days.csv; MP3 and MP4 placements against the scope.
- No multiplication rule or formal tests (progression limits).
- unitplan.py check.

Not checked: section plans, days, items. External links (no network in this session).

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s08.md day list rows 140, 141, 156, 157 replaced with the days.csv notes.
2. s08.md line 20: 175 of 760 minutes, 23.0 percent, with the forty excluded assessment minutes named; unit counted among the scope's 8 of 8 units.
3. s08.md line 7 and the field 5 owners: sections now follow days.csv 8.1 to 8.4.
unitplan.py check: 0 failures on s08.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-7:8": {"docs/courses/math-grade-7/s08.md": "1b9f4ca42b9fdc53"}} -->
