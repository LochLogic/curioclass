STATUS: PASS
Line: ss precalculus (trusted final read)

Read cold: docs/courses/precalculus/scope-and-sequence.md in full and every row of data/plans/precalculus/days.csv (scope columns only), against frame.md, the course's frames.csv and course-list.csv rows, the 25 pc- rows of data/progressions/math.csv, DEFAULTS.md, the standards lists and the brief's context files. The scope and days.csv agree with the frame on unit count, order, names, day spans (16, 16, 14, 16, 14, 19, 13, 18, 11, 14 = 151 plus 9 = 160), checks, readiness days, seams, modeling cycles and safety controls, and every owned code is taught and then assessed in its unit. The read found four FIRM faults: check 3's extended task contradicted the frame, a ship "located" from one time difference, a finite table said to show divergence, and two wrong Calculus day references. All four are fixed in the scope's home. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:117, :119, :168; days.csv days 159, 160 | FIRM | contradicts frame | The frame sets check 3's extended task as "one extended task joining two of units 7 to 9" (an ellipse traced parametrically, units 8 and 9, or a polar curve rotated by a matrix, units 7 and 8). The frame also says a check right after a unit's end draws no new items on that unit. The scope and day 159 used a parametric path read for its rate at an instant instead, which samples CUR-PC.15, a unit 10 code, with fresh items. | Day 159 goal, codes and note changed to the frame's ellipse traced parametrically as (a cos t, b sin t), units 8 and 9, coded CUR-PC.12; CUR-PC.13, with no items on unit 10. Day 160 codes changed from CUR-PC.15 to CUR-PC.13. The table cell (line 117), the clause about unit 10's rate skill (line 119) and the For the lead note (line 168) now match. |
| scope-and-sequence.md:103; days.csv day 139 | FIRM | wrong content, contradicts frame | The text said to "locate a ship from the time difference of two shore signals". One time difference fixes only one branch of a hyperbola, not a position, and the frame's extension says so ("explain why the ship's precise position is still unknown"). | Day 139 goal now reads: sketch the branch of possible ship positions from the time difference of two shore signals, and explain why one time difference does not fix the ship's position. Line 103 now reads "the branch of possible ship positions from two shore signals (day 139)". |
| days.csv day 146 | FIRM | wrong content, contradicts progression | The goal said students "see that one grows without bound and one does not" from partial-sum tables. A finite table cannot show divergence. pc-sequences-series-binomial and the frame give both results to students and ask what the table suggests and what it leaves undecided. | Goal now reads: compare one partial-sum table of the two series, with the results given (the first grows without bound, the second stays bounded), and say what the table suggests and what it leaves undecided. |
| scope-and-sequence.md:127, :137 | FIRM | claim the source does not support | The Handed on to Calculus table cited Calculus day 1 for the informal-limits seam. Calculus day 1 says the seam is carried by day 2. The table also cited Calculus day 98 for the logistic model, but day 98 is the cooling draft; Calculus retrieves pc-exp-log-models on day 97 (and reads the logistic model on day 99). | Day 1 changed to 2. The day 98 row changed to "97, Exponential growth and decay models; the logistic model read and fitted, Days 39 and 42". |
| scope-and-sequence.md:7 | SOFT | frame wording | The frame says Fluency days fall "mostly in units 3, 4 and 5". The scope places 6 of 12 there, which is half, not most. | Accepted. |
| scope-and-sequence.md:73 | SOFT | reason misread | The scope drops the sum-of-two-sines extension "because the frame puts sums of sinusoids out of the unit". The frame excludes them only "beyond the extension". Dropping an optional extension is allowed. | Accepted. A better reason would be that three rows fill the unit's 16 days. |
| days.csv day 4 | SOFT | retrieval not named | The frame's Source map (1.6) says to retrieve the absolute-value graph from alg1-piecewise-absolute-value. Day 4 reads absolute value as a piecewise rule but does not name that retrieval. | Accepted. See For the layer above. |

Counts: 4 FIRM, 3 SOFT.

For the layer above: the frame's Source map row 1.6 names a retrieval of alg1-piecewise-absolute-value. That row is neither in the frame's Seams table nor in any pc- row's assumes, so its grade-count treatment is unstated. This is a note only; nothing was edited.

