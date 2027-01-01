STATUS: FAIL  
Line: section math-grade-6 8.5

I read the complete section plan, all 22 non-day pieces, the unit plan, the applicable course and assessment records, and the governing lesson and engine rules. The assessment covers the intended statistics content, preserves the independent choice of measures and provides all 18 changed retries. One FIRM stands. Day 157 counts revision of the original assessment toward an independent-work requirement that specifies a parallel case. The section needs that allocation corrected before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-6/u08-5.md:158-161` | FIRM | engine | `ENGINES.md:108` requires Respond independent work on a parallel case, “never the same item.” Lines 54 and 155 make the independent-work floor binding on this kit. Of the 15 minutes labeled On your own, 5 + 5 revise the original assessments. Only 5 minutes before the exit use the changed case. That leaves 5 qualifying minutes against the required 13. Even including the separate exit would give only 10. The same allocation survives on the 45-minute path. | Keep the unit's 5 feedback, 20 repair, 10 revision and 10 retry minutes. Run the first 10 repair minutes as Groups. Make the remaining 10 repair minutes independent, with 3 for First change, 2 for individual evidence, 3 for Then and the extra case, and 2 for independent checking. Follow with the 10 revision minutes and first 5 retry minutes in the same 25-minute On your own block. Finish with the 5-minute exit. The changed practice and checking give 8 qualifying minutes plus 5 on the unseen retry, reaching 13 even without counting the evidence form or revision. Change the day and CSV together. |
| `docs/courses/math-grade-6/u08-5.md:11` | SOFT | content | “Only the original observations preserve exact repeats” can be read as excluding a correctly constructed dot plot. P1c specifically rewards a display that preserves those repeats. | Replace the sentence with “A dot plot preserves every recorded length and its frequency. Grouped bins and a five-number summary can hide exact repeats.” |
| `docs/courses/math-grade-6/u08-5.md:157` | SOFT | timing | A student whose first miss is on the short paper may not know the route by the stated deadline, the start of that paper's return. The final 120 seconds already contain 90 seconds of scanning and 30 seconds of redirects. Preassignment makes this repairable without changing the budget. | Put the priority letter on the outside of the private folder during preparation. Have students jot that letter during the report return, verify it against both cues and signal a mismatch. Retain the 90-second scan and 30-second redirect allowance. |
| `docs/courses/math-grade-6/u08-5.md:167-169` | SOFT | other | Field 7 supplies a written task and look-fors but omits the two or three planned questions with their days requested by `UNIT-PLAN.md:268-271`. | Identify P1h-1 and P1h-3 on day 155 and F3-c on day 156 as the planned questions. Refer to their existing item IDs and look-fors. No additional scored questions are needed. |

Counts: 1 FIRM, 3 SOFT

**Data fixes for the lead**

- In `data/plans/math-grade-6/days.csv:158`, day 157, replace `by_hand` with `Groups: targeted repair 10; On your own 25; Exit ticket 5`. Retain `opens` as `Groups: return and sort 5`, `opens_min` as `5`, and the existing goal, evidence IDs and retry designation. The 25-minute block includes the second half of repair, revision and the first half of E157.
- No change to the assessment questions, assigned retry questions, component scores or handback minutes is needed for that correction.

**For the layer above**

- Resolve the receiving time for day 158 before writing that course-check page. `handbacks.csv:185` assigns one minute to the Warm-up, while `scope-and-sequence.md:143` removes the assessment opening on the shorter path. The specified day 158 assessment already occupies 10 + 10 + 15 + 10 = 45 minutes. Preserve that assessment and explicitly allocate a one-minute private return that works on both paths.
- Confirm the five-minute E157 follow-up in the day 160 course plan. `handbacks.csv:186` explicitly records that allocation as pending. Preserve the two course-check repairs and the grade 7 handoff. This is an outstanding receiving allocation, not a failure of an unwritten page.

**For the layers below**

- Apply the independent-work correction and earlier route identification to `d157.md:37-63`. The independent-work FIRM is counted here once.
- The days report records additional page-level clarifications.

**Checked / not checked**

- Read `lessons.txt` first, followed by the section plan, opener, feedback form, both display records, folded retries A through R and the three days in order. Checked the complete unit plan, relevant course rules, assessment record, handbacks, materials, item rows, wrong answers, error register, standards parts, ledger and source map.
- Checked the P1 assessment's independent choice and calculation order, F1 through F4, the 18 E157 alternatives, their practice faces and the opener's 18 follow-up cases. The calculation results and diagram data examined agree with the intended mathematics.
- Checked the 23 report judgments and 24 short-paper judgments against `u08-1/record.md:18-28`. Marking arithmetic is 30 × 110 seconds = 55 minutes, 30 × 70 seconds = 35 minutes, and 30 × 270 seconds = 135 minutes. Total 225 minutes. These remain untested classroom estimates.
- Both requested day-shape reports completed with zero exceptions. The full filtered lesson check stopped with a traceback. The course-specific equivalent, with browser printing disabled for the read-only sandbox, returned zero failures for all three days and 22 pieces. The structural frame check returned zero failures.
- Verified the adaptation's mathematical purpose against [Illustrative Mathematics, grade 6, unit 8, lesson 18 preparation](https://im.kendallhunt.com/MS/teachers/1/8/18/preparation.html) and its [student tasks](https://im.kendallhunt.com/MS/students/1/8/18/index.html). The error predictions are identified as from memory in the curriculum. No outside empirical claim about the proposed timings is made here.
- Checked SVG coordinates and supplied values for mathematical agreement. Printed pagination, physical writing space and classroom execution were not verified. Days 158 through 160 have no receiving day files yet.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:8.5": {"courses/math-grade-6/u08-5/feedback.md": "e527a71d20958337", "courses/math-grade-6/u08-5/opener.md": "af6c9a7b24416bfe", "courses/math-grade-6/u08-5/report-grid.md": "8014926c9d16d6b8", "courses/math-grade-6/u08-5/retry-a.md": "feb4e0836a3dc676", "courses/math-grade-6/u08-5/retry-b.md": "91867cfc7bc0d2c9", "courses/math-grade-6/u08-5/retry-c.md": "271890aef2cd2ff6", "courses/math-grade-6/u08-5/retry-d.md": "125e34d6ed0350fe", "courses/math-grade-6/u08-5/retry-e.md": "aa55194bbd4c3c2f", "courses/math-grade-6/u08-5/retry-f.md": "8082d954c6dbc149", "courses/math-grade-6/u08-5/retry-g.md": "d73b5ec33310658c", "courses/math-grade-6/u08-5/retry-h.md": "9c9866eebfa4546b", "courses/math-grade-6/u08-5/retry-i.md": "3aefb7612e187913", "courses/math-grade-6/u08-5/retry-j.md": "6b3b4252e458a214", "courses/math-grade-6/u08-5/retry-k.md": "5ed0383d9a1e5962", "courses/math-grade-6/u08-5/retry-l.md": "40c9f825291ba87c", "courses/math-grade-6/u08-5/retry-m.md": "eca5f9dfb7b69497", "courses/math-grade-6/u08-5/retry-n.md": "c6bfdf306c88e7d5", "courses/math-grade-6/u08-5/retry-o.md": "7027be3c58f5182c", "courses/math-grade-6/u08-5/retry-p.md": "d2dd8b5194dc3afa", "courses/math-grade-6/u08-5/retry-q.md": "ab94b2d8ea748b40", "courses/math-grade-6/u08-5/retry-r.md": "bddf5d47c7abb137", "courses/math-grade-6/u08-5/short-grid.md": "710db9d04619fc5c", "docs/courses/math-grade-6/u08-5.md": "6d29db6250885ada"}} -->
