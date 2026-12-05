STATUS: PASS
Line: frame english-language-arts-grade-6 (trusted final read)

I read the whole frame against frames.csv, course-list.csv, all 29 grade 6 rows of data/progressions/ela.csv (with the grade 5 and grade 7 rows for `assumes` and hand-offs), the ELA lens and RUBRIC-ELA.md. It has no hard faults. The unit and day counts, minutes, placement of rows, standards coverage, hand-offs and the arithmetic I could check all hold. The open question is settled under "For the layer above": the row's "first scale" names the wrong column, and the frame correctly and consistently gives the band as Lexile.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/english-language-arts-grade-6/frame.md:176 | SOFT | timing | Unit 3 hears its talks at "three minutes each including transition/question", but line 161 sets each talk at "two to three minute[s]". A 3-minute talk leaves 0 seconds for transition and question; only talks held to about 2 to 2.5 minutes fit. The days still run (11 x 3 = 33 of 50 minutes), so this is not a hard fault. | At line 161, change "A two to three minute talk" to "A two-minute talk (at most two and a half)". Or, at line 176, budget 3.5 minutes each (11 x 3.5 = 38.5 of 50). |
| docs/courses/english-language-arts-grade-6/frame.md:206-209 | SOFT | internal count | "about 31 original texts", but the list that follows adds up to 34: 1 novella, 4 stories, 9 poems, 1 play, 1 retelling, about 8 articles, 2 editorials, 2 letters, 1 notice, 2 ads, 1 talk and 2 recordings. | Change "about 31" to "about 34", or drop the two course recordings from the list and say "about 32". |
| docs/courses/english-language-arts-grade-6/frame.md:178 (and 157-164) | SOFT | checkability | "eight informational groups and five literary groups, 61.5 percent" (8/13 = 61.5 is right). The Units table never marks which texts are anchors: units 3 and 4 each have an original story with no anchor or paired label. So the count cannot be checked from the frame, and a naive count finds 6 to 7 literary texts. | In the Texts cell of units 3 and 4, mark the weather-log story and the Hangul story as anchor or paired. Unit 2's cell already marks its anchors this way. |
| docs/courses/english-language-arts-grade-6/frame.md:105, 162 | SOFT | seam consistency | The seam table hands e5-figurative to unit 4, because e6-word-strategies assumes it. Unit 4's "First-use retrieval" list leaves it out, and unit 5 lists it as first-use retrieval instead. Line 110 says each pick-up is retrieved at its first use. | Add "simile and metaphor (e5-figurative), for word relationships" to unit 4's first-use list and say "met again" in unit 5. Or remove e5-figurative from the line 105 seam row. |
| docs/courses/english-language-arts-grade-6/frame.md:160 | SOFT | content precision | "the figurative 'an eye for an eye'". In Hammurabi's code (laws 196 to 197) the phrase is a literal punishment. It is figurative only in present-day use. As written, the line could teach that the code meant it figuratively. | Write: "'an eye for an eye', literal in the code and figurative in present-day speech, as an example of how a phrase's meaning shifts". |
| docs/courses/english-language-arts-grade-6/frame.md:172 | SOFT | wording | "using unfamiliar unit 3 content" contradicts itself: unit 3 content is familiar, not unfamiliar. | Write: "about a new forecasting instrument not taught in unit 3, drawing on unit 3's weather knowledge". |

Counts: 0 FIRM, 6 SOFT.

For the layer above:
- **e6-reading-range (data/progressions/ela.csv), notes: "The 2012 supplement's 6 to 8 band (925 to 1185 on its first scale)".** This names the wrong scale. Figure 1 of the 2012 Supplemental Information for Appendix A gives six measures in this column order: ATOS, Degrees of Reading Power, Flesch-Kincaid, The Lexile Framework, Reading Maturity, SourceRater. Its first scale is ATOS, where grades 6 to 8 are 7.00 to 9.98. The values 925 to 1185 are the Lexile column, the fourth measure. Fix: replace "925 to 1185 on its first scale" with "925L to 1185L on the Lexile scale, Figure 1's Lexile column". The frame is not at fault. It states the band once (line 42, "925L to 1185L in Figure 1 of the 2012 supplement"), names the Lexile scale correctly, and says nothing that conflicts with it. APPROACH-ELA.md line 35 also gives it as Lexile.
- No other row is false or unreachable.

Checked:
- frames.csv and course-list.csv rows: 6 units, 160 days, 50 minutes, 5 a week, 32 weeks, year. The frame agrees: 160 / 5 = 32.
- Unit days: 32 + 26 + 24 + 22 + 24 + 20 = 148, plus 12 course-level days = 160. `frame.py check` reports 0 failures for english-language-arts-grade-6.
- Day ranges: unit 1 is days 1-32, unit 2 33-58, check 1 59-62, unit 3 63-86, unit 4 87-108, check 2 109-112, unit 5 113-136, unit 6 137-156 and check 3 157-160. Every end, mid and response day named on line 174, and every day in the cross-subject table, falls inside its own unit.
- All 29 grade 6 rows are placed once each (10, 5, 3, 4, 5 and 2 across the units), and no row of another grade is claimed. Every `assumes` is a grade 5 row, so the order of units is unconstrained.
- Every `hands_on` and `assumes` link is matched both ways in the CSV. The frame's seam and hand-off tables agree with the rows.
- Standards: every RL (1-7, 9, 10), RI (1-10), W (1-10), SL (1-6) and L (1-6) grade 6 code is owned. Each lettered part is named in its teaching unit, and the wording I checked against the CCSS standard text matches.
- Writing calendar: 9 pieces, 3 of each type, 3 through the full process and 6 on demand. This matches the row minimums.
- Arithmetic:
  - Conferences: 7 or 8 pupils x 1.5 minutes leaves 4.5 or 3 minutes of each 15-minute slot, and covers 30 pupils every two weeks.
  - Fluency check: 8 pupils x 2 minutes = 16 minutes a day.
  - Unit 6 talks: 15 x 2.5 = 37.5 minutes.
  - Anchor share: 8 / 13 = 61.5 percent.
- Facts:
  - Stele found 1901 and held in Paris; King's translation 1910; Legge's Shoo King 1865.
  - Rosetta Stone taken by the British in 1801; Hangul made 1443 to 1446.
  - Cline's 1900 report in the Monthly Weather Review, and his wife's death.
  - About 18,000 dead or missing in 2011; 17 U.S.C. 105.
  - Stevenson 1885, Rossetti 1872.
- Reading-level statement compared with the row and APPROACH-ELA.md.

Not checked: scope and sequence, days.csv, unit plans, days. I also did not check the other courses' unit day claims in the cross-subject table, or the Hasbrouck and Tindal figure, which is the row's own citation.

<!-- read-hashes {"frame:english-language-arts-grade-6": {"docs/courses/english-language-arts-grade-6/frame.md": "f1d655d0c0483c6c"}} -->
