STATUS: PASS
Line: unit music-grades-9-to-12 06

I read docs/courses/music-grades-9-to-12/s06.md in full, its plan_facts merged view, days.csv rows 161 to 166 (all columns), the frame's unit 6 row, Seams and course rules, the scope and sequence's unit 6 entry, UNIT-PLAN.md ("Facts live in data", "The rules", the unit plan fields, "Length"), APPROACH.md and the AGENTS.md read rules. The unit has no owned ids. It matches the layers above on days, kinds (U1, F1, A3, C1), retrieval rows, the unscored placement record, the "existing work counts" rule and the rule that a short sitting alone never places a student. The works are the frame's three revisits, with correct rights lines: Mussorgsky and Petzold are public domain, and Shaw is described and linked. The timings add up: day 162 is 5 + 36 + 4, day 164 is 5 + 10 + 22 + 5 + 3, and day 166 is 3 + 5 + 34 + 3, all 45. The day 164 group sharing is about 6 groups of 5 in 22 minutes, about 3.5 minutes a group, which one teacher can run. Verdict: PASS, with SOFTs only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/music-grades-9-to-12/s06.md:56 | SOFT | content | The "Meets" sample cites "the new dotted rhythm in B" on the Minuet in G (BWV Anh. 114). The piece's only dotted values are phrase-end dotted halves, which also close A. That makes a weak and arguably wrong distinguishing feature. | Replace "citing the new dotted rhythm in B" with "citing B's opening move to D major, the dominant". |
| docs/courses/music-grades-9-to-12/s06.md:17 | SOFT | content | Partita for 8 Voices is dated "2009 to 2012". The frame dates it 2012, and the composition is usually given as 2009 to 2011 (recording 2012). | Write "(composed 2009 to 2011, recorded 2012; Pulitzer 2013)", or match the frame's "2012". |
| docs/courses/music-grades-9-to-12/s06.md:41 | SOFT | data-agreement | A day 165 retrieval miss is deferred to "Units 9 and 10". The days.csv day 162 note and UNIT-PLAN rule 6 put the reteach in the next day's warm-up. | Write: "Miss: noted on day 166's review record; reteach in day 168's opener (unit 7), whole class if more than a third missed, otherwise a small group." |
| docs/courses/music-grades-9-to-12/s06.md:23 | SOFT | other | "Carried" lists seven Level 1 models and leaves out `describe-interpret-judge`, which day 164's `mu-g9-respond` retrieval uses. | Add `describe-interpret-judge` (retrieved 164) to the list. |

Counts: 0 FIRM, 4 SOFT.
Data fixes for the lead: none
For the layer above: none
Checked / not checked:
- Checked: days.csv rows 161 to 166 against the Day list (verbatim) and the kinds header; the retrieval rows on days 162 to 165; that the unit claims no ids; that the placement rules match the frame and scope; the minute sums; the showing and consent lines; that the family note is in both languages; that the works and rights match the frame; and `unitplan.py check` (PASS).
- Not checked: the Shaw and IMSLP pages were not opened (the plan marks recordings "browser check").
The read found 0 FIRM. This is a no-edit final: nothing was changed.

<!-- read-hashes {"unit:music-grades-9-to-12:6": {"docs/courses/music-grades-9-to-12/s06.md": "49d5e6c67276becc"}} -->
