STATUS: PASS
Line: frame english-language-arts-grade-3 (trusted final read)

Read the whole frame (docs/courses/english-language-arts-grade-3/frame.md) against its frames.csv and course-list.csv rows, all 28 grade 3 rows of data/progressions/ela.csv (with the grade 2 and grade 4 rows as context), the ELA lens, RUBRIC-ELA.md, AGENTS.md "Reads and stamps" and DEFAULTS.md. No hard fault was found: the day and minute arithmetic holds, every owned row is placed exactly once, the seams and hand-ons match the rows, and the standards text is accurate. The frame passes with four SOFT findings.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/english-language-arts-grade-3/frame.md:158 | SOFT | bookkeeping | Unit 2 lists L.3.1b and L.3.1c as owned standards, and its cell says that plurals (1b) and abstract nouns (1c) "are continued in unit 4". Its closing line "Lettered parts of these standards taught in another unit" names L.3.1a, L.3.1f and L.3.3b but leaves out L.3.1b and L.3.1c. Unit 4 (line 160) says "Grammar continued from unit 2", but unit 2 never teaches plurals or abstract nouns. Unit 4 is where they are first taught. | In unit 2's closing line, replace "L.3.1a, L.3.1f (unit 3); L.3.3b (unit 3, unit 4)." with "L.3.1a, L.3.1f (unit 3); L.3.1b, L.3.1c (unit 4); L.3.3b (unit 3, unit 4).". In unit 4, replace "Grammar continued from unit 2 on the water texts: regular and irregular plurals (L.3.1b) and abstract nouns (1c)" with "Grammar on the water texts: regular and irregular plurals (L.3.1b) and abstract nouns (1c), the parts of e3-word-forms waiting from unit 2". |
| docs/courses/english-language-arts-grade-3/frame.md:157 | SOFT | bookkeeping | Unit 1 places RF.3.3b in unit 2 ("Study Latin suffixes from unit 2") and RF.3.3c in unit 3 ("Independent multisyllable decoding begins in unit 3"). Its closing deferral line does not name either part. Units 2 and 3 also do not name them as continued, which lines 41 to 42 require. | Add "RF.3.3b (unit 2); RF.3.3c (unit 3)" to unit 1's closing line. In unit 2, add "Skills block: Latin suffixes (RF.3.3b, continued from unit 1)." In unit 3, add "Skills block: independent multisyllable decoding (RF.3.3c, continued from unit 1)." |
| docs/courses/english-language-arts-grade-3/frame.md:48 | SOFT | unclear count | "Five of eleven designated anchors are informational (45.5 percent)" cannot be traced in the Units table. The table labels about twenty texts as anchors, and the frame never names the eleven. The arithmetic (5/11 = 45.5) is right. The rubric reports this share in words and does not score it. | Name the eleven designated anchors in one parenthesis, or reword the claim as "counted from the course text records in the scope and sequence; provisional 5 of 11 informational". |
| docs/courses/english-language-arts-grade-3/frame.md:44 | SOFT | review not named | Line 44 says that later units practice every placed row again and that the table names those returns as review. No later unit names e3-text-questions, e3-pictures-and-words (its row says it is practiced on the unit 2 life-cycle diagrams), e3-reading-range, e3-academic-words or e3-story-parts as review. | Name these returns in the later units. For example, in unit 2 add "Review: e3-pictures-and-words on the life-cycle diagrams and habitat photographs; e3-text-questions on every anchor". In unit 4 add "Review: e3-story-parts on the well story; e3-academic-words on the water word list". Otherwise, soften line 44 to "most placed rows". |

Counts: 0 FIRM, 4 SOFT.

For the layer above: none.

Checked:
- frames.csv: units 4, days 160, minutes 90 to 90, 5 per week, 32 weeks (160/5 = 32). The frame says the same: 4 units, 160 days, a 90-minute block five days a week.
- Days: 39 + 38 + 39 + 37 = 153 unit days. Course level: check 1 (2 + 1) and check 2 (2 + 2) give 7 days. 153 + 7 = 160. The cross-subject day ranges agree: unit 2 is days 40 to 77, check 1 is days 78 to 80, unit 3 is days 81 to 119 (39 days), unit 4 is days 120 to 156 and check 2 is days 157 to 160.
- Source map: module 1 has 11 + 12 + 14 = 37 lessons, +2 screens = 39. Module 2 has 14 + 12 + 12 = 38. Module 3 has 12 + 14 + 13 = 39. Module 4 has 12 + 14 + 13 = 39, -2 = 37. The base total is 153 lessons.
- Skills block: 10 x 5 = 50, 20 x 3 = 60, 5 x 2 = 10 and 15 x 2 = 30, for 150 minutes a week = 30 x 5. Each day comes to 30 minutes: Monday 10 + 20 and Tuesday 10 + 5 + 15. The 60-minute lesson plus the 30-minute block makes 90, the frames.csv figure. The 90-minute block is supported by LESSON-DAY.md line 368.
- Placement: all 28 grade 3 rows appear exactly once (unit 1 has 15, unit 2 has 7, unit 3 has 5, unit 4 has 1). No row of another grade is claimed. Every grade 3 `assumes` points to grade 2 rows, so no unit order is forbidden.
- Seams: all 30 grade 2 rows whose `hands_on` names a grade 3 row appear in the "Picked up" table, under the right grade 3 row. Every hand-on to grade 4 matches the grade 4 rows' `assumes`.
- Models carried agree with each row's model_in and model_out.
- Owned standards against the rows' codes and the CCSS wording, checked from knowledge: RL, RI, RF.3.3a to d, RF.3.4a to c, W.3.1 to 3.8 and 3.10, SL.3.1 to 3.6, and L.3.1a to i, L.3.2a to g, L.3.3a and b, L.3.4a to d, L.3.5a to c and L.3.6. The frame's lettered-part descriptions are accurate. W.3.9 does not exist in grade 3, which is correct.
- Course checks ask only what has been taught by then: check 1 covers RL.3.1 to 3.4, RL.3.7, RI.3.1 to 3.5 and RI.3.8 after unit 2, and check 2 covers W.3.1 and RI.3.9 after units 3 and 4. The oral reading checks are in fall, winter and spring, matching the fluency row.
- Rubric shares: the writing shares are 30/35/35, as the rubric sets for grades 3 to 5. The informational share of 45.5 percent is near the rubric's 50/50, which is reported and not scored.
- Facts: Booker T. Washington's 1901 account, the 1930s Kentucky packhorse librarians, The Wonderful Wizard of Oz (1900), the "tribe" chapters of Peter Pan, the 420 to 820 band for grades 2 to 3 and the 740 to 1010 band for grades 4 to 5.
- The record sheet count: 3 x 4 = 12.
- `python -X utf8 scripts/frame.py check`: "frame english-language-arts-grade-3: 0 failure(s)"; note: 4 units, 160 days (153 in units, 7 for checks and respond days).

Not checked: scope and sequence, days.csv, unit plans, days. The other courses' frames, for the cross-subject claims about social studies and science units and days, were also not checked. Base-text lesson counts were not checked against the source zips.

<!-- read-hashes {"frame:english-language-arts-grade-3": {"docs/courses/english-language-arts-grade-3/frame.md": "3332243a425fc6f1"}} -->