For the layers below: none. No unit plans exist yet; the s01 to s10 unit plans should carry the day 139, 146 and 159 wording as it now stands.

Checked:
- Days 1 to 160 have no gaps. Stretches match the frame's day spans and the frame's calendar line. Kinds total 96 Understanding, 22 Application, 12 Fluency, 17 Check and 13 Respond, as the scope states. Fluency is 12 of 151 unit days, 6 of them in units 3 to 5.
- Week claims hold at 5 days a week: unit 1 is weeks 1 to 4, check 1 week 10, check 2 weeks 20 to 21, unit 10 weeks 29 to 32, and check 3 week 32.
- In every unit, each frame-owned code (including the lettered parts) is taught on an Understanding, Application or Fluency day before it is assessed, and it appears on the unit's end day. No unit day claims another unit's owned code; day 121's CUR-PC.8 is a named revisit. Every code in days.csv exists in the CCSS or curio-math-electives lists.
- Minutes on earlier courses' rows: 14.5 review days come to 725 minutes, matching the frame row by row (1.5 + 2 + 2 + 2 + 7 x 1). Adding readiness (30) and 70 openings (350) gives 1,105 of 7,550 minutes, 14.6 percent, under the 15 percent cap. The 13 opening-retrieval days match the list.
- Seams: every retrieval and readiness day matches the frame's Seams table. Readiness checks fall on days 49, 101 and 132, each in the last ten minutes. Day 1 of every unit stays clean.
- Modeling: for units 3, 6, 7 and 8, the draft, feedback and revision days hold, and no revision falls on an end day or on a day that first teaches a topic. Unit 6 sits twice (days 85 and 97). The tide task runs a compact cycle on day 63.
- Practices: the scope's MP days cover the frame's C3 placement for all eight practices.
- Shorter path: the 10 fold-ins do not overlap, none lands on an opening-retrieval day, and the first five follow the frame's senior-calendar order.
- Facts and worked numbers: (-1 + root 3 i) cubed = 8 (modulus 2 cubed, argument 3 x 120 degrees); r = 4 cos theta is (x - 2)^2 + y^2 = 4; the carbon-14 half-life is about 5,730 years; ln(y/(L - y)) is linear in t for a logistic model. Compass and peg safety lines are present on every compass or string day (50, 82, 132, 134, 135, 136, 142) and match the progression's wording.
- sequence.py check precalculus: 0 failures. frame.py check: 0 failures for precalculus.

Not checked: unit plans, section plans, days, items.

The read found 4 FIRM. Fixed in the scope and re-checked:
1. Check 3's extended task now follows the frame: an ellipse traced parametrically (units 8 and 9), coded CUR-PC.12; CUR-PC.13, with no items on unit 10. Changed in days.csv days 159 and 160 and in scope lines 117, 119 and 168.
2. The ship task now sketches the branch of possible positions and explains why one time difference does not fix the position. Changed in days.csv day 139 and scope line 103.
3. The series table now gives both results and asks what the table suggests and leaves undecided. Changed in days.csv day 146.
4. The Calculus day references are corrected (1 to 2; 98 to 97, with days 39 and 42). Changed in scope lines 127 and 137.

SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

Final message to the lead: STATUS: PASS. The read found 4 FIRM and 3 SOFT; all 4 FIRM are fixed. Check 3's extended task now follows the frame's ellipse traced parametrically (units 8 and 9) instead of resampling unit 10's rate code. Day 139's ship now gets a hyperbola branch, not a fixed position. Day 146's partial-sum table no longer "shows" divergence. The Calculus handoff day references are corrected. Files changed: docs/courses/precalculus/scope-and-sequence.md and data/plans/precalculus/days.csv (days 139, 146, 159 and 160 only; other rows byte-identical). sequence.py check: 0 failures. gate --course precalculus: 0 new failing lines. No unit plans exist, so none were touched.

<!-- read-hashes {"ss:precalculus": {"docs/courses/precalculus/scope-and-sequence.md": "d9af966d32030228", "data/plans/precalculus/days.csv": "c264b8d7d33be542"}} -->
