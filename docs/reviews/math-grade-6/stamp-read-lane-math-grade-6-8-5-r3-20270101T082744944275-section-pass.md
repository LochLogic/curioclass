STATUS: PASS  
Line: section math-grade-6 8.5

I read the section plan in full, all 22 non-day pieces, the complete unit plan, the relevant course rules and CSV records, and the teaching and assessment handoffs. The section preserves the independent assessment, the original dated choice, the revision opportunity and a changed retry for each of the 18 error letters. The mathematical content and allocation agree with the unit plan. Three SOFT findings remain. The section is ready for Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-6/u08-5.md:11` | SOFT | content | “Only the original observations preserve exact repeats” could be read as excluding a correctly constructed dot plot. P1c specifically requires a display preserving those observations. | Write “A dot plot preserves each original observation, including repeats. Bins and quartiles can hide their exact values and counts.” |
| `docs/courses/math-grade-6/u08-5.md:45` | SOFT | key | The H sample describes 8 centimeters by repeating the supplied mean label. The stronger `s08-X157h` key explains its equal-share meaning. Both identify the correct quantity, but the section sample leaves the expected interpretation less clear. | Replace the first answer sentence with “Eight centimeters is the equal-share length, or balance point, of the readings.” Keep the average-distance explanation. |
| `docs/courses/math-grade-6/u08-5.md:166-168` | SOFT | other | Field 7 gives the written evidence and marking instructions but omits the two or three planned questions requested by `UNIT-PLAN.md:268-270`. The actual questions are available elsewhere in the plan. | Identify P1d and P1h-3 on day 155 and the private remaining-question prompt on day 157 in field 7. Preserve independent written responses. |

Counts: 0 FIRM, 3 SOFT

Data fixes for the lead: none.

For the layer above: none.

For the layers below: Day 157 has two SOFT findings concerning the sorting deadline and the home assignment of a retry. Days 158 to 160 are unwritten. Their writers must carry `handbacks.csv:185-186`, including the separate five-minute unresolved-retry allocation on day 160, which the row explicitly marks pending. Day 159 must retain the report without rescoring.

Checked / not checked:

- Read `lessons.txt` first, followed by the complete section plan, opener, Feedback form, both assessment grids and all 18 folded retry masters.
- Checked the unit plan, section ownership, applicable frame and scope lines, defaults, engine and lesson rules, and relevant assessment, practice, wrong-answer, material, handback, error, ledger and source-map records.
- Both required `dayshape.py` reports returned zero deviations. The reports filter to teaching kinds, so I checked the Respond engine separately in substance.
- The full filtered `lesson.py check` stopped because the sandbox provided no usable temporary directory. `frame.py check math-grade-6` returned zero failures. The course-specific non-print check for days 155 to 157 and their pieces returned zero failures.
- Checked the assessment arithmetic. Day 155 has 14 + 5 + 21 = 40 investigation minutes and five explanation minutes. Day 156 has 4 + 6 + 16 + 14 = 40 independent minutes and five diagnostic minutes. Both retain their cores on the shorter path.
- Checked report measurements, F2 frequencies, F3 axes and landmarks, F4 measures, the H summary, the O diagram and the Q dot counts against their supplied data. Checked the SVG coordinates for factual agreement. Printed pagination and physical handwriting space remain unverified.
- Confirmed the day 155 adaptation's purpose against [Grade 6, Unit 8, Lesson 18, Using Data to Solve Problems](https://im.kendallhunt.com/MS/teachers/1/8/18/preparation.html). Days 156 and 157 are recorded as original work. The predicted errors are explicitly from memory. Timing estimates remain untested.
- Checked that the assessment retains one report, one component score after revision and no additional score for the parent standard or retry. The record contains 23 report judgments and 24 short-paper judgments.
- No personal measurements, family financial disclosures or unsafe activities are required.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:8.5": {"courses/math-grade-6/u08-5/feedback.md": "e527a71d20958337", "courses/math-grade-6/u08-5/opener.md": "af6c9a7b24416bfe", "courses/math-grade-6/u08-5/report-grid.md": "8014926c9d16d6b8", "courses/math-grade-6/u08-5/retry-a.md": "feb4e0836a3dc676", "courses/math-grade-6/u08-5/retry-b.md": "91867cfc7bc0d2c9", "courses/math-grade-6/u08-5/retry-c.md": "271890aef2cd2ff6", "courses/math-grade-6/u08-5/retry-d.md": "125e34d6ed0350fe", "courses/math-grade-6/u08-5/retry-e.md": "aa55194bbd4c3c2f", "courses/math-grade-6/u08-5/retry-f.md": "8082d954c6dbc149", "courses/math-grade-6/u08-5/retry-g.md": "d73b5ec33310658c", "courses/math-grade-6/u08-5/retry-h.md": "9c9866eebfa4546b", "courses/math-grade-6/u08-5/retry-i.md": "3aefb7612e187913", "courses/math-grade-6/u08-5/retry-j.md": "6b3b4252e458a214", "courses/math-grade-6/u08-5/retry-k.md": "5ed0383d9a1e5962", "courses/math-grade-6/u08-5/retry-l.md": "40c9f825291ba87c", "courses/math-grade-6/u08-5/retry-m.md": "eca5f9dfb7b69497", "courses/math-grade-6/u08-5/retry-n.md": "c6bfdf306c88e7d5", "courses/math-grade-6/u08-5/retry-o.md": "7027be3c58f5182c", "courses/math-grade-6/u08-5/retry-p.md": "d2dd8b5194dc3afa", "courses/math-grade-6/u08-5/retry-q.md": "ab94b2d8ea748b40", "courses/math-grade-6/u08-5/retry-r.md": "bddf5d47c7abb137", "courses/math-grade-6/u08-5/short-grid.md": "710db9d04619fc5c", "docs/courses/math-grade-6/u08-5.md": "67747f44737fd311"}} -->
